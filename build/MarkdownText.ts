import * as path from 'path';
import * as fs from 'fs';

/*
 * The plain Markdown of a page : what build/Build.ts writes in the Markdown twin of a page and in llms-full.txt.
 *
 * The source of a page is Markdown for mkdocs. The reader of the twin (a person who pastes it in a chat, an AI
 * assistant which reads llms-full.txt) has no mkdocs, so nothing which only mkdocs understands may be left :
 *
 *   - snippets ( --8<-- "file" , "file:section" , the block form ) are read the way pymdownx.snippets reads
 *     them, and the section markers ( <!-- --8<-- [start:body] --> ) are removed ;
 *   - the HTML of the components (cards, steps, download and release lists, HTML tables) becomes lists, links
 *     and tables, and a diagram becomes its description ;
 *   - a part which works only in a browser (a form of docs/v4/common) becomes the words of its data-twin ;
 *   - admonitions ( !!! info "Title" ) become quotes, content tabs become titles, and the options of a code
 *     block ( title="..." linenums="1" ) are removed, with the title kept above the block ;
 *   - a video ( <!-- am-video: <slug> --> , build/am_videos.py ) becomes a link to its page, with its length ;
 *   - attribute lists ( { #id } ), abbreviations, keys ( ++ctrl+c++ ), icons and comments are removed ;
 *   - links and images get their full URL, since the text is read away from the site.
 *
 * Code blocks and inline code are set aside first and put back at the end : none of the steps may touch them.
 *
 * One language ( page.language ) : a group of tabs of the languages of the code ( === "TypeScript", === "Python"… )
 * keeps the tab of that language only, written without its tab. An AI assistant which writes Python reads the page
 * with the code of Python only. Every other group of tabs (MongoDB, MySQL…) stays, the groups of languages inside it
 * included. render() tells the languages the groups of a page have, whichever language is picked.
 */
class MarkdownText {

    /** The titles of the tabs of the languages of the code, in the order of the pages, with the name of each in a URL. */
    readonly languages: { tab: string; slug: string }[] = [
        { tab: 'TypeScript', slug: 'typescript' },
        { tab: 'Python', slug: 'python' },
        { tab: 'PHP', slug: 'php' },
        { tab: 'C#', slug: 'csharp' },
        { tab: 'Go', slug: 'go' },
        { tab: 'Rust', slug: 'rust' },
        { tab: 'Java', slug: 'java' },
        { tab: 'Kotlin', slug: 'kotlin' },
    ];

    // Private use characters : they never occur in a page, and no step of the conversion matches them.
    private readonly open = '\uE000';
    private readonly close = '\uE001';
    private readonly blockToken = /\uE000C(\d+)\uE001/;
    private readonly spanToken = /\uE000S(\d+)\uE001/g;

    private readonly voidTags = ['br', 'img', 'source', 'hr', 'meta', 'link', 'input', 'wbr'];
    /** Read as text up to the closing tag : their content is not the HTML of the page. */
    private readonly rawTags = ['svg', 'style', 'script', 'pre'];
    private readonly blockTags = [
        'div', 'p', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'ul', 'ol', 'li', 'table', 'thead', 'tbody', 'tfoot', 'tr', 'td', 'th',
        'pre', 'video', 'iframe', 'figure', 'figcaption', 'hr', 'section', 'details', 'summary', 'blockquote', 'svg', 'style', 'script',
    ];
    private readonly inlineTags = ['a', 'b', 'strong', 'i', 'em', 'code', 'span', 'br', 'img', 'source', 'sub', 'sup', 'u', 'small', 'kbd', 'mark', 's', 'del'];

    private readonly admonitionTitles: { [type: string]: string } = { ai: 'AI', faq: 'FAQ', tldr: 'TL;DR' };
    /** Types which say nothing more than "read this" : their title stands alone. */
    private readonly plainAdmonitions = ['note', 'info', 'ai', 'abstract', 'summary', 'quote'];

    private readonly entities: { [name: string]: string } = {
        amp: '&', quot: '"', apos: '\'', nbsp: ' ', middot: '·', hellip: '…', mdash: '—', ndash: '–', rarr: '→', larr: '←',
        uarr: '↑', darr: '↓', copy: '©', reg: '®', times: '×', check: '✓', bull: '•', laquo: '«', raquo: '»',
    };

    private page: IPageContext = <any>{};
    private codeBlocks: ICodeBlock[] = [];
    private codeSpans: string[] = [];
    /** The languages of the groups of tabs of the page being rendered. */
    private languagesSeen: string[] = [];

    /**
     * The Markdown source of a page (without its front matter) as plain Markdown, its first heading, and the slugs of
     * the languages its groups of tabs of code have (empty : the page is the same in every language).
     */
    render(source: string, page: IPageContext): { text: string; h1: string; languages: string[] } {
        this.page = page;
        this.codeBlocks = [];
        this.codeSpans = [];
        this.languagesSeen = [];

        // the stack starts empty, as in mkdocs : a page may bring in a section of itself
        let text = this.resolveSnippets(source.split(/\r?\n/), [], false).join('\n');
        text = this.fillVariables(text);
        text = this.protectCodeBlocks(text);
        text = this.protectCodeSpans(text);
        // The code is set aside : a line of code which looks like a tab ( === "x" ) is no tab.
        text = this.pickLanguage(text.split('\n'), page.language || '').join('\n');
        text = this.videoLinks(text);
        text = text.replace(/<!--[\s\S]*?-->/g, '');
        text = text.replace(/^\[\/\/\]:[ \t]*#.*$/gm, ''); // markdown comments
        text = this.flow(this.parseHtml(text));
        text = this.convertAdmonitions(text.split('\n')).join('\n');
        text = this.removeMkdocsSyntax(text);
        text = text.replace(/\]\((<[^>\n]*>|[^)\s]+)/g, (all, url) => '](' + (url[0] === '<' ? `<${this.fullUrl(url.slice(1, -1))}>` : this.fullUrl(url)));
        text = text.replace(/[ \t]+$/gm, m => (m === '  ' ? m : '')); // two spaces are a line break
        text = text.replace(/^[ \t>]*>[ \t]*\n(?=(?:[ \t>]*>[ \t]*\n)+)/gm, '').replace(/\n{3,}/g, '\n\n').trim();
        text = this.restoreCodeSpans(text);

        let h1 = '';
        text = text.replace(/^#[ \t]+(.+?)[ \t]*(?:\n+|$)/m, (all, title) => {
            h1 = this.plainTitle(title);
            return '';
        });
        const languages = this.languages.map(one => one.slug).filter(slug => this.languagesSeen.indexOf(slug) >= 0);
        return { text: this.restoreCodeBlocks(text).trim(), h1, languages };
    }

    // ── one language ───────────────────────────────────────────────────────
    /**
     * The groups of tabs of the lines : a group whose every tab is a language of the code keeps the content of the tab
     * of `language` (a slug), moved left to where the tabs stood ; without a language, or a group which has no tab of
     * it, the group stays as it is (its tabs become titles later, see convertAdmonitions). The content of every tab is
     * read the same way : a group inside a tab of MongoDB is picked from too.
     */
    private pickLanguage(lines: string[], language: string): string[] {
        const out: string[] = [];
        for (let i = 0; i < lines.length; i++) {
            const first = this.tabMarker(lines[i]);
            if (!first) {
                out.push(lines[i]);
                continue;
            }
            // The tabs of the group : one after the other at the same indentation, until a line which is no part of a
            // tab, or a tab which starts a group of its own ( ===! ).
            const tabs: { title: string; marker: string; body: string[] }[] = [];
            const inside = new RegExp('^' + first.indent.replace(/\t/g, '\\t') + '(?: {4}|\\t)');
            let at = i;
            for (;;) {
                const marker = this.tabMarker(lines[at])!;
                let end = at + 1;
                while (end < lines.length && (!lines[end].trim() || inside.test(lines[end]))) end++;
                let last = end;
                while (last > at + 1 && !lines[last - 1].trim()) last--; // the empty lines after it are no part of it
                tabs.push({ title: marker.title, marker: lines[at], body: lines.slice(at + 1, last).map(l => l.replace(inside, '')) });
                at = last;
                // The next tab of the group comes after the empty lines which end this one.
                const next = end < lines.length ? this.tabMarker(lines[end]) : null;
                if (!next || next.indent !== first.indent || next.startsGroup) break;
                at = end;
            }
            const slugs = tabs.map(tab => this.slugOfTab(tab.title));
            const ofLanguages = slugs.every(slug => !!slug);
            if (ofLanguages) slugs.forEach(slug => this.languagesSeen.indexOf(slug!) < 0 && this.languagesSeen.push(slug!));
            // A group without the language picked (every group with TypeScript has the 8 : a test of api_maker_be_rust
            // says so) : its TypeScript, under its title.
            const picked = ofLanguages && language ? tabs[slugs.indexOf(language)] || tabs[slugs.indexOf('typescript')] : undefined;
            if (picked) {
                const body = this.pickLanguage(picked.body, language);
                while (body.length && !body[0].trim()) body.shift();
                if (this.slugOfTab(picked.title) !== language) out.push(`${first.indent}**${picked.title}**`, '');
                body.forEach(l => out.push(l ? first.indent + l : ''));
            } else if (!language) {
                // Nothing to pick : the lines stay as they are, the groups inside the tabs are only looked at.
                tabs.forEach(tab => this.pickLanguage(tab.body, ''));
                for (let k = i; k < at; k++) out.push(lines[k]);
            } else {
                for (const tab of tabs) {
                    out.push(tab.marker);
                    this.pickLanguage(tab.body, language).forEach(l => out.push(l ? first.indent + '    ' + l : ''));
                    out.push('');
                }
            }
            i = at - 1;
        }
        return out;
    }

    /** === "Title" , ===! "Title" , ===+ "Title" : a tab, its indentation, and whether it starts a group of its own. */
    private tabMarker(line: string): { indent: string; title: string; startsGroup: boolean } | null {
        const m = /^([ \t]*)===([+!]*)[ \t]+"(.*)"[ \t]*$/.exec(line);
        return m ? { indent: m[1], title: m[3], startsGroup: m[2].indexOf('!') >= 0 } : null;
    }

    /** The slug of the language a tab is titled with : `Python` is `python`, `C#` is `csharp`. Nothing for another tab. */
    slugOfTab(title: string): string | undefined {
        const found = this.languages.filter(one => one.tab === title.trim())[0];
        return found ? found.slug : undefined;
    }

    /** The videos of build/videos.json (npm run generate-videos of the website), read once */
    private videos?: { [slug: string]: { title: string; page: string; seconds: number } };

    /** <!-- am-video: <slug> --> and <!-- am-videos: <slug>, <slug> --> : a line with a link to the page of each video */
    private videoLinks(text: string): string {
        return text.replace(/^<!--[ \t]*am-videos?:[ \t]*([a-z0-9][a-z0-9,\s-]*?)[ \t]*-->[ \t]*$/gm, (all, list: string) => {
            if (!this.videos) {
                try {
                    this.videos = JSON.parse(fs.readFileSync(path.join(__dirname, 'videos.json'), 'utf8')).videos || {};
                } catch (e) {
                    this.videos = {};
                }
            }
            return list.split(',').map(slug => this.videos![slug.trim()]).filter(Boolean)
                .map(video => `- Video: [${video.title}](${video.page}) (${Math.max(1, Math.round(video.seconds / 60))} min)`)
                .join('\n');
        });
    }

    readFrontMatter(raw: string): { title: string; description: string; body: string } {
        const m = /^---\r?\n([\s\S]*?)\r?\n---\r?\n?/.exec(raw);
        if (!m) return { title: '', description: '', body: raw };
        const meta: { [k: string]: string } = {};
        for (const line of m[1].split(/\r?\n/)) {
            const kv = /^([A-Za-z_]+):\s*(.*)$/.exec(line);
            if (kv) meta[kv[1]] = kv[2].trim().replace(/^["']|["']$/g, '');
        }
        return { title: meta.title || '', description: meta.description || '', body: raw.slice(m[0].length) };
    }

    private plainTitle(t: string): string {
        return t.replace(/<[^>]+>/g, '').replace(/[*`]/g, '').replace(/(^|\s)_+|_+(?=\s|$)/g, '$1').replace(/\s+/g, ' ').trim();
    }

    // ── snippets ───────────────────────────────────────────────────────────
    /**
     * pymdownx.snippets, line by line the way the extension does it (paths from the repository root) :
     * --8<-- "file" , "file:section" , "file:start:end" , the block form between two --8<-- lines, an escaped
     * marker ( ;--8<-- ), and the indentation of the marker given to every line it brings in.
     * A section marker is any line which holds --8<-- [start:name] , whatever stands around it ( <!-- --> ).
     */
    private resolveSnippets(lines: string[], stack: string[], isSection: boolean): string[] {
        const marker = /^([ \t]*)(;*)(?:-+8<-+[ \t]+("(?:\\"|[^"])+?"|'(?:\\'|[^'])+?')|(-+8<-+))$/;
        const out: string[] = [];
        let block = false;
        for (const line of lines) {
            const m = marker.exec(line);
            let space = '';
            let spec = '';
            if (m) {
                if (m[2]) {
                    out.push(line.replace(';', '')); // escaped : the text of the marker is wanted
                    continue;
                }
                if (m[4]) {
                    block = !block;
                    continue;
                }
                if (block) continue; // mkdocs ignores the inline form inside a block
                space = m[1];
                spec = m[3].slice(1, -1).trim();
            } else if (block) {
                space = (/^[ \t]*/.exec(line) || [''])[0];
                spec = line.trim();
                if (!spec) {
                    out.push('');
                    continue;
                }
            } else {
                const section = isSection ? null : this.sectionMarker(line);
                if (section && section.escape) out.push(line.replace(';', ''));
                else if (!section) out.push(line);
                continue;
            }
            if (spec[0] === ';') continue; // commented out
            for (const included of this.includeSnippet(spec, stack)) out.push(space + included);
        }
        return out;
    }

    private includeSnippet(spec: string, stack: string[]): string[] {
        // file , file:section , file:3:10 , file:3:10,20:-1 (lines, a negative number counts from the end)
        const m = /^(.*?)(?:((?::-?[0-9]*){1,2}(?:(?:,(?=[-0-9:])-?[0-9]*)(?::-?[0-9]*)?)*)|(:[a-z][-_0-9a-z]*))?$/i.exec(spec) || [spec, spec];
        const file = (m[1] || '').trim();
        if (!file || /^https?:\/\//i.test(file)) return []; // url_download is off in mkdocs.yml
        const abs = path.join(this.page.rootDir, file);
        // pymdownx.snippets (check_paths: false) drops a missing snippet silently, and a file which includes itself
        if (!fs.existsSync(abs) || fs.statSync(abs).isDirectory() || stack.indexOf(abs) >= 0) return [];
        let lines = fs.readFileSync(abs, 'utf8').split(/\r?\n/);
        const section = m[3] ? m[3].slice(1) : '';
        if (m[2]) {
            const total = lines.length;
            const clamp = (n: number) => Math.min(Math.max(n, 0), total);
            const picked: string[] = [];
            for (const range of m[2].slice(1).split(',')) {
                const span = range.split(':');
                const from = span[0] ? +span[0] : undefined;
                const to = span.length > 1 && span[1] ? +span[1] : undefined;
                const start = from === undefined ? 0 : from < 0 ? clamp(total + from) : Math.max(0, from - 1);
                lines.slice(start, to === undefined ? total : to < 0 ? clamp(total + 1 + to) : to).forEach(l => picked.push(l));
            }
            lines = picked;
        } else if (section) lines = this.extractSection(section, lines);
        // mkdocs would bring the front matter of a file included whole into the page : it is not text of the page
        else lines = this.readFrontMatter(lines.join('\n')).body.split('\n');
        return this.resolveSnippets(lines, stack.concat(abs), !!section);
    }

    private extractSection(name: string, lines: string[]): string[] {
        const out: string[] = [];
        let started = false;
        for (let line of lines) {
            const m = this.sectionMarker(line);
            if (m && started && m.escape) line = line.replace(';', '');
            else if (m && m.name === name) {
                if (m.type === 'end') break;
                started = true;
                continue;
            } else if (m && started) continue; // the marker of another section inside this one
            if (started) out.push(line);
        }
        return out;
    }

    private sectionMarker(line: string): { type: string; name: string; escape: boolean } | null {
        const m = /^.*?(;*)-+8<-+[ \t]+\[[ \t]*(start|end)[ \t]*:[ \t]*([a-z][-_0-9a-z]*)[ \t]*\]/i.exec(line);
        return m ? { type: m[2].toLowerCase(), name: m[3], escape: !!m[1] } : null;
    }

    /** {{ am.version }} etc. : the values of extra.am in mkdocs.yml. What is between {% raw %} and {% endraw %} stays
     *  as it is written, as Jinja keeps it (the {{AM_RUNNER}} markers of a Dockerfile), and the two tags go. */
    private fillVariables(text: string): string {
        const fill = (part: string) =>
            part.replace(/\{\{\s*am\.([a-zA-Z_]+)\s*\}\}/g, (all, key) => (this.page.variables[key] !== undefined ? this.page.variables[key] : all));
        const parts = text.split(/\{%-?\s*raw\s*-?%\}([\s\S]*?)\{%-?\s*endraw\s*-?%\}/);
        return parts.map((part, i) => (i % 2 ? part : fill(part))).join('');
    }

    // ── code : set aside, put back ─────────────────────────────────────────
    private protectCodeBlocks(text: string): string {
        const lines = text.split('\n');
        const out: string[] = [];
        for (let i = 0; i < lines.length; i++) {
            const m = /^([ \t]*)(`{3,}|~{3,})([^`]*)$/.exec(lines[i]);
            let end = -1;
            if (m) {
                const closing = new RegExp('^[ \\t]*' + m[2][0] + '{' + m[2].length + ',}[ \\t]*$');
                for (let j = i + 1; j < lines.length && end < 0; j++) if (closing.test(lines[j])) end = j;
            }
            if (!m || end < 0) {
                out.push(lines[i]);
                continue;
            }
            const indent = m[1].length;
            const body = lines.slice(i + 1, end).map(l => l.slice(Math.min(indent, l.length - l.replace(/^[ \t]+/, '').length)));
            out.push(m[1] + this.keepCodeBlock(m[2], m[3], body));
            i = end;
        }
        return out.join('\n');
    }

    private keepCodeBlock(fence: string, info: string, body: string[]): string {
        this.codeBlocks.push({ fence, info, body });
        return `${this.open}C${this.codeBlocks.length - 1}${this.close}`;
    }

    private protectCodeSpans(text: string): string {
        return text.replace(/(`+)(?!`)([^\n]*?[^`\n])\1(?!`)/g, all => this.keepCodeSpan(all));
    }

    private keepCodeSpan(markdown: string): string {
        this.codeSpans.push(markdown);
        return `${this.open}S${this.codeSpans.length - 1}${this.close}`;
    }

    private restoreCodeSpans(text: string): string {
        return text.replace(this.spanToken, (all, i) => this.codeSpans[+i]);
    }

    /** Every code block back in its place, behind whatever its line starts with (the indentation of a list, the > of a quote). */
    private restoreCodeBlocks(text: string): string {
        const out: string[] = [];
        for (const line of text.split('\n')) {
            const m = this.blockToken.exec(line);
            if (!m) {
                out.push(line);
                continue;
            }
            let prefix = line.slice(0, m.index);
            const after = line.slice(m.index + m[0].length).trim();
            if (/[^\s>]/.test(prefix)) {
                // a block which follows text on its line (a list marker) : the text first, the block under it
                out.push(prefix.replace(/\s+$/, ''));
                prefix = prefix.replace(/[^\s>]/g, ' ');
            }
            const block = this.codeBlocks[+m[1]];
            const info = this.fenceInfo(block.info);
            const put = (l: string) => out.push(l ? prefix + l : prefix.replace(/\s+$/, ''));
            const above = out.length ? out[out.length - 1].slice(prefix.length).trim() : '';
            // the title of the block, unless the heading above it says the same
            if (info.title && above.replace(/^#+\s*/, '').toLowerCase() !== info.title.toLowerCase()) {
                if (above) put('');
                put(`**${info.title}**`);
                put('');
            }
            put(block.fence + info.lang);
            block.body.forEach(put);
            put(block.fence);
            if (after) put(after);
        }
        return out.join('\n');
    }

    /** ```ts title="Answer" linenums="1" hl_lines="2" and ``` { .ts .annotate } : the language and the title. */
    private fenceInfo(info: string): { lang: string; title: string } {
        const title = /\btitle=(?:"([^"]*)"|'([^']*)')/.exec(info);
        const rest = info.replace(/\b[\w-]+=(?:"[^"]*"|'[^']*'|\S+)/g, ' ').trim();
        const braces = /^\{[ \t]*\.?([\w+#-]+)/.exec(rest);
        const lang = braces ? braces[1] : (/^[\w+#.-]+/.exec(rest) || [''])[0];
        return { lang, title: title ? title[1] || title[2] || '' : '' };
    }

    // ── HTML written in the page ───────────────────────────────────────────
    private parseHtml(text: string): IHtmlNode[] {
        const root: IHtmlNode = { tag: 'root', text: '', attrs: {}, children: [], closed: true };
        const stack: IHtmlNode[] = [root];
        const re = /<(\/?)([a-zA-Z][a-zA-Z0-9]*)((?:\s+(?:"[^"]*"|'[^']*'|[^'">])*)?)(\/?)>/g;
        let last = 0;
        let m: RegExpExecArray | null;
        const top = () => stack[stack.length - 1];
        const addText = (to: number) => {
            if (to > last) top().children.push({ tag: '', text: text.slice(last, to), attrs: {}, children: [], closed: true });
        };
        /** <li> after <li>, <td> after <td> : the first one ends there, as in a browser. */
        const endOpen = (tags: string[], inside: string[]) => {
            for (let i = stack.length - 1; i > 0 && inside.indexOf(stack[i].tag) < 0; i--) {
                if (tags.indexOf(stack[i].tag) < 0) continue;
                stack[i].closed = true;
                stack.length = i;
                return;
            }
        };
        while ((m = re.exec(text))) {
            const tag = m[2].toLowerCase();
            if (this.blockTags.indexOf(tag) < 0 && this.inlineTags.indexOf(tag) < 0) continue; // <user>, <T> : text
            if (m[1]) {
                addText(m.index);
                last = re.lastIndex;
                let i = stack.length - 1;
                while (i > 0 && stack[i].tag !== tag) i--;
                if (i > 0) {
                    stack[i].closed = true;
                    stack.length = i;
                }
                continue;
            }
            const node: IHtmlNode = { tag, text: '', attrs: this.readAttributes(m[3]), children: [], closed: false };
            if (this.rawTags.indexOf(tag) >= 0) {
                const closing = new RegExp(`</${tag}\\s*>`, 'ig');
                closing.lastIndex = re.lastIndex;
                const c = closing.exec(text);
                if (!c) continue;
                addText(m.index);
                node.text = text.slice(re.lastIndex, c.index);
                node.closed = true;
                top().children.push(node);
                last = re.lastIndex = closing.lastIndex;
                continue;
            }
            addText(m.index);
            last = re.lastIndex;
            if (tag === 'li') endOpen(['li'], ['ul', 'ol']);
            else if (tag === 'tr') endOpen(['tr'], ['table']);
            else if (tag === 'td' || tag === 'th') endOpen(['td', 'th'], ['tr', 'table']);
            else if (tag === 'p') endOpen(['p'], this.blockTags.filter(t => t !== 'p'));
            top().children.push(node);
            if (this.voidTags.indexOf(tag) >= 0 || m[4] || /\/\s*$/.test(m[3])) node.closed = true;
            else stack.push(node);
        }
        addText(text.length);
        return this.unwrapUnclosed(root.children);
    }

    /** A tag which is never closed holds nothing : what follows it belongs to the page, not to the tag. */
    private unwrapUnclosed(nodes: IHtmlNode[]): IHtmlNode[] {
        const out: IHtmlNode[] = [];
        for (const node of nodes) {
            node.children = this.unwrapUnclosed(node.children);
            if (node.closed) out.push(node);
            else node.children.forEach(c => out.push(c));
        }
        return out;
    }

    private readAttributes(raw: string): { [name: string]: string } {
        const attrs: { [name: string]: string } = {};
        const re = /([a-zA-Z_:][\w:.-]*)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'>/]+)))?/g;
        let m: RegExpExecArray | null;
        while ((m = re.exec(raw))) attrs[m[1].toLowerCase()] = this.decode(m[2] !== undefined ? m[2] : m[3] !== undefined ? m[3] : m[4] || '', true);
        return attrs;
    }

    /** Markdown with HTML in it (the page, or a tag with the `markdown` attribute) : the text stays as written. */
    private flow(nodes: IHtmlNode[]): string {
        let out = '';
        let before: IHtmlNode | null = null;
        for (const node of nodes) {
            if (!node.tag) {
                out += node.text;
                before = null;
                continue;
            }
            if (this.blockTags.indexOf(node.tag) < 0) {
                const piece = this.inline(node, true, out);
                if (piece && before && this.isPart(before, node)) out += piece[0] === '(' ? ' ' : ' · ';
                out += piece;
                if (piece) before = node;
                continue;
            }
            before = null;
            // the block takes the indentation of its line : inside a list or an admonition it stays inside
            const indent = (/(?:^|\n)([ \t]*)$/.exec(out) || ['', ''])[1];
            const block = this.block(node);
            if (!block) continue;
            out = out.slice(0, out.length - indent.length) + '\n' + this.indent(block, indent, indent) + '\n\n';
        }
        return out;
    }

    private block(node: IHtmlNode): string {
        const cls = node.attrs.class || '';
        switch (node.tag) {
            case 'style':
            case 'script':
            case 'svg':
                return '';
            case 'hr':
                return '---';
            case 'pre':
                return this.preformatted(node);
            case 'ul':
            case 'ol':
                return this.list(node);
            case 'table':
                return this.table(node);
            case 'video':
            case 'iframe':
                return this.media(node);
            case 'h1': // the page has its title already
                return this.wrap('**', this.inlineAll(node.children, false).trim());
            case 'h2':
            case 'h3':
            case 'h4':
            case 'h5':
            case 'h6':
                return '#'.repeat(+node.tag[1]) + ' ' + this.inlineAll(node.children, false).trim();
        }
        if (/\bam-diagram\b/.test(cls)) return this.diagram(node);
        if (node.attrs['data-twin']) return node.attrs['data-twin'];
        if ('markdown' in node.attrs) return this.flow(node.children).replace(/^\n+|\s+$/g, '');
        return this.blocks(node.children).join('\n\n');
    }

    /** The content of an HTML block as Markdown blocks : paragraphs, lists, tables, code. */
    private blocks(nodes: IHtmlNode[]): string[] {
        const elements = nodes.filter(n => n.tag);
        // cards, buttons, previous / next : links one after the other read as a list
        if (elements.length > 1 && elements.every(n => n.tag === 'a') && nodes.every(n => !!n.tag || !n.text.trim())) {
            return [elements.map(a => this.inline(a, false, '')).filter(Boolean).map(l => `- ${l}`).join('\n')];
        }
        const out: string[] = [];
        let run: IHtmlNode[] = [];
        const flush = () => {
            this.paragraphs(run).forEach(p => out.push(p));
            run = [];
        };
        nodes.forEach((node, i) => {
            if (node.tag && this.blockTags.indexOf(node.tag) >= 0) {
                flush();
                const block = this.block(node);
                if (block) out.push(block);
            } else if (!node.tag && !node.text.trim() && node.text.indexOf('\n') >= 0 && this.hasClass(nodes[i - 1]) && this.hasClass(nodes[i + 1])) {
                flush(); // the parts of a component, one per line : each one is a line of its own on the page
            } else run.push(node);
        });
        flush();
        return out;
    }

    private paragraphs(run: IHtmlNode[]): string[] {
        const text = this.inlineAll(run, false);
        // a code block written inside the HTML (a table cell) stands on its own
        return text.split(/(\uE000C\d+\uE001)/).map(part => part.split('\n').map(l => l.trim()).filter(Boolean).join('\n')).filter(Boolean);
    }

    private inlineAll(nodes: IHtmlNode[], markdown: boolean): string {
        let out = '';
        let before: IHtmlNode | null = null;
        for (const node of nodes) {
            if (!node.tag) {
                out += markdown ? node.text : this.decode(node.text.replace(/\s+/g, ' '), false);
                if (node.text) before = null;
                continue;
            }
            const piece = this.inline(node, markdown, out);
            if (!piece) continue;
            if (before && this.isPart(before, node)) out += piece[0] === '(' ? ' ' : ' · ';
            out += piece;
            before = node;
        }
        return out;
    }

    /** Two tags with nothing between them ( </span><span> ) are two parts of a component, which the page shows apart. */
    private isPart(a: IHtmlNode, b: IHtmlNode): boolean {
        return a.tag !== 'br' && b.tag !== 'br' && [a.tag, b.tag].some(t => t === 'span' || t === 'a');
    }

    private hasClass(node: IHtmlNode | undefined): boolean {
        return !!node && !!node.tag && !!node.attrs.class;
    }

    /** `markdown` : the text inside the tag is Markdown already. `before` : the text of the line so far. */
    private inline(node: IHtmlNode, markdown: boolean, before: string): string {
        const cls = node.attrs.class || '';
        const inTable = /(?:^|\n)[ \t]*\|[^\n]*$/.test(before);
        switch (node.tag) {
            case 'br': // a table row has to stay on one line
                return markdown && inTable ? '<br>' : '\n';
            case 'source':
                return '';
            case 'img':
                return node.attrs.src ? `![${node.attrs.alt || ''}](${this.fullUrl(node.attrs.src)})` : '';
            case 'a':
                return this.link(node, markdown);
            case 'code': {
                const code = this.decode(this.restoreCodeSpans(this.textOf(node)), true).trim();
                if (!code) return '';
                const tick = code.indexOf('`') >= 0 ? '``' : '`';
                const pad = tick.length > 1 ? ' ' : '';
                return this.keepCodeSpan(tick + pad + (inTable ? code.replace(/\|/g, '\\|') : code) + pad + tick);
            }
        }
        if (/__(?:icon|play)\b/.test(cls)) return ''; // __play : the button on a moving picture
        if (this.blockTags.indexOf(node.tag) >= 0) return this.block(node); // a block inside a line : its text
        const inner = this.inlineAll(node.children, markdown).trim();
        if (node.tag === 'b' || node.tag === 'strong' || /__(title|os)\b/.test(cls)) return this.wrap('**', inner);
        if (node.tag === 'i' || node.tag === 'em') return this.wrap('*', inner);
        if (/(__(badge|meta)|\bam-pill)\b/.test(cls)) return inner ? `(${inner})` : '';
        return inner;
    }

    private wrap(mark: string, inner: string): string {
        return inner ? mark + inner + mark : '';
    }

    private link(node: IHtmlNode, markdown: boolean): string {
        const href = node.attrs.href;
        const title = node.children.filter(c => /__title\b/.test(c.attrs.class || ''))[0];
        let label = this.inlineAll(title ? title.children : node.children, markdown);
        const words = label.replace(/!\[[^\]]*\]\([^)]*\)/g, ''); // a picture next to its name says nothing more
        label = (words.trim() ? words : label).replace(/\s+/g, ' ').trim();
        // a card : its title is the link, its text follows
        const text = title ? this.inlineAll(node.children.filter(c => c !== title), markdown).replace(/\s+/g, ' ').trim() : '';
        if (!label) return '';
        if (!href) return label; // an anchor ( <a id="..."> ), or a name written as a link
        return `[${label}](${this.fullUrl(href)})` + (text ? ` : ${text}` : '');
    }

    private list(node: IHtmlNode): string {
        const items: string[] = [];
        for (const li of node.children) {
            if (li.tag !== 'li') continue;
            const marker = node.tag === 'ol' ? `${items.length + 1}. ` : '- ';
            items.push(this.indent(marker + this.blocks(li.children).join('\n\n'), '', '    '));
        }
        return items.join('\n');
    }

    /** A table whose cells are one line each stays a table. Cells with code blocks or lists become a list : a Markdown table can not hold them. */
    private table(node: IHtmlNode): string {
        const rows: { head: boolean; cells: string[][] }[] = [];
        const collect = (nodes: IHtmlNode[]) => {
            for (const n of nodes) {
                if (n.tag === 'tr') {
                    const cells = n.children.filter(c => c.tag === 'td' || c.tag === 'th');
                    if (cells.length) rows.push({ head: cells.every(c => c.tag === 'th'), cells: cells.map(c => this.blocks(c.children)) });
                } else if (n.tag === 'thead' || n.tag === 'tbody' || n.tag === 'tfoot') collect(n.children);
            }
        };
        collect(node.children);
        if (!rows.length) return '';
        const columns = Math.max.apply(null, rows.map(r => r.cells.length));
        const isLine = (cell: string[]) => cell.length < 2 && !/\uE000C|^(?:- |\d+\. |\|)/m.test(cell[0] || '');
        if (rows.every(r => r.cells.every(isLine))) {
            const line = (cells: string[][]) => {
                const texts = cells.map(c => (c[0] || '').replace(/\n/g, '<br>').replace(/\|/g, '\\|'));
                while (texts.length < columns) texts.push('');
                return `| ${texts.join(' | ')} |`;
            };
            const hasHead = rows[0].head && rows[0].cells.length === columns && rows.length > 1;
            const out = [hasHead ? line(rows[0].cells) : line([]), `|${'---|'.repeat(columns)}`];
            for (const row of hasHead ? rows.slice(1) : rows) {
                out.push(row.head && row.cells.length === 1 ? line([[this.wrap('**', row.cells[0][0] || '')]]) : line(row.cells));
            }
            return out.join('\n');
        }
        const out: string[] = [];
        for (const row of rows) {
            const first = row.cells[0].join(' ').replace(/\n/g, ' ');
            if (row.cells.length === 1) out.push(row.head ? this.wrap('**', first) : first);
            else if (!row.head) {
                // the name, then what the other cells say about it
                const rest = row.cells.slice(1).reduce((all, cell) => all.concat(cell), <string[]>[]);
                const sameLine = rest.length && isLine([rest[0]]) && rest[0].indexOf('\n') < 0 ? ` : ${rest.shift()}` : '';
                out.push(this.indent(['- ' + first + sameLine].concat(rest).join('\n\n'), '', '    '));
            }
        }
        return out.join('\n\n');
    }

    private preformatted(node: IHtmlNode): string {
        const lang = /<code[^>]*\bclass=["'][^"']*\blanguage-([\w+#-]+)/i.exec(node.text);
        const code = this.decode(this.restoreCodeSpans(node.text).replace(/<\/?[a-zA-Z][^>]*>/g, ''), true).replace(/^\n+|\s+$/g, '');
        return this.keepCodeBlock('```', lang ? lang[1] : '', code.split('\n'));
    }

    private media(node: IHtmlNode): string {
        const source = node.children.filter(c => c.tag === 'source')[0];
        const src = node.attrs.src || (source ? source.attrs.src : '');
        return src ? `[${node.attrs.title || 'Video'}](${this.fullUrl(src)})` : '';
    }

    /** A diagram is drawn, so its text is what it says for a screen reader : the title, then the description. */
    private diagram(node: IHtmlNode): string {
        const find = (nodes: IHtmlNode[], tag: string): IHtmlNode | undefined => {
            for (const n of nodes) {
                const found = n.tag === tag ? n : find(n.children, tag);
                if (found) return found;
            }
            return undefined;
        };
        const tidy = (t: string) => this.decode(this.restoreCodeSpans(t).replace(/<[^>]+>/g, '').replace(/\s+/g, ' '), false).trim();
        const svg = find(node.children, 'svg');
        const caption = find(node.children, 'figcaption');
        const svgTitle = svg ? /<title>([\s\S]*?)<\/title>/.exec(svg.text) : null;
        const title = caption ? this.inlineAll(caption.children, false).trim() : svgTitle ? tidy(svgTitle[1]) : '';
        const description = svg ? tidy(svg.attrs['aria-label'] || '') : '';
        if (!title && !description) return '';
        if (!title || !description || title === description) return `> Diagram : ${title || description}`;
        return `> Diagram : ${title}\n>\n> ${description}`;
    }

    private textOf(node: IHtmlNode): string {
        return node.tag ? node.text + node.children.map(c => this.textOf(c)).join('') : node.text;
    }

    /** &amp; &#x27; etc. as characters. Outside code, &lt; and &gt; stay : as characters they would read as a tag. */
    private decode(text: string, code: boolean): string {
        return text.replace(/&(?:#(\d+)|#x([0-9a-fA-F]+)|([a-zA-Z]+));/g, (all, dec, hex, name) => {
            if (dec || hex) {
                const ch = String.fromCodePoint(dec ? +dec : parseInt(hex, 16));
                return !code && (ch === '<' || ch === '>') ? (ch === '<' ? '&lt;' : '&gt;') : ch;
            }
            if (name === 'lt' || name === 'gt') return code ? (name === 'lt' ? '<' : '>') : all;
            return this.entities[name] !== undefined ? this.entities[name] : all;
        });
    }

    /** `first` before the first line, `rest` before the others ; an empty line stays empty. */
    private indent(text: string, first: string, rest: string): string {
        return text.split('\n').map((l, i) => (l ? (i ? rest : first) + l : l)).join('\n');
    }

    // ── what only mkdocs reads ─────────────────────────────────────────────
    /**
     * !!! type "Title" and the collapsible ??? become a quote which starts with the title, === "Title" (a content
     * tab) becomes the title above its content. Their content is what follows with four more spaces.
     */
    private convertAdmonitions(lines: string[]): string[] {
        const out: string[] = [];
        for (let i = 0; i < lines.length; i++) {
            const m = /^([ \t]*)(!!!|\?\?\?\+?|===[+!]?)[ \t]+(?:([\w-]+)(?:[ \t]+[\w-]+)*)?[ \t]*(?:"(.*)")?[ \t]*$/.exec(lines[i]);
            const tab = !!m && m[2][0] === '=';
            if (!m || (tab ? m[3] !== undefined || m[4] === undefined : !m[3])) {
                out.push(lines[i]);
                continue;
            }
            const indent = m[1];
            const inside = new RegExp('^' + indent.replace(/\t/g, '\\t') + '(?: {4}|\\t)');
            let end = i + 1;
            while (end < lines.length && (!lines[end].trim() || inside.test(lines[end]))) end++;
            while (end > i + 1 && !lines[end - 1].trim()) end--; // the empty lines after the content are not part of it
            const body = this.convertAdmonitions(lines.slice(i + 1, end).map(l => l.replace(inside, '')));
            while (body.length && !body[0].trim()) body.shift();
            i = end - 1;
            if (tab) {
                out.push(`${indent}**${m[4]}**`, '');
                body.forEach(l => out.push(l ? indent + l : ''));
                continue;
            }
            const title = this.admonitionTitle(m[3], m[4]);
            if (title) out.push(`${indent}> **${title}**`);
            if (title && body.length) out.push(`${indent}>`);
            body.forEach(l => out.push(l ? `${indent}> ${l}` : `${indent}>`));
        }
        return out;
    }

    private admonitionTitle(type: string, title: string | undefined): string {
        const name = this.admonitionTitles[type] || type[0].toUpperCase() + type.slice(1).replace(/-/g, ' ');
        if (title === undefined) return name;
        // "Deprecated : This key is deprecated" says it twice
        if (!title || this.plainAdmonitions.indexOf(type) >= 0 || title.toLowerCase().indexOf(type.toLowerCase()) >= 0) return title;
        return `${name} : ${title}`;
    }

    private removeMkdocsSyntax(text: string): string {
        const attr = '(?:[#.][\\w-]+|[\\w-]+=(?:"[^"\\n]*"|\'[^\'\\n]*\'|[^\\s{}]+))';
        const attrList = `\\{:?[ \\t]*${attr}(?:[ \\t]+${attr})*[ \\t]*\\}`;
        text = text.replace(/^\*\[[^\]\n]+\]:[ \t].*$/gm, ''); // abbreviations : *[HTML]: Hyper Text Markup Language
        text = text.replace(/^[ \t]*\[TOC\][ \t]*$/gm, '');
        // attribute lists : after a heading, after a link or an image, alone on a line
        text = text.replace(new RegExp(`^(#{1,6}[ \\t].*?)[ \\t]*${attrList}[ \\t]*$`, 'gm'), '$1');
        text = text.replace(new RegExp(`(\\))${attrList}`, 'g'), '$1');
        text = text.replace(new RegExp(`^[ \\t]*${attrList}[ \\t]*$`, 'gm'), '');
        text = text.replace(new RegExp(`[ \\t]*\\{:[ \\t]*${attr}(?:[ \\t]+${attr})*[ \\t]*\\}[ \\t]*$`, 'gm'), '');
        text = text.replace(/:(?:material|fontawesome|octicons|simple)-[a-z0-9-]+:[ \t]?/g, ''); // icons
        // keys : ++ctrl+space++ reads Ctrl+Space
        text = text.replace(/\+\+([a-z0-9]+(?:[+-][a-z0-9]+)*)\+\+/g, (all, keys) => keys.split('+').map(k => k[0].toUpperCase() + k.slice(1)).join('+'));
        return text;
    }

    /**
     * /v1/x.html , ../img/x.png , #anchor : the address which works from anywhere. A link to a .md page is the page.
     * page.pageLink may then send the link of a page elsewhere (the Markdown of that page in the language picked).
     */
    private fullUrl(url: string): string {
        const full = this.absoluteUrl(url);
        return this.page.pageLink && full.indexOf(this.open) < 0 ? this.page.pageLink(full) : full;
    }

    private absoluteUrl(url: string): string {
        if (!url || /^(?:[a-z][a-z0-9+.-]*:|\/\/)/i.test(url) || url.indexOf(this.open) >= 0) return url;
        if (url[0] === '#') return this.page.url + url;
        if (url[0] === '/') return this.page.siteUrl.replace(/\/$/, '') + url;
        try {
            return new URL(url, this.page.url).href.replace(/\.md(?=$|[#?])/, '.html');
        } catch (e) {
            return url;
        }
    }
}

const temp = new MarkdownText();
export = temp;


interface IPageContext {
    /** The URL of the page : https://docs.apimaker.dev/v4/docs/schema/schema.html */
    url: string;
    siteUrl: string;
    /** Snippet paths start here : the folder of mkdocs.yml. */
    rootDir: string;
    variables: { [key: string]: string };
    /** The slug of the one language whose tabs of code are kept (`python`) : nothing keeps every tab. */
    language?: string;
    /** Where a link goes, given its full URL : the Markdown of a page in the language picked, for one. */
    pageLink?: (url: string) => string;
}

interface ICodeBlock {
    fence: string;
    info: string;
    body: string[];
}

interface IHtmlNode {
    /** Empty for text. */
    tag: string;
    /** The text of a text node, or what stands inside a tag which is read as text (svg, pre). */
    text: string;
    attrs: { [name: string]: string };
    children: IHtmlNode[];
    closed: boolean;
}
