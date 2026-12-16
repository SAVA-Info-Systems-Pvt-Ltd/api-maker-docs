# Contributing

Thank you for helping to improve the documentation of API Maker®. This page tells you how a change gets from your
computer to [docs.apimaker.dev](https://docs.apimaker.dev).

By taking part you agree to follow the [Code of Conduct](CODE_OF_CONDUCT.md). A security problem is not reported here:
read [SECURITY.md](SECURITY.md).

## What we welcome

- A fix for a wrong, old or unclear sentence, a typo, a broken link or an example of code that does not work.
- A page that looks wrong: in the light or the dark theme, on a phone, or with the keyboard or a screen reader.
- A missing explanation: a question you had that the docs did not answer.

For a new page, a new section or a change of the navigation, **open an issue first** and wait for an answer. It saves
you the work of a pull request we can not take.

## Rules for the content

- **Every sentence must be true and must be possible to check.** Run the commands and the code you write about on a
  real installation of API Maker before you send them. If you do not know that a thing is true, do not write it.
- Write short sentences in simple words. Many readers do not have English as their first language.
- A page about a feature of API Maker Enterprise says so with the sentence "This page is about [API Maker Enterprise]"
  near its top (see [the README](README.md#pages-about-api-maker-enterprise)).
- Use placeholders in examples: `example.com`, `10.0.0.5`, `203.0.113.10`, `user:password`. Never paste a real
  address, token, key, password or license key, even an old one.
- Page URLs never change. To move or remove a page, add its old address to `extra.am_redirects` of `mkdocs.yml`.
- Do not add photographs of people, logos of companies, or other marks without the written permission of their owner.
  See [NOTICE](NOTICE): images are not covered by the license of this repository.

## Set up

Follow [Quick start](README.md#quick-start) in the README. You need Python 3.11 or newer, Node.js 18 or newer and a
git clone of this repository.

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
npm ci
.venv/bin/mkdocs serve           # http://127.0.0.1:8000
```

`requirements.txt` and `package-lock.json` are part of the repository. If you add or change a dependency, commit the
new version of the file with it.

## Before you open a pull request

1. **Build the site** and read the warnings of MkDocs: a new warning (a broken link, a page missing from the nav) must
   not stay.
   ```sh
   .venv/bin/mkdocs build
   npm run build
   ```
2. **Look at the page** in the light theme, the dark theme and a phone width (375 px).
3. **Do not edit generated files by hand**: `docs/assets/ts/*.js` (compile the `.ts` file), `build/videos.json` and
   `docs/v4/docs/blog/release-notes/release_notes_summary.md`.
4. Follow `.editorconfig` (4 spaces, a final newline).

## Pull requests

- One subject for one pull request. Keep it small.
- Write the title in the imperative mood and in under 70 characters: `Fix the example of the GET request`.
- Say what you changed and why, and add a screenshot for a visible change.
- A maintainer reviews every pull request. You may be asked to change it. We may also close one that does not fit the
  docs, and we will say why.

## License of your contribution

This repository is under the [Apache License 2.0](LICENSE). As section 5 of that license says, a contribution that you
send on purpose is under the same license, unless you state otherwise in writing. Send only what you wrote yourself or
have the right to send.
