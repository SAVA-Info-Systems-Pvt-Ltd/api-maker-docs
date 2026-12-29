---
title: Skills for AI Agents like Claude Code and Codex
description: Skills for AI agents which work with API Maker - move a Supabase app, write APIs, tables and tests. Download them, or get them with each Git commit.
keywords: ai skill allowlist, ai skill allowlisting, allow agent skills, supabase skill, migrate from supabase with AI, agent skills, SKILL.md, .agents/skills, .claude/skills, Claude Code skills, Codex skills, Copilot skills, Cursor skills, Gemini CLI skills, AGENTS.md, AI agent, API Maker
---

# Skills for AI agents

A **skill** is a folder with a file `SKILL.md` : a name, one line which says what it does and when to use it, then its steps. Small files beside it hold the details. It is an [open format](https://agentskills.io/specification) : Claude Code, Codex, GitHub Copilot, Cursor and Gemini CLI read it, and so does the [AI Assistant](/v4/docs/features/ai-assistant.html) of API Maker Enterprise.

!!! abstract "In short"
    - [A public pack](#the-public-pack) has every skill, and a zip of each, for your repositories, your personal folders and claude.ai.
    - API Maker writes the skill `api-maker-moving-from-supabase` into the repository of the account on every commit : `.agents/skills/` and `.claude/skills/`, the same files. API Maker Enterprise writes all of them but the last one of the table.
    - An agent sees the names and the descriptions at the start, opens a skill when its task fits, and one part of it when a step needs it : it knows a lot and reads little.
    - [Which skills an agent may use](#allowlist) is yours to say : by what is in the folders, and by its permission rules.
    - `AGENTS.md` is the short map : the rules that always hold, and which skill to open for which job.

## Move a Supabase app with an agent { #supabase }

In the folder of your app, the one which holds `supabase/` :

```sh
curl -LO {{ am.docs }}/ai/skills/api-maker-moving-from-supabase.zip
mkdir -p .claude/skills .agents/skills
unzip api-maker-moving-from-supabase.zip -d .claude/skills     # Claude Code
unzip api-maker-moving-from-supabase.zip -d .agents/skills     # Codex, Cursor, Copilot, Gemini CLI
```

Then ask your agent :

```text
Move this Supabase app to API Maker with the skill api-maker-moving-from-supabase.
Start with the dry run, show me its score and what needs a look, and wait for my yes.
```

The skill knows the commands of [the move](/v4/docs/supabase/migrate.html), the import report, shadow mode, what is not the same, and what a server needs.

## The skills

| Skill | What it gives the agent | Opened when |
|---|---|---|
| `api-maker-moving-from-supabase` | moving an app from Supabase : the import, its report, the commands, shadow mode, mails and SMS, going live | moving from Supabase, fixing its import report |
| `am-editing-items` | the files of every kind of item : folders, YAML, settings files, names | adding, copying, renaming or deleting an item |
| `am-writing-code` | `main`, `g` and the calls of `g.sys`, one part per kind of code and language | writing the code of an item |
| `am-using-tables` | generated and schema APIs, query parameters, filters, deep populate, master save, schemas, caching, indexes, databases | before code which reads or writes tables |
| `am-building-websites` | SSR websites : pages, routes, data, forms, sign-in, caching, SEO | building a website or a page |
| `am-securing-apis` | tokens, row scoping, access, groups, secrets, the rules of the code scan | writing hooks, custom APIs, groups, API users, access |
| `am-fixing-security-findings` | the categories of the security report and how to fix each finding in the repository | fixing findings of `src/api_security_report/report.md` |
| `am-writing-tests` | test cases, mocks, `npm run test`, coverage | adding tests, a test fails, after a change |
| `am-reviewing-changes` | a checklist, security first | reviewing changes before a commit |
| `am-going-live` | the [go-live checklist](/v4/docs/security/go-live.html) : what the repository shows, what to check in the panel | before a first release |
| `am-moving-apis` | moving APIs from Laravel, Symfony, Rails, FastAPI, NestJS, Spring Boot, Django, ASP.NET Core and others, comparing answers | migrating or rewriting APIs |
| `am-shipping-changes` | the local client, offline checks, Git, packages, environments | syncing, committing, deploying, adding a package |
| `am-calling-apis` | addresses, tokens, the answer, errors, WebSockets, encrypted payloads | in the code of an app which calls your APIs (public pack only) |

The skills follow the version of API Maker : an update brings its skills with the next commit, and their texts are held to the code by the tests of API Maker. Some also speak of what Enterprise adds, such as more languages, and say so.

## Which skills may an agent use ? { #allowlist }

A skill is text an agent follows. So treat a skill as you treat code : know who wrote it, and decide who may start it. There is no single switch for all agents. These four gates together make an allowlist :

1. **What is in the repository.** Agents read the folders `.agents/skills/` and `.claude/skills/`. Let every change of them pass a review, for example with `CODEOWNERS`. A skill which is not there can not be opened.
2. **Who may start it.** In Claude Code a skill with `disable-model-invocation: true` runs only when a person types its name. Good for deploying, sending or deleting.
3. **What is refused.** Permission rules of Claude Code name skills : `Skill(name)` is one skill, `Skill(name *)` one with any words after it, `Skill` alone is all of them.
4. **What the skill may touch.** The rights of the tools it uses still hold : files, commands, the network. For API Maker, give the agent an [API user](/v4/docs/authorization/handle-role-based-permissions.html) of its own, with a group which opens only what it needs.

```json title=".claude/settings.json : no question for two skills, never for a third"
{
  "permissions": {
    "allow": ["Skill(am-writing-tests)", "Skill(am-reviewing-changes)"],
    "deny": ["Skill(am-going-live)"]
  }
}
```

An `allow` rule only leaves out the question. It does not keep the agent from other skills : for that, deny them, or leave them out of the folders.

The rules of Claude Code come from [its docs](https://code.claude.com/docs/en/skills), read on 29 December 2026. Other agents have their own settings.

## In your repository

```text
AGENTS.md                                         the map : the block of API Maker, and your text around it
.agents/skills/api-maker-moving-from-supabase/    written by API Maker on every commit
.claude/skills/api-maker-moving-from-supabase/    the same files : Claude Code reads only this folder
.agents/skills/am-…/, .claude/skills/am-…/        the other skills, written by API Maker Enterprise
.agents/skills/<yours>/                           your own skills : never touched
src/…                                             the items
```

| Tool | Reads |
|---|---|
| Claude Code | `.claude/skills/`, and `AGENTS.md` when the folder has no `CLAUDE.md` |
| Codex | `.agents/skills/`, from the folder where it starts up to the root of the repository |
| GitHub Copilot | `.agents/skills/`, `.claude/skills/` or `.github/skills/`, depending on the surface |
| Cursor | `.agents/skills/` and `.claude/skills/` |
| Gemini CLI | `.agents/skills/`, which wins over `.gemini/skills/` |

- A skill folder whose `SKILL.md` says `written-by: server` in its head is API Maker's : every commit writes it again, so an edit there is lost. To change one, copy its folder under another name : that copy is yours.
- A folder of your own is never written, moved or deleted, even one with the name of a skill of API Maker : API Maker then writes nothing into it.
- The other skills without Enterprise : unzip the ones you want from [the public pack](#the-public-pack) into the two folders, and commit them. They are yours then : API Maker leaves them as they are.
- The Git page lists the skills under **Skills for AI agents (.agents/skills)** and **(.claude/skills)**, one row per skill with its files. They can not be reverted from the page.
- The [IDE](/v4/docs/features/ide.html) of Enterprise shows `.agents/skills/` read only.
- The [local client](/v4/docs/features/developer-tools.html#your-own-editor) does not write them : they come with `git pull`, with the rest of the commit. A folder of [API Maker Launchpad](/v4/docs/getting-started/local-run.html) set up as *Just a folder* gets them, with `AGENTS.md`, from the API Maker it runs with.

## The public pack

Every skill is published with these docs, with the latest version :

- the files : `https://docs.apimaker.dev/ai/skills/<skill>/SKILL.md` and its `references/` ;
- a zip of each : `https://docs.apimaker.dev/ai/skills/<skill>.zip`, the folder of the skill at its root.

Use them where API Maker does not write them :

- **Your personal folders**, for every project : unzip a skill into `~/.agents/skills/` (Codex, Gemini CLI) or `~/.claude/skills/` (Claude Code).
- **claude.ai** : upload the zip of a skill in the settings of skills.
- **The repository of a web, mobile or server app** which calls your APIs : copy `am-calling-apis` into its `.agents/skills/` or `.claude/skills/`.

A skill which your API Maker writes with its commits has the text of its own version : prefer it to the one of the pack.

## In the AI Assistant (Enterprise) { #in-the-ai-assistant }

The AI Assistant reads the same skills with its tool `get_guide` : a topic gives the skill of a job, `part` one of its parts (`row-gate`, `deep-populate`, `python/scheduler`), `language` the code of a kind in that language. It leaves out the steps which need a shell, and adds the steps of its own tools.

## Related

- [Docs for AI assistants](/v4/docs/ai/llms.html) · [Items as files](/v4/docs/ai/items-as-files.html) · [Git integration](/v4/docs/Git/git.html) · [APIs Security Report & Actions](/v4/docs/apis-security/api-security-report.html)
