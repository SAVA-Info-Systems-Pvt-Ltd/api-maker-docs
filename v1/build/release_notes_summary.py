"""
Writes docs/v1/docs/blog/release-notes/release_notes_summary.md from the release pages next to it.

Every release page gives its version (the file name), its date (the first `## Month Year` heading) and its
changes (the `- **[FEATURE] :** …` items). The summary shows the latest release, one section per major
version and a card per release with the number of features, improvements and fixes and its highlights.

build/mkdocs_hooks.py runs it before every build and serve, and the file is only written when it changes.
Run it by hand with `python3 build/release_notes_summary.py`.
"""
import html
import os
import re

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTES_DIR = os.path.join(ROOT_DIR, 'docs', 'v1', 'docs', 'blog', 'release-notes')
SUMMARY_FILE = os.path.join(NOTES_DIR, 'release_notes_summary.md')
URL_DIR = '/v1/docs/blog/release-notes/'
NOT_RELEASES = {'release_notes_summary.md', 'v2-to-v3-prompt.md'}

MONTHS = ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec']
MONTH_RE = re.compile(r'\b(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s+(\d{4})\b', re.I)
TAG_RE = re.compile(r'^-\s*[*_]*\s*\[?\s*(features?|improvements?|bugs?|fix(?:es)?|patch|installation)\s*\]?\s*:?\s*[*_]*\s*:?\s*(.*)$', re.I)
KINDS = {'feature': 'feature', 'features': 'feature', 'installation': 'feature',
         'improvement': 'improvement', 'improvements': 'improvement',
         'bug': 'fix', 'bugs': 'fix', 'fix': 'fix', 'fixes': 'fix', 'patch': 'fix'}
KIND_NAMES = {'feature': ('feature', 'features'), 'improvement': ('improvement', 'improvements'), 'fix': ('fix', 'fixes')}


def read_release(name):
    m = re.match(r'^v(\d+)\.(\d+)\.(\d+)\.md$', name) or re.match(r'^API-Maker-(\d+)\.(\d+)\.(\d+)-Released\.md$', name)
    if not m:
        return None
    with open(os.path.join(NOTES_DIR, name), encoding='utf-8') as f:
        text = f.read()
    body = re.sub(r'^---\n[\s\S]*?\n---\n', '', text)
    version = tuple(int(x) for x in m.groups())
    # A page with `moved_to` answers 301 to that address (Caddyfile of docs.apimaker.dev) : the card links there.
    front = re.match(r'^---\n([\s\S]*?)\n---\n', text)
    moved_to = re.search(r'^moved_to:\s*https://docs\.apimaker\.dev(/\S+)\s*$', front.group(1), re.M) if front else None

    month, year = 0, 0
    for heading in re.findall(r'^##\s+(.+)$', body, re.M):
        d = MONTH_RE.search(heading)
        if d:
            month, year = MONTHS.index(d.group(1).lower()[:3]) + 1, int(d.group(2))
            break

    # An item without a tag takes its kind from its section (`## Bug Fixing`, `## Performance improvements`…).
    # A `Breaking changes` section explains changes listed above it : it marks the release and is not counted.
    items = []
    section_kind, breaking = 'improvement', False
    for line in body.split('\n'):
        heading = re.match(r'^#{2,4}\s+(.+)$', line)
        if heading:
            title = heading.group(1).lower()
            breaking_section = 'breaking' in title
            breaking = breaking or breaking_section
            section_kind = None if breaking_section else 'fix' if re.search(r'bug|fix', title) \
                else 'feature' if 'feature' in title else 'improvement'
            continue
        if not line.startswith('- ') or section_kind is None:
            continue  # sub items, other text, breaking change notes
        t = TAG_RE.match(line)
        kind, rest = (KINDS[t.group(1).lower()], t.group(2)) if t else (section_kind, line[2:])
        if rest.strip():
            items.append((kind, rest.strip()))
    first_release = not items
    if first_release:
        # v1.0.0 : an announcement with `#### ✔ Feature` lines instead of tagged items
        items = [('feature', h.strip()) for h in re.findall(r'^####\s*✔\s*(.+)$', body, re.M)]

    return {
        'name': name,
        'version': version,
        'label': 'v%d.%d.%d' % version,
        'url': moved_to.group(1) if moved_to else URL_DIR + name[:-3] + '.html',
        'month': month,
        'year': year,
        'items': items,
        'first': first_release,
        'breaking': breaking,
    }


def inline(text):
    """Markdown of one item → escaped HTML : `code` kept, emphasis and links reduced to their text."""
    text = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', text)
    parts = re.split(r'(`[^`]+`)', text)
    out = []
    for part in parts:
        if part.startswith('`') and part.endswith('`') and len(part) > 1:
            out.append('<code>%s</code>' % html.escape(part[1:-1]))
        else:
            out.append(html.escape(part.replace('*', '')))
    return ''.join(out).strip()


def highlight(text, limit=118):
    """The title of an item : its bold lead when it has one, else its first sentence, shortened."""
    bold = re.match(r'^\*\*(.+?)\*\*', text)
    if bold and len(bold.group(1)) > 3:
        text = bold.group(1)
    else:
        sentence = re.match(r'^(.{24,}?[.!?])\s', text + ' ')
        if sentence:
            text = sentence.group(1)
    text = text.strip().rstrip(':.').strip()
    if len(text) > limit:
        text = text[:limit].rsplit(' ', 1)[0].rstrip(',;:') + '…'
    return inline(text)


def date_label(r):
    return '%s %d' % (MONTHS[r['month'] - 1].capitalize(), r['year']) if r['year'] else ''


def counts_html(r):
    if r['first']:
        return '<span class="am-rel__n am-rel__n--feature">First release</span>'
    out = []
    for kind in ('feature', 'improvement', 'fix'):
        n = sum(1 for k, _ in r['items'] if k == kind)
        if n:
            out.append('<span class="am-rel__n am-rel__n--%s">%d %s</span>' % (kind, n, KIND_NAMES[kind][n > 1]))
    if r['breaking']:
        out.append('<span class="am-rel__n am-rel__n--breaking">Breaking change</span>')
    return ''.join(out)


def highlights(r, count):
    order = {'feature': 0, 'improvement': 1, 'fix': 2}
    ranked = sorted(enumerate(r['items']), key=lambda e: (order[e[1][0]], e[0]))
    return [highlight(text) for _, (_, text) in ranked[:count]]


def card(r, latest, compact):
    head = '<span class="am-rel__head"><a class="am-rel__ver" href="%s">%s</a><span class="am-rel__date">%s</span>%s</span>' % (
        r['url'], r['label'], date_label(r), '<span class="am-rel__latest">Latest</span>' if latest else '')
    if compact:
        first = highlights(r, 1)
        return '<div class="am-rel am-rel--patch">%s<span class="am-rel__counts">%s</span><span class="am-rel__one">%s</span></div>' % (
            head, counts_html(r), first[0] if first else '')
    items = ''.join('<li>%s</li>' % h for h in highlights(r, 4))
    return '<div class="am-rel">%s<span class="am-rel__counts">%s</span><ul class="am-rel__hl">%s</ul></div>' % (head, counts_html(r), items)


def span_label(releases):
    dated = sorted((r['year'], r['month']) for r in releases if r['year'])
    if not dated:
        return ''
    a = '%s %d' % (MONTHS[dated[0][1] - 1].capitalize(), dated[0][0])
    b = '%s %d' % (MONTHS[dated[-1][1] - 1].capitalize(), dated[-1][0])
    return a if a == b else '%s – %s' % (a, b)


def generate():
    releases = [r for r in (read_release(n) for n in sorted(os.listdir(NOTES_DIR)) if n not in NOT_RELEASES) if r]
    releases.sort(key=lambda r: r['version'], reverse=True)
    latest = releases[0]
    majors = []
    for r in releases:
        if not majors or majors[-1][0] != r['version'][0]:
            majors.append((r['version'][0], []))
        majors[-1][1].append(r)
    first_of_major = {rs[-1]['name'] for _, rs in majors}
    oldest = releases[-1]

    out = [
        '---',
        'title: API Maker Release Notes',
        'description: Every API Maker release from %s (%s) to %s - the date, the number of features, improvements and fixes, and the highlights of each version.' % (
            oldest['label'], date_label(oldest), latest['label']),
        'keywords: API Maker release notes, changelog, what is new, versions, upgrade, API Maker',
        '---',
        '',
        '<!-- Written by build/release_notes_summary.py from the release pages of this folder, before every build.',
        '     Edit the release pages (or the script), not this file. -->',
        '',
        '# Release notes',
        '',
        '<div class="am-rel-hero">',
        '<span class="am-hero__eyebrow"><i></i>Latest release · %s</span>' % date_label(latest),
        '<span class="am-rel-hero__title"><a href="%s">API Maker %s</a></span>' % (latest['url'], latest['label']),
        '<span class="am-rel__counts">%s</span>' % counts_html(latest),
        '<ul class="am-rel-hero__hl">%s</ul>' % ''.join('<li>%s</li>' % h for h in highlights(latest, 4)),
        '<span class="am-hero__actions"><a class="am-btn am-btn--primary" href="%s">Read the %s notes →</a>'
        '<a class="am-btn" href="/v1/docs/features/deploy-api-maker.html">How to upgrade</a></span>' % (latest['url'], latest['label']),
        '</div>',
        '',
        '%d releases since %s. Each version below lists its new features, improvements and fixes ; open it for every change. '
        'A server upgrades from the admin panel with [Deploy API Maker](/v1/docs/features/deploy-api-maker.html), '
        'or with the [install script](/v1/docs/getting-started/install-on-server.html#1-run-the-installer) and `--version`.' % (len(releases), date_label(oldest)),
        '',
        '<div class="am-rel-jump">%s</div>' % ''.join(
            '<a class="am-rel-jump__item" href="#v%d"><b>v%d</b><span>%d release%s · %s</span></a>' % (
                major, major, len(rs), 's' if len(rs) > 1 else '', span_label(rs)) for major, rs in majors),
        '',
    ]

    for major, rs in majors:
        out += ['## v%d { #v%d }' % (major, major), '']
        if major == 3 and os.path.exists(os.path.join(NOTES_DIR, 'v2-to-v3-prompt.md')):
            out += [
                '!!! ai "Moving a project from v2 to v3"',
                '    The [v2 to v3 migration prompt](%sv2-to-v3-prompt.html) lets an AI assistant update the code of a v2 repository for v3.' % URL_DIR,
                '',
            ]
        years = sorted({r['year'] for r in rs}, reverse=True)
        by_year = len(years) > 1
        for year in years:
            group = [r for r in rs if r['year'] == year]
            if by_year:
                out += ['### %s { #v%d-%s }' % (year or 'Undated', major, year or 'undated'), '']
            # A patch release is one line, unless it brings features or opens its major version.
            cards = [card(r, r is latest, r['version'][2] != 0 and r['name'] not in first_of_major
                          and not any(k == 'feature' for k, _ in r['items'])) for r in group]
            out += ['<div class="am-rel-list">'] + cards + ['</div>', '']

    return '\n'.join(out).rstrip('\n') + '\n'


def write_if_changed():
    content = generate()
    try:
        with open(SUMMARY_FILE, encoding='utf-8') as f:
            if f.read() == content:
                return False
    except FileNotFoundError:
        pass
    with open(SUMMARY_FILE, 'w', encoding='utf-8') as f:
        f.write(content)
    return True


if __name__ == '__main__':
    print('written' if write_if_changed() else 'unchanged')
