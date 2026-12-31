"""
mkdocs hooks (mkdocs.yml `hooks:`).

`mkdocs serve` builds into a temporary folder and never runs `npm run build`, so the Markdown twin of
every page ("View Markdown", "Copy as Markdown"), llms.txt and llms-full.txt did not exist on the
local preview. After every serve build, this runs `build/Build.ts SERVE <site dir>`, which writes them.
`mkdocs build` is left alone : the deploy runs `npm run build` after it (README.md, "Build the site").

Every page may show videos : `<!-- am-video: <slug> -->` (build/am_videos.py).

Both commands also write the redirect pages of `extra.am_redirects` (mkdocs.yml) : a removed or moved page
keeps its old URL as a small page which sends the visitor on to the new one. The same is done for every page of a
folder which moved as a whole (`extra.am_moved_folders`, old folder: new folder) : the pages of /v4/ answer at /v1/
too, where every link of before still points. And before the pages are read, build/release_notes_summary.py brings
the release notes summary up to date with the release pages.

The tables of some pages are data files too, docs/data/*.json and *.csv : build/datasets.py brings them up to date before
the pages are read, and those pages say so to search engines (a schema.org Dataset, theme_overrides/main.html).

A page whose front matter says `faq: true` gives its questions (the headings which end with ?) to search engines and
AI assistants as a FAQPage (theme_overrides/main.html).

The docs are about the open source API Maker. A page about a feature of API Maker Enterprise says so in a note under its
title (ENTERPRISE_NOTE below). On every other page, this marks by itself what Enterprise adds : a small "Enterprise"
after the first link to each of those pages, one line above the first tabs of code in other languages than TypeScript and
JavaScript (not on the pages about an app's own code, CLIENT_DIRS), and one line at the end of a page which names SQL Server or Oracle. The pages of the benchmarks say that their
numbers were measured on API Maker Enterprise (the tools which write those pages do not). build/Build.ts writes the same in
the Markdown twins.

The HTML of every page gets its last changes for page speed (Lighthouse 100) : build/page_speed.py.
"""
import hashlib
import html
import json
import logging
import mimetypes
import os
import posixpath
import re
import subprocess
import sys
import time
import urllib.parse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import release_notes_summary  # noqa: E402
import am_videos  # noqa: E402
import datasets  # noqa: E402
import page_speed  # noqa: E402

log = logging.getLogger('mkdocs.hooks.markdown_twins')
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_serving = False
_asset_versions = {}
_files_by_url = {}  # address of a file in the site -> its file (8. of build/page_speed.py)
ENTERPRISE_NOTE = 'This page is about [API Maker Enterprise]'  # in the Markdown of each page about Enterprise
ENTERPRISE_HOME = 'v4/docs/enterprise/'
BENCHMARKS_DIR = 'v4/docs/benchmarks/'  # measured on API Maker Enterprise
_enterprise_pages = set()  # the addresses of those pages : v4/docs/features/ide.html
_nav = None  # the navigation of the build (on_nav), for write_nav_json


def on_startup(command, dirty):
    global _serving
    _serving = command == 'serve'
    if _serving:
        # The dev server takes the Content-Type from Python's mimetypes, which does not know .md (the
        # browser downloads it) and gives no charset (the — and › of the pages come out garbled).
        mimetypes.add_type('text/plain; charset=utf-8', '.md')
        mimetypes.add_type('text/plain; charset=utf-8', '.txt')


def on_pre_build(config):
    if release_notes_summary.write_if_changed():
        log.info('Release notes summary updated from the release pages')
    changed = datasets.write_if_changed()
    if changed:
        log.info('Data files updated from the tables of the pages : %s', ', '.join(changed))


RELEASE_NOTES_DIR = 'v4/docs/blog/release-notes/'

# The tag in front of an item of the older release pages (`- **[BUG] :** ...`) : its kind and its label.
RELEASE_TAGS = {
    'FEATURE': ('feature', 'Feature'), 'IMPROVEMENT': ('improvement', 'Improvement'),
    'IMPROVEMENTS': ('improvement', 'Improvement'), 'BUG': ('fix', 'Bug fix'), 'PATCH': ('fix', 'Patch'),
    'INSTALLATION': ('improvement', 'Install'),
}
RELEASE_TAG_RE = re.compile(r'<li>(\s*<p>)?\s*<strong>\[([A-Z]+)\]\s*:?\s*</strong>\s*:?\s*')


def _release_tag(m):
    kind, label = RELEASE_TAGS.get(m.group(2), ('improvement', m.group(2).title()))
    return f'<li class="am-rn-row am-rn--{kind}">{m.group(1) or ""}<span class="am-rn-tag">{label}</span>'


def on_page_markdown(markdown, page, config, files):
    # The home page is the address of the site itself, not /index.html : its canonical and its line of the sitemap
    if page.file.src_uri == 'index.md' and config.site_url:
        page.canonical_url = config.site_url
    if page.meta.get('faq'):
        page.meta['am_faqs'] = questions_of(markdown, config)
    # The tables of the page as files, docs/data/ (build/datasets.py) : their schema.org Dataset
    page.meta['am_datasets'] = datasets.json_ld(page.file.src_uri, str(((config.extra or {}).get('am') or {}).get('version', '')).lstrip('v'))
    # <!-- am-video: <slug> --> : the video, its thumbnail first (build/am_videos.py)
    markdown = am_videos.expand(markdown, page.file.src_uri)
    # The hero of a release page counts the items of its sections (release_notes_summary.fill_counts).
    if page.file.src_uri.startswith(RELEASE_NOTES_DIR):
        # Release pages are read top to bottom : no table of contents on the right, the page takes its width.
        hide = page.meta.get('hide') or []
        page.meta['hide'] = list(hide) + ['toc']
        return release_notes_summary.fill_counts(markdown)
    return markdown


QUESTION_RE = re.compile(r'^#{2,4}\s+(.+\?)\s*(?:\{[^}]*\})?\s*$')


def questions_of(markdown, config):
    """The questions of a page : each heading which ends with "?", and the text under it up to the next heading, as plain
    text (the links and the code as their words, the variables of mkdocs.yml filled)."""
    faqs, question, answer = [], None, []
    variables = (config.get('extra') or {}).get('am') or {}

    def plain(text):
        text = re.sub(r'\{\{\s*am\.(\w+)\s*\}\}', lambda m: str(variables.get(m.group(1), m.group(0))), text)
        text = re.sub(r'!?\[([^\]]*)\]\([^)]*\)', r'\1', text)
        text = re.sub(r'(?m)^\s*(?:[-*]|\d+\.)\s+', '', text)
        return re.sub(r'\s+', ' ', text.replace('**', '').replace('`', '')).strip()

    for line in markdown.split('\n') + ['# end']:
        if line.startswith('#'):
            if question and ''.join(answer).strip():
                faqs.append({'q': plain(question).replace(' ?', '?'), 'a': plain('\n'.join(answer))})
            found = QUESTION_RE.match(line)
            question, answer = (found.group(1) if found else None), []
        elif question:
            answer.append(line)
    return faqs


# The pages about the code of an app, with the client of its language : in every language with the open source API Maker
CLIENT_DIRS = ('v4/docs/supabase/', 'v4/examples/app/')
# The first group of tabs of a page which shows the code of other languages than TypeScript and JavaScript
CODE_TABS_RE = re.compile(r'<div class="tabbed-set[^"]*"[^>]*>(?:(?!<div class="tabbed-content").)*?<label[^>]*>(?:Python|PHP|C#|Go|Rust|Java|Kotlin)</label>', re.S)
ENTERPRISE_LINK = '<a href="/v4/docs/enterprise/index.html">API Maker Enterprise</a>'
LANGUAGES_LINE = f'<p class="am-ent-line">TypeScript and JavaScript run on API Maker. The other languages are part of {ENTERPRISE_LINK}.</p>\n'
MEASURED_LINE = f'<p class="am-ent-line">Measured on {ENTERPRISE_LINK}, which runs on the same engine.</p>\n'
# The numbers of the benchmarks as files : the website writes them (its build-work/datasets.ts)
BENCHMARK_FILES = (('v4/docs/benchmarks/websockets/', 'websocket_benchmark'), (BENCHMARKS_DIR, 'rest_benchmark'))
DATA_LINE = ('<p class="am-ent-line">These numbers as data : <a href="https://apimaker.dev/json/{0}.json">JSON</a>, '
             '<a href="https://apimaker.dev/json/{0}.csv">CSV</a>. <a href="https://apimaker.dev/datasets">All our datasets</a>.</p>\n')
# A link with plain words in it : not a card, not a picture
PLAIN_LINK_RE = re.compile(r'<a\b[^>]*\shref="([^"#?]+)[^"]*"[^>]*>(?:[^<]|</?(?:code|strong|em|b)>)*</a>(?!\s*\((?:Enterprise|with Enterprise)\b)')
ENTERPRISE_MARK = '<span class="am-ent" title="Part of API Maker Enterprise">Enterprise</span>'


def mark_enterprise(html_text, page_url):
    """What Enterprise adds, marked on a page about the open source API Maker (see the top of this file)."""
    if page_url in _enterprise_pages or page_url.startswith((ENTERPRISE_HOME, RELEASE_NOTES_DIR)):
        return html_text
    page_dir = posixpath.dirname(page_url)
    marked = set()

    def mark(m):
        href = m.group(1)
        if re.match(r'^[a-z][a-z0-9+.-]*:|^//', href):
            return m.group(0)
        target = href.lstrip('/') if href.startswith('/') else posixpath.normpath(posixpath.join(page_dir, href))
        if target not in _enterprise_pages or target in marked:
            return m.group(0)
        marked.add(target)
        return m.group(0) + ENTERPRISE_MARK

    html_text = PLAIN_LINK_RE.sub(mark, html_text)
    first = None if page_url.startswith(CLIENT_DIRS) else CODE_TABS_RE.search(html_text)
    if first:
        html_text = html_text[:first.start()] + LANGUAGES_LINE + html_text[first.start():]
    if page_url.startswith(BENCHMARKS_DIR):
        file = next(name for folder, name in BENCHMARK_FILES if page_url.startswith(folder))
        html_text = re.sub(r'<h2\b', lambda m: MEASURED_LINE + DATA_LINE.format(file) + m.group(0), html_text, count=1)
    named = [name for name in ('SQL Server', 'Oracle') if re.search(rf'\b{name}\b', re.sub(r'<[^>]+>', ' ', html_text))]
    if named:
        html_text += f'\n<p class="am-ent-line">{" and ".join(named)} : with {ENTERPRISE_LINK}.</p>'
    return html_text


def on_page_content(html_text, page, config, files):
    html_text = mark_enterprise(html_text, page.url)
    # Release pages : a mark the CSS widens the page by (.md-main:has(.am-rn-page)). The items of the older pages,
    # tagged in their Markdown, become rows with a coloured tag (the Markdown and its twin are left as they are).
    if not page.file.src_uri.startswith(RELEASE_NOTES_DIR):
        return html_text
    classic = 'am-rn-hero' not in html_text and 'am-rel-hero' not in html_text
    if classic:
        html_text = RELEASE_TAG_RE.sub(_release_tag, html_text)
    mark = 'am-rn-page am-rn-page--classic' if classic else 'am-rn-page'
    return f'<span class="{mark}" hidden></span>\n' + html_text


def on_config(config):
    # The filter of the left nav reads assets/nav.json (write_nav_json) : its address carries the hash of the nav, so a
    # browser takes the new file when the nav changes (theme_overrides/partials/am-nav-filter.html).
    config.extra['am_nav_version'] = hashlib.sha1(json.dumps(config.nav, sort_keys=True).encode('utf-8')).hexdigest()[:10]
    # 7. of build/page_speed.py : each stylesheet and script of the site is linked with the hash of its file, the scripts which
    # only some pages load (a box of docs/v4/common) too
    _asset_versions.clear()
    scripts = [f'assets/ts/{name}' for name in sorted(os.listdir(os.path.join(config.docs_dir, 'assets', 'ts'))) if name.endswith('.js')]
    for path in dict.fromkeys(list(config.extra_css) + [getattr(script, 'path', script) for script in config.extra_javascript] + scripts):
        file = os.path.join(config.docs_dir, *str(path).split('/'))
        if os.path.isfile(file):
            with open(file, 'rb') as f:
                _asset_versions[str(path)] = hashlib.sha1(f.read()).hexdigest()[:10]


def on_files(files, config):
    _files_by_url.clear()
    _enterprise_pages.clear()
    for file in files:
        _files_by_url[file.dest_uri] = file.abs_src_path
        if file.src_uri.endswith('.md') and file.abs_src_path and os.path.isfile(file.abs_src_path):
            with open(file.abs_src_path, encoding='utf-8') as f:
                if ENTERPRISE_NOTE in f.read():
                    _enterprise_pages.add(file.dest_uri)
    return files


def on_nav(nav, config, files):
    global _nav
    _nav = nav
    return nav


def on_post_page(output, page, config):
    output = home_links(output, config, page.url)
    return page_speed.speed_up(output, asset_versions=_asset_versions, picture_file=_picture_file_for(page, config))


HREF_RE = re.compile(r'(\shref=")([^"#?]*)([#?][^"]*)?"')
URL_SCHEME_RE = re.compile(r'^[a-z][a-z0-9+.-]*:|^//')


def home_links(output, config, page_url=None):
    """The home page is the address of the site itself (its canonical and its line of the sitemap : on_page_markdown),
    not /index.html. But Material links a section by its first page, and index.md is the first page of "Getting
    started" : the tab, the section of the left nav and the crumbs of every page said ../../index.html, and the
    BreadcrumbList of main.html https://docs.apimaker.dev/index.html. Google followed them and listed /index.html as
    "Alternate page with proper canonical tag" (Search Console, 14 Dec 2026). Here they all get the address of the site
    (relative, like every link of MkDocs : ../../ from /v4/docs/x.html). Caddy also answers /index.html with a 301 to /.
    The page for a missing address (404.html, no page_url) links from the root of the site : its home is the site path."""
    site_url = (config.site_url or '/').rstrip('/') + '/'
    site_path = urllib.parse.urlparse(site_url).path or '/'
    page_dir = posixpath.dirname(page_url or '')
    home = site_path if page_url is None else (posixpath.relpath('.', page_dir) + '/' if page_dir else './')

    def link(m):
        attr, url, rest = m.group(1), m.group(2), m.group(3) or ''
        if url == site_url + 'index.html':
            return f'{attr}{site_url}{rest}"'
        if not url.endswith('index.html') or URL_SCHEME_RE.match(url):
            return m.group(0)
        if url.startswith('/'):
            path = url[len(site_path):] if url.startswith(site_path) else None
        else:
            path = posixpath.normpath(posixpath.join(page_dir, url))
        return f'{attr}{home}{rest}"' if path == 'index.html' else m.group(0)

    output = HREF_RE.sub(link, output)
    return output.replace(f'"{site_url}index.html"', f'"{site_url}"')


def on_post_template(output_content, template_name, config):
    # The page for a missing address (404.html) is a template of the theme, not a page
    if template_name != '404.html':
        return output_content
    return page_speed.speed_up(home_links(output_content, config), asset_versions=_asset_versions)


def _picture_file_for(page, config):
    """8. of build/page_speed.py : the file of a picture from its src on this page."""
    site_path = urllib.parse.urlparse(config.site_url or '/').path or '/'
    page_dir = posixpath.dirname(page.url or '')

    def find(src):
        if re.match(r'^[a-z][a-z0-9+.-]*:|^//', src):
            return None
        src = urllib.parse.unquote(src.split('#')[0].split('?')[0])
        if src.startswith('/'):
            if not src.startswith(site_path):
                return None
            path = src[len(site_path):]
        else:
            path = posixpath.normpath(posixpath.join(page_dir, src))
        return _files_by_url.get(path)
    return find


def on_post_build(config):
    if not _serving:
        minify_stylesheets(config)
    write_redirects(config)
    write_moved_folders(config)
    write_nav_json(config)
    if not _serving:
        return
    ts_node = os.path.join(ROOT_DIR, 'node_modules', '.bin', 'ts-node')
    if not os.path.exists(ts_node):
        log.warning('Markdown twins skipped : run `npm install` in %s first.', ROOT_DIR)
        return
    started = time.time()
    result = subprocess.run(
        [ts_node, '-T', '--prefer-ts-exts', '--skip-ignore', 'build/Build.ts', 'SERVE', config.site_dir],
        cwd=ROOT_DIR, capture_output=True, text=True,
    )
    if result.returncode != 0:
        log.warning('Markdown twins failed :\n%s', (result.stderr or result.stdout).strip())
        return
    log.info('Markdown twins written in %.1f seconds', time.time() - started)


def minify_stylesheets(config):
    """The stylesheets of extra_css without comments and spaces (build/page_speed.py), on `mkdocs build` only : the files of
    `mkdocs serve` stay as they are written."""
    for path in config.extra_css:
        file = os.path.join(config.site_dir, *str(path).split('/'))
        if not str(path).endswith('.css') or not os.path.isfile(file):
            continue
        with open(file, encoding='utf-8') as f:
            css = f.read()
        with open(file, 'w', encoding='utf-8') as f:
            f.write(page_speed.minify_css(css))


def redirect_page(site_url, new):
    """A small page which sends the visitor on to `new` (a path of the site, its #anchor kept or the one of the old link)."""
    path, _, anchor = new.partition('#')
    target = '/' + new
    return (
        '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        '<title>Moved - API Maker Documentation</title>\n'
        '<meta name="robots" content="noindex">\n'
        f'<link rel="canonical" href="{html.escape(site_url + new)}">\n'
        f'<meta http-equiv="refresh" content="0; url={html.escape(target)}">\n'
        f'<script>location.replace({json.dumps("/" + path)} + ({json.dumps("#" + anchor) if anchor else "location.hash"}));</script>\n'
        '</head>\n<body>\n'
        f'<p>This page moved to <a href="{html.escape(target)}">{html.escape(site_url + new)}</a>.</p>\n'
        '</body>\n</html>\n'
    )


def write_moved_folders(config):
    """Writes <site>/<old folder>/<page> for every page of <new folder>, for each entry of extra.am_moved_folders :
    the old URL of a page of a folder which moved sends the visitor to its new URL. A real page, or a redirect of
    extra.am_redirects, at the old URL is left as it is."""
    moved = (config.get('extra') or {}).get('am_moved_folders') or {}
    site_url = (config.get('site_url') or '/').rstrip('/') + '/'
    written = 0
    for old, new in moved.items():
        old, new = old.strip('/'), new.strip('/')
        source = os.path.join(config.site_dir, *new.split('/'))
        for dirpath, _, filenames in os.walk(source):
            for name in filenames:
                if not name.endswith('.html'):
                    continue
                relative = os.path.relpath(os.path.join(dirpath, name), source).replace(os.sep, '/')
                old_file = os.path.join(config.site_dir, *old.split('/'), *relative.split('/'))
                if os.path.exists(old_file):
                    continue
                os.makedirs(os.path.dirname(old_file), exist_ok=True)
                with open(old_file, 'w', encoding='utf-8') as f:
                    f.write(redirect_page(site_url, f'{new}/{relative}'))
                written += 1
    if written:
        log.info('%d redirect pages of moved folders written', written)


def write_redirects(config):
    """Writes <site>/<old URL> for every entry of extra.am_redirects. The anchor of the new URL wins ; when it has
    none, the anchor of the old link is kept, since moved pages keep their headings."""
    redirects = (config.get('extra') or {}).get('am_redirects') or {}
    site_url = (config.get('site_url') or '/').rstrip('/') + '/'
    for old, new in redirects.items():
        old_file = os.path.join(config.site_dir, *old.split('/'))
        if os.path.exists(old_file):
            log.warning('Redirect skipped : %s is a real page.', old)
            continue
        path, _, anchor = new.partition('#')
        if not os.path.exists(os.path.join(config.site_dir, *path.split('/'))):
            log.warning('Redirect %s : the target %s does not exist.', old, path)
        page = redirect_page(site_url, new)
        os.makedirs(os.path.dirname(old_file), exist_ok=True)
        with open(old_file, 'w', encoding='utf-8') as f:
            f.write(page)
    if redirects:
        log.info('%d redirect pages written', len(redirects))


def write_nav_json(config):
    """<site>/assets/nav.json : every page of the nav, for the filter of the left nav (docs/assets/ts/utils.ts). The left
    nav of a page holds the pages of its tab only, and only the groups of the page open (navigation.prune) : the filter
    finds the other pages here. {"tabs": [title of each tab], "pages": [[tab index, title, url, "Group › Sub-group"]]}.
    The url is from the root of the site (v4/docs/x.html) ; a link of the nav to another site, or to /v1/, is as given."""
    if _nav is None:
        return
    tabs, pages = [], []

    def walk(items, tab, trail):
        for item in items:
            if item.children:
                walk(item.children, tab, trail + [item.title])
            elif item.url is not None and item.title:
                pages.append([tab, item.title, item.url, ' › '.join(trail)])

    for item in _nav.items:
        tabs.append(item.title)
        walk(item.children if item.children else [item], len(tabs) - 1, [])
    folder = os.path.join(config.site_dir, 'assets')
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, 'nav.json'), 'w', encoding='utf-8') as f:
        json.dump({'tabs': tabs, 'pages': pages}, f, ensure_ascii=False, separators=(',', ':'))
