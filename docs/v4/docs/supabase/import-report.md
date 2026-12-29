---
title: The Supabase Import Report
description: What npx api-maker supabase import writes, what each statement of your Supabase migrations became, the score on top, the lock file and the dry run.
keywords: supabase import, import report, migrations, compatibility, api maker, import.lock.json
---

# The import report

`npx api-maker supabase import` reads `supabase/` and writes `api_maker/`, inside the [whole move](migrate.md) ; `--convert-only` writes `api_maker/` and changes nothing else. `api_maker/reports/import.md` says what each statement of the migrations became ; `import.json` says the same for programs.

!!! abstract "In short"
    - Every statement of the migrations and of `seed.sql` is read and named : tables, policies, cron jobs, webhooks, buckets, Vault secrets…
    - The score on top is the share that works as it did on Supabase.
    - It says how the mails and SMS of Auth go out from now on, and what is left for you to set.
    - A file you changed stays yours : the importer writes its own version beside it.

## What is written

| File | From |
|---|---|
| `migrations/<version>_<name>.sql` | Each migration, its SQL as it is : applied with Supabase's history, never an API Maker migration script. |
| `edge_functions/<name>/`, `edge_functions/_shared/` | The Edge Functions and what they share, with `deno.json`, import maps, `deno.lock` and `.npmrc`. Never custom APIs. Their `.env` stays in `supabase/functions/`. |
| `src/instances/supabase/`, `src/groups/<role>/` | The database of the project as an instance of the account (each request runs as its caller's role), and a group per role. |
| `src/web_socket_events/` | A WebSocket event per table of the realtime publication (`supabase/realtime/<schema>/<table>`), and per database webhook (`supabase/webhooks/<name>`). |
| `webhooks/<name>.json` | The webhooks of Supabase's Dashboard, which the engine delivers : it disables their triggers at its start, and `[webhooks] mode = "database"` enables them again. |
| `types/database.types.ts` | The `Database` type, when the database answers. |
| `config.toml` | When there is none : the name and the ports of your Supabase project, and `[webhooks] mode = "events"` when the migrations have database webhooks. |
| `.gitignore`, `AGENTS.md` | The folder's own. |
| `reports/import.md`, `reports/import.json` | The report. |
| `import.lock.json` | Who owns each file. |

## What each statement becomes

| Status | What it means |
|---|---|
| Served | The engine answers it : a table or a view on `/rest/v1`, a function on `/rest/v1/rpc`, a policy enforced by PostgreSQL, a bucket on `/storage/v1`, a table of the realtime publication on `/realtime/v1`. |
| Kept | It stays in PostgreSQL and works there : triggers, cron jobs (pg_cron), Vault secrets, database webhooks (pg_net, with `[webhooks] mode = "database"`), data. |
| Needs a look | Something a person decides : a role made in this database only, an Edge Function which needs something of you (another program with `Deno.Command`, a model of your own with `Supabase.ai`) or which uses what is not there (`Deno.openKv`, `Deno.cron`). The report says why, and what to do. |

The settings of `supabase/` are read one by one too. One which does nothing here is named, with what to do instead : nothing is left out in silence. `npx api-maker doctor` and the page **Import report** of the panel name them later too, and what your app asked for meanwhile which API Maker does not do.

The values of Vault secrets are never written in the report.

## Mails, SMS and hooks { #auth }

The mails and the SMS of Auth go out with your own provider. The report has a part for it :

- the hooks your project has already : they are called as on Supabase ;
- the provider your settings name (`[auth.sms.twilio]`, `[auth.email.smtp]`), and the command which writes its function ;
- what to set before people use the app on the Internet. On your computer, nothing has to be set.

[Mail and SMS](mail.md) has every step.

## Who owns a file

`import.lock.json` keeps, for each file the importer wrote, where it came from and the hash of what was written. A run of the importer writes a file again only when it is still what the importer wrote. A file you changed is yours : the importer writes its version beside it (`<file>.import`) and the report says so.

## Dry run

`npx api-maker supabase import --dry-run` prints the report and writes nothing : no restore point, no database.
