---
title: The api_maker Folder and config.toml
description: "The api_maker folder of a Supabase project moved to API Maker: config.toml and its keys, the engine next to the app, engine.json, where data is kept."
keywords: api maker, project mode, config.toml, supabase config, supabase config.jsonc, engine, local socket, engine.json, api_maker folder
---

# The api_maker folder

A project moved from Supabase has an `api_maker/` folder beside `supabase/`. The engine reads its settings there, and keeps what it needs for itself in two folders that are not committed.

!!! abstract "In short"
    - `config.toml` holds the settings ; the [settings of `supabase/`](#supabase-settings) are its defaults.
    - The engine runs next to the app : `npx api-maker dev`, or in the background with `npx api-maker project start`.
    - `.run/engine.json` says where a running engine answers ; `.run/engine.sock` is its local socket.

## The folder

```
my-app/
├── supabase/                     kept as it is
└── api_maker/
    ├── config.toml               the settings of the project
    ├── migrations/               the migrations of Supabase, their SQL as it is
    ├── edge_functions/           the Edge Functions, with _shared (never custom APIs)
    │   └── .env                  their secrets : npx api-maker supabase secrets set (not committed)
    ├── src/                      the items of the project's account as files : its instance, groups,
    │                             WebSocket events… The files are the truth.
    ├── webhooks/                 the database webhooks the engine delivers
    ├── types/database.types.ts   the Database type, as `supabase gen types typescript` writes it
    ├── reports/import.md         what each statement became (and import.json)
    ├── import.lock.json          who owns each written file
    ├── AGENTS.md                 the project for AI assistants
    ├── .gitignore                .run/, data/, .env.secrets, edge_functions/.env
    ├── .env.secrets              passwords the settings name with env(NAME) (not committed)
    ├── .run/                     engine.json, engine.sock, engine.log, the functions' packages (not committed)
    └── data/                     the engine's own store, the keys (Vault's too) and stored files (not committed)
```

## config.toml

```toml
[project]
name = "teamboard"
admin_path = "admin"           # the admin account the project uses

[api]
port = 54321                   # kept from the Supabase project : .env needs no change
panel_port = 54323

[db]
url = "env(SUPABASE_DB_URL)"   # an existing PostgreSQL ; or docker = true

[redis]
url = "env(REDIS_URL)"         # or docker = true

[mail]
port = 54324                   # the mail catcher, with Mailpit's API

[webhooks]
mode = "events"                # the engine delivers the database webhooks ; "database" keeps pg_net
```

| Key | What it does |
|---|---|
| `[project] name` | The name of the project. Default : `project_id` of the Supabase project. |
| `[project] admin_path` | The admin account of the project. Default `admin`. |
| `[api] port`, `panel_port` | The ports of the APIs and of the admin panel, on every address of the machine. A project of the Supabase CLI keeps its ports. |
| `[api] external_url` | The address the APIs are reached at from outside : the links of Auth, the OAuth callbacks, the issuer of the tokens. Default `http://127.0.0.1:<port>`. |
| `[api] schemas`, `extra_search_path`, `max_rows` | As in the settings of Supabase. Default schemas : `public` and `graphql_public`, as Supabase's ; add `pgmq_public` for [Queues](queues.md). `max_rows` is 1,000 where nothing is said, as Supabase's. |
| `[api] aggregates` | `true` turns `sum()`, `avg()` and the others on in `select` ([Sums and groups](rest.md#aggregates)). |
| `[api] prepared_statements` | `true` by default : PostgreSQL parses and plans each statement of `/rest/v1` and `/graphql/v1` once per connection, as PostgREST does, and the reads Auth and Storage make at every request (who is signed in, where a file is). Set `false` when a pooler in transaction mode stands between the engine and the database (PgBouncer, Supavisor on port 6543). `pgrst.db_prepared_statements` in the database wins, as for PostgREST. |
| `[db] url` | The database. Without it, a project of the Supabase CLI uses the CLI's local database (`127.0.0.1:54322`). |
| `[db] docker` | `true`, or `{ image, port, volume }` : PostgreSQL in Docker (the image `supabase/postgres` by default), started by the engine. A fresh database gets what Supabase's own services make (the `auth`, `storage` and `realtime` schemas), then the migrations of `supabase/migrations`, then `supabase/seed.sql`, as `supabase start` does the first time ([what is left out](compatibility.md#not-yet)). |
| `[db] max_connections` | The most connections the APIs open to the database, all together. Default : 4 for each processor of the machine, 10 at least and 40 at most. On a small server, fewer connections use less memory and answer more evenly. Give it more when your requests wait a long time for something else than the processor. |
| `[redis] url`, `[redis] docker` | The Redis of the engine. |
| `[storage] backend`, `folder` | Where the files of Storage are kept : `"folder"` (the default : `api_maker/data/storage`, or `folder`), or `"s3"`. See [Storage](storage.md#where-the-files-are-kept). |
| `[storage.s3]` | `bucket`, `region`, `endpoint`, `access_key_id = "env(…)"`, `secret_access_key = "env(…)"`, `session_token`, `prefix`, `force_path_style` : your own bucket ([Storage](storage.md#your-own-s3-bucket)). |
| `[auth.saml] enabled`, `private_key` | SAML single sign-on ([Auth](auth.md#saml-single-sign-on)). |
| `[mail] port`, `bind` | Where the mail catcher listens. Default : `54324`, on `127.0.0.1` only. |
| `[mail] sending`, `keep_copy`, `[sms] sending` | How the mails and the SMS of Auth go out : [the settings](mail.md#settings). |
| `[auth.hook.<name>]` | `enabled`, `uri`, `secrets` : [a hook of Auth](auth.md#hooks), with Supabase's own keys. |
| `[policies] mode` | `native` : PostgreSQL enforces the policies (the default). |
| `[webhooks] mode` | `events` : the engine delivers the database webhooks from the changes of their tables, and tells each as a WebSocket event (the default of an import which finds them). `database` : they stay triggers, pg_net calls their URL. |
| `[functions.<name>] verify_jwt`, `entrypoint`, `import_map`, `static_files`, `enabled` | As in the settings of Supabase. |
| `[edge_runtime] timeout` | How long an Edge Function may take to answer. Default `"150s"`. |
| `[edge_runtime] run_in` | What the Edge Functions run in : `"automatic"`, `"sandbox"` or `"process"`. It wins over the [Sandbox Settings](/v4/docs/settings/sandboxSettings.html#edge-functions). See [the sandbox of the functions](functions.md#sandbox). |
| `[secrets] env` | The names (with `*`) the Edge Functions, and the code of the account, may read from the environment. |

`env(NAME)` takes a value from the environment, as in Supabase's config. A name which is not set is as if the line were not there. A port or a `true` may come from there too : `port = "env(API_PORT)"`. The values come from these places, each one winning over the ones after it : the process, `supabase/.env.local`, `supabase/.env`, `.env.local`, `.env`, `api_maker/.env.secrets`.

## The settings of supabase/ { #supabase-settings }

The engine reads the settings file which the Supabase CLI reads. Nothing in it changes. A few settings have no effect yet : [the list](compatibility.md#not-yet).

| In `supabase/` | What it is |
|---|---|
| `config.jsonc` | What `supabase init` writes today : JSON with comments. A `config.json` is read the same way |
| `config.toml` | What older versions of the Supabase CLI wrote. It is read when there is no JSON file |

Both hold the same settings under the same names : `"site_url"` in `"auth"` of `config.jsonc` is `site_url` under `[auth]` of `config.toml`. The pages here write `[auth] site_url`, as in `api_maker/config.toml`.

A folder with a `config.json` and a `config.jsonc` is refused, as by the Supabase CLI : keep the one you use.

## The project's account

The engine uses the admin account whose path is `[project] admin_path` (`admin`, made at the first start of a server). At start it reads `api_maker/src/` into that account, then watches the folder : a changed file is read again. A save in the admin panel is written back to the files. Commit `src/` with the app : the files are the truth.

## The engine next to the app

- `npx api-maker dev` runs the engine of the folder in the foreground.
- `npx api-maker project start` runs it in the background ; its log is `.run/engine.log`. `npx api-maker stop` stops it.
- `npx api-maker attach` gives the running engine of the folder, or starts one : the client package does this at its first `createClient`.

A running engine describes itself in `.run/engine.json` (readable by its owner alone) : its process, its version, where its API, admin panel and mail catcher answer, the keys of the project, its local socket and the token the socket takes.

## The local socket

`.run/engine.sock` answers as the API port does, for programs of the same user on the same machine. Its file is readable and writable by its owner alone, a client of another user is refused, and each request carries the token of `engine.json` in `x-am-local-token`. The socket gives no more rights than the port : the API key and the user's JWT still decide the role.

## Without Supabase running

To stop Supabase's local stack and run the app on the engine alone, write `[db] docker = true` in `config.toml`, run `supabase stop`, then `npx api-maker dev` : the engine starts its own PostgreSQL on Supabase's database port, prepares it as above, and answers on Supabase's ports. `npx api-maker supabase status -o env` prints the same names as before.

## Keys

A project of the Supabase CLI keeps the CLI's local keys : the JWT secret, the anon and service role keys, the publishable and secret keys. They are the same on every computer, and public : a server needs [keys of its own](production.md#keys). Tokens of signed-in users are ES256, signed with a key the engine makes once for the project (`data/keys.json`). Tokens signed with the JWT secret are still taken.
