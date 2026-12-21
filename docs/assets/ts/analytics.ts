/*
 * Google Analytics 4 of the docs : the events GA4 does not see by itself. The tag and its settings are in
 * theme_overrides/main.html (window.amGa) : the events are sent from docs.apimaker.dev only, and written to the console
 * elsewhere (and with ?am_debug=1). GA4 counts by itself the page views, the 90 % scroll, the links to other sites and the
 * downloads of .zip, .exe and .gz files.
 *
 * The names are those of apimaker.dev (api_maker_website_rust, src/app/shared/analytics.service.ts), so the two
 * properties read alike :
 * - launchpad_download : a file of API Maker Launchpad, its .dmg and .deb too (GA4 does not know these two)
 * - install_command_copy, content_copy : the copy buttons of the code blocks, and copies by hand. The kind of the text
 *   only, its code tab (TypeScript, Python…) and the heading it is under : never its words.
 * - repo_click : a link to GitHub, Docker Hub or npm
 * - page_tool_click : Copy as Markdown, View Markdown, Open in ChatGPT, Open in Claude, Hide panels
 * - search, search_result_click : what readers look for. search_results 0 : a subject the docs do not answer.
 * - docs_feedback : "Was this page helpful?" under each page (extra.analytics.feedback of mkdocs.yml)
 * - scroll_depth (25, 50, 75, 100 %), video_start / video_progress / video_complete, page_not_found
 * - LCP, INP, CLS : the Core Web Vitals of real visits, page by page (web-vitals, loaded once the page is idle)
 *
 * The site loads analytics.js, written from this file by `npm run tsc-analytics` : commit both, like utils.ts.
 */

interface AmGa {
    live: boolean;              // docs.apimaker.dev : the events are sent
    debug: boolean;             // the events are written to the console
    notFound: boolean;          // the 404 page
}

interface Window {
    amGa?: AmGa;
    gtag?: (...args: unknown[]) => void;
    amLater?: (fn: () => void) => void;
}

// In a function : utils.js shares the global scope of the page, and has names of its own
(function () {
    type GaParams = { [key: string]: string | number | boolean | null | undefined };

    const ga = window.amGa;
    if (!ga) return;

    function track(name: string, params: GaParams = {}) {
        const clean: { [key: string]: string | number | boolean } = {};
        for (const key of Object.keys(params)) {
            const value = params[key];
            if (value === undefined || value === null || value === '') continue;
            // GA4 keeps 100 characters of a value
            clean[key] = typeof value === 'string' ? value.slice(0, 100) : value;
        }
        if (ga!.debug) console.debug('[am-ga]', name, clean);
        if (ga!.live && typeof window.gtag === 'function') window.gtag('event', name, clean);
    }

    // What an element says : its text, else its label (icon buttons)
    function textOf(el: Element): string {
        const text = (el.textContent || '').replace(/\s+/g, ' ').trim();
        return (text || el.getAttribute('aria-label') || el.getAttribute('title') || '').slice(0, 100);
    }

    // Where an element sits : the anchor of the heading it is under (#download), else the part of the page
    function placeOf(el: Element): string {
        if (el.closest('.md-header, .md-tabs')) return 'header';
        if (el.closest('.md-sidebar--primary')) return 'nav';
        if (el.closest('.md-sidebar--secondary')) return 'toc';
        if (el.closest('.md-footer')) return 'footer';
        const content = el.closest('.md-content');
        if (!content) return 'page';
        let anchor = '';
        for (const heading of Array.from(content.querySelectorAll('h1[id], h2[id], h3[id], h4[id]'))) {
            if (!(heading.compareDocumentPosition(el) & Node.DOCUMENT_POSITION_FOLLOWING)) break;
            anchor = heading.id;
        }
        return anchor ? '#' + anchor : 'top';
    }

    // A file of API Maker Launchpad (docs/v4/common/commonText.md, localRunDownloads), from its name
    function launchpadFile(url: URL): GaParams | null {
        const name = decodeURIComponent(url.pathname.split('/').pop() || '');
        if (!/launchpad/i.test(url.pathname) || !/\.(dmg|exe|zip|deb|tar\.gz|msi|rpm|appimage)$/i.test(name)) return null;
        const lower = name.toLowerCase();
        return {
            file_name: name,
            download_os: /mac|darwin/.test(lower) ? 'macos' : /win/.test(lower) ? 'windows' : 'linux',
            download_arch: /universal/.test(lower) ? 'universal' : /arm64|aarch64/.test(lower) ? 'arm64' : 'x64',
            file_format: lower.endsWith('.tar.gz') ? 'tar.gz' : lower.split('.').pop() || '',
            launchpad_version: (name.match(/\d+\.\d+\.\d+/) || [''])[0],
        };
    }

    // The kind of a copied text, by its look : as copyKind of apimaker.dev, except that a docker command installs API Maker
    // only with its image (the docs show docker commands of databases too)
    function copyKind(text: string): { kind: string; install?: string } {
        const t = text.trim();
        if (/api-maker-launchpad/i.test(t)) return { kind: 'command', install: 'launchpad_linux' };
        if (/^#!/.test(t) && /install\.sh/.test(t)) return { kind: 'script', install: 'user_data_script' };
        if (/install\.sh/.test(t)) return { kind: 'command', install: 'one_line' };
        if (/savainfosystems\/api-maker/.test(t)) return { kind: 'command', install: 'docker' };
        if (/@sava-info-systems\/api-maker/.test(t)) return { kind: 'command', install: 'npm' };
        if (/^[a-f0-9]{64}$/i.test(t)) return { kind: 'checksum' };
        if (/^https?:\/\/\S+$/.test(t)) return { kind: 'link' };
        if (/^[[{]/.test(t)) return { kind: 'json' };
        if (/^\$?\s*(curl|sudo|npm|npx|pnpm|yarn|git|wget|apt|apt-get|tar|bash|sh|cd|export|docker|podman|mkdir|cp|mv|ls|cat|echo|chmod|chown|systemctl|journalctl|ufw|ssh|scp|unzip|brew|choco|winget|pip3?|python3?|node|go|cargo|dotnet|java|mvn|gradle|kubectl|helm|psql|mysql|mongosh|redis-cli|openssl)\b/.test(t)) return { kind: 'command' };
        if (/[{};=<>]|^\s*(const|let|import|function|def|class|select|return)\b/im.test(t)) return { kind: 'code' };
        return { kind: 'text' };
    }

    // ---- Copies ----

    // A copy button copies through a hidden textarea of its own : its copy event is not a copy by hand
    let buttonCopyAt = 0;

    // The label of the code tab the element is in (TypeScript, Python, cURL…) : the code blocks have no class of their
    // language (pymdownx.highlight, pygments_lang_class off), the tabs of the examples name it
    function codeTab(el: Element): string {
        const block = el.closest('.tabbed-block');
        const set = block && block.closest('.tabbed-set');
        const labels = set && set.querySelector(':scope > .tabbed-labels');
        if (!block || !block.parentElement || !labels) return '';
        const label = labels.querySelectorAll(':scope > label')[Array.from(block.parentElement.children).indexOf(block)];
        return label ? textOf(label).slice(0, 40) : '';
    }

    function copied(text: string, source: 'button' | 'selection', from: Element) {
        if (text.trim().length < 3) return;
        const where = { copy_source: source, code_tab: codeTab(from), cta_location: placeOf(from) };
        const kind = copyKind(text);
        if (kind.install) track('install_command_copy', { install_method: kind.install, ...where });
        else track('content_copy', { copy_kind: kind.kind, ...where });
    }

    // Copies by hand, in the text of the page only
    document.addEventListener('copy', () => {
        if (Date.now() - buttonCopyAt < 1500) return;
        const selection = document.getSelection();
        const node = selection && selection.anchorNode;
        const from = node instanceof Element ? node : node && node.parentElement;
        if (!from || !from.closest('.md-content') || from.closest('form, input, textarea, [contenteditable="true"]')) return;
        copied(selection ? selection.toString() : '', 'selection', from);
    }, true);

    // ---- Clicks : capture, so a play button is seen before utils.js puts the player in its place ----

    function onClick(event: MouseEvent) {
        if (event.button > 1 || (event.type === 'auxclick' && event.button !== 1)) return;
        const target = event.target instanceof Element ? event.target : null;
        if (!target) return;

        // The copy button of a code block : .md-code__button since Material 9.7, .md-clipboard before
        const copyButton = target.closest('[data-clipboard-target]');
        if (copyButton) {
            buttonCopyAt = Date.now();
            const selector = copyButton.getAttribute('data-clipboard-target');
            const code = selector ? document.querySelector(selector) : null;
            if (code) copied(code.textContent || '', 'button', copyButton);
            return;
        }

        const tool = target.closest('[data-am-tool]');
        if (tool) {
            const name = tool.getAttribute('data-am-tool');
            if (name === 'copy') buttonCopyAt = Date.now();
            track('page_tool_click', { page_tool: name });
            return;
        }

        const play = target.closest('.am-video__play');
        if (play) {
            if (event.type === 'click') videoStarted(play);
            return;
        }

        const result = target.closest('.md-search-result__link');
        if (result instanceof HTMLAnchorElement) {
            searchResultClicked(result);
            return;
        }

        const link = target.closest('a[href]');
        if (!(link instanceof HTMLAnchorElement)) return;
        let url: URL;
        try {
            url = new URL(link.href);
        } catch (e) {
            return;
        }
        const file = launchpadFile(url);
        if (file) {
            track('launchpad_download', { ...file, cta_text: textOf(link), cta_location: placeOf(link) });
            return;
        }
        // The code and the packages, as repo_click of apimaker.dev
        const host = url.hostname.replace(/^www\./, '');
        const site = host === 'github.com' ? 'github' : host === 'hub.docker.com' ? 'docker_hub' : host === 'npmjs.com' ? 'npm' : '';
        if (site && !/\/(releases\/download|raw)\//.test(url.pathname)) {
            track('repo_click', { repo_site: site, link_url: link.href, cta_text: textOf(link), cta_location: placeOf(link) });
        }
    }

    document.addEventListener('click', onClick, true);
    document.addEventListener('auxclick', onClick, true);

    // ---- Search (Material) : sent once the reader stops typing, with the number of pages found ----

    const searchInput = document.querySelector<HTMLInputElement>('.md-search__input');
    let searchTimer = 0;
    let searchSent = '';

    // Never an email, a phone number or a key : a term that looks like one is not sent
    function searchTerm(): string {
        const raw = searchInput ? searchInput.value.trim() : '';
        if (/@|\d{7,}|(?=\S*\d)(?=\S*[a-z])(?=\S*[A-Z])[\w+/=.-]{32,}/.test(raw)) return '(redacted)';
        return raw.toLowerCase().replace(/\s+/g, ' ').slice(0, 100);
    }

    // "12 matching documents", "No matching documents" ; nothing while the search starts
    function searchResults(): number | undefined {
        const meta = document.querySelector('.md-search-result__meta');
        const text = meta ? (meta.textContent || '').trim() : '';
        const count = text.match(/\d+/);
        if (count) return Number(count[0]);
        return /^no /i.test(text) ? 0 : undefined;
    }

    // The search index loads on the first search, about 4 s after typing (seen live 12 Dec 2026) : wait for the count,
    // up to 10 s, else 19 of 20 searches went out without it
    function sendSearch(waited = 0) {
        window.clearTimeout(searchTimer);
        const term = searchTerm();
        if (term.length < 2 || term === searchSent) return;
        const results = searchResults();
        if (results === undefined && waited < 10000) {
            searchTimer = window.setTimeout(() => sendSearch(waited + 500), 500);
            return;
        }
        searchSent = term;
        track('search', { search_term: term, search_results: results });
    }

    function searchResultClicked(link: HTMLAnchorElement) {
        sendSearch();
        const links = Array.from(document.querySelectorAll('.md-search-result__link'));
        track('search_result_click', { search_term: searchSent, result_position: links.indexOf(link) + 1, link_url: link.href });
    }

    if (searchInput) {
        searchInput.addEventListener('input', () => {
            window.clearTimeout(searchTimer);
            searchTimer = window.setTimeout(() => sendSearch(), 1500);
        });
        searchInput.addEventListener('keydown', event => {
            if (event.key === 'Enter') sendSearch();
        });
    }

    // ---- "Was this page helpful?" : Material renders it hidden, its script for it is the analytics block left out ----

    const feedback = document.forms.namedItem('feedback');
    if (feedback) {
        feedback.hidden = false;
        feedback.addEventListener('submit', event => event.preventDefault());
        for (const button of Array.from(feedback.querySelectorAll('[type="submit"]'))) {
            button.addEventListener('click', event => {
                event.preventDefault();
                const value = button.getAttribute('data-md-value') || '';
                track('docs_feedback', { feedback_rating: value === '1' ? 'helpful' : 'not_helpful' });
                const fieldset = feedback.querySelector('fieldset');
                if (fieldset) fieldset.disabled = true;
                const note = feedback.querySelector<HTMLElement>('.md-feedback__note [data-md-value="' + value + '"]');
                if (note) note.hidden = false;
            });
        }
    }

    // ---- How far the reader goes : the marks passed before the first scroll (a link to #a-heading) do not count ----

    const SCROLL_MARKS = [25, 50, 75, 100];
    const scrollMarks = new Set<number>();
    let scrollReady = false;
    let scrollQueued = false;

    // 0 to 100 (98 counts as the end) ; 0 for a page with little to scroll
    function scrollPercent(): number {
        const room = document.documentElement.scrollHeight - window.innerHeight;
        if (room < 300) return 0;
        const percent = (window.scrollY / room) * 100;
        return percent >= 98 ? 100 : percent;
    }

    window.setTimeout(() => {
        const start = scrollPercent();
        SCROLL_MARKS.filter(mark => start >= mark).forEach(mark => scrollMarks.add(mark));
        scrollReady = true;
    }, 800);

    window.addEventListener('scroll', () => {
        if (scrollQueued || !scrollReady) return;
        scrollQueued = true;
        window.requestAnimationFrame(() => {
            scrollQueued = false;
            const percent = scrollPercent();
            for (const mark of SCROLL_MARKS) {
                if (scrollMarks.has(mark) || percent < mark) continue;
                scrollMarks.add(mark);
                track('scroll_depth', { percent_scrolled: mark });
            }
        });
    }, { passive: true });

    // ---- Videos : the names and parameters of GA4's own video events. The player of YouTube says where it is to
    // utils.js (its "listening" handshake) ; the same messages reach this listener. ----

    const VIDEO_ORIGIN = 'https://www.youtube-nocookie.com';
    const VIDEO_MARKS = [10, 25, 50, 75];

    interface VideoTrack {
        title: string;
        url: string;
        seconds: number;
        state: number;              // -1 not started, 0 ended, 1 playing, 2 paused, 3 buffering, 5 cued
        marks: Set<number>;
        seen: boolean;              // a first position came : the marks before it (a video resumed half-way) do not count
        done: boolean;
    }

    const videos = new Map<Element, VideoTrack>();

    function videoOf(figure: Element): VideoTrack {
        let video = videos.get(figure);
        if (!video) {
            const id = figure.getAttribute('data-am-video') || '';
            video = {
                title: figure.getAttribute('data-am-title') || '',
                url: id ? 'https://www.youtube.com/watch?v=' + encodeURIComponent(id) : '',
                seconds: Number(figure.getAttribute('data-am-seconds')) || 0,
                state: -1,
                marks: new Set<number>(),
                seen: false,
                done: false,
            };
            videos.set(figure, video);
        }
        return video;
    }

    function videoParams(video: VideoTrack, more: GaParams = {}): GaParams {
        return { video_provider: 'youtube', video_title: video.title, video_url: video.url, video_duration: video.seconds || undefined, ...more };
    }

    function videoStarted(button: Element) {
        const figure = button.closest('.am-video');
        if (figure && figure.getAttribute('data-am-video')) track('video_start', videoParams(videoOf(figure)));
    }

    window.addEventListener('message', event => {
        if (event.origin !== VIDEO_ORIGIN || !event.source) return;
        let figure: Element | null = null;
        for (const frame of Array.from(document.querySelectorAll('.am-video iframe'))) {
            if ((frame as HTMLIFrameElement).contentWindow === event.source) figure = frame.closest('.am-video');
        }
        if (!figure) return;
        let data: { event?: string; info?: any };
        try {
            data = typeof event.data === 'string' ? JSON.parse(event.data) : event.data;
        } catch (e) {
            return;
        }
        if (!data || typeof data !== 'object') return;
        const video = videoOf(figure);
        const info = data.info;
        if (data.event === 'onStateChange' && typeof info === 'number') video.state = info;
        if (data.event === 'infoDelivery' && info && typeof info === 'object') {
            if (typeof info.playerState === 'number') video.state = info.playerState;
            const seconds = video.seconds || (typeof info.duration === 'number' ? info.duration : 0);
            // Playing or paused only : before it plays, a video started half-way still says 0
            if (typeof info.currentTime === 'number' && seconds > 0 && (video.state === 1 || video.state === 2)) {
                const percent = (info.currentTime / seconds) * 100;
                for (const mark of VIDEO_MARKS) {
                    if (percent < mark || video.marks.has(mark)) continue;
                    video.marks.add(mark);
                    if (video.seen) track('video_progress', videoParams(video, { video_percent: mark, video_current_time: Math.round(info.currentTime) }));
                }
                video.seen = true;
            }
        }
        if (video.state === 0 && !video.done) {
            video.done = true;
            track('video_complete', videoParams(video, { video_percent: 100, video_current_time: video.seconds || undefined }));
        }
    });

    // ---- The 404 page : the page with the broken link is the page_referrer of the event ----

    if (ga.notFound) track('page_not_found', { missing_path: location.pathname });

    // ---- Core Web Vitals of real visits, per page (LCP, INP, CLS) : web-vitals of GoogleChrome, its attribution build,
    // pinned and checked (SRI), loaded once the page is idle. As on apimaker.dev and in the README of web-vitals : value
    // is the delta (GA sums it), metric_id groups the reports of one visit of a page, debug_target is the element behind
    // the number. ----

    const WEB_VITALS_URL = 'https://cdn.jsdelivr.net/npm/web-vitals@6.2.3/dist/web-vitals.attribution.iife.js';
    const WEB_VITALS_SRI = 'sha384-bSPMhMuPB18LwEGFcpZicU+jejYEBF6gjTLbhZmvGPEuRRGFe0brplHVsLCDoCP/';

    interface WebVitalsMetric {
        name: string;
        value: number;
        delta: number;
        id: string;
        rating: string;
        attribution?: { target?: string; largestShiftTarget?: string; interactionTarget?: string };
    }

    type OnMetric = (report: (metric: WebVitalsMetric) => void) => void;

    function loadWebVitals() {
        const script = document.createElement('script');
        script.src = WEB_VITALS_URL;
        script.integrity = WEB_VITALS_SRI;
        script.crossOrigin = 'anonymous';
        script.async = true;
        script.onload = () => {
            const vitals = (window as unknown as { webVitals?: { onLCP: OnMetric; onINP: OnMetric; onCLS: OnMetric } }).webVitals;
            if (!vitals) return;
            const report = (metric: WebVitalsMetric) => {
                const attribution = metric.attribution || {};
                track(metric.name, {
                    value: metric.delta,
                    metric_id: metric.id,
                    metric_value: metric.value,
                    metric_delta: metric.delta,
                    metric_rating: metric.rating,
                    debug_target: attribution.target || attribution.largestShiftTarget || attribution.interactionTarget,
                });
            };
            vitals.onLCP(report);
            vitals.onINP(report);
            vitals.onCLS(report);
        };
        document.head.appendChild(script);
    }

    // With the Google tag : once the page has loaded and the reader acts, or 3.5 seconds after the load (window.amLater,
    // theme_overrides/main.html). The reports of web-vitals look back at the whole visit.
    if (ga.live || ga.debug) {
        const whenIdle = () => {
            if ('requestIdleCallback' in window) window.requestIdleCallback(loadWebVitals, { timeout: 5000 });
            else window.setTimeout(loadWebVitals, 2000);
        };
        if (typeof window.amLater === 'function') window.amLater(whenIdle);
        else if (document.readyState === 'complete') whenIdle();
        else window.addEventListener('load', whenIdle, { once: true });
    }
})();
