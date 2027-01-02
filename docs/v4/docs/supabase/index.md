---
title: "Run a Supabase App on API Maker: Drop-in, Open Source"
description: API Maker answers Supabase's REST, Auth, Storage, Realtime, Edge Functions and GraphQL APIs on your own server. Your app keeps supabase-js.
keywords: supabase alternative, drop-in replacement for supabase, self-hosted supabase, open source supabase alternative, migrate from supabase, supabase-js, postgrest, gotrue, api maker
---

# Run a Supabase app on API Maker

**API Maker is a free, open source drop-in replacement for the backend of a Supabase app.** It answers Supabase's APIs on your computer, or on your own server : `/rest/v1`, `/auth/v1`, `/storage/v1`, `/realtime/v1`, `/functions/v1` and `/graphql/v1`. Your app keeps supabase-js. Your data stays in PostgreSQL, and your policies still decide who reads what.

!!! abstract "In short"
    - Your code may stay as it is : [keep supabase-js](keep-supabase-js.md), and the engine answers on the URL and the ports Supabase used. Or change one import, and in Node.js the client starts the engine for you.
    - `npx api-maker supabase import` moves the project. It makes a restore point first, and works on its own copy of the database.
    - `npx api-maker supabase restore` brings the project back to Supabase. `API_MAKER=off` switches the client back, with one variable.
    - API Maker is open source, under the Apache License 2.0. You host it, so there is no plan and no meter.

<!-- am-video: atomic-crm-on-api-maker -->

## Where do you start? { #start }

| Your app | Read |
|---|---|
| Runs on your computer with the Supabase CLI | [Move a project, and go back](migrate.md) : one command |
| Is hosted on supabase.com | [Move a project of supabase.com](hosted.md) : its schema, its rows, its files |
| Should be hosted, with its pages, and nobody wants to look after a server | [API Maker Cloud](cloud.md) : a repository in, every push deploys it, the data comes with a connection string |
| Was made with Lovable, Bolt, v0 or Cursor | [Lovable, Bolt, v0 and Cursor apps](lovable.md) |
| You want to see a real app moved first | [Zola](zola.md), an AI chat on Next.js, [Grida](grida.md), a design canvas with 92 tables, [Atomic CRM](atomic-crm.md), with 2 import lines changed, or [Midday](midday.md), with 1 line changed : their projects, settings and tests |
| Must keep its code as it is | [Keep supabase-js](keep-supabase-js.md) : how it works, with a small example |
| Is ready for real users | [On your own server](production.md) : keys, HTTPS, start at boot, backups |
| You want to look first | [Compatibility](compatibility.md) and [Questions](questions.md) |

## Three commands

```sh
npm install {{ am.client_js }}   # the client, and the engine of this machine
npx api-maker supabase import --plan             # what the move does, what to answer first ; nothing changes
npx api-maker supabase import                    # the move : restore point, api_maker/, a copy of the database
npx api-maker dev                                # runs the engine of the project
```

In a file which imports supabase-js, one line changes :

```ts
import { createClient } from '{{ am.client_js }}'

const supabase = createClient(process.env.SUPABASE_URL!, process.env.SUPABASE_ANON_KEY!)
```

`createClient` takes the arguments of supabase-js and gives the same client.

**You do not have to change that line.** The engine answers on Supabase's URL, so supabase-js itself works against it, while `npx api-maker dev` runs. [Keep supabase-js](keep-supabase-js.md) explains it in simple words, and says when the client package is worth the change.

Prefer buttons ? The page **Supabase To API Maker** of [API Maker Launchpad](migrate.md#with-api-maker-launchpad) does the same.

## What changes, what does not

| | On Supabase | On API Maker |
|---|---|---|
| Your code | supabase-js | The same calls ; the client package or supabase-js itself |
| URL and keys | `SUPABASE_URL`, anon, service role, publishable, secret keys | The same on your computer : the engine keeps the keys of the project |
| Database | PostgreSQL with Supabase's schemas | The same database : the engine works on it as it is |
| Row Level Security | Enforced by PostgreSQL | Enforced by PostgreSQL, for every request, as PostgREST does |
| Migrations | `supabase/migrations` | Kept as they are, in `api_maker/migrations/`. `npx api-maker supabase migration up` runs the new ones |
| Edge Functions | Deno, Supabase's edge runtime | The same files in `api_maker/edge_functions/`, run in [Deno](functions.md) |
| Realtime, database webhooks | Supabase Realtime, pg_net | The same channels ; each change is a WebSocket event of the account too |
| Mails and SMS of Auth | Your own provider. The mail server built in is for tests | [Your own provider](mail.md) : one command. On your computer nothing to set up |
| Studio | Supabase Studio | The admin panel of API Maker : its [Supabase section](panel.md) |
| Code of your server | supabase-js with the secret key | The same, and [`g`](g.md) : the calls of API Maker's code (streams, SQL, locks, rate limits, events, the cache) |

## How close is it ?

TeamBoard is a Supabase app which uses most of Supabase : 14 tables, 44 policies, 26 SQL functions, 6 Edge Functions, storage, live updates, cron jobs, and the settings of `config.jsonc` (secrets of Vault, seed files, a bucket with its files, a role, the tokens of another sign-in service). It has 191 tests. They ran on Supabase itself first, then on API Maker with Supabase stopped : the answers are the same. [Compatibility](compatibility.md) lists every part, and what is not done yet.

## Going back

`API_MAKER=off` in the environment makes the client package plain supabase-js, against `SUPABASE_URL` : the app talks to Supabase again. Nothing else changes.

A project moved with `npx api-maker supabase import` (or Launchpad) goes back to its restore point with `npx api-maker supabase restore` : the code at its commit, `api_maker/` moved away, Supabase's database as it was.

## The pages of this section

- **Move** : [keep supabase-js](keep-supabase-js.md), [a project of your computer](migrate.md), [a project of supabase.com](hosted.md), [on your own server](production.md), [Lovable, Bolt, v0 and Cursor apps](lovable.md), real apps : [Zola](zola.md), [Grida](grida.md), [Atomic CRM](atomic-crm.md) and [Midday](midday.md).
- **The APIs** : [Database REST](rest.md), [Auth](auth.md), [Row Level Security](policies.md), [Storage](storage.md), [Realtime](realtime.md), [Edge Functions](functions.md), [GraphQL](graphql.md), [Queues](queues.md), [Mail and SMS](mail.md).
- **At hand** : the [supabase-js cheat sheet](supabase-js-cheat-sheet.md), the [error codes](error-codes.md) and how to fix them, [recipes of `g` for your app](/v4/examples/app/g.html).
- **Your project** : [the api_maker folder](project-mode.md), [the command line](cli.md), [the import report](import-report.md), [the client package](client.md), [`g` in your app](g.md), [other languages](languages.md), [the panel](panel.md).
- **In API Maker Cloud** : [host a project](cloud.md), [bring its data and switch](cloud-data.md), [pages and programs](pages-and-programs.md), [the command line](cloud-cli.md).
- **Before you decide** : [Compatibility](compatibility.md), [Questions](questions.md), and [API Maker and Supabase side by side](https://apimaker.dev/compare/supabase) on the website.

An AI agent moves a project with the skill [`api-maker-moving-from-supabase`](/v4/docs/ai/skills.html#supabase), or with this whole section in one text file : [`llms-supabase.txt`]({{ am.docs }}/llms-supabase.txt).

API Maker is made by SAVA Info Systems. It is not part of Supabase, and Supabase does not endorse it.
