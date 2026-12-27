---
title: Grida on API Maker, an Open Source Design Canvas without Supabase
description: "Grida, the open source canvas for design and forms built on Supabase, runs on API Maker with 24 import lines changed. The commands, its settings, its tests."
keywords: grida self host, self-host grida, grida supabase, open source design tool self hosted, open source canvas, form builder self hosted, pgvector supabase, supabase realtime cursors, supabase alternative, api maker
---

# Grida, a real app moved

[Grida](https://github.com/gridaco/grida) is an open source canvas for design, with forms, customers, referral campaigns and a library of pictures beside it. Its editor is a Next.js app, and Supabase keeps its accounts, data, files and live cursors. This page shows how it runs on API Maker, with its own code, and how that was checked. The results and the benchmark are on [apimaker.dev/supabase-compatible-projects/grida](https://apimaker.dev/supabase-compatible-projects/grida).

!!! abstract "In short"
    - `api-maker supabase import --start` moves its project and starts API Maker : 88 migrations, 92 tables, 99 policies.
    - 24 import lines of Grida change, each the name of one library, to [use API Maker's client](#swap). If it keeps supabase-js, no line changes.
    - On your computer the address and the keys are the ones Supabase gives.
    - Grida's own tests pass on API Maker : the pgTAP tests of its database, the proofs of its Forms API and of its sign-in for programs, its browser tests.
    - Use API Maker 4.8.1 or newer.

<!-- am-video: grida-on-api-maker -->

## What Grida uses of Supabase { #uses }

| Part | What Grida does with it |
|---|---|
| [Database REST](rest.md) | All its data, in 15 schemas which are open to the app. Rows come with their relations, from one schema to another, and through views. |
| [Auth](auth.md) | Google, or a code by email. On your computer, a password. |
| [OAuth server](auth.md#oauth-server) | Grida's command line and its desktop app sign in through the browser, and get a token of that person. |
| [Row Level Security](policies.md) | Policies on every table, and on the files. |
| [Storage](storage.md) | Nine buckets. A visitor without an account attaches a file to a form through a signed upload link. |
| [Realtime](realtime.md) | The cursors of the people in one design (presence and broadcast), the answers of a form as they come. |
| PostgreSQL | `pgvector` for a search of pictures by meaning, `pgmq` for a queue, TimescaleDB for the events of a campaign, Vault for the keys of a connected project. |

## 1. Start it { #start }

You need Docker, Node.js and pnpm. In a new folder :

```sh
git clone https://github.com/gridaco/grida.git
cd grida
pnpm install
pnpm build:packages

# In the place of `supabase start` and `supabase db reset`
npx --package={{ am.client_js }} api-maker supabase import --start
```

The program comes from npm, and Grida's packages stay as they are. `--plan` in the place of `--start` says what the import will do, and changes nothing. Does Supabase run already for this project ? Add `--stop-supabase`. [The import report](import-report.md) says what works as on Supabase, and `api-maker supabase restore` [goes back](migrate.md).

Grida's project says PostgreSQL 15, and API Maker starts that version : its migrations use TimescaleDB, which Supabase's PostgreSQL 17 no longer has.

## 2. Its settings { #settings }

`editor/.env.local` names the backend. Copy `editor/.env.example`, then write the values of :

```sh
npx --package={{ am.client_js }} api-maker supabase status -o env
```

| Grida's setting | Value |
|---|---|
| `SUPABASE_URL`, `NEXT_PUBLIC_SUPABASE_URL` | `API_URL` |
| `NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY` | `PUBLISHABLE_KEY` |
| `SUPABASE_SECRET_KEY` | `SECRET_KEY` |
| `NEXT_PUBLIC_GRIDA_USE_INSIDERS_AUTH` | `1` on your computer : a page to sign in with a password |

Then start the editor, and sign in with the person of Grida's seed, `insider@grida.co` and `password` :

```sh
pnpm dev:editor      # Grida, at http://localhost:3000
```

The Forms API (`apps/api`) reads two of them, `SUPABASE_URL` and `SUPABASE_SECRET_KEY`. What Grida uses besides Supabase stays as it is : its mail service, its AI providers, its payments. [On your own server](production.md) has the rest : keys of your own, HTTPS, mail, backups.

## 3. The commands of Grida's guide { #commands }

Grida's guide for contributors uses the Supabase CLI. Put `api-maker` in front, in the same folder :

| Grida's guide says | On API Maker |
|---|---|
| `supabase start` | `api-maker supabase start` |
| `supabase db reset --local` | `api-maker supabase db reset` : the database made again from the migrations and the seed |
| `supabase status -o env` | `api-maker supabase status -o env` |
| `supabase migration new <name>` | `api-maker supabase migration new <name>` |
| `supabase migration up` | `api-maker supabase migration up` |
| `supabase test db` | `api-maker supabase test db` : the pgTAP tests of `supabase/tests` |

[The command line](cli.md) has them all.

## The 24 import lines { #swap }

To use API Maker's client in the place of supabase-js, one import line changes in each of 24 files : 18 of the editor, 4 of the Forms API, 2 of the package `database`. Every one of them is this change :

```ts
// editor/lib/supabase/server.ts
// Before
import { createClient as _createClient } from "@supabase/supabase-js";
// After
import { createClient as _createClient } from "@sava-info-systems/api-maker-client";
```

The three `package.json` files name the client too, and two unit tests which name the library. `@supabase/ssr`, which keeps the session in cookies, stays. supabase-js can also stay everywhere, as in the commands above : then no line changes.

## 4. Add to it { #add }

Grida keeps its calls. Beside them, the project can hold what Supabase has no place for, as files in `api_maker/src` ([items as files](../ai/items-as-files.md)). Each of these was tried on this project :

- **Another database** : an instance of MySQL, MariaDB or MongoDB, and its tables have REST APIs. A new instance is closed until a group names it : add its name to `instanceNames` in `src/groups/service_role/service_role.yaml`.
- **API Maker's own REST API for Grida's tables**, as the signed-in person : `x-supabase-authorization` carries the token, and [the policies](policies.md) decide the rows.
- **Cached answers** : `enableCaching: true` in the settings of a table keeps the answers of that API in Redis. Every write of Grida drops them, also one through a view ([automatic caching](../features/automatic-caching.md)).
- **An API of your own**, in TypeScript, which reads PostgreSQL and MySQL together, and **a hook** which cleans a row before it is saved.

## How it was checked { #tests }

Each check ran on Supabase first, then on API Maker, with the same code :

- **Grida's own tests** : the pgTAP tests of its database, the proofs its team runs on each pull request (its Forms API, the sign-in of its command line with OAuth 2.1), its browser tests. Not one line of them changed.
- **The calls it makes to Supabase** : accounts, studios and projects, forms from the visitor's side and from the studio's, customers, campaigns, files, the library, live updates. Each answer of Supabase was recorded, then compared with API Maker's.
- **Every page of its editor which uses the backend**, opened in a browser, and a working day in it : draw, upload, rename, answer a form, export, two people in one design.
- **The same pages, the same day and its unit tests with API Maker's client** in the place of supabase-js.
- **Its screens under load**, Supabase then API Maker, each alone on one virtual machine of 2 vCPUs and 4 GB.

The numbers of each are on [apimaker.dev/supabase-compatible-projects/grida](https://apimaker.dev/supabase-compatible-projects/grida).

## Next { #next }

- [Move a project of your computer](migrate.md)
- [On your own server](production.md)
- [Realtime](realtime.md)
- [Compatibility](compatibility.md)
