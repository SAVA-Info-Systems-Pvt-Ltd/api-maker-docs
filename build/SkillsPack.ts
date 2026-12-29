import * as fs from 'fs';
import * as path from 'path';
import * as zlib from 'zlib';

/*
 * The public pack of the skills for AI agents : site/ai/skills/<skill>/… and site/ai/skills/<skill>.zip.
 *
 * - The skills of the engine are the ones API Maker Enterprise writes into the repository of every account
 *   (.agents/skills, .claude/skills) : api_maker_be_rust/crates/am-core/assets/skills, the project next to this one. A
 *   build without it says so and leaves them out.
 * - The open source API Maker writes one of them, api-maker-moving-from-supabase : the pack has its text, which names the
 *   open source packages, as these docs do. A folder of a later source takes the place of the one before.
 * - In the pack a skill is marked `written-by: docs` : the engine and Launchpad write, change and delete only the folders
 *   marked `written-by: server`, so a skill somebody took from here stays as it is.
 * - The client skill (am-calling-apis) is for the repositories of the apps which call the APIs : the engine never
 *   writes it, it lives here, in skills/.
 * - Each skill is also one zip, its folder at the root of the zip : what claude.ai takes as the upload of a skill, and
 *   what a person unpacks into ~/.agents/skills or ~/.claude/skills.
 *
 * The pack follows the latest version, like the docs. A repository gets the skills of its own engine with its commits.
 */

/**
 * The skills of an engine : in its project next to this one, else a copy of them in engine-skills/. The server which builds
 * docs.apimaker.dev has this repository alone, so the deployment copies them there. This repository itself holds no copy.
 */
function engineSkills(project: string[], copy: string): string {
    const there = path.join(__dirname, '..', '..', ...project, 'crates', 'am-core', 'assets', 'skills');
    return fs.existsSync(there) ? there : path.join(__dirname, '..', 'engine-skills', copy);
}

/** The skills of the engine. */
export const ENGINE_SKILLS = engineSkills(['api_maker_be_rust'], 'enterprise');

/** The skill of the open source engine. */
export const OPEN_SOURCE_SKILLS = engineSkills(['api-maker-community', 'api_maker_be'], 'open-source');

/** The skills of this repository : the client skill. */
export const CLIENT_SKILLS = path.join(__dirname, '..', 'skills');

/** The folder of the pack in the site. */
export const PACK = path.join('ai', 'skills');

/** The two lines of the head of a skill which say that the server writes it again, and what they are in the pack. */
const OF_THE_SERVER = /^  written-by: server\n  note: "[^"\n]*"$/m;
const OF_THE_PACK = '  written-by: docs\n  note: "From docs.apimaker.dev. To change it, copy the folder under another name."';

/** A file of a skill as the pack has it : the head of its SKILL.md says that it comes from these docs. */
export function inThePack(rel: string, content: Buffer): Buffer {
    if (rel.split('/')[1] !== 'SKILL.md') return content;
    const text = content.toString('utf8');
    const end = text.indexOf('\n---\n', 3);
    const head = text.slice(0, end);
    return Buffer.from(head.replace(OF_THE_SERVER, OF_THE_PACK) + text.slice(end), 'utf8');
}

/** Every file of the skills of a folder, by its path below it with `/` (`am-editing-items/SKILL.md`), in order. */
export function skillFiles(folder: string): Map<string, Buffer> {
    const files = new Map<string, Buffer>();
    const walk = (at: string, rel: string[]) => {
        for (const entry of fs.readdirSync(at, { withFileTypes: true }).sort((a, b) => (a.name < b.name ? -1 : 1))) {
            if (entry.name.startsWith('.')) continue;
            const full = path.join(at, entry.name);
            if (entry.isDirectory()) walk(full, [...rel, entry.name]);
            else if (entry.isFile()) files.set([...rel, entry.name].join('/'), fs.readFileSync(full));
        }
    };
    if (fs.existsSync(folder)) walk(folder, []);
    return files;
}

/** The table of CRC-32 (the polynomial of zip files). */
const CRC_TABLE = (() => {
    const table = new Uint32Array(256);
    for (let n = 0; n < 256; n++) {
        let c = n;
        for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
        table[n] = c >>> 0;
    }
    return table;
})();

/** The CRC-32 of bytes, as zip files take it. */
export function crc32(bytes: Buffer): number {
    let crc = 0xffffffff;
    for (const byte of bytes) crc = CRC_TABLE[(crc ^ byte) & 0xff] ^ (crc >>> 8);
    return (crc ^ 0xffffffff) >>> 0;
}

/**
 * A zip of files, each deflated, its path with `/` and in UTF-8. Every entry has the same date (1 January 1980) : the
 * same files make the same zip, build after build.
 */
export function zip(files: Map<string, Buffer>): Buffer {
    const locals: Buffer[] = [];
    const centrals: Buffer[] = [];
    let offset = 0;
    const DOS_TIME = 0;
    const DOS_DATE = (0 << 9) | (1 << 5) | 1; // 1980-01-01
    const UTF8 = 0x0800;
    for (const [name, content] of files) {
        const nameBytes = Buffer.from(name, 'utf8');
        const deflated = zlib.deflateRawSync(content, { level: 9 });
        const crc = crc32(content);
        const local = Buffer.alloc(30);
        local.writeUInt32LE(0x04034b50, 0);
        local.writeUInt16LE(20, 4);
        local.writeUInt16LE(UTF8, 6);
        local.writeUInt16LE(8, 8);
        local.writeUInt16LE(DOS_TIME, 10);
        local.writeUInt16LE(DOS_DATE, 12);
        local.writeUInt32LE(crc, 14);
        local.writeUInt32LE(deflated.length, 18);
        local.writeUInt32LE(content.length, 22);
        local.writeUInt16LE(nameBytes.length, 26);
        local.writeUInt16LE(0, 28);
        locals.push(local, nameBytes, deflated);
        const central = Buffer.alloc(46);
        central.writeUInt32LE(0x02014b50, 0);
        central.writeUInt16LE(20, 4);
        central.writeUInt16LE(20, 6);
        central.writeUInt16LE(UTF8, 8);
        central.writeUInt16LE(8, 10);
        central.writeUInt16LE(DOS_TIME, 12);
        central.writeUInt16LE(DOS_DATE, 14);
        central.writeUInt32LE(crc, 16);
        central.writeUInt32LE(deflated.length, 20);
        central.writeUInt32LE(content.length, 24);
        central.writeUInt16LE(nameBytes.length, 28);
        central.writeUInt16LE(0, 30);
        central.writeUInt16LE(0, 32);
        central.writeUInt16LE(0, 34);
        central.writeUInt16LE(0, 36);
        central.writeUInt32LE(0o100644 * 0x10000, 38); // a plain file, rw-r--r--
        central.writeUInt32LE(offset, 42);
        centrals.push(central, nameBytes);
        offset += local.length + nameBytes.length + deflated.length;
    }
    const directory = Buffer.concat(centrals);
    const end = Buffer.alloc(22);
    end.writeUInt32LE(0x06054b50, 0);
    end.writeUInt16LE(0, 4);
    end.writeUInt16LE(0, 6);
    end.writeUInt16LE(files.size, 8);
    end.writeUInt16LE(files.size, 10);
    end.writeUInt32LE(directory.length, 12);
    end.writeUInt32LE(offset, 16);
    end.writeUInt16LE(0, 20);
    return Buffer.concat([...locals, directory, end]);
}

/** The files of a zip [`zip`] made, read back : path → bytes. */
export function unzip(archive: Buffer): Map<string, Buffer> {
    const files = new Map<string, Buffer>();
    const endAt = archive.lastIndexOf(Buffer.from([0x50, 0x4b, 0x05, 0x06]));
    if (endAt < 0) throw new Error('no end of the central directory');
    const count = archive.readUInt16LE(endAt + 10);
    let at = archive.readUInt32LE(endAt + 16);
    for (let i = 0; i < count; i++) {
        if (archive.readUInt32LE(at) !== 0x02014b50) throw new Error('no entry of the central directory');
        const method = archive.readUInt16LE(at + 10);
        const crc = archive.readUInt32LE(at + 16);
        const size = archive.readUInt32LE(at + 20);
        const nameLength = archive.readUInt16LE(at + 28);
        const extraLength = archive.readUInt16LE(at + 30);
        const commentLength = archive.readUInt16LE(at + 32);
        const localAt = archive.readUInt32LE(at + 42);
        const name = archive.subarray(at + 46, at + 46 + nameLength).toString('utf8');
        const localName = archive.readUInt16LE(localAt + 26);
        const localExtra = archive.readUInt16LE(localAt + 28);
        const data = archive.subarray(localAt + 30 + localName + localExtra, localAt + 30 + localName + localExtra + size);
        const content = method === 8 ? zlib.inflateRawSync(data) : Buffer.from(data);
        if (crc32(content) !== crc) throw new Error(`the CRC of ${name} is wrong`);
        files.set(name, content);
        at += 46 + nameLength + extraLength + commentLength;
    }
    return files;
}

/**
 * Writes the pack into `<siteDir>/ai/skills` from the folders of skills (the engine's, the one of the open source engine,
 * then this repository's) : every file, and `<skill>.zip` of each skill with its folder at the root. A skill which is in
 * two of them is the one of the later folder. A folder which is not there is said and left out. The names of the skills
 * written.
 */
export function writePack(siteDir: string, folders: string[] = [ENGINE_SKILLS, OPEN_SOURCE_SKILLS, CLIENT_SKILLS]): string[] {
    const pack = path.join(siteDir, PACK);
    fs.rmSync(pack, { recursive: true, force: true });
    const skills = new Map<string, Map<string, Buffer>>();
    for (const folder of folders) {
        if (!fs.existsSync(folder)) {
            console.warn(`[skills] ${folder} is not there : its skills are not in the pack.`);
            continue;
        }
        const own = new Map<string, Map<string, Buffer>>();
        for (const [rel, content] of skillFiles(folder)) {
            const [skill] = rel.split('/');
            if (!own.has(skill)) own.set(skill, new Map());
            own.get(skill)!.set(rel, inThePack(rel, content));
        }
        for (const [skill, files] of own) skills.set(skill, files);
    }
    for (const [skill, files] of skills) {
        for (const [rel, content] of files) {
            const target = path.join(pack, ...rel.split('/'));
            fs.mkdirSync(path.dirname(target), { recursive: true });
            fs.writeFileSync(target, content);
        }
        fs.writeFileSync(path.join(pack, `${skill}.zip`), zip(files));
    }
    const names = [...skills.keys()].sort();
    console.log(`[skills] ${names.length} skills in ${path.join(siteDir, PACK)}, each with its zip.`);
    return names;
}
