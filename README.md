# API Maker® documentation

Source of [docs.apimaker.dev](https://docs.apimaker.dev), the documentation of [API Maker®](https://apimaker.dev): an
open source backend that gives every table of your databases ready APIs, runs your own logic in TypeScript, and is a
drop-in replacement for Supabase, on your own server.

[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)

- [MkDocs](https://www.mkdocs.org) with the [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/) theme.
  Every page is a Markdown file under `docs/`.
- A small TypeScript step after `mkdocs build` writes what search engines and AI assistants read: the sitemap,
  `llms.txt`, `llms-full.txt`, a Markdown copy of every page and the public pack of skills for AI agents.

## Contents

- [Requirements](#requirements)
- [Quick start](#quick-start)
- [Build the site](#build-the-site)
- [Scripts](#scripts)
- [Repository layout](#repository-layout)
- [How the pages are organised](#how-the-pages-are-organised)
- [Maintainer scripts](#maintainer-scripts)
- [Contributing and security](#contributing-and-security)
- [License](#license)

## Requirements

| Tool | Version |
|---|---|
| Python | 3.11 or newer (Markdown 3.11 of `requirements.txt` needs it) |
| Node.js | 18 or newer; 22 is the version of `.nvmrc` (`nvm use` reads it) |
| git | A clone of this repository, not a ZIP download (the sitemap takes the last change date of a page from `git log`) |

The Python packages are pinned in `requirements.txt` and the Node.js packages in `package-lock.json`.

## Quick start

```sh
git clone https://github.com/SAVA-Info-Systems-Pvt-Ltd/api-maker-docs.git
cd api-maker-docs

python3 -m venv .venv
.venv/bin/pip install -r requirements.txt

nvm use
npm ci

.venv/bin/mkdocs serve           # http://127.0.0.1:8000
```

`mkdocs serve` rebuilds a page when its file changes. After every build it also writes the Markdown copy of each page,
`llms.txt` and `llms-full.txt` (`build/mkdocs_hooks.py`), so the **View Markdown** and **Copy as Markdown** buttons work
on the local preview too.

## Build the site

```sh
.venv/bin/mkdocs build           # the HTML site, in site/
npm run build                    # the sitemap, llms.txt, the Markdown copies and the skills pack, in site/
```

Run both, in this order. `site/` is then the whole site, as it is served at docs.apimaker.dev.

## Scripts

| Command | What it does |
|---|---|
| `npm run build` | Finishes a site built by `mkdocs build` (see `build/Build.ts`). |
| `npm run build-test` | The same, with the address of a test site. |
| `npm run tsc-watch` | Compiles `docs/assets/ts/utils.ts` (the behaviour of the pages) on every change. |
| `npm run tsc-analytics` | Compiles `docs/assets/ts/analytics.ts`. |
| `npm run test-skills` | Tests the pack of skills (`build/SkillsPack.ts`). |
| `python3 build/release_notes_summary.py` | Writes the summary page of the release notes. `mkdocs build` and `mkdocs serve` run it too. |

The `.js` files next to the `.ts` files of `docs/assets/ts/` are compiled output, committed so that `mkdocs` alone
builds a working site. Change the `.ts` file and compile it again: do not edit the `.js` file by hand.

## Repository layout

| Path | What it holds |
|---|---|
| `docs/index.md` | The home page. |
| `docs/v4/docs/` | The pages, one folder per subject. The path of a file is the URL of its page. |
| `docs/v4/common/` | Parts that several pages include (`--8<--`): snippets, diagrams and screenshots. Not pages of their own. |
| `docs/v4/examples/`, `docs/v4/extensions/` | Examples of code and pages about extensions. |
| `docs/assets/` | CSS, the scripts of the pages, fonts, images and video thumbnails. |
| `theme_overrides/` | Templates that change or extend the Material theme. |
| `skills/` | The skill for AI agents that call the APIs of an API Maker backend. |
| `build/` | The hooks of MkDocs and the steps after the build. |
| `mkdocs.yml` | The navigation, the redirects of old addresses, the theme and the Markdown extensions. |

Page URLs never change: every page keeps its file path (`use_directory_urls: false`, so
`docs/v4/docs/schema/schema.md` is `https://docs.apimaker.dev/v4/docs/schema/schema.html`). When a page moves or is
removed, add its old address to `extra.am_redirects` of `mkdocs.yml`.

## How the pages are organised

### The learning path

The first pages of the **Getting started** tab are a path of seven steps: how it works, install (API Maker Launchpad),
the admin panel, the first API, the first custom API, security, a server. `extra.am_learn` of `mkdocs.yml` lists them in
the order of the nav: each of them gets a bar of the steps above its title and a "Next step" card under it
(`theme_overrides/partials/content.html`). Change both lists together.

### Pages about API Maker Enterprise

A page is about API Maker Enterprise when its Markdown holds the sentence "This page is about [API Maker Enterprise]".
`build/mkdocs_hooks.py` and `build/Build.ts` then mark the links to it on the other pages by themselves.

### Screenshots

Pages show real screens of Launchpad and of the admin panel, with numbered boxes on what to look at. A page includes
one with `--8<-- "docs/v4/common/screens/<name>.html"`. `build/screens/shots.json` lists every shot: its frame, its crop,
its boxes and the line under each box.

## Maintainer scripts

These scripts read the other repositories of API Maker or private recordings, which are not part of this repository.
They do not work on a plain clone, and a normal change of the docs does not need them.

- `build/screens/make.mjs` makes the screenshots from frames of the video recordings
  (`SHARP=<folder of the sharp package>` and `CAPTURES=<folder of the recordings>`).
- `build/videos.json` is generated by the video tool of the website: do not edit it by hand.
- The skills pack also takes the skills of the API Maker engine, when its repository is next to this one. Without it,
  `npm run build` says so and the pack has the skills of this repository only.
- `build/page_speed.py` is used by the hooks to keep the pages fast; it needs no setup.

## Contributing and security

- Read [CONTRIBUTING.md](CONTRIBUTING.md) before you open a pull request.
- Report a security problem in private, as [SECURITY.md](SECURITY.md) says. Do not open a public issue for it.
- Everyone who takes part follows the [Code of Conduct](CODE_OF_CONDUCT.md).

## License

The text and the code of this repository are licensed under the [Apache License 2.0](LICENSE).

The API Maker® name and logo, the other logos and marks, and the images of this repository are **not** covered by that
license: [NOTICE](NOTICE) lists them, together with the third-party software in this repository and its license.

API Maker® is a trademark of SAVA Info Systems Private Limited.
