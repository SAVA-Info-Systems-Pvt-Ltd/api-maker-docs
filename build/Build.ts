import * as path from 'path';
import * as fs from 'fs';
import * as SProcessUtils from './SProcessUtils';
import * as MarkdownText from './MarkdownText';
import * as SkillsPack from './SkillsPack';

const { parseStringPromise, Builder } = require('xml2js');

/*
 * Runs after `mkdocs build` (`npm run build`, see README.md) and finishes the site :
 *
 *   1. sitemap.xml : the lastmod of every page from git.
 *   2. A Markdown twin of every page : site/<page>.md next to site/<page>.html, as plain Markdown
 *      (build/MarkdownText.ts : the snippets resolved, the front matter removed, the site variables
 *      filled, the components and diagrams as text, nothing left which only mkdocs understands).
 *      No page links it : Google found the twins through links and counted each one as a page it does not
 *      index (Search Console, 10 Dec 2026). The "View Markdown" button opens it with a script, llms.txt lists it
 *      (robots.txt keeps Googlebot out of llms.txt), and Caddy sends it with noindex.
 *   3. site/llms.txt : the index of the documentation for AI assistants (title, description,
 *      Markdown URL of every page, grouped like the navigation).
 *   4. site/llms-full.txt : every page in one text file, in navigation order, made to fit an assistant : the code
 *      in TypeScript only (the twin of a page keeps every language), without the raw output of the benchmarks
 *      and without the release notes of v1 to v3. site/llms-<tab>.txt : the same for one tab of the navigation.
 *   5. One language : an assistant writes the code of one language, so a page whose groups of tabs show the code in
 *      the 8 languages also has a twin with the code of each language only, site/<page>.<language>.md
 *      (<page>.python.md), whose links lead to the twins of the same language. site/ai/<language>/llms.txt,
 *      llms-full.txt and llms-<tab>.txt are 3 and 4 with the code of that language. The twin of every page names the
 *      twins of its languages, and site/llms.txt names the files of every language.
 *   6. site/ai/skills/ : the skills for AI agents, every file and a zip per skill (build/SkillsPack.ts) : the skills
 *      of the engines next to this repository, and the client skill of skills/.
 *
 * `Build.ts SERVE <site dir>` writes only 2 to 5 into <site dir>. build/mkdocs_hooks.py runs it
 * after every `mkdocs serve` build, so the Markdown twins also work on the local preview.
 */
class Build {
    rootDir = path.join(__dirname, '..');
    docsDir = path.join(this.rootDir, 'docs');
    mode: 'PROD' | 'TEST' | 'SERVE' = <any>process.argv[2];
    siteDir = process.argv[3] ? path.resolve(process.argv[3]) : path.join(this.rootDir, 'site');
    testReplaceRegex = /`\[TEST\].*`/gmi;
    baseURL = 'https://docs.apimaker.dev/';
    variables: { [key: string]: string } = {};

    async start() {
        this.variables = this.readSiteVariables();
        const nav = this.readNav();
        await this.writeMarkdownTwinsAndLlms(nav);
        SkillsPack.writePack(this.siteDir);
        if (this.mode !== 'SERVE') await this.readSitemapXML();
    }

    // ── 1. sitemap ─────────────────────────────────────────────────────────
    async readSitemapXML() {
        const xml = await fs.promises.readFile(path.join(this.siteDir, 'sitemap.xml'), 'utf8');
        const obj = await parseStringPromise(xml, {
            explicitArray: false, // arrays only when needed
            mergeAttrs: true,     // put attributes alongside elements
        });
        const urlArr: ISitemapItem[] = obj.urlset.url;
        for (const urlItem of urlArr) {
            // The home page is listed as the site itself (build/mkdocs_hooks.py) : its file is index.md
            const htmlUrl = (urlItem.loc.replace(this.baseURL, '') || 'index.html').replace('.html', '.md');
            const mdPath = path.join('docs', htmlUrl);
            const fileChangedAt: string = await SProcessUtils.runCommand(`git log -1 --format="%cd" --date=short -- ${mdPath}`, this.rootDir, true);
            urlItem.lastmod = (fileChangedAt || '').trim();
            if (!urlItem.lastmod) {
                // A page not committed yet (a local build, or a file git does not know) : the date of the file itself.
                try {
                    const stat = await fs.promises.stat(path.join(this.rootDir, mdPath));
                    urlItem.lastmod = stat.mtime.toISOString().slice(0, 10);
                    console.log(`[lastmod] ${mdPath} is not in git yet, using the file date ${urlItem.lastmod}`);
                } catch (e) {
                    console.error(`Unable to find lastmod of file : ${mdPath}`);
                    process.exit(1);
                }
            }
        }

        // Build JS object -> XML
        obj.urlset.$ = { xmlns: 'http://www.sitemaps.org/schemas/sitemap/0.9' };
        delete obj.urlset.xmlns;
        const builder = new Builder({
            xmldec: { version: '1.0', encoding: 'UTF-8' },
            renderOpts: { pretty: true, indent: '    ', newline: '\n' },
        });
        const updatedXml = builder.buildObject(obj);

        await fs.promises.rename(path.join(this.siteDir, 'sitemap.xml'), path.join(this.siteDir, 'sitemap_mkdocs.xml'));
        await fs.promises.writeFile(path.join(this.siteDir, 'sitemap.xml'), updatedXml, 'utf8');
    }

    // ── 2 to 5. markdown twins and llms files ──────────────────────────────
    async writeMarkdownTwinsAndLlms(nav: INavItem[]) {
        const pages: IPageText[] = [];
        const seen = new Set<string>();

        const walk = (items: INavItem[], tab: string, section: string) => {
            for (const item of items) {
                if (item.path) {
                    if (seen.has(item.path)) continue;
                    seen.add(item.path);
                    const page = this.renderPage(item.path, item.title);
                    if (page) {
                        page.tab = tab;
                        page.section = section;
                        pages.push(page);
                    }
                } else if (item.children) {
                    const nextTab = tab || item.title;
                    const nextSection = tab ? (section ? `${section} › ${item.title}` : item.title) : '';
                    walk(item.children, nextTab, nextSection);
                }
            }
        };
        walk(nav, '', '');

        // Pages which are not in the navigation still get their Markdown twin (they are in the sitemap).
        for (const mdPath of await this.walk(this.docsDir)) {
            if (path.extname(mdPath) !== '.md') continue;
            const rel = path.relative(this.docsDir, mdPath).split(path.sep).join('/');
            if (rel.startsWith('v4/common/')) continue;
            if (seen.has(rel)) continue;
            // A file MkDocs did not build (exclude_docs of mkdocs.yml, a snippet) is no page : no twin, not in llms.txt.
            if (!fs.existsSync(path.join(this.siteDir, rel.replace(/\.md$/, '.html')))) continue;
            seen.add(rel);
            const page = this.renderPage(rel, '');
            if (page) {
                // The release notes of v1 to v3 are listed on the summary page, not in the navigation
                const olderRelease = rel.startsWith(Build.RELEASE_NOTES);
                page.tab = olderRelease ? 'Release notes' : 'Other pages';
                page.section = olderRelease ? Build.OLDER_RELEASES : '';
                pages.push(page);
            }
        }
        // The older release notes go with the tab of the release notes, after its pages
        const older = pages.filter(page => page.section === Build.OLDER_RELEASES);
        const others = pages.filter(page => page.section !== Build.OLDER_RELEASES);
        const lastOfReleaseNotes = others.map(page => page.tab).lastIndexOf('Release notes');
        pages.splice(0, pages.length, ...others.slice(0, lastOfReleaseNotes + 1), ...older, ...others.slice(lastOfReleaseNotes + 1));

        // Every page with the code of each language : its links lead to the pages in the same language.
        const known = new Set(pages.map(page => page.path));
        const ofLanguages = new Set(pages.filter(page => page.languages.length).map(page => page.path));
        for (const page of pages) {
            for (const language of Build.LANGUAGES) page.bodies[language.slug] = this.renderBody(page.path, language.slug, known, ofLanguages);
        }

        let written = 0;
        let ofOneLanguage = 0;
        for (const page of pages) {
            const target = path.join(this.siteDir, page.path);
            if (!fs.existsSync(path.dirname(target))) continue; // mkdocs did not build this page
            await fs.promises.writeFile(target, this.twinOf(page, ''), 'utf8');
            written++;
            for (const slug of page.languages) {
                await fs.promises.writeFile(path.join(this.siteDir, Build.pathIn(page.path, slug)), this.twinOf(page, slug), 'utf8');
                ofOneLanguage++;
            }
        }

        const topics = this.topicsOf(pages);
        await fs.promises.writeFile(path.join(this.siteDir, 'llms.txt'), this.buildLlmsIndex(pages, topics, ''), 'utf8');
        // The whole text has the code of TypeScript : what an assistant gets which names no language.
        await fs.promises.writeFile(path.join(this.siteDir, 'llms-full.txt'), this.buildLlmsFull(pages, 'API Maker Documentation (full text)', 'typescript'), 'utf8');
        for (const topic of topics) {
            const ofTopic = pages.filter(page => page.tab === topic.tab);
            await fs.promises.writeFile(path.join(this.siteDir, topic.file), this.buildLlmsFull(ofTopic, `API Maker Documentation : ${topic.tab}`, 'typescript'), 'utf8');
        }
        for (const language of Build.LANGUAGES) {
            const folder = path.join(this.siteDir, 'ai', language.slug);
            await fs.promises.mkdir(folder, { recursive: true });
            await fs.promises.writeFile(path.join(folder, 'llms.txt'), this.buildLlmsIndex(pages, topics, language.slug), 'utf8');
            await fs.promises.writeFile(path.join(folder, 'llms-full.txt'), this.buildLlmsFull(pages, `API Maker Documentation (full text), the code in ${language.name}`, language.slug), 'utf8');
            for (const topic of topics) {
                const ofTopic = pages.filter(page => page.tab === topic.tab);
                await fs.promises.writeFile(path.join(folder, topic.file), this.buildLlmsFull(ofTopic, `API Maker Documentation : ${topic.tab}, the code in ${language.name}`, language.slug), 'utf8');
            }
        }
        console.log(`[llms] ${pages.length} pages, ${written} markdown twins and ${ofOneLanguage} twins of one language, llms.txt, llms-full.txt, ${topics.length} topic files, and the same for each of the ${Build.LANGUAGES.length} languages in ai/.`);
    }

    static RELEASE_NOTES = 'v4/docs/blog/release-notes/';
    /** In the note at the top of each page about a feature of API Maker Enterprise (ENTERPRISE_NOTE of build/mkdocs_hooks.py). */
    static ENTERPRISE_NOTE = 'This page is about [API Maker Enterprise]';
    /** The pages about the code of an app, whose client is open source in every language (CLIENT_DIRS of build/mkdocs_hooks.py). */
    static CLIENT_DIRS = ['v4/docs/supabase/', 'v4/examples/app/'];
    /** The pages of the benchmarks : measured on API Maker Enterprise (BENCHMARKS_DIR of build/mkdocs_hooks.py). */
    static BENCHMARKS = 'v4/docs/benchmarks/';
    static OLDER_RELEASES = 'Older versions';
    /** The languages of the code, as the tabs of the pages name them (MarkdownText), with the name a reader knows. */
    static LANGUAGES: { slug: string; tab: string; name: string }[] = MarkdownText.languages.map(language => ({
        slug: language.slug,
        tab: language.tab,
        name: language.slug === 'typescript' ? 'TypeScript (and JavaScript)' : language.tab,
    }));

    /** v4/docs/schema/schema.md in one language : v4/docs/schema/schema.python.md */
    static pathIn(relPath: string, slug: string): string {
        return relPath.replace(/\.md$/, `.${slug}.md`);
    }

    /** One text file per tab of the navigation : llms-security.txt, llms-build.txt… */
    topicsOf(pages: IPageText[]): { tab: string; file: string }[] {
        const tabs: string[] = [];
        for (const page of pages) if (page.tab && page.tab !== 'Other pages' && tabs.indexOf(page.tab) < 0) tabs.push(page.tab);
        return tabs.map(tab => ({ tab, file: `llms-${tab.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '')}.txt` }));
    }

    /**
     * A page as llms-full.txt has it : the code of one language (renderBody), and without the raw output of autocannon
     * on the pages of a benchmark (its numbers stay).
     */
    slim(page: IPageText, slug: string): string {
        const text = page.header + '\n' + (page.bodies[slug] || page.body);
        if (!page.path.startsWith('v4/docs/benchmarks/')) return text.trim();
        const lines = text.split('\n');
        const out: string[] = [];
        for (let i = 0; i < lines.length; i++) {
            const fence = /^[ \t]*(`{3,}|~{3,})/.exec(lines[i]);
            if (!fence) {
                out.push(lines[i]);
                continue;
            }
            const closing = new RegExp('^[ \\t]*' + fence[1][0] + '{' + fence[1].length + ',}[ \\t]*$');
            let end = i + 1;
            while (end < lines.length && !closing.test(lines[end])) end++;
            const block = lines.slice(i, Math.min(end, lines.length - 1) + 1);
            if (!block.some(line => /[│┌└├]/.test(line))) out.push(...block);
            i = end;
        }
        return out.join('\n').replace(/\n{3,}/g, '\n\n').trim();
    }

    renderPage(relPath: string, navTitle: string): IPageText | null {
        const file = path.join(this.docsDir, relPath);
        if (!fs.existsSync(file)) {
            console.error(`[llms] page not found : ${relPath}`);
            return null;
        }
        const meta = MarkdownText.readFrontMatter(fs.readFileSync(file, 'utf8'));
        const url = this.baseURL + relPath.replace(/\.md$/, '.html');
        const mdUrl = this.baseURL + relPath;
        const page = MarkdownText.render(meta.body, { url, siteUrl: this.baseURL, rootDir: this.rootDir, variables: this.variables });
        const title = (meta.title || page.h1 || navTitle || relPath).trim();
        const header = [`# ${title}`, ''];
        if (meta.description) header.push(`> ${meta.description}`, '');
        header.push(`Source: ${url}`, '');
        // What Enterprise adds, as build/mkdocs_hooks.py marks it on the pages
        const enterprise = meta.body.indexOf(Build.ENTERPRISE_NOTE) >= 0;
        if (!enterprise && relPath.indexOf('v4/docs/enterprise/') !== 0 && relPath.indexOf(Build.RELEASE_NOTES) !== 0) {
            const editions: string[] = [];
            if (page.languages.length > 1 && !Build.CLIENT_DIRS.some(dir => relPath.indexOf(dir) === 0)) editions.push('TypeScript and JavaScript run on API Maker, which is free and open source. The other languages are part of API Maker Enterprise.');
            const named = ['SQL Server', 'Oracle'].filter(name => new RegExp(`\\b${name}\\b`).test(page.text));
            if (named.length) editions.push(`${named.join(' and ')}: with API Maker Enterprise.`);
            if (relPath.indexOf(Build.BENCHMARKS) === 0) editions.push('The numbers were measured on API Maker Enterprise, which runs on the same engine.');
            if (editions.length) header.push(`Editions: ${editions.join(' ')}`, '');
        }
        if (relPath.indexOf(Build.BENCHMARKS) === 0) {
            const file = 'https://apimaker.dev/json/' + (relPath.indexOf(`${Build.BENCHMARKS}websockets/`) === 0 ? 'websocket_benchmark' : 'rest_benchmark');
            header.push(`These numbers as data: ${file}.json and ${file}.csv`, '');
        }
        return {
            path: relPath,
            title,
            enterprise,
            description: meta.description || '',
            url,
            mdUrl,
            header: header.join('\n'),
            body: page.text,
            languages: page.languages,
            bodies: {},
            tab: '',
            section: '',
        };
    }

    /**
     * The text of a page with the code of one language : a link to a page of the docs leads to its Markdown, in that
     * language when the page has its code in tabs, else the one Markdown of the page.
     */
    renderBody(relPath: string, slug: string, known: Set<string>, ofLanguages: Set<string>): string {
        const meta = MarkdownText.readFrontMatter(fs.readFileSync(path.join(this.docsDir, relPath), 'utf8'));
        const url = this.baseURL + relPath.replace(/\.md$/, '.html');
        const pageLink = (link: string): string => {
            if (link.indexOf(this.baseURL) !== 0) return link;
            const m = /^([^#?]+)\.html((?:[#?].*)?)$/.exec(link.slice(this.baseURL.length));
            if (!m || !known.has(m[1] + '.md')) return link; // a page of v1 to v3, a page which moved
            const target = ofLanguages.has(m[1] + '.md') ? Build.pathIn(m[1] + '.md', slug) : m[1] + '.md';
            return this.baseURL + target + m[2];
        };
        return MarkdownText.render(meta.body, { url, siteUrl: this.baseURL, rootDir: this.rootDir, variables: this.variables, language: slug, pageLink }).text;
    }

    /**
     * The Markdown twin of a page : every language (`slug` empty), else the code of one language. Both name the twins
     * of the languages of the page.
     */
    twinOf(page: IPageText, slug: string): string {
        const lines = [page.header.trimEnd()];
        if (page.languages.length) {
            const links = page.languages.map(other => {
                const language = Build.LANGUAGES.filter(one => one.slug === other)[0];
                return `[${language.tab}](${this.baseURL}${Build.pathIn(page.path, other)})`;
            });
            if (slug) {
                const language = Build.LANGUAGES.filter(one => one.slug === slug)[0];
                lines.push(`Code: ${language.name} only. The same page with the code of another language: ${links.filter((link, at) => page.languages[at] !== slug).join(' · ')}`);
            } else {
                lines.push(`Code: in ${page.languages.length} languages. The same page with the code of one language only: ${links.join(' · ')}`);
            }
        }
        return (lines.join('\n') + '\n\n' + (slug ? page.bodies[slug] : page.body)).trim() + '\n';
    }

    /** llms.txt : every page, grouped like the navigation. `slug` : the index of one language (ai/<slug>/llms.txt). */
    /** The tables of the docs as data files (build/datasets.py wrote them, docs/data/index.json lists them). */
    dataFiles(): string[] {
        const index = JSON.parse(fs.readFileSync(path.join(this.docsDir, 'data', 'index.json'), 'utf8'));
        return [
            '## Data files',
            '',
            `Tables of this documentation as JSON and CSV, free to use with a link (${index.license.name}). Every dataset of API Maker, its benchmarks included : ${index.page}`,
            '',
            ...index.datasets.map((one: any) => `- [${one.title}](${one.files[0].url}) : ${one.rows} rows. ${one.description} CSV : ${one.files[1].url}`),
            '',
        ];
    }

    buildLlmsIndex(pages: IPageText[], topics: { tab: string; file: string }[], slug: string): string {
        const language = Build.LANGUAGES.filter(one => one.slug === slug)[0];
        const files = slug ? `${this.baseURL}ai/${slug}/` : this.baseURL;
        // The Markdown of the page which tells how the files of an item are written, in the language of the index.
        const items = pages.filter(page => page.path === Build.ITEMS_AS_FILES)[0];
        const itemsUrl = !items ? '' : this.baseURL + (slug && items.languages.length ? Build.pathIn(items.path, slug) : items.path);
        const out: string[] = [
            language ? `# API Maker Documentation : the code in ${language.name}` : '# API Maker Documentation',
            '',
            '> API Maker is a free, open source backend (Apache-2.0) and a drop-in replacement for Supabase. It connects to your databases (PostgreSQL, MySQL, MariaDB, MongoDB ; TiDB and Percona as MySQL) and gives every table secure REST APIs at once. It also answers Supabase\'s APIs (/rest/v1, /auth/v1, /storage/v1, /realtime/v1, /functions/v1, /graphql/v1) on your own server, so an app keeps supabase-js and changes one import. You, or your AI assistant, write only the business logic, in TypeScript or JavaScript. It runs on one server or on many.',
            '',
            '> API Maker Enterprise, sold only on AWS, Google Cloud and Azure Marketplace, adds SQL Server, Oracle, Python, PHP, C#, Go, Rust, Java, Kotlin, AI tools, backups, rate limits and more. A page about one of its features is marked (Enterprise) below, and says so at its top.',
            '',
        ];
        if (language) {
            out.push(
                `- Every page below is Markdown. A page whose code is written in every language links to its Markdown with the code of ${language.name} only (\`<page>.${slug}.md\`) ; a page whose text is the same in every language links to its one Markdown (\`<page>.md\`).`,
                `- The whole documentation in one file, the code in ${language.name} : ${files}llms-full.txt`,
                `- One file per part : ${topics.map(topic => `${topic.tab} ${files}${topic.file}`).join(' · ')}`,
                ...(itemsUrl ? [`- To write the files of an item (a custom API, a hook, a scheduler…) : ${itemsUrl}`] : []),
                `- Another language : ${Build.LANGUAGES.filter(one => one.slug !== slug).map(one => `${one.tab} ${this.baseURL}ai/${one.slug}/llms.txt`).join(' · ')}`,
            );
        } else {
            out.push(
                '- Every page of this documentation exists as Markdown at the same URL with .md instead of .html (the links below).',
                '- The whole documentation in one file, the code in TypeScript only : https://docs.apimaker.dev/llms-full.txt',
                `- One file per part : ${topics.map(topic => `${topic.tab} ${this.baseURL}${topic.file}`).join(' · ')}`,
            );
        }
        out.push('- The website and its feature pages : https://apimaker.dev/llms.txt', '- Supabase compared with Firebase, Appwrite, PocketBase, Neon, Convex, Nhost, Hasura, PlanetScale, MongoDB and AWS Amplify, API Maker among them : https://apimaker.dev/compare/supabase-alternatives.md (data : https://apimaker.dev/json/supabase_alternatives.json)', '- Made by SAVA Info Systems. Contact : contact@apimaker.dev', '');
        if (!language) out.push(...this.dataFiles());
        if (!language) {
            // An assistant writes the code of one language : the same files with the code of that language only.
            out.push(
                '## The code of one language',
                '',
                `Code on API Maker is TypeScript or JavaScript ; API Maker Enterprise also runs Python, PHP, C#, Go, Rust, Java and Kotlin. The pages show the code in all of them. Each file below has the code of one language only : take the one of the language you write. A page with code in every language has the same twin, \`<page>.<language>.md\` (\`/v4/docs/apis-all/hooks/preHook-api.python.md\`).${itemsUrl ? ` To write the files of an item (a custom API, a hook, a scheduler…) read ${itemsUrl} first.` : ''}`,
                '',
            );
            for (const one of Build.LANGUAGES) out.push(`- ${one.name} : ${this.baseURL}ai/${one.slug}/llms.txt (index) · ${this.baseURL}ai/${one.slug}/llms-full.txt (the whole documentation)`);
            out.push('');
        }
        let lastTab = '';
        let lastSection = '';
        for (const page of pages) {
            if (page.tab !== lastTab) {
                out.push(`## ${page.tab}`, '');
                lastTab = page.tab;
                lastSection = '';
            }
            if (page.section && page.section !== lastSection) {
                out.push(`### ${page.section}`, '');
                lastSection = page.section;
            }
            const desc = page.description ? `: ${page.description}` : '';
            const link = slug && page.languages.length ? this.baseURL + Build.pathIn(page.path, slug) : page.mdUrl;
            out.push(`- [${page.title}](${link})${page.enterprise ? ' (Enterprise)' : ''}${desc}`);
            // A blank line closes a group : before the next section, and before the next tab.
            const next = pages[pages.indexOf(page) + 1];
            if (!next || next.section !== page.section || next.tab !== page.tab) out.push('');
        }
        return out.join('\n').replace(/\n{3,}/g, '\n\n') + '\n';
    }

    /** The page which tells how an item is written as files : named by the indexes of the languages. */
    static ITEMS_AS_FILES = 'v4/docs/ai/items-as-files.md';

    buildLlmsFull(pages: IPageText[], title: string, slug: string): string {
        const language = Build.LANGUAGES.filter(one => one.slug === slug)[0];
        const others = Build.LANGUAGES.filter(one => one.slug !== slug).map(one => `${one.tab} ${this.baseURL}ai/${one.slug}/llms-full.txt`).join(' · ');
        const out: string[] = [
            `# ${title}`,
            '',
            `> The pages of https://docs.apimaker.dev in the order of the navigation, each with its title, its description and its URL. The code is in ${language.name} only, and the links lead to the Markdown of the pages in ${language.tab}. The same with the code of another language : ${others}.`,
            '',
        ];
        for (const page of pages) {
            if (page.section === Build.OLDER_RELEASES) continue;
            out.push('---', '', this.slim(page, slug), '');
        }
        return out.join('\n') + '\n';
    }

    // ── mkdocs.yml : the nav and the variables, without a YAML library ─────
    readNav(): INavItem[] {
        const yml = fs.readFileSync(path.join(this.rootDir, 'mkdocs.yml'), 'utf8').split(/\r?\n/);
        const root: INavItem = { title: '', children: [] };
        const stack: { indent: number; item: INavItem }[] = [{ indent: -1, item: root }];
        let inNav = false;
        for (const rawLine of yml) {
            if (/^nav:\s*$/.test(rawLine)) {
                inNav = true;
                continue;
            }
            if (!inNav) continue;
            if (/^\S/.test(rawLine)) break; // next top level key
            const line = rawLine.replace(/\s+$/, '');
            if (!line.trim() || /^\s*#/.test(line)) continue;
            const indent = line.search(/\S/);
            let m: RegExpExecArray | null;
            let item: INavItem;
            if ((m = /^\s*- (.+?):\s+(\S+\.md)$/.exec(line))) item = { title: m[1].trim(), path: m[2] };
            else if ((m = /^\s*- (\S+\.md)$/.exec(line))) item = { title: '', path: m[1] };
            else if ((m = /^\s*- (.+?):$/.exec(line))) item = { title: m[1].trim(), children: [] };
            else continue;
            while (stack.length > 1 && stack[stack.length - 1].indent >= indent) stack.pop();
            const parent = stack[stack.length - 1].item;
            (parent.children = parent.children || []).push(item);
            if (item.children) stack.push({ indent, item });
        }
        return root.children || [];
    }

    readSiteVariables(): { [key: string]: string } {
        const yml = fs.readFileSync(path.join(this.rootDir, 'mkdocs.yml'), 'utf8').split(/\r?\n/);
        const vars: { [key: string]: string } = {};
        let inAm = false;
        let amIndent = 0;
        for (const line of yml) {
            const m = /^(\s*)am:\s*$/.exec(line);
            if (m) {
                inAm = true;
                amIndent = m[1].length;
                continue;
            }
            if (!inAm) continue;
            if (line.trim() && line.search(/\S/) <= amIndent) break;
            const kv = /^\s*([a-zA-Z_]+):\s*(.*)$/.exec(line);
            if (kv) vars[kv[1]] = kv[2].trim().replace(/^["']|["']$/g, '');
        }
        return vars;
    }

    async removeTestingBlocks(dir: string) {
        const files = await this.walk(path.join(this.rootDir, dir));
        for (let mdFile of files) {
            const ext = path.extname(mdFile);
            if (ext === '.md') {
                setTimeout(async () => {
                    let fileContent: string = await fs.promises.readFile(mdFile, { encoding: 'utf8' });
                    fileContent = fileContent.replace(this.testReplaceRegex, '');
                    await fs.promises.writeFile(mdFile, fileContent, { encoding: 'utf8' });
                });
            }
        }
    }

    async walk(dir): Promise<string[]> {
        let results: string[] = [];
        const list = await fs.promises.readdir(dir);
        for (let file of list) {
            file = dir + '/' + file;
            const stat = fs.statSync(file);
            if (stat && stat.isDirectory()) results = results.concat(await this.walk(file));
            else results.push(file);
        }
        return results;
    }
}

new Build().start();


interface ISitemapItem {
    loc: string;
    lastmod: string;
}

interface INavItem {
    title: string;
    path?: string;
    children?: INavItem[];
}

interface IPageText {
    path: string;
    title: string;
    /** A page about a feature of API Maker Enterprise. */
    enterprise: boolean;
    description: string;
    url: string;
    mdUrl: string;
    /** # title, > description, Source : url */
    header: string;
    /** The text of the page, with the code of every language. */
    body: string;
    /** The slugs of the languages of its groups of tabs of code : none for a page which is the same in every language. */
    languages: string[];
    /** The text with the code of one language, by its slug. */
    bodies: { [slug: string]: string };
    tab: string;
    section: string;
}
