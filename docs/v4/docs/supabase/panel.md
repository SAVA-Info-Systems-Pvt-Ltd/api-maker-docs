---
title: "A Supabase Studio Alternative: The Admin Panel"
description: "The Supabase section of API Maker's admin panel: users, buckets, policies, Edge Functions, realtime, queues, GraphQL, mails, webhooks and the import report."
keywords: supabase admin panel, supabase admin ui, supabase self hosted dashboard, supabase studio alternative, api maker admin panel, supabase dashboard, api maker supabase section
---

# The Supabase section of the panel

What Supabase Studio shows, the admin panel of API Maker shows in its Supabase section : users, buckets, policies, functions, queues, mails, webhooks. The panel of the project's account (`[project] admin_path`) has one tile for it on its dashboard, **Supabase**, which opens the pages of the project.

!!! abstract "In short"
    - One tile, only on the dashboard of the project's account.
    - Its pages show what the project has. Queues and GraphQL are turned on there too.
    - Edge Functions are shown there, never in the list of custom APIs.

## Open it { #open }

```sh
npx api-maker dev                  # the engine, and the panel with it
npx api-maker supabase status      # the addresses and the keys
```

The panel is at `http://127.0.0.1:54323`, the port of Supabase Studio. Sign in as the admin of the project, then open the tile **Supabase**. On a server, reach it [through SSH or HTTPS](production.md#7-https).

--8<-- "docs/v4/common/screens/sb-overview.html"

## The pages { #pages }

| Page | What it shows |
|---|---|
| Overview | The addresses and the keys (the secret ones in part), the database, how policies and webhooks run. |
| Auth | How people sign in (providers, SAML, passkeys) ; the users : search, remove. |
| Storage | The buckets, their files and size, where the files are kept (a folder, or your S3 bucket), image transformations, resumable uploads, the S3 protocol and its keys. |
| Edge Functions | Each function, its file, `verify_jwt`, its address. Whether it runs, why it does not start, and the last lines it wrote. Where they run : [their sandbox](functions.md#sandbox), or the server itself, with a link to its settings. |
| Realtime | The tables which send their changes, the channels and their clients. |
| Secrets | The secrets of the functions : names, where each comes from, a digest of the value. Read only. |
| Mail and SMS | How the mails and SMS of Auth go out, a test of each, and the messages the catcher keeps. With API Maker Enterprise, SMTP too ([Mail and SMS](mail.md)). |
| Import report | The report of the last import : the score, the mails and SMS, each statement, *Needs a look* first. |
| Policies | Row level security of each table, and its policies, as PostgreSQL holds them. |
| Webhooks | The database webhooks, where each sends, and the last deliveries. |
| Shadow mode | The differences seen while Supabase still answers ([The client package](client.md#shadow-mode)). |
| GraphQL | Whether pg_graphql is on (and a button which turns it on), the address of `/graphql/v1`, a query run as the anon key or the secret key ([GraphQL](graphql.md)). |
| Queues | pgmq and the queues : make one, empty it, drop it ; send, read, archive and delete messages ; expose the queues to apps ([Queues](queues.md)). |

The page **Secret Management** of the account shows the same secrets as a read-only card beside the account's own secrets.

## What people open most { #most }

**Users** : who signed up, how, and when they came last.

--8<-- "docs/v4/common/screens/sb-auth.html"

**Edge Functions** : their addresses, who may call them, and the last lines they wrote.

--8<-- "docs/v4/common/screens/sb-functions.html"

**Policies** : who may see which row, as the database holds it now.

--8<-- "docs/v4/common/screens/sb-policies.html"

**Queues** : what waits, and how often a worker took it.

--8<-- "docs/v4/common/screens/sb-queues.html"

**Webhooks** : each delivery to another program, with the answer it got.

--8<-- "docs/v4/common/screens/sb-webhooks.html"

**Import report** : what became of each table, policy and function on the day of the move.

--8<-- "docs/v4/common/screens/sb-report.html"

## Beside the Supabase section { #beside }

The rest of the panel works for the project too : the [table designer](/v4/docs/schema/table-designer.html) for your tables, [API Testing](/v4/docs/features/developer-tools.html#api-testing-page) for your calls, the [log explorer](/v4/docs/logs/logs-and-dashboards.html#log-explorer) for what was asked.
