#!/usr/bin/env node
/**
 * Screenshots of the docs : real screens of Launchpad and of the admin panel, with numbered boxes on what to look at.
 *
 * The pictures are frames of the capture flows of the videos (api_maker_video_work_rust/media/<video>/public/captures/
 * <flow>/), so they show the real product on the demo data. Each flow has a flow.json : the size of the window (1440 x 810
 * CSS pixels, 2 device pixels per CSS pixel), and for every step the box of the control it used (`target`) and the
 * boxes of what it showed (`regions`). A box of a shot is one of those, or written by hand in CSS pixels.
 *
 * Writes, for every shot of build/screens/shots.json :
 *   docs/assets/images/screens/<name>.webp     the frame, cut to `crop`, at most 1600 pixels wide
 *   docs/assets/images/screens/<name>-800.webp the same, 800 pixels wide : phones and desktops of 1 device pixel per CSS
 *                                              pixel load this one (srcset), a third of the bytes (page speed)
 *   docs/v4/common/screens/<name>.html         the figure : the picture, its boxes (in % of the picture) and the keys
 * A page shows it with :  --8<-- "docs/v4/common/screens/<name>.html"
 *
 *   node build/screens/make.mjs                    every shot
 *   node build/screens/make.mjs lp-welcome ...     only these
 *   node build/screens/make.mjs --preview out.jpg  also a contact sheet with the boxes drawn in, to check them by eye
 *
 * Needs sharp : SHARP=<folder of the sharp package>, else the one of api_maker_website_rust/build-work/videos
 * (`npm install` there once). CAPTURES=<folder> changes where the captures are read.
 */
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(HERE, '../..');
const FULL = path.resolve(ROOT, '..');
const require = createRequire(import.meta.url);
const sharp = require(process.env.SHARP || path.join(FULL, 'api_maker_website_rust/build-work/videos/node_modules/sharp'));
const VIDEO_REPO = path.join(FULL, 'api_maker_video_work_rust');
// The captures are in `mediaDir` of the video config, which may be on another disk
const CAPTURES = process.env.CAPTURES || path.resolve(VIDEO_REPO, JSON.parse(fs.readFileSync(path.join(VIDEO_REPO, 'video_config.json'), 'utf8')).mediaDir);
const IMG_DIR = path.join(ROOT, 'docs/assets/images/screens');
const HTML_DIR = path.join(ROOT, 'docs/v4/common/screens');
const MAX_WIDTH = 1600;
const SMALL_WIDTH = 800;
// The figure takes the width of the page up to 76.25em (no navigation on the left), 800 CSS pixels at most beyond
const SIZES = '(max-width: 76.25em) 100vw, 800px';
const PAD = 4; // CSS pixels around a box, so its line does not cover the control

const args = process.argv.slice(2);
const previewAt = args.indexOf('--preview');
const preview = previewAt >= 0 ? path.resolve(args[previewAt + 1]) : '';
const only = args.filter((a, i) => !a.startsWith('--') && (previewAt < 0 || i !== previewAt + 1));

const manifest = JSON.parse(fs.readFileSync(path.join(HERE, 'shots.json'), 'utf8'));
const shots = manifest.shots.filter(s => !only.length || only.includes(s.name));
if (only.length && shots.length !== only.length) {
    const known = new Set(manifest.shots.map(s => s.name));
    throw new Error('Unknown shot : ' + only.filter(n => !known.has(n)).join(', '));
}

const flows = new Map();
function flowOf(file) {
    const dir = path.dirname(path.join(CAPTURES, file));
    if (!flows.has(dir)) flows.set(dir, JSON.parse(fs.readFileSync(path.join(dir, 'flow.json'), 'utf8')));
    return flows.get(dir);
}

/** A box : {x, y, w, h} in CSS pixels, or "<step>.target", or "<step>.<region>" of the flow of the frame. */
function boxOf(at, flow, shot) {
    if (typeof at !== 'string') return at;
    const [stepId, part] = at.split('.');
    const step = flow.steps.find(s => s.id === stepId);
    if (!step) throw new Error(`${shot.name} : no step "${stepId}" in the flow ${flow.id}`);
    const box = part === 'target' ? step.target : (step.regions || {})[part];
    if (!box) throw new Error(`${shot.name} : the step "${stepId}" has no "${part}"`);
    return box;
}

function clampToView(b, view) {
    const x = Math.max(0, b.x), y = Math.max(0, b.y);
    return { x, y, w: Math.min(view.w, b.x + b.w) - x, h: Math.min(view.h, b.y + b.h) - y };
}

const pct = n => +(Math.max(0, Math.min(100, n))).toFixed(2);
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
/** Keys and captions may use **bold** and `code`. */
const inline = s => esc(s).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>').replace(/`(.+?)`/g, '<code>$1</code>');

async function make(shot) {
    const flow = flowOf(shot.from);
    const view = flow.viewport;
    const dpr = flow.dpr || 2;
    let crop = shot.crop ? boxOf(shot.crop, flow, shot) : { x: 0, y: 0, w: view.w, h: view.h };
    if (shot.cropPad) crop = { x: crop.x - shot.cropPad, y: crop.y - shot.cropPad, w: crop.w + 2 * shot.cropPad, h: crop.h + 2 * shot.cropPad };
    crop = clampToView(crop, view);
    const px = {
        left: Math.round(crop.x * dpr), top: Math.round(crop.y * dpr),
        width: Math.round(crop.w * dpr), height: Math.round(crop.h * dpr),
    };
    const width = Math.min(MAX_WIDTH, px.width);
    const height = Math.round(px.height * width / px.width);
    const file = `${shot.name}.webp`;
    const image = await sharp(path.join(CAPTURES, shot.from)).extract(px).resize(width, height).webp({ quality: 82, effort: 5 }).toBuffer();
    fs.writeFileSync(path.join(IMG_DIR, file), image);
    const small = width > SMALL_WIDTH ? `${shot.name}-${SMALL_WIDTH}.webp` : '';
    if (small) {
        const smallImage = await sharp(path.join(CAPTURES, shot.from)).extract(px)
            .resize(SMALL_WIDTH, Math.round(height * SMALL_WIDTH / width)).webp({ quality: 82, effort: 5 }).toBuffer();
        fs.writeFileSync(path.join(IMG_DIR, small), smallImage);
    }

    const boxes = (shot.boxes || []).map((b, i) => {
        const raw = boxOf(b.at, flow, shot);
        const pad = b.pad ?? PAD;
        const at = { x: raw.x - pad, y: raw.y - pad, w: raw.w + 2 * pad, h: raw.h + 2 * pad };
        return {
            n: b.n ?? i + 1, label: b.label,
            left: pct((at.x - crop.x) / crop.w * 100), top: pct((at.y - crop.y) / crop.h * 100),
            right: pct((at.x + at.w - crop.x) / crop.w * 100), bottom: pct((at.y + at.h - crop.y) / crop.h * 100),
        };
    });
    const src = `/assets/images/screens/${file}`;
    const lines = [
        `<figure class="am-shot${shot.size ? ' am-shot--' + shot.size : ''}" id="shot-${shot.name}">`,
        `<a class="am-shot__frame" href="${src}" target="_blank" rel="noopener" title="Open the picture in full size">`,
        `<img src="${src}"${small ? ` srcset="/assets/images/screens/${small} ${SMALL_WIDTH}w, ${src} ${width}w" sizes="${SIZES}"` : ''} alt="${esc(shot.alt)}" width="${width}" height="${height}" loading="lazy" decoding="async">`,
        ...boxes.map(b => `<span class="am-shot__box" style="left:${b.left}%;top:${b.top}%;width:${pct(b.right - b.left)}%;height:${pct(b.bottom - b.top)}%" data-n="${b.n}" aria-hidden="true"></span>`),
        `</a>`,
        `<figcaption>`,
        shot.caption ? `<span class="am-shot__caption">${inline(shot.caption)}</span>` : '',
        boxes.length ? `<ol class="am-shot__keys">${boxes.map(b => `<li data-n="${b.n}">${inline(b.label)}</li>`).join('')}</ol>` : '',
        `</figcaption>`,
        `</figure>`,
    ].filter(Boolean);
    fs.writeFileSync(path.join(HTML_DIR, `${shot.name}.html`), lines.join('\n') + '\n');
    return { shot, image, width, height, boxes, bytes: image.length };
}

async function sheet(made, out) {
    const W = 720;
    const tiles = [];
    let y = 0;
    for (const m of made) {
        const h = Math.round(m.height * W / m.width);
        const rects = m.boxes.map(b => `<rect x="${b.left / 100 * W}" y="${b.top / 100 * h}" width="${(b.right - b.left) / 100 * W}" height="${(b.bottom - b.top) / 100 * h}" fill="none" stroke="#ffc83d" stroke-width="3" rx="6"/><circle cx="${b.left / 100 * W}" cy="${b.top / 100 * h}" r="11" fill="#ffc83d"/><text x="${b.left / 100 * W}" y="${b.top / 100 * h + 5}" font-size="14" font-family="Helvetica" font-weight="bold" text-anchor="middle">${b.n}</text>`).join('');
        const label = `<rect width="${W}" height="24" fill="#000" opacity="0.7"/><text x="8" y="17" font-size="15" fill="#fff" font-family="Helvetica">${esc(m.shot.name)} · ${Math.round(m.bytes / 1024)} KB</text>`;
        const overlay = Buffer.from(`<svg width="${W}" height="${h}" xmlns="http://www.w3.org/2000/svg">${rects}${label}</svg>`);
        tiles.push({ input: await sharp(m.image).resize(W, h).composite([{ input: overlay, top: 0, left: 0 }]).png().toBuffer(), top: y, left: 0 });
        y += h + 8;
    }
    await sharp({ create: { width: W, height: y, channels: 3, background: '#444' } }).composite(tiles).jpeg({ quality: 72 }).toFile(out);
    console.log('preview', out);
}

fs.mkdirSync(IMG_DIR, { recursive: true });
fs.mkdirSync(HTML_DIR, { recursive: true });
const made = [];
for (const shot of shots) made.push(await make(shot));
const total = made.reduce((t, m) => t + m.bytes, 0);
console.log(`${made.length} shots, ${Math.round(total / 1024)} KB`);
if (preview) await sheet(made, preview);
