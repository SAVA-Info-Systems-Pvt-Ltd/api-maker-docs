---
title: Atomic CRM on API Maker, an Open Source CRM without Supabase
description: "Atomic CRM, the open source React CRM built on Supabase, runs on API Maker with 2 import lines changed. The commands, its settings, and how it was tested."
keywords: atomic crm self host, self-host atomic crm, atomic crm supabase, open source crm self hosted, react-admin supabase, ra-supabase, marmelab crm, crm mcp server, supabase alternative, api maker
---

# Atomic CRM, a real app moved

[Atomic CRM](https://github.com/marmelab/atomic-crm) is an open source CRM made by Marmelab : contacts, companies, deals, notes and tasks. It is a React app built with react-admin, and it has no server of its own : Supabase does that work. This page shows how it runs on API Maker, with its own code, and how that was checked. The results and the benchmark are on [apimaker.dev/supabase-compatible-projects/atomic-crm](https://apimaker.dev/supabase-compatible-projects/atomic-crm).

!!! abstract "In short"
    - `npx api-maker supabase import --start` moves its project and starts API Maker.
    - 2 import lines of Atomic CRM change, in 1 file, to [use API Maker's client](#swap). If it keeps supabase-js, no line changes.
    - No setting changes on your computer : the address and the key are the same.
    - Its own browser tests pass on API Maker, and so do the calls it makes to Supabase.
    - Use an API Maker newer than 4.8.0 : the [OAuth server](auth.md#oauth-server) of its AI assistants came after it.

<!-- am-video: atomic-crm-on-api-maker -->

## What Atomic CRM uses of Supabase { #uses }

| Part | What Atomic CRM does with it |
|---|---|
| [Database REST](rest.md) | All its data. react-admin's lists, filters, sorting, pages and counts, over tables and views, and a search with `rpc()`. |
| [Auth](auth.md) | Sign-up of the first person, who is the administrator, sign-in with a password, invitations and new passwords by email. Single sign-on with Google Workspace (SAML), when you turn it on. |
| [OAuth server](auth.md#oauth-server) | An AI assistant registers itself, the person signs in and agrees on a page of the CRM, and the assistant gets a token of that person. |
| [Row Level Security](policies.md) | Policies on every table, and on the files. |
| [Storage](storage.md) | The bucket `attachments` : files of notes, pictures of people, logos of companies. |
| [Edge Functions](functions.md) | Six : `users`, `update_password`, `merge_contacts`, `delete_note_attachments`, `postmark` (an email becomes a note) and `mcp` (the door for AI assistants). |

## 1. Start it { #start }

You need Docker and Node.js. In a new folder :

```sh
git clone https://github.com/marmelab/atomic-crm.git
cd atomic-crm
npm install
npm install --no-save {{ am.client_js }}     # API Maker's program ; package.json stays as it is
npx api-maker supabase import --plan         # what it will do ; nothing changes
npx api-maker supabase import --start
npm run dev                                  # Atomic CRM, at http://localhost:5173
```

Does Supabase run already for this project ? Add `--stop-supabase`. [The import report](import-report.md) says what works as on Supabase, and `npx api-maker supabase restore` [goes back](migrate.md).

The first person who signs up is the administrator. The emails of Auth, such as an invitation, are read in the admin panel : none leaves your computer.

## 2. Its settings { #settings }

There is nothing to change on your computer. `.env.development` of Atomic CRM names the address and the key which `supabase start` gives to every project, and API Maker answers there with the same key.

On a server, build the app with your own values, those of `npx api-maker supabase status -o env` :

| Atomic CRM's setting | Value |
|---|---|
| `VITE_SUPABASE_URL` | `API_URL` |
| `VITE_SB_PUBLISHABLE_KEY` | `PUBLISHABLE_KEY` |

Two values of `supabase/functions/.env` are for your server too : `CRM_BASE_URL`, the address of the CRM, and `SB_JWT_ISSUER`, your `API_URL` with `/auth/v1` at its end. [On your own server](production.md) has the rest : keys of your own, HTTPS, mail, backups.

## 3. An AI assistant { #assistant }

Atomic CRM's function `mcp` is an MCP server. Give its address to ChatGPT, Claude or another assistant which speaks MCP :

```
https://<your API Maker>/functions/v1/mcp
```

The assistant finds the OAuth server of the project by itself, and opens the page where the person signs in and agrees. It then sees what that person may see : the policies of the database decide.

## 4. Add to it { #add }

The CRM keeps its calls. Beside them, the project can hold what Supabase has no place for, as files in `api_maker/src` ([items as files](../ai/items-as-files.md)). Each of these was tried on this project :

- **Another database** : an instance of MySQL, MariaDB or MongoDB, and its tables have REST APIs. A new instance is closed until a group names it : add its name to `instanceNames` in `src/groups/service_role/service_role.yaml`.
- **API Maker's own REST API for the CRM's tables**, as the signed-in person : `x-supabase-authorization` carries the token, and [the policies](policies.md) decide the rows.
- **Cached answers** : `enableCaching: true` in the settings of a table keeps the answers of that API in Redis, and every write of the CRM drops them ([automatic caching](../features/automatic-caching.md)).
- **An API of your own**, in TypeScript, which reads PostgreSQL and MySQL together, and **a hook** which cleans a row before it is saved.

## The 2 import lines { #swap }

To use API Maker's client in the place of supabase-js, 2 import lines of one file change, and the dependency in `package.json`. supabase-js can also stay, as in the commands above : then no line changes.

```ts
// src/components/atomic-crm/providers/supabase/supabase.ts
// Before
import type { SupabaseClient } from "@supabase/supabase-js";
import { createClient } from "@supabase/supabase-js";
// After
import type { SupabaseClient } from "@sava-info-systems/api-maker-client";
import { createClient } from "@sava-info-systems/api-maker-client";
```

## How it was checked { #tests }

Each check ran on Supabase CLI 2.122.0 first, the version Atomic CRM names, then on API Maker, with the same code :

- **Atomic CRM's own browser tests**, on a desktop and on a phone : sign-up, the first steps, contacts, a contact made from a deal, tasks, tags, the search.
- **The calls it makes to Supabase** : accounts, invitations, the queries of react-admin, the search, files, the six functions, and an assistant from its registration to a change in the CRM. Each answer of Supabase was recorded, then compared with API Maker's.
- **The same browser tests, and its unit tests, with API Maker's client** in the place of supabase-js.
- **Its screens under load**, Supabase then API Maker, each alone on one virtual machine of 2 vCPUs and 4 GB.

One answer differs on purpose : on your computer API Maker says that sign-in by phone is on, since its panel shows the text messages.

The numbers of each are on [apimaker.dev/supabase-compatible-projects/atomic-crm](https://apimaker.dev/supabase-compatible-projects/atomic-crm).

## Next { #next }

- [Move a project of your computer](migrate.md)
- [On your own server](production.md)
- [Edge Functions](functions.md)
- [Compatibility](compatibility.md)
