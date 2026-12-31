"""
Page speed : the last changes to the HTML of every page (build/mkdocs_hooks.py, on_post_page).

Lighthouse (PageSpeed Insights, Chrome DevTools) gives a page 100 for performance when its first paint and its largest
paint come early, nothing moves on the page and no script holds the main thread. docs.apimaker.dev is served through
Cloudflare, which changes the pages on the way :

- Rocket Loader rewrites every <script>, so that its own loader runs them late and all at once, and brings the beacon of
  Cloudflare Web Analytics with it. It leaves a script with data-cfasync="false" as it is.
- Email Address Obfuscation hides every e-mail address of a page and adds a script, which blocks the page, to show it
  again. It leaves alone what is between <!--email_off--> and <!--/email_off-->. The addresses of the docs are public
  (contact@apimaker.dev).

So here :
1. every <script> says data-cfasync="false" ;
2. the scripts with a src and no async (Material's bundle, utils.js, analytics.js, at the end of the page) load after the
   first paint : the browser lays out and paints the page before any of them runs (as it did with Rocket Loader).
   utils.js and analytics.js at once ; Material's bundle once the reader acts (window.amLater of
   theme_overrides/main.html : a key, a click, a touch, the wheel, the mouse, a scroll of the page) or 3.5 seconds after
   the load, at once in the frame of the admin panel and for a #target, ?q= or ?h=. Its start is the heaviest work of a
   page (it styles and lays out the page again several times), and what it adds (the search, the copy buttons, the
   linked tabs, the table of contents which follows) waits for the reader. A key of the search (/, s, f) which woke it
   opens the search, a code tab picked before it started switches the other groups of tabs then. Material starts on
   DOMContentLoaded, which is over by then : the listeners added for it run at once.
   Just before, the big blocks of the article below the first screen (code, the content of code tabs, tables, notes) get
   content-visibility: auto at the size they have : the browser leaves them out of its work until the reader comes near
   them, so the start of Material styles a page of examples in 1 000 elements, not 3 400, and nothing moves. Never the
   labels of tabs : Material links the tabs of a page by their text, which an element left out does not give. And
   <body> says data-md-color-switching from the start : the palette of Material puts it there when it starts (no
   transitions while the colours change) and takes it away after, and putting it there made the browser work out the
   style of the whole page again, in the middle of the start of Material ;
3. the whole page is between <!--email_off--> and <!--/email_off--> ;
4. the first picture of the article, when it is near the top of the page, is not lazy and loads before the other ones
   (fetchpriority="high") : it is often the largest thing the page paints first ;
5. on a page with the code in every language, the label of the page tool bar names the language of the first tab from the
   start ("This page in TypeScript") : utils.ts wrote it after the load, and the buttons after it moved ;
6. in the code, the spans of Pygments which no stylesheet colours become plain text : the browser has fewer elements to
   style each time a script of the page changes it (a page of examples had 17 000 spans, 7 000 of them for nothing) ;
7. the stylesheets and scripts of the site (extra_css, extra_javascript, assets/ts) are linked with ?v=<the hash of their file> :
   Cloudflare and the browsers keep them for hours, and a new page must not get the stylesheet of before. Material's
   own files have the hash in their name ;
8. the pictures of the article (![](...) of Markdown) get their width and height, read from their file, so the page
   keeps their room before they come, and loading="lazy" (but the first one near the top, 4.) : a picture far below
   does not take the network from the start of the page.

And after the build (build/mkdocs_hooks.py, on_post_build), the stylesheets of the site (extra_css) lose their comments
and their spaces : the first paint waits for them, and theme-overrides.css was more comment than rule (43 KB, 24 KB of
rules). The files of the repository keep them.

The rest is in theme_overrides/main.html : the fonts come from this site, and the Google tag, web-vitals and the search
index wait until the page is ready. The docs of v4 (theme_overrides/ here) and of v1 to v3 (v1/theme_overrides/) have
this same file : change both.
"""
import html
import json
import re

SCRIPT_OPEN_RE = re.compile(r'<script\b(?![^>]*\bdata-cfasync=)', re.I)
EXTERNAL_SCRIPT_RE = re.compile(r'<script\b([^>]*\ssrc="[^"]*"[^>]*)>', re.I)
ASYNC_OR_DEFER_RE = re.compile(r'\s(?:async|defer)(?:[\s=]|$)', re.I)
SRC_RE = re.compile(r'\ssrc="([^"]*)"', re.I)
HTML_OPEN_RE = re.compile(r'<html\b[^>]*>', re.I)
BODY_PALETTE_RE = re.compile(r'(<body\b(?![^>]*data-md-color-switching)[^>]*\bdata-md-color-scheme="[^"]*")')
ARTICLE_OPEN_RE = re.compile(r'<article\b[^>]*>', re.I)
IMG_RE = re.compile(r'<img\b[^>]*>', re.I)
TAG_RE = re.compile(r'<[^>]+>')

# 4. "Near the top" : at most this many characters of text between the start of the article and the picture. Lighthouse
# looks at a phone of 412 x 823 CSS pixels and a desktop of 1350 x 940 ; on the 274 pages of the v4 docs (10 Dec 2026),
# the first picture was the largest paint of the phone up to about 800 characters of text before it, never after 850.
FIRST_PICTURE_MAX_TEXT = 850


# 2. Runs the scripts once the first contentful paint is on the screen. A tab which is hidden paints nothing : they run at
# its load. A page which paints no content (none so far 3 seconds after its load) : they run then.
AFTER_PAINT_LOADER = '''<script data-cfasync="false">
/* build/page_speed.py : the scripts of the site after the first paint ; the bundle of Material once the reader acts. */
(function (sources) {
    var add = document.addEventListener, own = Object.prototype.hasOwnProperty.call(document, 'addEventListener'), started = false;
    var bundle = sources.filter(function (src) { return /\\/javascripts\\/bundle\\.[^/]*$/.test(src.split('?')[0]); });
    var site = sources.filter(function (src) { return bundle.indexOf(src) < 0; });
    function append(list, done) {
        for (var i = 0; i < list.length; i++) {
            var script = document.createElement('script');
            script.src = list[i];
            script.async = false;
            if (done && i === list.length - 1) script.onload = script.onerror = done;
            document.body.appendChild(script);
        }
    }
    // A code tab picked before Material started : Material links the tabs of the page once it is there
    var picked = null;
    function pick(event) {
        if (event.target && event.target.matches && event.target.matches('.tabbed-set > input')) picked = event.target;
    }
    document.addEventListener('change', pick, true);
    // Material starts on DOMContentLoaded, which is over when its bundle runs : a listener added for it runs at once.
    function material() {
        document.addEventListener = function (type, listener) {
            if (type !== 'DOMContentLoaded' || document.readyState === 'loading') return add.apply(this, arguments);
            setTimeout(function () {
                var event = new Event('DOMContentLoaded');
                if (typeof listener === 'function') listener.call(document, event);
                else if (listener && typeof listener.handleEvent === 'function') listener.handleEvent(event);
            }, 0);
        };
        append(bundle, function () {
            if (own) document.addEventListener = add;
            else delete document.addEventListener;
            document.removeEventListener('change', pick, true);
            if (picked) setTimeout(function () { picked.dispatchEvent(new Event('change', { bubbles: true })); }, 100);
            // The key which woke the page was a key of the search (/, s, f) : the search opens, as Material would have done.
            // Cmd/Ctrl + K (utils.ts) opened it before Material was there : the field has the focus, but Material only
            // follows the focus it sees come, so the field gets it again.
            var first = window.amLater && window.amLater.first, target = first && first.target;
            var opened = window.amSearchOpened;
            if (opened || (first && first.type === 'keydown' && /^[/sSfF]$/.test(first.key)
                && !(target && (target.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(target.tagName))))) {
                setTimeout(function () {
                    var input = document.querySelector('.md-search__input');
                    if (!input) return;
                    if (opened && document.activeElement === input) input.blur();
                    input.focus();
                }, 100);
            }
        });
    }
    function start() {
        if (started) return;
        started = true;
        try {
            // Every size first, then every change, then the browser applies them at once, here : reading a size after each
            // change made it work out the page again for each block, and the bundle would otherwise do it.
            var limit = innerHeight + 200, article = document.querySelector('article.md-content__inner'), later = [];
            var consider = function (block) {
                if (block.querySelector('.tabbed-labels')) return;
                var box = block.getBoundingClientRect();
                if (box.top >= limit && box.height >= 120) later.push([block, box]);
            };
            // Code tabs : their content only. Material links the tabs of a page by the text of their labels (innerText),
            // which an element left out does not give.
            Array.prototype.forEach.call(article ? article.querySelectorAll('.tabbed-set > .tabbed-content') : [], consider);
            Array.prototype.forEach.call(article ? article.children : [], function (block) {
                if (block.matches('.highlight, .admonition, details, table')) consider(block);
            });
            for (var b = 0; b < later.length; b++) {
                later[b][0].style.containIntrinsicSize = 'auto ' + Math.round(later[b][1].width) + 'px auto ' + Math.round(later[b][1].height) + 'px';
                later[b][0].style.contentVisibility = 'auto';
            }
            if (later.length) void document.body.offsetHeight;
        } catch (e) {}
        append(site);
        // Material at once in the frame of the admin panel, for a #target and for a search (?q=, ?h=) ; else with amLater
        // (theme_overrides/main.html) : at the first key, click, touch, wheel, move of the mouse or scroll of the page, or
        // 3.5 seconds after the load. What it adds (the search, the copy buttons, the linked tabs) is not there sooner.
        var now = window.self !== window.top || location.hash.length > 1 || /[?&](q|h|hideHeaderFooter)=/.test(location.search);
        if (bundle.length && !now && typeof window.amLater === 'function') window.amLater(material);
        else if (bundle.length) material();
    }
    // The first contentful paint is on the screen (a paint entry), else the first frame. The tab is hidden : the load.
    var types = window.PerformanceObserver && PerformanceObserver.supportedEntryTypes || [];
    if (types.indexOf('paint') >= 0) {
        var observer = new PerformanceObserver(function (list) {
            if (!list.getEntriesByName('first-contentful-paint').length) return;
            observer.disconnect();
            setTimeout(start, 0);
        });
        observer.observe({ type: 'paint', buffered: true });
    } else {
        requestAnimationFrame(function () { setTimeout(start, 0); });
    }
    addEventListener('load', function () {
        if (document.visibilityState === 'hidden') start();
        else setTimeout(start, 3000);
    });
})(%s);
</script>'''


def speed_up(html_text, page_tools_language=True, asset_versions=None, picture_file=None):
    """page_tools_language : 5., for a site whose utils.ts keeps the label of the page tool bar up to date.
    asset_versions : 7., {path of extra_css or extra_javascript : version}.
    picture_file : 8., the file of a picture from its src on this page, or None."""
    if asset_versions:
        html_text = _versioned_assets(html_text, asset_versions)
    html_text = SCRIPT_OPEN_RE.sub('<script data-cfasync="false"', html_text)
    html_text = _scripts_after_paint(html_text)
    html_text = BODY_PALETTE_RE.sub(r'\1 data-md-color-switching=""', html_text, count=1)
    html_text = _email_off(html_text)
    html_text = _first_picture_first(html_text)
    if picture_file:
        html_text = _sized_lazy_pictures(html_text, picture_file)
    if page_tools_language:
        html_text = _page_tools_language(html_text)
    return _plain_code_spans(html_text)


def _scripts_after_paint(html_text):
    sources, first = [], None
    for m in reversed(list(EXTERNAL_SCRIPT_RE.finditer(html_text))):
        attributes = m.group(1)
        end = html_text.find('</script>', m.end())
        if ASYNC_OR_DEFER_RE.search(attributes) or end < 0 or html_text[m.end():end].strip():
            continue
        sources.insert(0, html.unescape(SRC_RE.search(attributes).group(1)))
        html_text = html_text[:m.start()] + html_text[end + len('</script>'):]
        first = m.start()
    if not sources:
        return html_text
    loader = AFTER_PAINT_LOADER % json.dumps(sources)
    return html_text[:first] + loader + html_text[first:]


def _email_off(html_text):
    m = HTML_OPEN_RE.search(html_text)
    end = html_text.rfind('</html>')
    if not m or end < m.end():
        return html_text
    return html_text[:m.end()] + '<!--email_off-->' + html_text[m.end():end] + '<!--/email_off-->' + html_text[end:]


def _first_picture_first(html_text):
    article = ARTICLE_OPEN_RE.search(html_text)
    if not article:
        return html_text
    picture = IMG_RE.search(html_text, article.end())
    if not picture or 'fetchpriority=' in picture.group(0):
        return html_text
    text_before = TAG_RE.sub(' ', html_text[article.end():picture.start()])
    if len(' '.join(text_before.split())) > FIRST_PICTURE_MAX_TEXT:
        return html_text
    tag = picture.group(0).replace(' loading="lazy"', '').replace(' decoding="async"', '')
    if 'fetchpriority=' not in tag:
        tag = tag[:-1].rstrip('/').rstrip() + ' fetchpriority="high">'
    return html_text[:picture.start()] + tag + html_text[picture.end():]


# 5. The languages of the code tabs : codeLanguageOfTab of docs/assets/ts/utils.ts (pickedCodeLanguage reads the first group
# of tabs whose labels are all languages).
CODE_LANGUAGES = {'TypeScript', 'Python', 'PHP', 'C#', 'Go', 'Rust', 'Java', 'Kotlin'}
TAB_LABELS_RE = re.compile(r'<div class="tabbed-labels">(.*?)</div>', re.S)
LABEL_RE = re.compile(r'<label\b[^>]*>(.*?)</label>', re.S)
PAGE_TOOLS_LABEL = '<span class="am-page-tools__label">This page</span>'


def _page_tools_language(html_text):
    if PAGE_TOOLS_LABEL not in html_text:
        return html_text
    for labels in TAB_LABELS_RE.finditer(html_text):
        names = [html.unescape(TAG_RE.sub('', label)).strip() for label in LABEL_RE.findall(labels.group(1))]
        if names and all(name in CODE_LANGUAGES for name in names):
            label = f'<span class="am-page-tools__label am-page-tools__label--code">This page in {html.escape(names[0])}</span>'
            return html_text.replace(PAGE_TOOLS_LABEL, label, 1)
    return html_text


# 6. Spans of Pygments without a colour : w (white space), nx (a name in TypeScript), x (other text), normal (a line number).
# No rule of Material's stylesheets or of assets/css names them ; token spans of Pygments never hold other tags.
PRE_RE = re.compile(r'<pre\b[^>]*>.*?</pre>', re.S)
PLAIN_SPAN_RE = re.compile(r'<span class="(?:w|nx|x|normal)">([^<]*)</span>')


def _plain_code_spans(html_text):
    return PRE_RE.sub(lambda m: PLAIN_SPAN_RE.sub(r'\1', m.group(0)), html_text)


# After the build : the stylesheets without comments and spaces. Strings ("...", '...') stay as they are : a comment or
# spaces inside one are text.
CSS_STRING_OR_COMMENT_RE = re.compile(r'''("(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*')|/\*.*?\*/''', re.S)


def minify_css(css):
    out, pos = [], 0
    for m in CSS_STRING_OR_COMMENT_RE.finditer(css):
        out.append(_squeeze_css(css[pos:m.start()]))
        if m.group(1):
            out.append(m.group(1))
        pos = m.end()
    out.append(_squeeze_css(css[pos:]))
    return ''.join(out).strip() + '\n'


def _squeeze_css(part):
    part = re.sub(r'\s+', ' ', part)
    return re.sub(r'\s*([{};])\s*', r'\1', part).replace(';}', '}')


# 7. href="../../assets/css/am-components.css" or src="assets/ts/utils.js" : the address of a file of the site
ASSET_ATTR_RE = re.compile(r'\b(href|src)="([^"?#]+\.(?:css|js))"')


def _versioned_assets(html_text, versions):
    def add(m):
        url = m.group(2)
        for path, version in versions.items():
            if url == path or url.endswith('/' + path):
                return f'{m.group(1)}="{url}?v={version}"'
        return m.group(0)
    return ASSET_ATTR_RE.sub(add, html_text)


# 8. Width and height of a picture from its first bytes : PNG, GIF, JPEG, WebP, SVG
def picture_size(path):
    try:
        with open(path, 'rb') as f:
            head = f.read(65536)
    except OSError:
        return None
    if head[:8] == b'\x89PNG\r\n\x1a\n' and head[12:16] == b'IHDR':
        return int.from_bytes(head[16:20], 'big'), int.from_bytes(head[20:24], 'big')
    if head[:6] in (b'GIF87a', b'GIF89a'):
        return int.from_bytes(head[6:8], 'little'), int.from_bytes(head[8:10], 'little')
    if head[:4] == b'RIFF' and head[8:12] == b'WEBP':
        kind = head[12:16]
        if kind == b'VP8 ':
            return int.from_bytes(head[26:28], 'little') & 0x3fff, int.from_bytes(head[28:30], 'little') & 0x3fff
        if kind == b'VP8L':
            bits = int.from_bytes(head[21:25], 'little')
            return (bits & 0x3fff) + 1, ((bits >> 14) & 0x3fff) + 1
        if kind == b'VP8X':
            return int.from_bytes(head[24:27], 'little') + 1, int.from_bytes(head[27:30], 'little') + 1
        return None
    if head[:2] == b'\xff\xd8':
        i = 2
        while i + 9 < len(head):
            if head[i] != 0xff:
                return None
            marker, length = head[i + 1], int.from_bytes(head[i + 2:i + 4], 'big')
            if 0xc0 <= marker <= 0xcf and marker not in (0xc4, 0xc8, 0xcc):
                return int.from_bytes(head[i + 7:i + 9], 'big'), int.from_bytes(head[i + 5:i + 7], 'big')
            i += 2 + length
        return None
    if path.endswith('.svg'):
        svg = re.search(rb'<svg\b[^>]*>', head)
        if not svg:
            return None
        tag = svg.group(0).decode('utf-8', 'replace')
        w, h = re.search(r'\swidth="([\d.]+)(?:px)?"', tag), re.search(r'\sheight="([\d.]+)(?:px)?"', tag)
        if w and h:
            return round(float(w.group(1))), round(float(h.group(1)))
        box = re.search(r'\sviewBox="[\d.-]+[ ,]+[\d.-]+[ ,]+([\d.]+)[ ,]+([\d.]+)"', tag)
        if box:
            return round(float(box.group(1))), round(float(box.group(2)))
    return None


SRC_ATTR_RE = re.compile(r'\ssrc="([^"]+)"')
WIDTH_ATTR_RE = re.compile(r'\swidth="?(\d+)"?')
HEIGHT_ATTR_RE = re.compile(r'\sheight="?(\d+)"?')


def _sized_lazy_pictures(html_text, picture_file):
    start = ARTICLE_OPEN_RE.search(html_text)
    end = html_text.find('</article>')
    if not start or end < 0:
        return html_text

    def fix(m):
        tag = m.group(0)
        add = ''
        width, height = WIDTH_ATTR_RE.search(tag), HEIGHT_ATTR_RE.search(tag)
        if not (width and height):
            src = SRC_ATTR_RE.search(tag)
            file = picture_file(html.unescape(src.group(1))) if src else None
            size = picture_size(file) if file else None
            if size and size[0] and size[1]:
                # One of them written by hand (width="300") : the other one in the same proportion
                if width:
                    add += f' height="{round(int(width.group(1)) * size[1] / size[0])}"'
                elif height:
                    add += f' width="{round(int(height.group(1)) * size[0] / size[1])}"'
                else:
                    add += f' width="{size[0]}" height="{size[1]}"'
        if 'loading=' not in tag and 'fetchpriority=' not in tag:
            add += ' loading="lazy" decoding="async"'
        if not add:
            return tag
        return tag[:-1].rstrip('/').rstrip() + add + ('/>' if tag.endswith('/>') else '>')

    article = IMG_RE.sub(fix, html_text[start.end():end])
    return html_text[:start.end()] + article + html_text[end:]

