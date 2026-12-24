"""
mkdocs hooks (mkdocs.yml `hooks:`).

`mkdocs serve` builds into a temporary folder and never runs `npm run build`, so the Markdown twin of
every page ("View Markdown", "Copy as Markdown"), llms.txt and llms-full.txt did not exist on the
local preview. After every serve build, this runs `build/Build.ts SERVE <site dir>`, which writes them.
`mkdocs build` is left alone : .drone.yml runs `npm run build-v1` after it.

Both commands also write the redirect pages of `extra.am_redirects` (mkdocs.yml) : a removed or moved page
keeps its old URL as a small page which sends the visitor on to the new one. And before the pages are read,
build/release_notes_summary.py brings the release notes summary up to date with the release pages.

The site is served at https://docs.apimaker.dev/v1/ (site_url) : Caddy sends /v1/... to this project (the folder v1/
of the repository api-maker-docs) and every other URL to the docs of v4 (the rest of that repository). Both sites
share the node_modules of the repository root. So the site holds everything under /v1/, with its own
assets and search index : on_files publishes docs/v1/<path> at <site>/<path> (its URL /v1/<path> does not change)
and the rest of docs/ (the home page, assets/) at /v1/ too. A link in Markdown follows by itself ; a raw HTML link
or an absolute one must say /v1/assets/..., not /assets/... (that is the v4 site).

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
import page_speed  # noqa: E402

log = logging.getLogger('mkdocs.hooks.markdown_twins')
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_serving = False
_asset_versions = {}
_files_by_url = {}  # address of a file in the site -> its file (8. of build/page_speed.py)

# The folder of docs/ whose pages answer at the root of the site (site_url ends with it).
SITE_FOLDER = 'v1/'


def site_path(src_path):
    """The path in the site of a path of docs/ : v1/docs/x.html is docs/x.html, the rest keeps its path."""
    return src_path[len(SITE_FOLDER):] if src_path.startswith(SITE_FOLDER) else src_path


def on_files(files, config):
    # Theme files (assets/javascripts/...) come from the theme, not from docs/ : they keep their path.
    taken = {}
    for file in files:
        if file.src_dir != config.docs_dir or not file.src_uri.startswith(SITE_FOLDER):
            taken[file.dest_uri] = file.src_uri
    for file in files:
        if file.src_dir != config.docs_dir or not file.src_uri.startswith(SITE_FOLDER):
            continue
        dest = site_path(file.dest_uri)
        if dest in taken:
            raise ValueError(f'{file.src_uri} and {taken[dest]} would both be published at /{SITE_FOLDER}{dest}')
        taken[dest] = file.src_uri
        file.dest_uri = dest
        file.url = file._get_url()
        file.abs_dest_path = os.path.normpath(os.path.join(file.dest_dir, dest))
    _files_by_url.clear()
    for file in files:
        _files_by_url[file.dest_uri] = file.abs_src_path
    return files


def on_startup(command, dirty):
    global _serving
    _serving = command == 'serve'
    if _serving:
        # The dev server takes the Content-Type from Python's mimetypes, which does not know .md (the
        # browser downloads it) and gives no charset (the — and › of the pages come out garbled).
        mimetypes.add_type('text/plain; charset=utf-8', '.md')
        mimetypes.add_type('text/plain; charset=utf-8', '.txt')


def on_pre_build(config):
    _moved.clear()
    if release_notes_summary.write_if_changed():
        log.info('Release notes summary updated from the release pages')


# A page whose front matter says `moved_to` answers 301 to that URL (Caddyfile of docs.apimaker.dev) : its address in
# the site (docs/x.html) -> its new URL. MkDocs reads every page before it writes the first one, so on_post_page has them all.
_moved = {}


def on_page_markdown(markdown, page, config, files):
    moved_to = (page.meta or {}).get('moved_to')
    if moved_to:
        _moved[page.file.dest_uri] = str(moved_to)
    canonical = (page.meta or {}).get('canonical')
    return in_v4(markdown, page, str(canonical)) if canonical else markdown


def in_v4(markdown, page, canonical):
    """A page whose front matter says `canonical` : nearly the same text as its page of the v4 docs (80 to 90 %). Google kept
    one of the two and left the other out, mostly the one of v4 (Search Console, 24 Dec 2026 : 14 of its 15 code
    examples which were not indexed had such a copy here). The page stays for the readers of v1 to v3, its canonical
    names the page of v4, build/Build.ts leaves it out of the sitemap, and its first line leads to that page."""
    page.canonical_url = canonical
    note = f'!!! info "This page is about API Maker v1 to v3"\n\n    [The same page for the current version of API Maker]({canonical})\n'
    heading = re.match(r'\s*# [^\n]*\n', markdown)
    at = heading.end() if heading else 0
    return markdown[:at] + '\n' + note + '\n' + markdown[at:]


def on_config(config):
    # 7. of build/page_speed.py : each stylesheet and script of the site is linked with the hash of its file
    _asset_versions.clear()
    for path in list(config.extra_css) + [getattr(script, 'path', script) for script in config.extra_javascript]:
        file = os.path.join(config.docs_dir, *str(path).split('/'))
        if os.path.isfile(file):
            with open(file, 'rb') as f:
                _asset_versions[str(path)] = hashlib.sha1(f.read()).hexdigest()[:10]


def on_post_page(output, page, config):
    output = moved_links(output, page, config)
    # utils.ts of this site keeps "This page" as the label of the page tool bar : no language there (5. of page_speed.py)
    return page_speed.speed_up(output, page_tools_language=False, asset_versions=_asset_versions,
                               picture_file=_picture_file_for(page, config))


HREF_RE = re.compile(r'(\shref=")([^"#?]*)([#?][^"]*)?"')
URL_SCHEME_RE = re.compile(r'^[a-z][a-z0-9+.-]*:|^//')


def moved_links(output, page, config):
    """Every link to a page which moved (`moved_to`) goes straight to its new URL. The left nav listed the six
    connection string pages and the release notes of v1.0.0 to v3.3.0, which Caddy sends to their v4 copy since 8 and
    10 Dec 2026 : Google followed the links of every page and listed them as "Page with redirect" (Search Console,
    14 Dec 2026). The pages keep their place in the nav and their old URL keeps its 301, for the links of other sites.
    A full URL of the site (the BreadcrumbList of main.html, og:url, canonical) changes the same way."""
    if not _moved:
        return output
    site_url = (config.site_url or '/').rstrip('/') + '/'
    site_path = urllib.parse.urlparse(site_url).path or '/'
    page_dir = posixpath.dirname(page.url or '')

    def link(m):
        attr, url, rest = m.group(1), m.group(2), m.group(3) or ''
        if not url.endswith('.html') or URL_SCHEME_RE.match(url):
            return m.group(0)
        if url.startswith('/'):
            path = url[len(site_path):] if url.startswith(site_path) else None
        else:
            path = posixpath.normpath(posixpath.join(page_dir, urllib.parse.unquote(url)))
        new = _moved.get(path)
        return f'{attr}{html.escape(new)}{rest}"' if new else m.group(0)

    output = HREF_RE.sub(link, output)
    full_url_re = re.compile('"' + re.escape(site_url) + r'([^"#?]+\.html)')
    return full_url_re.sub(lambda m: '"' + _moved[m.group(1)] if m.group(1) in _moved else m.group(0), output)


def on_post_template(output_content, template_name, config):
    # The page for a missing address (404.html) is a template of the theme, not a page
    return page_speed.speed_up(output_content, page_tools_language=False, asset_versions=_asset_versions) if template_name == '404.html' else output_content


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
    if not _serving:
        return
    # This project lives in the folder v1/ of the repository api-maker-docs, whose root holds the node_modules.
    repository_dir = os.path.dirname(ROOT_DIR)
    ts_node = next((path for path in (os.path.join(folder, 'node_modules', '.bin', 'ts-node')
                                      for folder in (ROOT_DIR, repository_dir)) if os.path.exists(path)), None)
    if ts_node is None:
        log.warning('Markdown twins skipped : run `npm install` in %s first.', repository_dir)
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


def write_redirects(config):
    """Writes <site>/<old URL> for every entry of extra.am_redirects. The anchor of the new URL wins ; when it has
    none, the anchor of the old link is kept, since moved pages keep their headings."""
    redirects = (config.get('extra') or {}).get('am_redirects') or {}
    # The keys and values are URLs from the root of the host (v1/docs/...) : the host without /v1/.
    site_url = (config.get('site_url') or '/').rstrip('/') + '/'
    if site_url.endswith('/' + SITE_FOLDER):
        site_url = site_url[:-len(SITE_FOLDER)]
    for old, new in redirects.items():
        old_file = os.path.join(config.site_dir, *site_path(old).split('/'))
        if os.path.exists(old_file):
            log.warning('Redirect skipped : %s is a real page.', old)
            continue
        path, _, anchor = new.partition('#')
        # A target outside /v1/ (v4/...) is a page of the v4 docs, another project : this build cannot check it.
        if path.startswith(SITE_FOLDER) and not os.path.exists(os.path.join(config.site_dir, *site_path(path).split('/'))):
            log.warning('Redirect %s : the target %s does not exist.', old, path)
        target = '/' + new
        page = (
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
        os.makedirs(os.path.dirname(old_file), exist_ok=True)
        with open(old_file, 'w', encoding='utf-8') as f:
            f.write(page)
    if redirects:
        log.info('%d redirect pages written', len(redirects))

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
