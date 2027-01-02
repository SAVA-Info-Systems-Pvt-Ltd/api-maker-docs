---
title: Midday on API Maker, a Real Supabase App Moved
description: "Midday, an open source finance app built on Supabase, runs on API Maker with its own code. Its project, the move, its settings, and how it was tested."
keywords: midday self host, self-host midday, midday supabase, midday-ai, supabase app migration example, drizzle supabase migration, supabase-js self hosted, supabase alternative, api maker
---

# Midday, a real app moved

[Midday](https://github.com/midday-ai/midday) is an open source app for the finances of freelancers and small companies : invoices, time tracking, receipts and a Vault for files. It is built with Next.js, Bun and Supabase. This page shows how it was moved to API Maker, with its own code, and how the move was checked. The results and the benchmark are on [apimaker.dev/supabase-compatible-projects/midday](https://apimaker.dev/supabase-compatible-projects/midday).

!!! abstract "In short"
    - Midday's repository has no `supabase/` folder : its database lived on supabase.com. Its schema was written as migrations first, from its Drizzle code and from the migrations its history keeps.
    - `npx api-maker supabase import` moved the project.
    - One line of Midday changed : its dashboard named a supabase.co address for resumable uploads.
    - Midday's own tests, the end-to-end tests of its API, and the calls it makes to Supabase passed on API Maker.

<!-- am-video: midday-on-api-maker -->

## What Midday uses of Supabase { #uses }

Midday reads and writes most of its data with Drizzle, straight from PostgreSQL. What it asks of Supabase is the rest :

| Part | What Midday does with it |
|---|---|
| [Auth](auth.md) | Sign-in by a 6-digit code sent by email (`signInWithOtp`, `verifyOtp`), Google, Apple, Microsoft and GitHub with PKCE, TOTP as a second factor, sessions in cookies with `@supabase/ssr`, `getClaims()`. |
| Tokens in its API | Its API checks each token with the JWKS of Auth (`/auth/v1/.well-known/jwks.json`, ES256 keys). |
| [Database REST](rest.md) | A few supabase-js queries : embedded relations, upserts, rows given back after a change. |
| [Row Level Security](policies.md) | Policies on every table of a team, through `private.get_teams_for_authenticated_user()`. |
| [Storage](storage.md) | The buckets `vault` (private), `avatars` and `apps` (public), resumable uploads from the browser (TUS), signed links, a trigger on `storage.objects` which lists each file of the Vault. |
| [Realtime](realtime.md) | Changes of transactions, inbox, documents, customers, activities and insights, filtered by team or by person. |

## 1. Write the project down { #project }

An app on supabase.com may keep its schema only there. Midday keeps it in Drizzle (`packages/db/src/schema.ts`), and its old migrations stay in its Git history. Its `supabase/` folder was made from both :

1. `supabase init`, then the settings Midday needs in `supabase/config.toml` : the URL of its dashboard (`site_url`, `additional_redirect_urls`), sign-in by email code (`otp_length = 6`), TOTP, the OAuth providers, the buckets.
2. `drizzle-kit export` writes the tables, indexes and policies of the Drizzle schema as SQL. Two things to fix in it :
    - The column names : Drizzle's `casing: "snake_case"` is not applied by `export`. Write them in snake case, as the app reads them.
    - The policies : Drizzle knows their names, not always their rules. Take the rules from the old migrations.
3. The SQL functions and triggers the app calls (`global_search`, `generate_inbox`, the trigger on `auth.users` which makes the row of `public.users`…), from the old migrations.
4. `supabase start`, then the app's own tests, until it works on Supabase.

Check the project on Supabase first : then any difference after the move is the move's.

## 2. Move { #move }

In the folder of the project :

```sh
npm install {{ am.client_js }}
npx api-maker supabase import --plan     # what it will do ; nothing changes
npx api-maker supabase import --stop-supabase --start
npx api-maker supabase status -o env     # the URL and the keys for Midday's settings
```

[The import report](import-report.md) says what works as on Supabase.

## 3. Midday's settings { #settings }

Midday reads five settings of Supabase. Each takes a value of `npx api-maker supabase status -o env` :

| Midday's setting | Where | Value |
|---|---|---|
| `NEXT_PUBLIC_SUPABASE_URL` | dashboard | `API_URL` |
| `NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY` | dashboard | `PUBLISHABLE_KEY` |
| `SUPABASE_URL` | dashboard, API, jobs | `API_URL` |
| `SUPABASE_SECRET_KEY` | dashboard, API, jobs | `SECRET_KEY` |
| `SUPABASE_JWT_SECRET` | API | leave it empty : the API then checks tokens with the JWKS of Auth |

`DATABASE_PRIMARY_URL` and the other database URLs of Midday take `DB_URL`. Everything else stays as it is : its Redis, its mail provider, its banking providers.

!!! note "New people see a waiting list"
    Midday's own service takes nobody new since 20 April 2026, and its newest code knows that day : whoever signed up later reads « You're on the waitlist », on your server too. Set `NEW_USER_CUTOFF` in `apps/dashboard/src/utils/new-user-gate.ts` to a day far away. API Maker Cloud makes this change on the way into the build, lists it, and lets you switch it off.

## 4. The line which changed { #change }

The dashboard sent resumable uploads to an address of supabase.co, so it could only reach hosted Supabase. It now takes the URL of its settings, which is the same address on Supabase :

```ts
// apps/dashboard/src/utils/upload.ts
// Before
endpoint: `https://${process.env.NEXT_PUBLIC_SUPABASE_ID}.supabase.co/storage/v1/upload/resumable`,
// After
endpoint: `${process.env.NEXT_PUBLIC_SUPABASE_URL}/storage/v1/upload/resumable`,
```

## How it was checked { #tests }

Each check ran on Supabase CLI 3.6.0 first, then on API Maker, with the same code :

- **Midday's own tests**, with its database tests on : the database of the move gets Midday's test schema (`drizzle-kit push`), then `bun test` in every package.
- **The end-to-end tests of its API** : Midday's API runs against API Maker, with a team and an API key made through its own routes, and files uploaded as its dashboard uploads them.
- **The calls Midday makes to Supabase** : sign-in by code, OAuth, TOTP, the queries of its dashboard and its jobs, Storage with TUS, Realtime. Each answer of Supabase was recorded, then compared with API Maker's.
- **The dashboard in a browser** : a sign-in with an email code, the onboarding, a PDF into the Vault, its card updated live.
- **The same calls under load**, Supabase then API Maker alone on one virtual machine of 2 vCPUs and 4 GB.

The numbers of each are on [apimaker.dev/supabase-compatible-projects/midday](https://apimaker.dev/supabase-compatible-projects/midday).

## Next { #next }

- [Move a project of your computer](migrate.md)
- [Move a project of supabase.com](hosted.md)
- [On your own server](production.md)
- [Compatibility](compatibility.md)
