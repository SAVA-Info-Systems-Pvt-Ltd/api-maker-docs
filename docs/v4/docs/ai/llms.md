---
title: API Maker Docs for AI Assistants
description: Give ChatGPT, Claude, Cursor, Copilot or any agent the API Maker docs - llms.txt, llms-full.txt, Markdown pages with code in one language, and AGENTS.md.
keywords: llms.txt, llms-full.txt, AGENTS.md, AI assistant, ChatGPT, Claude, Cursor, Copilot, agent, markdown documentation, one language, Python, Go, Rust, Java, items as files, API Maker
---

# API Maker docs for AI assistants

API Maker is built for the AI era, and so is this documentation. Every page is available as plain Markdown, with the code of the language your assistant writes, an index lists them all for agents, and an assistant working in your project folder finds the code and the security report of your account as files.

<!-- am-video: ai-assistants -->

## Files an assistant can read

| What | URL | Use it for |
|---|---|---|
| Index of the documentation | [`{{ am.docs }}/llms.txt`]({{ am.docs }}/llms.txt) | One page per line with its title, description and Markdown URL, grouped like the navigation. Give it to an agent so it fetches only the pages it needs. |
| The whole documentation | [`{{ am.docs }}/llms-full.txt`]({{ am.docs }}/llms-full.txt) | Every page in one text file, in reading order, with the code in TypeScript only and without the raw output of the benchmarks. Upload it to a tool which searches its files (a project knowledge base), or give an agent `llms.txt` and let it fetch the pages it needs. |
| One part of it | [`llms-getting-started.txt`]({{ am.docs }}/llms-getting-started.txt), [`llms-supabase.txt`]({{ am.docs }}/llms-supabase.txt) (a Supabase app on API Maker : the move, the APIs, the errors), [`llms-security.txt`]({{ am.docs }}/llms-security.txt), [`llms-build.txt`]({{ am.docs }}/llms-build.txt), [`llms-operate.txt`]({{ am.docs }}/llms-operate.txt), [`llms-enterprise.txt`]({{ am.docs }}/llms-enterprise.txt), [`llms-code-examples.txt`]({{ am.docs }}/llms-code-examples.txt), [`llms-benchmarks.txt`]({{ am.docs }}/llms-benchmarks.txt), [`llms-release-notes.txt`]({{ am.docs }}/llms-release-notes.txt) | The pages of one tab of the navigation, the same way : a smaller file for an assistant which works on one part. |
| Any page as Markdown | the page URL with `.md` instead of `.html`, for example `/v4/docs/schema/schema.md` | Clean text without navigation, with the snippets resolved and the diagrams replaced by their caption. |
| The same, with the code of one language | see [below](#one-language) | What an assistant which writes Python, Go or Java reads. |
| The website for AI | [`{{ am.website }}/llms.txt`]({{ am.website }}/llms.txt) and [`llms-full.txt`]({{ am.website }}/llms-full.txt) | The feature pages and the deployment architectures. |

An agent can also ask for the Markdown at the address of the page itself : a request with the header `Accept: text/markdown` gets the Markdown twin. The pages do not link their twins, and the twins answer with `noindex` : they are written for assistants, not for search results.

## The code of one language { #one-language }

The pages show the code in TypeScript, and in the seven other languages of API Maker Enterprise, a tab each. An assistant writes one language : given the code of all eight, it can mix them. So every file above also exists with the code of one language only.

| What | URL |
|---|---|
| A page, with the code of one language | the page URL with `.<language>.md` instead of `.html` : `/v4/docs/apis-all/hooks/preHook-api.python.md`. Its links lead to the pages in the same language. A page whose text is the same in every language (no tabs of code) has only its `.md`. |
| The index of one language | [`/ai/python/llms.txt`]({{ am.docs }}/ai/python/llms.txt) : every page, each linked to its Markdown in that language. |
| The whole documentation in one language | [`/ai/python/llms-full.txt`]({{ am.docs }}/ai/python/llms-full.txt), and one file per part : [`/ai/python/llms-build.txt`]({{ am.docs }}/ai/python/llms-build.txt), [`/ai/python/llms-code-examples.txt`]({{ am.docs }}/ai/python/llms-code-examples.txt)… |

The languages are `typescript` (TypeScript and JavaScript), `python`, `php`, `csharp`, `go`, `rust`, `java` and `kotlin` : [`/ai/go/llms.txt`]({{ am.docs }}/ai/go/llms.txt), [`/ai/kotlin/llms-full.txt`]({{ am.docs }}/ai/kotlin/llms-full.txt). The Markdown of every page with tabs names the same page in the other languages at its top, and [`llms.txt`]({{ am.docs }}/llms.txt) names the files of every language.

The settings of an item (the basic info of a custom API, a schema, the settings of a table) are TypeScript in every language : those blocks stay in every file.

## The files of every item { #items-as-files }

To add a custom API, a hook, an event, a scheduler or a test case, an agent writes the files of the item into the folder of the account : its YAML, its code and its settings. [Items as files](/v4/docs/ai/items-as-files.html) gives every kind, with its folder, the keys of its YAML and its code in each language.

## On every page

The bar at the top of a page offers **Copy as Markdown** (the Markdown twin, ready to paste in a chat), **View Markdown**, and **Open in ChatGPT** or **Open in Claude**, which start a chat with the page already loaded. On a page with tabs of code, the bar takes the language picked in the tabs (it says **This page in Python**) : what it copies, shows and sends has the code of that language only.

## Prompts which work well

```text title="Move a Supabase app"
Read https://docs.apimaker.dev/llms-supabase.txt, then look at the folder supabase/ of this project.
Tell me what works on API Maker as it is, what needs a change, and the commands of the move.
Run nothing before I say so.
```

```text title="Ask about a feature"
Read https://docs.apimaker.dev/v4/docs/apis-all/query-params/deep.md and
https://docs.apimaker.dev/v4/docs/schema/schema.md, then write the schema of my orders table
so that a customer is populated from the customers table in another database.
```

```text title="Write a custom API"
Using https://docs.apimaker.dev/v4/examples/custom-apis/custom-api.python.md and
https://docs.apimaker.dev/v4/docs/pre-defined-terms/global-object-g.python.md, write a custom API
for API Maker in Python which returns the ten latest orders of the person in g.req.auth.authAMDB.
```

```text title="Add an item to the repository of the account"
Read https://docs.apimaker.dev/v4/docs/ai/items-as-files.go.md, then add to src/ a scheduler in Go
which removes the carts not changed for a week, every night at 02:30 Asia/Kolkata : its YAML and its code.
```

```text title="Give an agent the documentation of its language"
The backend platform we use is API Maker, and we write its code in Kotlin. Its documentation, with the
code in Kotlin, is listed at https://docs.apimaker.dev/ai/kotlin/llms.txt : fetch the pages you need from it.
```

```text title="Write a page of an SSR website"
Read https://docs.apimaker.dev/v4/docs/ssr/ai-guide.md and https://docs.apimaker.dev/v4/docs/ssr/data.md,
then write pages/account/orders.tsx for my SSR website : the orders of the signed-in customer,
newest first, 20 per page, and the rule of site.config.ts which keeps each customer to its own orders.
```

```text title="Give an agent the whole documentation"
The documentation of the backend platform we use is at https://docs.apimaker.dev/llms.txt.
Fetch the pages you need from it before answering questions about API Maker.
```

## The AI Assistant of the admin panel { #ai-assistant }

You can also work with an AI without an editor. The admin panel of API Maker Enterprise has an [AI Assistant](/v4/docs/features/ai-assistant.html) : a chat which reads your account, builds and tests what you ask, and asks before any risky step. It uses the key of your own AI provider.

## An assistant in your project folder

With the [local client](/v4/docs/features/developer-tools.html#your-own-editor) (or the Local Client page of [API Maker Launchpad](/v4/docs/getting-started/local-run.html)), every item of the account is a file in a Git repository : `src/custom_apis/…`, `src/utility_classes/…`, `src/schemas/…`, hooks, events, schedulers, migrations, test cases, settings and the SSR websites (`src/ssr/…`). An agent such as Claude Code, Cursor or Copilot can read and change them ; the local client syncs what it saves to API Maker.

- **The repository explains itself** : API Maker writes an [`AGENTS.md`](#agents-md) at its root, the map an agent reads before it starts, and [skills](/v4/docs/ai/skills.html) in `.agents/skills/` and `.claude/skills/`, which the agent opens when a task needs them : the one for a move from Supabase with API Maker, twelve with Enterprise. The others are a download.
- **A new item is a new folder** : [Items as files](/v4/docs/ai/items-as-files.html) gives the files of every kind, so an agent writes a custom API, a hook or a scheduler which saves at once.
- **Types come with the code** : `import * as T from 'types'` gives every interface of API Maker and `import * as db from 'db-interfaces'` the interfaces generated from your schemas, so an assistant writes typed code.
- **Tests run from the terminal** : `npm run test` runs the [test cases](/v4/docs/test-cases/test-cases.html) of the account with their mocks and writes the coverage to `coverage/lcov.info`.
- **The security report is in the repository** : `src/api_security_report/report.md` says where a person could read rows which are not theirs and how to fix it. It is kept fresh while the local client is connected, so an assistant can fix hooks, groups and settings and see the result on the next scan. See [APIs Security Report & Actions](/v4/docs/apis-security/api-security-report.html#in-the-repository).
- **The sample account is a tutorial** : a new account comes with sample custom APIs, a utility class and a WebSocket event, and the Database Installer adds a small shop with its default data (schemas, custom APIs, hooks, an event, a migration), written to be read. Point the assistant at `src/custom_apis/` before asking for something similar.

## AGENTS.md in your repository { #agents-md }

Agents such as Codex, Cursor, Copilot and Claude Code read a file called `AGENTS.md` at the root of a folder before they work in it. API Maker writes one into the [Git repository](/v4/docs/Git/git.html) of the account on every commit, so an agent knows API Maker before its first question. It is a short map :

- **The rules that always hold** : the files API Maker writes, which an agent never edits ; the two gates of every API ; never skipping a finding of the security report ; one language per API and its hooks.
- **How to make a change live** : the local client, a commit and a pull, `npm run test`.
- **Which skill to open for which job** : a move from Supabase ; with Enterprise also items, code, tables, websites, security, tests, reviews, going live, moving APIs, shipping. The [skills](/v4/docs/ai/skills.html) hold the details, in small parts an agent opens one at a time.
- **The docs** : the pages of these docs as Markdown, with the code of the language it writes ([`/ai/<language>/llms.txt`](#one-language)).

It is 3 to 5 KB, read at the start of every session, and it goes with the version of API Maker : an update of API Maker brings the map and the skills of that version with the next commit.

The guide is a block between two lines, `<!-- api-maker:begin … -->` and `<!-- api-maker:end -->`. Every commit writes the block again; what you write before or after it is yours and stays as it is. A repository which has an `AGENTS.md` of its own gets the block after its text.

```markdown title="AGENTS.md"
<!-- api-maker:begin : written on every commit. Edit outside this block : it is written again. -->
# Guide for AI agents
…
<!-- api-maker:end -->

# Our team

- Every new table gets a row scoping pre-hook before its first API user.
- Ask Diya before a migration script which deletes rows.
```

- The file comes to your folder with `git pull`, with the rest of the commit. The local client does not write it : git refuses a pull which would replace a file it does not track.
- The Git page lists it under **AGENTS.md (guide for AI agents)** the first time, and after an update of API Maker which changed the guide. It can not be reverted from the page : the next commit writes it again.
- Claude Code reads `AGENTS.md` by itself when the folder has no `CLAUDE.md` (version 2.1.277 or later). A folder with a `CLAUDE.md` gets the guide through the line `@AGENTS.md` in it. Claude Code reads the skills of `.claude/skills/` in both cases.
- The **project rules** you save on **Rules & Memory** of the [AI Assistant](/v4/docs/features/ai-assistant.html#rules-recipes-and-notes) are written before the block with your next commit. They are yours, like any text outside the block.

## Swagger for the APIs of your account (Enterprise) { #swagger-for-the-apis-of-your-account }

Every API user can have its own Swagger (OpenAPI) document with the APIs it may call, with a URL to share : enable it on the [API user](/v4/docs/features/developer-tools.html#swagger-docs-per-api-user). An assistant which generates a client for your APIs reads it directly.

!!! ai "Tell us what is missing"
    If an assistant gives a wrong answer about API Maker, the page it read is probably unclear. Write to [{{ am.contact }}](mailto:{{ am.contact }}) with the question and the page ; it helps every reader.
