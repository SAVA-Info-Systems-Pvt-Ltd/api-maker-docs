---
title: Supabase Edge Functions on Your Own Server
description: "/functions/v1 of API Maker runs the Edge Functions of a Supabase project in a Deno sandbox on your server: npm and jsr packages, streaming, WebSockets, secrets."
keywords: supabase edge functions self hosted, supabase edge function example, supabase edge function cors, supabase functions invoke, server-sent events, supabase edge functions alternative, functions v1, deno, deno sandbox, deno permissions, deno.serve, npm, jsr, private npm packages, supabase.ai, gte-small, embeddings, ollama, websocket, streaming, verify_jwt, edge function limits, api maker
---

# Edge Functions

`/functions/v1/<name>` runs the Edge Functions of the project : the ones the importer wrote into `api_maker/edge_functions/`, else the files of `supabase/functions/`. They run in [Deno](https://deno.com), as on Supabase, in [a sandbox of their own](#sandbox), and the files stay as they are. supabase-js's `functions.invoke()` works unchanged.

Edge Functions are not custom APIs : they never show in the list of custom APIs. The page **Edge Functions** of the panel's [Supabase section](panel.md) lists them. New logic of the server may also be a [custom API](/v4/docs/apis-all/custom-apis/user-created-custom-api.html) of API Maker, in TypeScript or JavaScript.

!!! abstract "In short"
    - Real Deno, in a Docker sandbox of the project. Without Docker it runs on the server itself. You install nothing.
    - `npm:`, `jsr:` and `https:` packages, private ones too, `deno.json` and import maps, streaming answers, WebSockets, background tasks, `Supabase.ai`.
    - Each function is a process of its own, with the permissions it has on Supabase. You can allow more, or less.
    - `verify_jwt` of each function is checked as Supabase's gateway checks it.

## Write your first one { #first }

A function which reads the name and the price of a product from its page. Good shops write both into the page for search engines, as JSON-LD, so nothing has to be guessed from the HTML.

**1. Start it.** The command writes a small function which already answers :

```sh
npx api-maker supabase functions new page-price
```

**2. Write it.** Save the file, and the next call runs it. There is nothing to deploy on your computer.

```typescript title="supabase/functions/page-price/index.ts" linenums="1"
// The name and the price of a product page, read from its structured data (JSON-LD)
Deno.serve(async (request) => {
    const { url } = await request.json();
    const page = await fetch(url, { headers: { 'User-Agent': 'price-watch/1.0 (+https://example.com/bot)' } });
    if (!page.ok) return Response.json({ error: `The page answered ${page.status}` }, { status: 502 });

    const html = await page.text();
    for (const [, json] of html.matchAll(/<script[^>]+application\/ld\+json[^>]*>([\s\S]*?)<\/script>/g)) {
        const data = JSON.parse(json);
        if (data['@type'] !== 'Product') continue;
        const { price, priceCurrency, availability } = data.offers;
        console.log(`${data.name} : ${price} ${priceCurrency}`);
        return Response.json({ name: data.name, price, priceCurrency, inStock: availability.endsWith('InStock') });
    }
    return Response.json({ error: 'No product on this page' }, { status: 404 });
});
```

**3. Call it** from your app. The token of the signed-in user goes with the call :

```ts
const { data, error } = await supabase.functions.invoke('page-price', { body: { url } })
// { name: 'Desk Lamp', price: '39.90', priceCurrency: 'EUR', inStock: true }
```

The first call started the function and took 0.23 seconds. The next ones took about 20 ms, with the product page on the same computer.

**4. Read what it wrote**, on the page **Supabase → Edge Functions** of the panel :

--8<-- "docs/v4/common/screens/sb-functions.html"

**5. Give it a key**, when it asks another service. It reads the key with `Deno.env.get('SHOP_API_KEY')`, and [the panel shows a digest of it](#secrets), never the value :

```sh
npx api-maker supabase secrets set SHOP_API_KEY=…
```

An answer of 400 or more is an error for supabase-js. [How to read it](error-codes.md#non-2xx).

*Reading pages of others ? Ask their `robots.txt` and their terms first, and say who you are in the `User-Agent`, as line 4 does.*

## Stream an answer { #stream }

A function may send its answer piece by piece. So the words of an AI model, or the steps of a long job, show at once :

```typescript title="supabase/functions/countdown/index.ts" linenums="1"
// Server-sent events : the caller gets each line when it is written
Deno.serve(() => {
    const text = new TextEncoder();
    const body = new ReadableStream({
        async start(stream) {
            for (let left = 3; left >= 0; left--) {
                stream.enqueue(text.encode(`data: ${left ? left : 'Go!'}\n\n`));
                await new Promise((done) => setTimeout(done, 1000));
            }
            stream.close();
        },
    });
    return new Response(body, { headers: { 'Content-Type': 'text/event-stream' } });
});
```

For the type `text/event-stream`, supabase-js gives you the answer itself, to read as it comes :

```ts
const { data } = await supabase.functions.invoke('countdown')
const reader = data.body.pipeThrough(new TextDecoderStream()).getReader()
for (let part; !(part = await reader.read()).done;) console.log(part.value)
// after 0.07 s  data: 3
// after 1.07 s  data: 2
// after 2.07 s  data: 1
// after 3.07 s  data: Go!
```

## Call it from a browser : CORS { #cors }

Before a page may call another address, the browser asks that address with `OPTIONS`.

- **On API Maker** each function answers this by itself, for every site. You write nothing.
- **On supabase.com** the function has to do it. This one works on both :

```ts
const cors = {
    'Access-Control-Allow-Origin': '*',
    'Access-Control-Allow-Headers': 'authorization, x-client-info, apikey, content-type',
}

Deno.serve(async (request) => {
    if (request.method === 'OPTIONS') return new Response('ok', { headers: cors })
    return Response.json({ message: 'Hello' }, { headers: cors })
})
```

API Maker answers `*`, even when your function names one site there. CORS stops only browsers, no other program : let [`verify_jwt`](#verify_jwt) and your own code decide who gets an answer.

## Run it on a schedule { #schedule }

pg_cron calls the function at the time you say, as on Supabase. Keep it in a migration :

```sql
create extension if not exists pg_cron;
create extension if not exists pg_net;

select cron.schedule('prices', '0 6 * * *', $$
  select net.http_post(
    url := 'https://api.example.com/functions/v1/page-price',
    headers := '{"Content-Type": "application/json", "apikey": "<publishable key>"}'::jsonb,
    body := '{"url": "https://shop.example/desk-lamp"}'::jsonb)
$$);
```

pg_cron counts in UTC. `select * from cron.job_run_details order by start_time desc limit 5;` says whether it ran. Or write a [scheduler of API Maker](/v4/docs/apis-all/schedulers/user-created-schedulers-api.html), in TypeScript.

## What a function may use { #deno }

| In the Edge Function | On API Maker |
|---|---|
| `Deno.serve(handler)`, `export default { fetch }`, the `serve` of the old standard library | Served at `/functions/v1/<name>` |
| A server of `node:http`, such as Express | Served the same way |
| `npm:pkg@1`, `jsr:@scope/pkg`, `https://esm.sh/pkg` | Deno fetches them when the engine starts, and at the first call which needs a new one |
| `deno.json`, `import_map.json`, `[functions.<name>] import_map` | Read as on Supabase. A `deno.json` of your app does not change the functions |
| `../_shared/x.ts`, a file of another folder of the repository | Imported as it is |
| `.npmrc` beside a function, or for all of them | Private npm packages come from the registry it names. `${NPM_TOKEN}` in it is a [secret](#secrets) |
| A streaming answer, server-sent events | Sent on piece by piece |
| `Deno.upgradeWebSocket` | Works. The function goes on while a socket is open |
| `new Supabase.ai.Session('gte-small')` | The [same embeddings](#ai) as on Supabase |
| `new Supabase.ai.Session('mistral')`, or any other model | Asks the server `AI_INFERENCE_API_HOST` names : [Ollama, or one which answers as OpenAI](#ai) |
| `Deno.Command` | Other programs, once you [allow and install them](#permissions). On supabase.com there are none |
| `EdgeRuntime.waitUntil(task)` | The task goes on after the answer |
| `beforeunload` | Told before a function ends |
| `static_files` of `[functions.<name>]`, files beside the code | Read with `Deno.readFile` |
| Files in `/tmp` | Written and read. They go with the sandbox |
| Web Workers | Work. On supabase.com they do not |
| `Deno.env.get('X')` | The [secrets](#secrets) of the functions, and Supabase's own names. Nothing else of the engine's environment ; on Windows also `SystemRoot`, `TEMP` and `TMP`, which Windows itself reads (its sockets, temporary files) |

Not there : `Deno.openKv` and `Deno.cron`. [The import report](import-report.md) names the functions which use them, and the ones which need something of you. For a schedule, use [cron jobs in PostgreSQL](compatibility.md#works).

## The sandbox of the functions { #sandbox }

The functions of a project run in one Docker sandbox, made for them alone. In it each function is a Deno process of its own.

- **A function sees its own files** : its folder, the shared folders (`_shared`), what it imports from elsewhere in the repository, and its `static_files`. It does not see your server, your `.env` files, or the files of another function.
- **Addresses stay the same.** `SUPABASE_URL`, `SUPABASE_DB_URL` and every secret which names `localhost` or `127.0.0.1` reach the services of your server from the sandbox too. `host.docker.internal` works as with the Supabase CLI.
- **No port of the sandbox is open** to your server or to the network. Only the engine reaches the functions.
- **Its packages stay** in a volume of Docker, so a new sandbox downloads nothing again.
- **Nothing to set.** The image of Deno (about 190 MB) is downloaded and built when the engine starts. The first call waits for it.

The page [Sandbox Settings](/v4/docs/settings/sandboxSettings.html#edge-functions) of the admin panel, tab **Edge Functions**, says what they run in :

| Run in | What it does |
|---|---|
| **Automatic** (default) | A sandbox where Docker answers. Else processes of the server itself, until Docker is there |
| **Sandbox** | A sandbox and nowhere else. Without Docker the functions do not start |
| **Process** | Processes of the server itself. The permissions of Deno still hold |

`run_in = "sandbox"` below `[edge_runtime]` of `api_maker/config.toml` says it for the project, over the page. The page **Edge Functions** of the Supabase section says where the functions run now, and why they have no sandbox when they have none.

## What a function may do { #permissions }

A function starts with what it may do on Supabase : call any host, read its own files and its secrets, write in `/tmp`. It starts no other program. Its code and the packages it uses are held to that by [Deno's own permissions](https://docs.deno.com/runtime/fundamentals/security/).

Change it on the tab **Edge Functions** of [Sandbox Settings](/v4/docs/settings/sandboxSettings.html#edge-functions). Each permission is **All**, **Only** a list, or **None** :

- **Hold a function back** : Network, only `api.stripe.com`. The project itself (`127.0.0.1`) stays reachable.
- **Allow a program** : Run other programs, only `ffmpeg`. Then install it in the [Dockerfile of Deno](/v4/docs/settings/sandboxSettings.html#dockerfile) :

{% raw %}
```dockerfile title="The Dockerfile of Deno, with ffmpeg" linenums="1"
FROM {{AM_BASE_IMAGE}}

RUN apt-get update && apt-get install -y --no-install-recommends ffmpeg && rm -rf /var/lib/apt/lists/*

{{AM_PACKAGES}}

{{AM_RUNNER}}
```
{% endraw %}

Functions which run as processes of the server find the programs of the server.

What you save holds for every function of the project within seconds. No call fails meanwhile.

## Models : Supabase.ai { #ai }

**Embeddings.** `new Supabase.ai.Session('gte-small')` makes the embeddings Supabase makes : the same model, the same numbers. So the vectors you moved and the new ones can be compared.

```typescript title="supabase/functions/embed/index.ts" linenums="1"
const model = new Supabase.ai.Session('gte-small');

Deno.serve(async (req) => {
    const { text } = await req.json();
    const embedding = await model.run(text, { mean_pool: true, normalize: true });
    return Response.json({ embedding }); // 384 numbers
});
```

The engine downloads the model (67 MB, from Hugging Face) once, when it starts. A function which uses it takes about 600 MB of memory. A short text took about 30 ms on our machine.

**Other models.** Set the secret `AI_INFERENCE_API_HOST` to the address of an [Ollama](https://ollama.com), as on Supabase. `run(prompt, { stream: true })` gives the answer as it is made. With `{ mode: 'openaicompatible' }`, a server which answers as OpenAI is asked. If it wants a key, set the secret `AI_INFERENCE_API_KEY`.

```bash
npx api-maker supabase secrets set AI_INFERENCE_API_HOST=http://localhost:11434
```

## Where Deno comes from { #deno-program }

**In the sandbox**, Deno is the official image `denoland/deno`, in the version the [Sandbox Settings](/v4/docs/settings/sandboxSettings.html#runtime) have for Deno (2.9.9 unless you pick another).

**As processes of the server**, the engine uses the first one it finds :

1. The program which the variable `AM_DENO_PATH` names : in the environment of the engine, or in a `.env` file of the project, such as `api_maker/.env.secrets`.
2. Its own copy of Deno 2.9.9, when it has one already.
3. The `deno` of the machine, when it is a Deno 2 as new as 2.9.9.

When there is none of them, the engine downloads Deno 2.9.9 (about 40 MB) once from [Deno's releases](https://github.com/denoland/deno/releases), checks its SHA-256, and keeps it in the cache folder of your user. Every project of the machine uses it.

Deno's releases run on macOS, Windows, and Linux with glibc (Debian, Ubuntu, Red Hat…). The first calls of a new machine wait for the download. A project without Edge Functions needs no Deno, and downloads none. On a server without Internet, copy a Deno there and set `AM_DENO_PATH`. `npx api-maker doctor` says what the functions run in.

A mail server or a proxy with a certificate of your own authority ? Set `DENO_CERT`, in the environment of the engine, to the file of that authority. The functions then trust it.

## How a function runs

- It starts at its first call, and takes the next calls too. A start took about 20 ms on our machine, once its packages were there. The first function of a new sandbox takes a second or two more.
- It ends after 5 minutes with nothing to do, or after the minutes the [Sandbox Settings](/v4/docs/settings/sandboxSettings.html#edge-functions) say. `0` keeps it.
- A changed file or secret starts it again : at the next call on your computer, within 5 seconds on a server. What the old one was doing comes to its end first.
- A sandbox which is gone (somebody removed its container) is made again at the next call.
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

--8<-- "docs/v4/common/screens/sb-secrets.html"

## verify_jwt

With `verify_jwt` (the default), a call needs a JWT of the project in `Authorization: Bearer …`, or in `apikey` when there is no `Authorization` ; a publishable or secret key in `apikey` passes too, and in `Authorization` when `apikey` holds one as well. A token of a service of `[auth.third_party]` passes too. Else the answer is `401` with `sb-error-code`, as on Supabase : `UNAUTHORIZED_NO_AUTH_HEADER`, `UNAUTHORIZED_INVALID_JWT_FORMAT`, `UNAUTHORIZED_JWT` (HS256), `UNAUTHORIZED_ASYMMETRIC_JWT` (ES256, RS256) or `UNAUTHORIZED_UNSUPPORTED_TOKEN_ALGORITHM`. A name no function has answers `404`, `Function not found`.

## Limits

| | On API Maker | On supabase.com |
|---|---|---|
| Processor time | No limit of its own | 2 seconds |
| Time to answer | 150 seconds, or yours : `[edge_runtime] timeout = "400s"` in `config.toml` | 150 seconds |
| Memory of a function | No limit of its own, or yours : [Sandbox Settings](/v4/docs/settings/sandboxSettings.html#edge-functions) | 256 MB |
| Memory and processors of all functions together | No limit, or yours : the same page | |
| Mail servers (ports 25 and 587) | Reached as any other | Not allowed |
| Number of functions | No limit | By plan |

A function which needs more memory than you gave it ends, and starts again at its next call. The other functions go on.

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
