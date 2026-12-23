---
title: Supabase Edge Functions on Your Own Server
description: "/functions/v1 of API Maker runs the Edge Functions of a Supabase project in Deno, on your server: npm and jsr packages, streaming, WebSockets, secrets."
keywords: supabase edge functions self hosted, supabase edge functions alternative, functions v1, deno, deno.serve, npm, jsr, websocket, streaming, verify_jwt, edge function limits, api maker
---

# Edge Functions

`/functions/v1/<name>` runs the Edge Functions of the project : the ones the importer wrote into `api_maker/edge_functions/`, else the files of `supabase/functions/`. They run in [Deno](https://deno.com), as on Supabase, and the files stay as they are. supabase-js's `functions.invoke()` works unchanged.

Edge Functions are not custom APIs : they never show in the list of custom APIs. The page **Edge Functions** of the panel's [Supabase section](panel.md) lists them. New logic of the server may also be a [custom API](/v4/docs/apis-all/custom-apis/user-created-custom-api.html) of API Maker, in TypeScript or JavaScript.

!!! abstract "In short"
    - Real Deno. You install nothing : the engine brings it.
    - `npm:`, `jsr:` and `https:` packages, `deno.json` and import maps, streaming answers, WebSockets, background tasks.
    - Each function is a process of its own. One which breaks takes no other one with it.
    - `verify_jwt` of each function is checked as Supabase's gateway checks it.

## What a function may use { #deno }

| In the Edge Function | On API Maker |
|---|---|
| `Deno.serve(handler)`, `export default { fetch }`, the `serve` of the old standard library | Served at `/functions/v1/<name>` |
| A server of `node:http`, such as Express | Served the same way |
| `npm:pkg@1`, `jsr:@scope/pkg`, `https://esm.sh/pkg` | Deno fetches them when the engine starts, and at the first call which needs a new one |
| `deno.json`, `import_map.json`, `[functions.<name>] import_map` | Read as on Supabase. A `deno.json` of your app does not change the functions |
| `../_shared/x.ts` | Imported as it is |
| A streaming answer, server-sent events | Sent on piece by piece |
| `Deno.upgradeWebSocket` | Works. The function goes on while a socket is open |
| `EdgeRuntime.waitUntil(task)` | The task goes on after the answer |
| `beforeunload` | Told before a function ends |
| `static_files` of `[functions.<name>]`, files beside the code | Read with `Deno.readFile` |
| Files in `/tmp` | Written and read |
| Web Workers | Work. On supabase.com they do not |
| `Deno.env.get('X')` | The [secrets](#secrets) of the functions, and Supabase's own names. Nothing else of the engine's environment ; on Windows also `SystemRoot`, `TEMP` and `TMP`, which Windows itself reads (its sockets, temporary files) |

Not there : `Supabase.ai`, `Deno.openKv`, `Deno.cron`, and starting other programs (`Deno.Command`). [The import report](import-report.md) names the functions which use them. For a schedule, use [cron jobs in PostgreSQL](compatibility.md#works).

**What a function sees of your server** : the network, the files of the functions, and `/tmp`. Its code and the packages it uses can not open other files, and they can not start a program. One thing to know : Deno loads each file which an `import` in your own function names, wherever it is.

## Where Deno comes from { #deno-program }

The engine uses the first one it finds :

1. The program which the variable `AM_DENO_PATH` names : in the environment of the engine, or in a `.env` file of the project, such as `api_maker/.env.secrets`.
2. Its own copy of Deno 2.9.9, when it has one already.
3. The `deno` of the machine, when it is a Deno 2 as new as 2.9.9.

When there is none of them, the engine downloads Deno 2.9.9 (about 40 MB) once from [Deno's releases](https://github.com/denoland/deno/releases), checks its SHA-256, and keeps it in the cache folder of your user. Every project of the machine uses it.

Deno's releases run on macOS, Windows, and Linux with glibc (Debian, Ubuntu, Red Hat…). The first calls of a new machine wait for the download. A project without Edge Functions needs no Deno, and downloads none. On a server without Internet, copy a Deno there and set `AM_DENO_PATH`. `npx api-maker doctor` says which one runs.

A mail server or a proxy with a certificate of your own authority ? Set `DENO_CERT`, in the environment of the engine, to the file of that authority. The functions then trust it.

## How a function runs

- It starts at its first call, and takes the next calls too. A start took about 20 ms on our machine, once its packages were there.
- It ends after 5 minutes with nothing to do.
- A changed file or secret starts it again : at the next call on your computer, within 5 seconds on a server. What the old one was doing comes to its end first.
- What it writes with `console.log` goes to the log of the engine, and to the page **Edge Functions** of the panel.

## Secrets { #secrets }

The functions read, the later over the earlier :

| From | Set with |
|---|---|
| Supabase's own names : `SUPABASE_URL`, `SUPABASE_ANON_KEY`, `SUPABASE_SERVICE_ROLE_KEY`, `SUPABASE_PUBLISHABLE_KEYS`, `SUPABASE_SECRET_KEYS`, `SUPABASE_DB_URL`, `SUPABASE_JWKS`, `SB_JWT_ISSUER`, `SUPABASE_FUNCTION_SLUG`, `SB_EXECUTION_ID` | the engine |
| The environment of the project | the names `[secrets] env` of `config.toml` allows (with `*`) : the process, `.env`, `.env.local`, `supabase/.env`, `api_maker/.env.secrets` |
| `supabase/functions/.env` | as on Supabase |
| `api_maker/edge_functions/.env` | `npx api-maker supabase secrets set NAME=VALUE`, or `--env-file` : its owner's only, never committed |
| `[edge_runtime.secrets]` of the settings, of `supabase/` or of `api_maker/` | `NAME = "env(NAME)"` |
| `supabase/functions/<name>/.env`, then `api_maker/edge_functions/<name>/.env` | that function alone reads it, as `supabase functions serve` does. A name which begins with `SUPABASE_` is skipped |

A changed value is read within seconds, with no restart of the engine. A change of the settings is read at the next start. The code of the project's account reads the same values with `g.sys.system.getSecret('NAME')`, and so does your app's server with [`g`](g.md). The page **Secrets** of the Supabase section, and the page **Secret Management** of the account, show each name, where it comes from and a SHA-256 digest of its value : never the value. The `.env` file of one function is not on these pages.

## verify_jwt

With `verify_jwt` (the default), a call needs a JWT of the project in `Authorization: Bearer …`, or in `apikey` when there is no `Authorization` ; a publishable or secret key in `apikey` passes too, and in `Authorization` when `apikey` holds one as well. A token of a service of `[auth.third_party]` passes too. Else the answer is `401` with `sb-error-code`, as on Supabase : `UNAUTHORIZED_NO_AUTH_HEADER`, `UNAUTHORIZED_INVALID_JWT_FORMAT`, `UNAUTHORIZED_JWT` (HS256), `UNAUTHORIZED_ASYMMETRIC_JWT` (ES256, RS256) or `UNAUTHORIZED_UNSUPPORTED_TOKEN_ALGORITHM`. A name no function has answers `404`, `Function not found`.

## Limits

| | On API Maker | On supabase.com |
|---|---|---|
| Processor time | No limit of its own | 2 seconds |
| Time to answer | 150 seconds, or yours : `[edge_runtime] timeout = "400s"` in `config.toml` | 150 seconds |
| Memory | What your server has. Set your own limit with `DENO_V8_FLAGS` | 256 MB |
| Mail servers (ports 25 and 587) | Reached as any other | Not allowed |
| Number of functions | No limit | By plan |

`DENO_V8_FLAGS=--max-old-space-size=256`, in the environment of the engine, gives each function about 256 MB. One which needs more ends, and starts again at its next call.

The limits of supabase.com come from [its docs](https://supabase.com/docs/guides/functions/limits), read on 16 December 2026.

## Change a function

Edit its files in `api_maker/edge_functions/<name>/`, and call it again : no deploy, no restart. `npx api-maker supabase functions new <name>` starts a new one in `supabase/functions/<name>/` : the engine serves the functions it finds there too.

## Errors

| Answer | When |
|---|---|
| `500`, `WORKER_ERROR` | The function threw |
| `503`, `BOOT_ERROR` | It could not start. The panel and the log say why |
| `546`, `WORKER_LIMIT` | It did not answer in time |

[Every code](error-codes.md#functions).
