---
title: "Supabase Compatible: What API Maker Answers Today"
description: "Which parts of Supabase work on API Maker, what is not done yet, and how it is checked: 191 tests which ran on Supabase itself first."
keywords: supabase compatible, supabase compatibility, supabase alternative, drop-in replacement, postgrest, gotrue, realtime, storage, edge functions, api maker
---

# Compatibility with Supabase

What of Supabase API Maker answers today, how it is checked, and what is not done yet.

!!! abstract "In short"
    - Database REST, RPC, Auth, Storage, Realtime, Edge Functions, GraphQL and Queues answer as Supabase answers.
    - Row Level Security, triggers, cron jobs, Vault and database webhooks work in PostgreSQL, as on Supabase.
    - OAuth, ID tokens, SAML, passkeys, image transformations, resumable uploads and the S3 protocol are done.
    - The files of Storage are kept in a folder or in your own S3 bucket.
    - PostgreSQL only : the tables stay in the project's PostgreSQL.
    - Edge Functions run in real Deno, in a sandbox of the project. Mails and SMS go out with your own provider, through Supabase's own hooks.
    - Not there : a phone as the second factor, CAPTCHA, branching, the Management API. [The whole list](#not-yet).

## What works { #works }

| Supabase | API Maker | State |
|---|---|---|
| Database REST (PostgREST) | `/rest/v1` | Done |
| Aggregates (`sum()`, `avg()`, groups) | `select` of `/rest/v1` ([Sums and groups](rest.md#aggregates)) | Done |
| RPC (SQL functions) | `/rest/v1/rpc` | Done |
| The OpenAPI document | `/rest/v1/`, with what the role of the key may use ([Database REST](rest.md#openapi)) | Done |
| Row Level Security | Enforced by PostgreSQL for every request | Done |
| Views, triggers, SQL functions | Stay in PostgreSQL | Done |
| The settings file | `supabase/config.jsonc` or `supabase/config.toml`, with `env(NAME)` and the `.env` files ([The settings](project-mode.md#supabase-settings)) | Done |
| Generated types | `npx api-maker supabase gen types typescript` | Done |
| The database made again, its tests | `npx api-maker supabase db reset` and `supabase test db` (pgTAP) ([The command line](cli.md)) | Done |
| Email and password, magic links, email codes | `/auth/v1` | Done |
| Phone sign-in | `/auth/v1`, the SMS [by your own provider](mail.md#production). On your computer, any number | Done |
| Anonymous sign-ins, MFA with TOTP | `/auth/v1` | Done |
| OAuth providers | `authorize` and `callback`, PKCE and implicit flows, account linking | Done |
| Auth hooks | All seven, `pg-functions://` and `https://` ([Hooks](auth.md#hooks)) | Done |
| Sign in with an ID token | Apple, Google, Azure, Facebook, Keycloak, Kakao | Done |
| SAML single sign-on | `/sso`, the ACS, the metadata, the admin API | Done |
| Passkeys, MFA with WebAuthn | `/passkeys`, `factors` | Done |
| Auth mails | [Your own provider](mail.md#production) : Resend, SendGrid, Postmark, any SMTP server. On your computer, a mail catcher with Mailpit's API | Done |
| Storage, public buckets, signed URLs, signed uploads | `/storage/v1`, the files in a folder or your own S3 bucket | Done |
| The files of a Supabase project | `npx api-maker supabase storage pull` ([Storage](storage.md#bring-the-files-of-your-supabase-project)) | Done |
| Image transformations, resumable uploads (TUS), S3 protocol | `/render/image`, `/upload/resumable`, `/storage/v1/s3` | Done |
| Realtime database changes | Logical replication, with Supabase Realtime's own SQL ; WebSocket events of the account too | Done |
| Broadcast, presence, private channels | `/realtime/v1`, across the processes of an installation | Done |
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

## What is not done yet { #not-yet }

| Part | What is not there |
|---|---|
| Database REST | `.explain()`, `.geojson()` |
| Auth | A phone as the second factor, codes by WhatsApp, Web3 wallets, sign-in with X (Twitter), CAPTCHA. Encrypted SAML assertions (signed ones are read) |
| Settings of Auth | `[auth.rate_limit]`, `[auth.sessions]`, `[auth.captcha]`, `password_requirements`, `secure_password_change`, `require_current_password` and `jwt_issuer` are not read. [What to do](auth.md#not-there) |
| Mails of Auth | The small mail server supabase.com has for tests. [Your own provider](mail.md#production) sends every mail |
| Storage | `listV2()`, analytics buckets, vector buckets |
| Realtime | The replay of old broadcasts |
| Edge Functions | `Deno.openKv` and `Deno.cron`. [The import report](import-report.md) names the functions which use them |
| Platform | Branching, the Management API, the services of supabase.com around the project |

## How it is checked { #checked }

TeamBoard is a Supabase app made for this : teams, projects, tasks, comments, labels, files, live updates. It uses most of Supabase : 14 tables, 26 SQL functions, 44 policies, 4 triggers, 2 views, a second schema, 6 Edge Functions, 2 cron jobs, a database webhook, secrets of Vault, three buckets, seed files, a role of `roles.sql`, the tokens of another sign-in service. Its settings are in `config.jsonc`, the file `supabase init` writes today.

1. Its 191 tests ran against Supabase itself : CLI 3.6.0, supabase-js 2.120.0, Postgres 17.12, GoTrue 2.199.0, PostgREST 16.7, Realtime 2.190.3, Storage 1.106.5. The answers of 184 of them were kept. The other 7 check that what `config.jsonc` says is what is served. 35 send tokens which REST, Auth, Storage and the functions must refuse : their words were kept too.
2. Supabase was stopped. The same tests ran on API Maker, with the same code.
3. The answers are the same on a Mac, on a Linux server of the Internet (Ubuntu 24.04, x64 : all 191, twice) and on Windows 11 (the engine for x64 : all 191). The 143 tests of the suite before 16 December passed on Linux ARM64 too. Last run : 16 December 2026.

The import of the same app names 178 of 178 objects as working as on Supabase.

Real apps are checked the same way, against the Supabase of their day. The newest one, [Zola](zola.md), ran on Supabase CLI 3.8.0 first (28 December 2026 : GoTrue 2.200.0, PostgREST 16.8, Realtime 2.194.4, Storage 1.112.34). Beside its own tests, 405 steps of sign-ins and 525 requests for files were recorded there, and API Maker answers each of them the same way.

Something answers differently in your app ? [Shadow mode](client.md#shadow-mode) finds it, and we want to know : [{{ am.contact }}](mailto:{{ am.contact }}).
