import { test } from 'node:test';
import { strict as assert } from 'node:assert';
import * as fs from 'fs';
import * as os from 'os';
import * as path from 'path';
import * as SkillsPack from './SkillsPack';

// npm run test-skills : the zips of the pack, the pack written from the folders of skills, and the client skill of
// this repository in the open format of skills.

test('the CRC of zip files', () => {
    assert.equal(SkillsPack.crc32(Buffer.from('123456789')), 0xcbf43926);
    assert.equal(SkillsPack.crc32(Buffer.alloc(0)), 0);
});

test('a zip holds its files as they are, the same files the same zip', () => {
    const files = new Map<string, Buffer>([
        ['am-x/SKILL.md', Buffer.from('---\nname: am-x\n---\n# X\n')],
        ['am-x/references/python/scheduler.md', Buffer.from('# Scheduler in Python · é\n'.repeat(50))],
        ['am-x/references/empty.md', Buffer.alloc(0)],
    ]);
    const archive = SkillsPack.zip(files);
    assert.deepEqual(SkillsPack.unzip(archive), files);
    assert.ok(archive.equals(SkillsPack.zip(files)), 'no date of the build in it');
    assert.equal(archive.readUInt32LE(0), 0x04034b50, 'a zip');
});

function tempDir(): string {
    return fs.mkdtempSync(path.join(os.tmpdir(), 'skills-pack-'));
}

function put(file: string, text: string) {
    fs.mkdirSync(path.dirname(file), { recursive: true });
    fs.writeFileSync(file, text);
}

test('the pack has every file of every skill, and a zip of each with its folder at the root', () => {
    const engine = tempDir();
    const client = tempDir();
    const site = tempDir();
    put(path.join(engine, 'am-a/SKILL.md'), '# A\n');
    put(path.join(engine, 'am-a/references/one.md'), '# One\n');
    put(path.join(engine, 'am-b/SKILL.md'), '# B\n');
    put(path.join(engine, 'am-b/.hidden'), 'left out');
    put(path.join(client, 'am-calling-apis/SKILL.md'), '# C\n');
    put(path.join(site, 'ai/skills/am-gone/SKILL.md'), 'a skill of an older build');
    const names = SkillsPack.writePack(site, [engine, client, path.join(engine, 'missing')]);
    assert.deepEqual(names, ['am-a', 'am-b', 'am-calling-apis']);
    const pack = path.join(site, 'ai/skills');
    assert.equal(fs.readFileSync(path.join(pack, 'am-a/references/one.md'), 'utf8'), '# One\n');
    assert.ok(!fs.existsSync(path.join(pack, 'am-gone')), 'a skill of an older build goes');
    assert.ok(!fs.existsSync(path.join(pack, 'am-b/.hidden')));
    const zipped = SkillsPack.unzip(fs.readFileSync(path.join(pack, 'am-a.zip')));
    assert.deepEqual([...zipped.keys()], ['am-a/SKILL.md', 'am-a/references/one.md']);
    assert.ok(fs.existsSync(path.join(pack, 'am-calling-apis.zip')));
});

test('a skill of two folders is the one of the later folder, whole', () => {
    const engine = tempDir();
    const openSource = tempDir();
    const site = tempDir();
    put(path.join(engine, 'am-a/SKILL.md'), '---\nname: am-a\n---\n# A of the engine\n');
    put(path.join(engine, 'am-a/references/only-there.md'), '# One\n');
    put(path.join(openSource, 'am-a/SKILL.md'), '---\nname: am-a\n---\n# A\n');
    assert.deepEqual(SkillsPack.writePack(site, [engine, openSource]), ['am-a']);
    const pack = path.join(site, 'ai/skills');
    assert.equal(fs.readFileSync(path.join(pack, 'am-a/SKILL.md'), 'utf8'), '---\nname: am-a\n---\n# A\n');
    assert.ok(!fs.existsSync(path.join(pack, 'am-a/references')));
});

test('a skill of the pack says that it comes from the docs, so nothing writes or deletes it', () => {
    const server = '---\nname: am-a\ndescription: "A."\nmetadata:\n  written-by: server\n  note: "Written again on every commit."\n---\n\n# A\n\nwritten-by: server\n';
    const packed = SkillsPack.inThePack('am-a/SKILL.md', Buffer.from(server)).toString();
    assert.ok(packed.includes('\n  written-by: docs\n  note: "From docs.apimaker.dev.'), packed);
    assert.ok(packed.endsWith('\n---\n\n# A\n\nwritten-by: server\n'), 'its text stays');
    assert.equal(SkillsPack.inThePack('am-a/references/SKILL.md', Buffer.from(server)).toString(), server);
    for (const folder of [SkillsPack.ENGINE_SKILLS, SkillsPack.OPEN_SOURCE_SKILLS, SkillsPack.CLIENT_SKILLS]) {
        for (const [rel, content] of SkillsPack.skillFiles(folder)) {
            if (rel.split('/')[1] !== 'SKILL.md') continue;
            const match = /^---\n([\s\S]*?)\n---\n/.exec(SkillsPack.inThePack(rel, content).toString());
            assert.ok(match && match[1].includes('  written-by: docs\n') && !match[1].includes('server\n'), rel);
        }
    }
});

/** The head of a SKILL.md : its fields, as `key: value` lines (the values of `metadata` indented). */
function head(text: string): Map<string, string> {
    const match = /^---\n([\s\S]*?)\n---\n/.exec(text);
    assert.ok(match, 'a head');
    const fields = new Map<string, string>();
    for (const line of match![1].split('\n')) {
        const field = /^([a-z-]+):\s*(.*)$/.exec(line);
        if (field) fields.set(field[1], field[2].replace(/^"(.*)"$/, '$1'));
    }
    return fields;
}

test('the client skill has the head of the open format and links its parts', () => {
    const folder = path.join(SkillsPack.CLIENT_SKILLS, 'am-calling-apis');
    const text = fs.readFileSync(path.join(folder, 'SKILL.md'), 'utf8');
    const fields = head(text);
    for (const field of fields.keys()) {
        assert.ok(['name', 'description', 'license', 'compatibility', 'metadata', 'allowed-tools'].includes(field), field);
    }
    assert.equal(fields.get('name'), 'am-calling-apis');
    const description = fields.get('description')!;
    assert.ok(description.length >= 1 && description.length <= 250, `${description.length} characters`);
    assert.ok(!/[<>]/.test(description) && / Use (when|before|in) /.test(description));
    assert.ok(text.split('\n').length <= 150);
    const parts = fs.readdirSync(path.join(folder, 'references')).filter(name => name.endsWith('.md'));
    assert.ok(parts.length >= 6);
    for (const part of parts) {
        assert.ok(text.includes(`(references/${part})`), `${part} is linked from SKILL.md`);
        const partText = fs.readFileSync(path.join(folder, 'references', part), 'utf8');
        assert.ok(partText.startsWith('# ') && partText.split('\n').length <= 300, part);
        assert.ok(!/\]\((?!https:\/\/)/.test(partText), `${part} links no other file`);
    }
});

test('the skill of the open source engine names the open source packages', () => {
    const files = SkillsPack.skillFiles(SkillsPack.OPEN_SOURCE_SKILLS);
    if (files.size === 0) return; // the project is not next to this one
    assert.deepEqual([...new Set([...files.keys()].map(rel => rel.split('/')[0]))], ['api-maker-moving-from-supabase']);
    const text = [...files.values()].map(content => content.toString()).join('\n');
    assert.ok(text.includes('npm install @sava-info-systems/api-maker-client\n'));
    assert.ok(!/api-maker-(ee|engine)/.test(text));
});

test('the skills of the engine, when the engine is next to this repository', () => {
    if (!fs.existsSync(SkillsPack.ENGINE_SKILLS)) return;
    const names = new Set([...SkillsPack.skillFiles(SkillsPack.ENGINE_SKILLS).keys()].map(rel => rel.split('/')[0]));
    assert.ok(names.size >= 11, `${names.size} skills`);
    // `am-` first, but for the skills the person named with the product (`PRODUCT_NAMED` of the engine's skills.rs).
    const productNamed = ['api-maker-moving-from-supabase'];
    for (const name of names) {
        assert.ok(name.startsWith('am-') || productNamed.includes(name), name);
        assert.equal(head(fs.readFileSync(path.join(SkillsPack.ENGINE_SKILLS, name, 'SKILL.md'), 'utf8')).get('name'), name);
    }
    assert.ok(!names.has('am-calling-apis'), 'the client skill is never written into an account');
});
