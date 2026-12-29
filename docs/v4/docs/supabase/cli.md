---
title: Supabase CLI Commands on API Maker
description: "Put npx api-maker in front of a Supabase CLI command: status, gen types, migration, functions, secrets. And import, restore, storage pull and doctor."
keywords: supabase cli alternative, npx api-maker, supabase status, supabase gen types, supabase migration, supabase functions, supabase secrets, doctor, api maker cli
---

# The command line

To run a command of the Supabase CLI on API Maker, **put `npx api-maker` in front of it** : `supabase status -o env` becomes `npx api-maker supabase status -o env`. The names and the outputs are Supabase's. The commands are part of the engine itself, so every language gets the same ones.

!!! abstract "In short"
    - `npx api-maker dev`, `status`, `attach`, `stop`, `logs`, `doctor` : the engine of the project.
    - `npx api-maker supabase …` : the commands made for Supabase projects, with Supabase's names and outputs.
    - `--dir=<folder>` names the api_maker folder ; by default `./api_maker`.

## A day of work { #day }

The commands you know, with `npx api-maker` in front. The times are from our Mac, with a small project of 6 tables.

**Start.** The engine was ready in half a second. When PostgreSQL and Redis were stopped too, it took a second and a half :

```sh
npx api-maker dev
npx api-maker supabase status -o env      # API_URL, PUBLISHABLE_KEY, DB_URL, MAILPIT_URL …
```

**Change a table.** Write the SQL into the new file, run it, and write the types your editor uses again :

```sh
npx api-maker supabase migration new add_priority     # supabase/migrations/<time>_add_priority.sql
npx api-maker supabase migration up
npx api-maker supabase gen types typescript > src/database.types.ts
```

**Add a function**, and give it its key. A saved file is what the next call runs :

```sh
npx api-maker supabase functions new page-price
npx api-maker supabase secrets set SHOP_API_KEY=…
```

**Test, before you push.** The pgTAP tests of `supabase/tests` run in under a second here :

```sh
npx api-maker supabase test db       # Files=1, Tests=2 … Result: PASS
```

**Something is wrong ?** These two say what :

```sh
npx api-maker doctor                 # the database, Redis, the ports, the functions, mails and SMS
npx api-maker logs                   # the end of the engine's log
```

**Start over.** The database is made again from your migrations and your seed. What it held is gone :

```sh
npx api-maker supabase db reset
```

The move itself is two commands, one there and one back :

--8<-- "docs/v4/common/screens/sb-move-film.html"

## API Maker's own verbs

| Command | What it does |
|---|---|
| `npx api-maker project init` | Writes `api_maker/` : `config.toml`, `.gitignore`, `AGENTS.md`. `--force` writes them again. |
| `npx api-maker dev` | Runs the engine of the project in the foreground. |
| `npx api-maker project start` | Runs it in the background (log : `.run/engine.log`) and waits until it answers. |
| `npx api-maker attach` | The running engine of the folder, else one started. `--json` prints `engine.json`. |
| `npx api-maker stop` | Stops it. |
| `npx api-maker status` | URLs, keys, the process and the socket, with API Maker's names. `-o env` or `-o json`. |
| `npx api-maker logs` | The end of the engine's log. `--lines=200`. |
| `npx api-maker doctor` | The folder, the database (`wal_level`), Redis, the ports, what the functions run in (Docker or Deno), how mails and SMS go out. |
| `npx api-maker hook new send-email` | Writes the Edge Function which sends the mails of Auth with your own provider, and turns its hook on. `--provider=resend`, `sendgrid`, `postmark`, `smtp` or `http`. See [Mail and SMS](mail.md#production). |
| `npx api-maker hook new send-sms` | The same for SMS. `--provider=twilio`, `messagebird`, `vonage`, `textlocal` or `http`. |
| `npx api-maker hook list` | The [hooks of Auth](auth.md#hooks) which are on, and why one can not be called. |

`AM_ENGINE_PATH=<api_maker_be>` runs another engine program than the one of the package.

## Supabase verbs

| Supabase CLI | API Maker |
|---|---|
| | `npx api-maker supabase import` : the whole move : a restore point, Supabase's containers stopped, `api_maker/` written from `supabase/`, API Maker's own copy of the database, the files of Storage, `api_maker/` on a branch, the engine started. `--plan` says what it would do. `--convert-only` only writes `api_maker/` ; `--dry-run` prints its report and writes nothing. `npx api-maker supabase migrate` is the same command. See [Move a project, and go back](migrate.md). |
| | `npx api-maker supabase restore` : back to a restore point : the code at its commit, `api_maker/` moved away, Supabase's database put back from its archive (`--database`). `--list`, `--delete=<id>`. |
| `supabase init` | `npx api-maker supabase init` : `init`, then `api_maker/` written from `supabase/` (`import --convert-only`). |
| `supabase start`, `stop` | `npx api-maker supabase start`, `stop` : the engine, in the background. |
| `supabase status` (`-o env`, `-o json`) | `npx api-maker supabase status`, with the same names : `API_URL`, `REST_URL`, `FUNCTIONS_URL`, `DB_URL`, `MAILPIT_URL`, `ANON_KEY`, `SERVICE_ROLE_KEY`, `PUBLISHABLE_KEY`, `SECRET_KEY`, `JWT_SECRET`, `GRAPHQL_URL`, `STORAGE_S3_URL`, `S3_PROTOCOL_ACCESS_KEY_ID`, `S3_PROTOCOL_ACCESS_KEY_SECRET`, `S3_PROTOCOL_REGION`. |
| `supabase gen types typescript` | `npx api-maker supabase gen types typescript --schema public,reporting` : the same file, byte for byte. |
| `supabase migration new <name>` | `npx api-maker supabase migration new <name>` : `supabase/migrations/<time>_<name>.sql`. |
| `supabase migration list` | `npx api-maker supabase migration list` : the files, and the versions the database ran. |
| `supabase migration up` | `npx api-maker supabase migration up` : the new migrations, each in a transaction, written in Supabase's history. One which is older than the last one the database ran is applied too, and named. |
| `supabase migration down`, `repair`, `fetch` | `npx api-maker supabase migration down`, `repair`, `fetch` : the last ones undone, the history mended, the files written again from the history. |
| `supabase db push` (`--include-all`, `--include-seed`, `--dry-run`) | `npx api-maker supabase db push` : the new migrations, on the database of the project, or on the one of `--db-url`. |
| `supabase db query` | `npx api-maker supabase db query "select …"` : one statement and its answer, as a table, JSON or CSV. |
| `supabase db reset` (`--no-seed`) | `npx api-maker supabase db reset` : the database made again from the migrations and the seed. What it held is gone, the files of Storage too. Only for the database API Maker runs in Docker for this folder : never one of `[db] url`. |
| `supabase test db` | `npx api-maker supabase test db` : the pgTAP tests of `supabase/tests`, run by `pg_prove` in Docker. Files or folders after it run only those ; `--db-url` names another database. |
| `supabase test new <name>` | `npx api-maker supabase test new <name>` : `supabase/tests/<name>_test.sql`. |
| `supabase functions new <name>` | `npx api-maker supabase functions new <name>`. |
| `supabase functions serve` | `npx api-maker supabase functions serve` : the engine serves every function. |
| `supabase functions deploy`, `download`, `delete` | The same words, for the functions this project serves (`api_maker/edge_functions`) : not for a project at supabase.com. |
| `supabase seed buckets` | `npx api-maker supabase seed buckets` : the buckets of the settings, with their files. |
| `supabase storage ls`, `cp`, `mv`, `rm` | `npx api-maker supabase storage ls ss:///avatars` : the files of the project's buckets. |
| `supabase gen signing-key`, `gen bearer-jwt` | `npx api-maker supabase gen signing-key`, `gen bearer-jwt` : a key of your own, a token for a test. |
| `supabase db diff`, `pull`, `dump`, `lint`, `advisors` ; `migration squash` ; `inspect db …`, `inspect report` ; `gen types --lang=go`, `python`, `swift` ; `config validate`, `convert` ; `issues` | The same words after `npx api-maker supabase`. Supabase's own command line does the work, if your project or your computer has it. It is told where the database of this project is. |
| | `npx api-maker supabase functions list` : each function, its file and `verify_jwt`. |
| `supabase secrets set NAME=VALUE …` (`--env-file`) | `npx api-maker supabase secrets set` : the secrets of the Edge Functions, in `api_maker/edge_functions/.env` (its owner's only, never committed). Read within seconds. Names which start with `SUPABASE_` are skipped, as Supabase skips them. |
| `supabase secrets list`, `unset` | `npx api-maker supabase secrets list` (`-o json`) : each name with a SHA-256 digest of its value ; `unset NAME …`. |
| | `npx api-maker supabase storage pull --from <url>` : the files of Storage, from the Supabase project, kept under the versions of their rows (the database came with the rows only). `--key`, `--bucket`, `--dry-run`, `--force`, `--parallel`. See [Storage](storage.md#bring-the-files-of-your-supabase-project). |
| | `npx api-maker supabase doctor` : what `doctor` checks, and Supabase's schemas in the database. |

`npx api-maker supabase --help` lists them. A verb API Maker does not have answers so, and says where to look.

## What doctor finds

| Finding | Fix |
|---|---|
| `config.toml` is missing | `npx api-maker project init` |
| The database does not answer | `[db] url` of `config.toml`, or `SUPABASE_DB_URL` |
| `wal_level` is not `logical` | `ALTER SYSTEM SET wal_level = logical`, then restart PostgreSQL : Realtime reads the changes of the database |
| A port is taken by another program | Stop it (`supabase stop`), or change the port in `config.toml` |
| The functions run in a sandbox of Docker, which does not answer | `run_in = "sandbox"` of `config.toml` wants Docker : start it, or say `"automatic"`. See [the sandbox of the functions](functions.md#sandbox) |
| Deno can not be used | `AM_DENO_PATH` names no Deno : set it to the program of a Deno 2, or unset it. The engine then [brings its own](functions.md#deno-program) |
| The mails, or the SMS, go nowhere | The project is on the Internet, and has no provider : `npx api-maker hook new send-email` ([Mail and SMS](mail.md#production)) |
| A hook of Auth can not be called | Its secret is not on this machine : `npx api-maker hook new send-email` makes it. Or its address is wrong |
| The function `send-email` (or `send-sms`) has no value for a name | A key of your provider is not on this machine : `npx api-maker supabase secrets set NAME=VALUE` ([Mail and SMS](mail.md#production)) |
| The files of Storage can not be kept | `[storage]` and `[storage.s3]` of `config.toml` : the bucket, its address and its keys ([Storage](storage.md#your-own-s3-bucket)) |
| Redis does not answer | Start it : `docker run -d -p 127.0.0.1:6379:6379 redis:7-alpine` |
| The secrets of Vault can not be read | They were written with another key. Bring `api_maker/data/vault_root.key` of that database back, or set each secret again with `vault.update_secret()` |
| Supabase's schemas are missing | Use the image `supabase/postgres`, or a database a Supabase project made |

Exit codes : `0` done, `1` a check found problems, `2` the command could not be done.
