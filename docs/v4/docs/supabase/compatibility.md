---
title: "Supabase Compatible: What API Maker Answers Today"
description: "Which parts of Supabase work on API Maker, which do not, and how it is checked: what Supabase itself answered to 8,659 requests is asked of every version."
keywords: supabase compatible, supabase compatibility, supabase alternative, drop-in replacement, postgrest, gotrue, realtime, storage, edge functions, api maker
---

# Compatibility with Supabase

What of Supabase API Maker answers today, what it does not, and how both are checked.

!!! abstract "In short"
    - Database REST, RPC, Auth, Storage, Realtime, Edge Functions, GraphQL and Queues answer as Supabase answers.
    - Row Level Security, triggers, cron jobs, Vault and database webhooks work in PostgreSQL, as on Supabase.
    - OAuth, ID tokens, SAML, passkeys, a phone as the second factor, CAPTCHA, image transformations, resumable uploads and the S3 protocol are done.
    - The files of Storage are kept in a folder or in your own S3 bucket.
    - PostgreSQL only : the tables stay in the project's PostgreSQL.
    - Edge Functions run in real Deno, in a sandbox of the project. Mails and SMS go out with your own provider, through Supabase's own hooks.
    - Not there : Web3 wallets, codes by WhatsApp, analytics and vector buckets, branching, the Management API. [The whole list](#not-yet).
    - Every version is asked what Supabase was asked, 8,659 times, before it is released. [How it is checked](#checked).

!!! note "Since 4.8.2"
    This page is about 4.8.2 and newer versions. An older one has fewer of these parts : [update it](/v4/docs/features/deploy-api-maker.html) first.

## What works { #works }

| Supabase | API Maker | State |
|---|---|---|
| Database REST (PostgREST) | `/rest/v1` | Done |
| Aggregates (`sum()`, `avg()`, groups) | `select` of `/rest/v1` ([Sums and groups](rest.md#aggregates)) | Done |
| RPC (SQL functions) | `/rest/v1/rpc` | Done |
| The OpenAPI document | `/rest/v1/`, with what the role of the key may use ([Database REST](rest.md#openapi)) | Done |
| Row Level Security | Enforced by PostgreSQL for every request | Done |
| Views, triggers, SQL functions | Stay in PostgreSQL | Done |
| `.explain()`, `.geojson()`, CSV, the kinds of answers your own functions make | `/rest/v1` ([Why is a request slow](rest.md#explain)) | Done |
| The settings file | `supabase/config.jsonc` or `supabase/config.toml`, with `env(NAME)` and the `.env` files ([The settings](project-mode.md#supabase-settings)) | Done |
| Generated types | `npx api-maker supabase gen types typescript`, the same file byte for byte | Done |
| The command line | Migrations, `db push`, `db query`, `storage cp`, `secrets`… ; `db diff`, `db pull`, `db lint` and the like through Supabase's own ([The command line](cli.md)) | Done |
| The database made again, its tests | `npx api-maker supabase db reset` and `supabase test db` (pgTAP) ([The command line](cli.md)) | Done |
| Email and password, magic links, email codes | `/auth/v1` | Done |
| Phone sign-in | `/auth/v1`, the SMS [by your own provider](mail.md#production). On your computer, any number | Done |
| Anonymous sign-ins, MFA with TOTP, WebAuthn, a phone, recovery codes | `/auth/v1` | Done |
| OAuth providers | Google, GitHub, Apple, X and the others ; one of your own ; PKCE and implicit flows, account linking | Done |
| CAPTCHA, limits for sign-ins, rules for passwords, an end for sessions, the audit log | The settings of `[auth]` ([Who may try, and how often](auth.md#guards)) | Done |
| Auth hooks | All seven, `pg-functions://` and `https://` ([Hooks](auth.md#hooks)) | Done |
| Sign in with an ID token | Apple, Google, Azure, Facebook, Keycloak, Kakao | Done |
| SAML single sign-on | `/sso`, the ACS, the metadata, the admin API | Done |
| Passkeys | `/passkeys` | Done |
| Auth mails | [Your own provider](mail.md#production) : Resend, SendGrid, Postmark, any SMTP server. On your computer, a mail catcher with Mailpit's API | Done |
| Storage, public buckets, signed URLs, signed uploads | `/storage/v1`, the files in a folder or your own S3 bucket | Done |
| The files of a Supabase project | `npx api-maker supabase storage pull` ([Storage](storage.md#bring-the-files-of-your-supabase-project)) | Done |
| Image transformations, resumable uploads (TUS), S3 protocol | `/render/image`, `/upload/resumable`, `/storage/v1/s3` | Done |
| Realtime database changes | Logical replication, with Supabase Realtime's own SQL ; WebSocket events of the account too | Done |
| Broadcast, its replay, presence, private channels | `/realtime/v1`, across the processes of an installation | Done |
| Edge Functions | Deno in a sandbox of the project, a process for each function ([Edge Functions](functions.md)) : streaming, WebSockets, background tasks, npm and jsr packages, private ones too | Done |
| Models in Edge Functions | `Supabase.ai.Session` : the embeddings of `gte-small`, and other models through [Ollama or a server which answers as OpenAI](functions.md#ai) | Done |
| Function secrets | `npx api-maker supabase secrets set`, read by the functions and `getSecret` | Done |
| Cron (pg_cron) | Stays in PostgreSQL | Done |
| Database webhooks (pg_net) | Delivered by the engine as WebSocket events, or triggers in PostgreSQL | Done |
| Vault | Stays in PostgreSQL. A move takes its key along, and the project keeps it in `api_maker/data` | Done |
| A new database as the settings make it | `[api] auto_expose_new_tables`, `[db.vault]`, `supabase/roles.sql`, `[db.seed]` with patterns ([A new database](migrate.md#new-database)) | Done |
| The Data API turned off | `[api] enabled = false` : `/rest/v1` and `/graphql/v1` answer 503, as on Supabase | Done |
| Buckets of the settings | `[storage.buckets]`, made and filled at each start ([Storage](storage.md#buckets-of-the-settings)) | Done |
| Tokens of another sign-in service | `[auth.third_party]` : Firebase, Auth0, Cognito, Clerk, WorkOS, an issuer of your own ([Auth](auth.md#third-party)) | Done |
| Variables of one function | `supabase/functions/<name>/.env`, as `supabase functions serve` reads it ([Edge Functions](functions.md#secrets)) | Done |
| Vector (pgvector) | Through REST and RPC | Done |
| GraphQL (pg_graphql) | `/graphql/v1`, run as the caller's role ([GraphQL](graphql.md)) | Done |
| Queues (pgmq) | `pgmq_public` through `rpc()`, the panel's page Queues ([Queues](queues.md)) | Done |
| Studio | The admin panel of API Maker | Done |
| Connection pooler (Supavisor) | Not needed : the engine pools its connections | |

## What is not there { #not-yet }

| Part | What is not there | In its place |
|---|---|---|
| Auth | Web3 wallets, codes by WhatsApp | Codes by SMS, passkeys |
| Mails and SMS of Auth | The small mail server supabase.com has for tests, the SMS providers of the settings, how many go out in an hour | [Your own provider](mail.md#production) sends them : one command writes the function |
| Storage | Analytics buckets, vector buckets | pgvector in the database |
| Storage | Older versions of a file, files which go by themselves after some days | The answers are the ones of a Supabase where this is off |
| Edge Functions | `Deno.openKv`, `Deno.cron`, regions | Tables, pg_cron, one server |
| Settings | `[db.pooler]`, `[db.settings]`, `[db.network_restrictions]`, `[api.tls]`, `[remotes]` | The engine pools its connections ; your PostgreSQL and the web server in front have settings of their own |
| Platform | Branching, the Management API, the services of supabase.com around the project | |

A setting of yours which does nothing here is named when you move ([The import report](import-report.md)), and so is what your app asks for later.

## What is different on purpose { #different }

Some answers are other ones than Supabase's, because they help or because apps of API Maker count on them :

| Part | On Supabase | On API Maker |
|---|---|---|
| Names of files | `账本.json` or `Größe.pdf` is refused | Files keep the names people gave them |
| A request which can not get a connection to the database | Is refused after ten seconds (`PGRST003`) | Waits for one |
| Pictures | `format=avif` gives an AVIF | It gives a WebP. An SVG stays an SVG |
| Errors of Supabase itself (`500`) | A broken template of a mail, a limit of `-1`, metadata of SAML which are none… | An answer which says what is wrong, or the right one |
| SAML | Requests are signed with SHA-1 | With SHA-256. `[auth.saml] request_signature = "rsa-sha1"` is for a provider which wants the other one |
| `supabase migration up` | Stops at a migration which is older than the last one | Applies it, and says so |
| The `Function not found` of an Edge Function | A sentence more, about Supabase's command line | The first sentence |

**On the Internet and on your computer.** supabase.com answers some requests otherwise than the Supabase of a computer, for example for a function nobody wrote. A project with an `external_url` on the Internet answers like supabase.com, one on your computer like the Supabase CLI.

The code of the comparison names all of them, each with its reason : `tools/supabase_compat/different.json`.

## How it is checked { #checked }

We do not trust our reading of the docs. Supabase itself is asked, and API Maker has to say the same.

**1. Everything Supabase has is written down.** Eight lists hold 1,191 lines : each setting, each address of Auth and Storage, each operator and header of the REST API, each message of Realtime, each method of supabase-js, each command. A line says what API Maker does with it, and a line which says « the same » needs a test which asked both. A program reads the names out of Supabase's own sources, so what is new there is not missed.

**2. Both are asked the same things.** 28 stories ask Supabase and API Maker, and compare the status, the headers, the body and the order of its fields. What Supabase answered is kept : 8,659 answers of Supabase CLI 3.8.0 (Auth 2.200.0, PostgREST 16.8, Realtime 2.194.4, Storage 1.112.34, PostgreSQL 17.12), recorded on 29 December 2026. Every version of API Maker is asked all of it before it is released. An answer which differs stops it, unless the reason is written beside it.

**3. Supabase's own tests run against API Maker**, without a change in them : the ones of `postgrest-js`, `auth-js`, `storage-js`, `functions-js` and `supabase-js` 2.121.0, and the ones of Realtime.

**4. An app made for this.** TeamBoard uses most of Supabase : 14 tables, 26 SQL functions, 44 policies, 4 triggers, 2 views, a second schema, 6 Edge Functions, 2 cron jobs, a database webhook, secrets of Vault, three buckets, seed files, a role of `roles.sql`, the tokens of another sign-in service. Its 191 tests ran on Supabase first, then on API Maker with the same code : the answers are the same. On a Mac on 29 December 2026, on a Linux server of the Internet (Ubuntu 24.04, x64) and on Windows 11 on 16 December 2026.

**5. Real apps.** [Zola](zola.md), [Grida](grida.md), [Atomic CRM](atomic-crm.md) and [Midday](midday.md) ran on both, and so did the calls of three more : ElatoAI, ClassroomIO and BeeCount.

The comparison is part of the open repository (`tools/supabase_compat`). It runs on your computer too, against your own Supabase.

Something answers differently in your app ? [Shadow mode](client.md#shadow-mode) finds it, and we want to know : [{{ am.contact }}](mailto:{{ am.contact }}).

## As data { #data }

This page, and the lists behind it, as files :

- **Every setting, endpoint, operator, method and command of Supabase** : [JSON](/data/supabase_api_surface.json) · [CSV](/data/supabase_api_surface.csv)
- **The tables of this page** : [JSON](/data/supabase_compatibility.json) · [CSV](/data/supabase_compatibility.csv)

The first one has a row for each of the 1,191 lines, with its state : `same`, `local` (only for a program on your own computer, or done by the client), `different` or `absent`. Use them freely, with a link to this page ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). [All our datasets](https://apimaker.dev/datasets).
