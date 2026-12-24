"""
Videos in the docs (build/mkdocs_hooks.py, on_page_markdown).

On a line of its own, at the left edge of the page (not in a list or an admonition) :

    <!-- am-video: websockets -->                      one video, the width of the page
    <!-- am-videos: launchpad-databases, scale-out -->  several, side by side

A video shows its thumbnail (a small WebP of the docs) with a play button ; only a click loads the player of YouTube,
which starts at once (docs/assets/ts/utils.ts, playVideo). No request to YouTube before that, so pages stay fast. No
schema.org VideoObject here : Google lists a video on its watch page only (the website, https://apimaker.dev/videos/<slug>),
and reported each docs page that carried one as "Video isn't on a watch page" (Search Console, 10 Dec 2026). With no player
and no markup before a click, a docs page shows no video to a crawler.

utils.ts also keeps what the visitor watched, in localStorage (data-am-slug, data-am-seconds) : a video shows "Watched",
or where it was left, and starts again from there.

The slugs are the pages of the website : https://apimaker.dev/videos/<slug>. The videos come from build/videos.json, made by
`npm run generate-videos` of api_maker_website_rust from the video project, with their thumbnails in docs/assets/videos.
The Markdown twin of a page gets a link to each video instead (build/MarkdownText.ts).
"""
import html
import json
import logging
import os
import re

log = logging.getLogger('mkdocs.hooks.videos')

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'videos.json')
MARKER = re.compile(r'^<!--[ \t]*am-(video|videos):[ \t]*([a-z0-9][a-z0-9,\s-]*?)[ \t]*-->[ \t]*$', re.M)
FENCE = re.compile(r'^(```|~~~)')

_cache = {'mtime': None, 'data': None}


def _load():
    """build/videos.json, read again when it changes (mkdocs serve)."""
    try:
        mtime = os.path.getmtime(DATA_FILE)
    except OSError:
        return None
    if _cache['mtime'] != mtime:
        with open(DATA_FILE, encoding='utf-8') as f:
            _cache['data'] = json.load(f)
        _cache['mtime'] = mtime
    return _cache['data']


def clock(seconds):
    seconds = max(0, int(round(seconds)))
    h, rest = divmod(seconds, 3600)
    m, s = divmod(rest, 60)
    return f'{h}:{m:02d}:{s:02d}' if h else f'{m}:{s:02d}'


def _figure(slug, video, small):
    e = html.escape
    title = video['title']
    length = clock(video['seconds'])
    label = f'Play the video: {title}, {length}'
    thumb = f'/assets/videos/{slug}.webp'
    thumb_small = f'/assets/videos/{slug}-640.webp'
    sizes = '(max-width: 44.9375em) 100vw, 380px' if small else '(max-width: 76.1875em) 100vw, 800px'
    chapters = len(video.get('chapters') or [])
    more = f'{chapters} chapters and the transcript' if chapters else 'The transcript'
    kind = 'am-video am-video--small' if small else 'am-video'
    # One block of HTML, no blank line : Markdown leaves it as it is
    return (
        f'<figure class="{kind}" data-am-video="{e(video["youtubeId"])}" data-am-slug="{e(slug)}" '
        f'data-am-seconds="{int(round(video["seconds"]))}" data-am-title="{e(title)}">'
        f'<button type="button" class="am-video__play" aria-label="{e(label)}">'
        f'<img src="{thumb_small if small else thumb}" srcset="{thumb_small} 640w, {thumb} 1280w" sizes="{sizes}" alt="{e(title)}" '
        f'width="1280" height="720" loading="lazy" decoding="async">'
        f'<span class="am-video__cta" aria-hidden="true"><span class="am-video__icon"></span>'
        f'<span class="am-video__watch">Watch</span><span class="am-video__time">{length}</span></span>'
        f'</button>'
        f'<figcaption class="am-video__caption"><span class="am-video__title">{e(title)}</span>'
        f'<a class="am-video__more" href="{e(video["page"])}" target="_blank" rel="noopener">{more}</a></figcaption>'
        f'</figure>'
    )


def expand(markdown, page_path):
    """The markers of a page as videos. A marker in a code block stays as it is : a page may show one."""
    if 'am-video' not in markdown:
        return markdown
    data = _load()
    if not data:
        log.warning('%s : build/videos.json is missing, its videos are left out (npm run generate-videos of the website).', page_path)
        return MARKER.sub('', markdown)
    videos = data.get('videos', {})

    def draw(m):
        kind = m.group(1)
        slugs = [s.strip() for s in m.group(2).split(',') if s.strip()]
        found = []
        for slug in slugs:
            if slug in videos:
                found.append((slug, videos[slug]))
            else:
                log.warning('%s : no video "%s" in build/videos.json', page_path, slug)
        if not found:
            return ''
        if kind == 'video':
            body = ''.join(_figure(slug, video, False) for slug, video in found)
        else:
            body = ('<div class="am-videos" role="group" aria-label="Videos"><p class="am-videos__label">On video</p>'
                    + ''.join(_figure(slug, video, True) for slug, video in found) + '</div>')
        return f'\n{body}\n'

    # Line by line, so a marker inside a fenced code block is not drawn
    out, in_fence = [], False
    for line in markdown.split('\n'):
        if FENCE.match(line.lstrip()):
            in_fence = not in_fence
        out.append(line if in_fence else MARKER.sub(draw, line))
    return '\n'.join(out)
