import * as path from 'path';
import * as fs from 'fs';
import * as zlib from 'zlib';
import * as crypto from 'crypto';
import * as SProcessUtils from './SProcessUtils';
import * as MarkdownText from './MarkdownText';

const { parseStringPromise, Builder } = require('xml2js');

/*
 * Runs after `mkdocs build` (see .drone.yml and package.json) and finishes the site :
 *
 *   1. sitemap.xml (and sitemap.xml.gz) : the lastmod of every page from git. A page with `moved_to` in its
 *      front matter is left out : Caddy answers its URL with a 301 to that address, and a sitemap lists no redirects.
 *      A page with `canonical` is left out too : it is nearly the same page as the one of the v4 docs it names.
 *      These docs came from their own repository (api_maker_docs) and git here has no history of before the move :
 *      build/lastmod-before-move.json holds the date and the SHA-1 of each page as it was then. A page which is still
 *      the same file keeps that date (dateBeforeMove) ; a page changed since gets its date from git.
 *   2. A Markdown twin of every page : site/<page>.md next to site/<page>.html, as plain Markdown
 *      (build/MarkdownText.ts : the snippets resolved, the front matter removed, the site variables
 *      filled, the components and diagrams as text, nothing left which only mkdocs understands).
 *      theme_overrides/main.html links it with <link rel="alternate" type="text/markdown"> and
 *      the "View Markdown" button.
 *   3. site/llms.txt : the index of the documentation for AI assistants (title, description,
 *      Markdown URL of every page, grouped like the navigation).
 *   4. site/llms-full.txt : every page in one text file, in navigation order.
 *
 * `Build.ts SERVE <site dir>` writes only 2, 3 and 4 into <site dir>. build/mkdocs_hooks.py runs it
 * after every `mkdocs serve` build, so the Markdown twins also work on the local preview.
 *
 * The site is served at https://docs.apimaker.dev/v1/ (build/mkdocs_hooks.py) : docs/v1/docs/x.md is site/docs/x.html,
 * docs/index.md is site/index.html, and both answer under /v1/ (urlPath / sitePath below).
 */
class Build {
    rootDir = path.join(__dirname, '..');
    docsDir = path.join(this.rootDir, 'docs');
    mode: 'PROD' | 'TEST' | 'SERVE' = <any>process.argv[2];
    siteDir = process.argv[3] ? path.resolve(process.argv[3]) : path.join(this.rootDir, 'site');
    testReplaceRegex = /`\[TEST\].*`/gmi;
    baseURL = 'https://docs.apimaker.dev/';
    /** The folder of docs/ whose pages answer at the root of the site, which is /v1/ of the host. */
    siteFolder = 'v1/';
    variables: { [key: string]: string } = {};
    /** docs/v1/docs/x.md -> the date and the SHA-1 of the page when these docs moved into this repository. */
    lastmodBeforeMove: { [mdPath: string]: { date: string; sha1: string } } = this.readLastmodBeforeMove();

    readLastmodBeforeMove(): { [mdPath: string]: { date: string; sha1: string } } {
        const file = path.join(__dirname, 'lastmod-before-move.json');
        return fs.existsSync(file) ? JSON.parse(fs.readFileSync(file, 'utf8')) : {};
    }

    /** The date of a page from before the move, or '' when the page was changed since (or was not listed). */
    dateBeforeMove(mdPath: string, mdFile: string): string {
        const known = this.lastmodBeforeMove[mdPath.split(path.sep).join('/')];
        if (!known || !fs.existsSync(mdFile)) return '';
        const sha1 = crypto.createHash('sha1').update(fs.readFileSync(mdFile)).digest('hex');
        return sha1 === known.sha1 ? known.date : '';
    }

    async start() {
        this.variables = this.readSiteVariables();
        const nav = this.readNav();
        await this.writeMarkdownTwinsAndLlms(nav);
        if (this.mode !== 'SERVE') await this.readSitemapXML();
    }

    /** The path of a file of docs/ in the URL, from the root of the host : v1/docs/x.md and index.md are v1/docs/x.md and v1/index.md. */
    urlPath(relPath: string): string {
        return relPath.startsWith(this.siteFolder) ? relPath : this.siteFolder + relPath;
    }

    /** The path of a file of docs/ in the site folder : v1/docs/x.md is docs/x.md, index.md stays index.md. */
    sitePath(relPath: string): string {
        return relPath.startsWith(this.siteFolder) ? relPath.slice(this.siteFolder.length) : relPath;
    }

    // ── 1. sitemap ─────────────────────────────────────────────────────────
    async readSitemapXML() {
        const xml = await fs.promises.readFile(path.join(this.siteDir, 'sitemap.xml'), 'utf8');
        const obj = await parseStringPromise(xml, {
            explicitArray: false, // arrays only when needed
            mergeAttrs: true,     // put attributes alongside elements
        });
        const urlArr: ISitemapItem[] = obj.urlset.url;
        const kept: ISitemapItem[] = [];
        for (const urlItem of urlArr) {
            // MkDocs lists the canonical address of a page : the one of the v4 docs for a page with `canonical` in its front
            // matter (in_v4 of build/mkdocs_hooks.py). The v4 sitemap has it.
            if (!urlItem.loc.startsWith(this.baseURL + this.siteFolder)) {
                console.log(`[sitemap] ${urlItem.loc} left out : a page of the v4 docs`);
                continue;
            }
            // https://docs.apimaker.dev/v1/docs/x.html is docs/v1/docs/x.md, https://docs.apimaker.dev/v1/index.html is docs/index.md
            const htmlUrl = urlItem.loc.replace(this.baseURL, '').replace('.html', '.md');
            const inDocs = fs.existsSync(path.join(this.docsDir, htmlUrl)) ? htmlUrl : htmlUrl.slice(this.siteFolder.length);
            const mdPath = path.join('docs', inDocs);
            const mdFile = path.join(this.rootDir, mdPath);
            const movedTo = fs.existsSync(mdFile) ? MarkdownText.readFrontMatter(fs.readFileSync(mdFile, 'utf8')).movedTo : '';
            if (movedTo) {
                console.log(`[sitemap] ${urlItem.loc} left out : it answers 301 to ${movedTo}`);
                continue;
            }
            kept.push(urlItem);
            const fileChangedAt: string = this.dateBeforeMove(mdPath, mdFile)
                || await SProcessUtils.runCommand(`git log -1 --format="%cd" --date=short -- ${mdPath}`, this.rootDir, true);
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

        obj.urlset.url = kept;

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
        // mkdocs also wrote sitemap.xml.gz from its own list : the same pages as sitemap.xml.
        await fs.promises.writeFile(path.join(this.siteDir, 'sitemap.xml.gz'), zlib.gzipSync(updatedXml));
    }

    // ── 2, 3, 4. markdown twins and llms files ─────────────────────────────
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
            if (rel.startsWith('v1/common/') || rel.startsWith('v1/extensions/ui_maker/form_controls_gen_src/')) continue;
            if (seen.has(rel)) continue;
            // A file MkDocs did not build (exclude_docs of mkdocs.yml) is no page : no twin, not in llms.txt.
            if (!fs.existsSync(path.join(this.siteDir, this.sitePath(rel).replace(/\.md$/, '.html')))) continue;
            seen.add(rel);
            const page = this.renderPage(rel, '');
            if (page) {
                page.tab = 'Other pages';
                page.section = '';
                pages.push(page);
            }
        }

        let written = 0;
        for (const page of pages) {
            const target = path.join(this.siteDir, this.sitePath(page.path));
            if (!fs.existsSync(path.dirname(target))) continue; // mkdocs did not build this page
            await fs.promises.writeFile(target, page.markdown, 'utf8');
            written++;
        }

        await fs.promises.writeFile(path.join(this.siteDir, 'llms.txt'), this.buildLlmsIndex(pages), 'utf8');
        await fs.promises.writeFile(path.join(this.siteDir, 'llms-full.txt'), this.buildLlmsFull(pages), 'utf8');
        console.log(`[llms] ${pages.length} pages, ${written} markdown twins, llms.txt and llms-full.txt written.`);
    }

    renderPage(relPath: string, navTitle: string): IPageText | null {
        const file = path.join(this.docsDir, relPath);
        if (!fs.existsSync(file)) {
            console.error(`[llms] page not found : ${relPath}`);
            return null;
        }
        const meta = MarkdownText.readFrontMatter(fs.readFileSync(file, 'utf8'));
        const url = this.baseURL + this.urlPath(relPath).replace(/\.md$/, '.html');
        const mdUrl = this.baseURL + this.urlPath(relPath);
        const page = MarkdownText.render(meta.body, {
            url,
            siteUrl: this.baseURL,
            sourceUrl: this.baseURL + relPath,
            publicUrl: href => (href.startsWith(this.baseURL) ? this.baseURL + this.urlPath(href.slice(this.baseURL.length)) : href),
            rootDir: this.rootDir,
            variables: this.variables,
        });
        const title = (meta.title || page.h1 || navTitle || relPath).trim();
        const header = [`# ${title}`, ''];
        if (meta.description) header.push(`> ${meta.description}`, '');
        header.push(`Source: ${url}`, '');
        return {
            path: relPath,
            title,
            description: meta.description || '',
            url,
            mdUrl,
            markdown: (header.join('\n') + '\n' + page.text).trim() + '\n',
            tab: '',
            section: '',
        };
    }

    buildLlmsIndex(pages: IPageText[]): string {
        const out: string[] = [
            '# API Maker Documentation : v1 to v3',
            '',
            '> API Maker is the framework for the AI era : it connects to your databases (MongoDB, MySQL, MariaDB, PostgreSQL, SQL Server, Oracle, TiDB, Percona XtraDB) and gives every table secure REST APIs at once, with your own TypeScript logic in custom APIs, hooks, schedulers and events. Caching, access control, logging, monitoring and Git deployment are built in. It runs on your own servers.',
            '',
            '- Every page of this documentation exists as Markdown at the same URL with .md instead of .html (the links below).',
            '- These pages are the documentation of API Maker v1 to v3. API Maker v4 has its own : https://docs.apimaker.dev/llms.txt',
            `- The whole documentation in one file : ${this.baseURL}${this.siteFolder}llms-full.txt`,
            '- The website and its feature pages : https://apimaker.dev/llms.txt',
            '- Made by SAVA Info Systems. Contact : contact@apimaker.dev',
            '',
        ];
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
            out.push(`- [${page.title}](${page.mdUrl})${desc}`);
            if (pages.indexOf(page) === pages.length - 1 || pages[pages.indexOf(page) + 1].section !== page.section) out.push('');
        }
        return out.join('\n').replace(/\n{3,}/g, '\n\n') + '\n';
    }

    buildLlmsFull(pages: IPageText[]): string {
        const out: string[] = [
            '# API Maker Documentation (full text)',
            '',
            `> Every page of ${this.baseURL}${this.siteFolder} (API Maker v1 to v3) in one file, in the order of the navigation. Each page starts with its title, its description and its URL.`,
            '',
        ];
        for (const page of pages) {
            out.push('---', '', page.markdown.trim(), '');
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
    description: string;
    url: string;
    mdUrl: string;
    markdown: string;
    tab: string;
    section: string;
}
