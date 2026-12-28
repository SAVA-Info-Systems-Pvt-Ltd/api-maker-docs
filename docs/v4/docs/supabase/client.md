---
title: "api-maker-client: supabase-js with Your Own Engine"
description: "The client of API Maker in JavaScript is supabase-js with API Maker as the engine: install, options, API_MAKER=off, browsers, shadow mode, every registry."
keywords: api-maker-client, npm, pnpm, yarn, bun, PyPI, Go modules, crates.io, NuGet, Maven Central, Packagist, supabase-js, createClient, client, api maker, supabase alternative
---

# The client package

The client of API Maker has one name in every language : `{{ am.client_name }}`. In JavaScript, `{{ am.client_js }}` is supabase-js, with API Maker as its engine. It exports what supabase-js exports ; `createClient` takes the same arguments and gives the same client.

!!! abstract "In short"
    - In Node.js, the first `createClient` of a local URL runs the engine of `./api_maker` inside the app's process : [The engine inside your app](in-process.md).
    - In a browser, a worker or an edge runtime, it is supabase-js against the URL it is given.
    - An app with its session in cookies (Next.js, SvelteKit, Nuxt) takes [`/ssr`](#ssr) in the place of `@supabase/ssr`.
    - `API_MAKER=off` makes it plain supabase-js : back to Supabase in one variable.
    - Every language installs `{{ am.client_name }}` from its own registry : npm, PyPI, Go modules, crates.io, NuGet, Maven Central, Packagist.

!!! tip "You may keep supabase-js"
    You do not need this package to use API Maker. supabase-js works with the engine's URL and key, without a change in your code : [Keep supabase-js](keep-supabase-js.md) says how, and [what this package adds](keep-supabase-js.md#which).

```ts
import { createClient } from '{{ am.client_js }}'
import type { Database } from './database.types'

const supabase = createClient<Database>(process.env.SUPABASE_URL!, process.env.SUPABASE_ANON_KEY!)
const { data, error } = await supabase.from('tasks').select('id, title, project:projects(name)').eq('status', 'todo')
```

`createClient<Database>(…)` keeps its types, as with supabase-js.

## Install

The JavaScript client comes from the npm registry. Any package manager of Node.js installs it :

```sh
npm install {{ am.client_js }}
pnpm add {{ am.client_js }}
yarn add {{ am.client_js }}
bun add {{ am.client_js }}
deno add npm:{{ am.client_js }}
```

On **Deno**, give your app three permissions for the engine : `deno run --allow-ffi --allow-read --allow-env app.ts`, and the ones it needs itself, as `--allow-net`. The engine runs [inside your app's process](in-process.md) as a library, so Deno's permissions hold your code, not the engine.

The client brings three packages with it, also from npm :

| Package | What it is |
|---|---|
| `@supabase/supabase-js` | The client itself : `{{ am.client_js }}` gives supabase-js. |
| `@supabase/ssr` | Sessions in cookies : `{{ am.client_js }}/ssr` gives it. |
| `{{ am.client_engine }}` | The engine of the machine and `npx api-maker`. An optional dependency : npm installs the build of your platform, and skips it where it cannot run (a browser bundle, an edge runtime). |

## Where the clients come from { #packages }

The client is `{{ am.client_name }}` in every language, from the registry of that language. JavaScript gets a whole client ; the other languages keep their Supabase SDK and add a small adapter, which runs the engine inside the app's process : see [From other languages](languages.md).

| Language | Registry | Package | Install |
|---|---|---|---|
| JavaScript, TypeScript | [npm](https://www.npmjs.com) (npm, pnpm, yarn, bun, deno) | `{{ am.client_js }}` | `npm install {{ am.client_js }}` |
| Python | [PyPI](https://pypi.org) (pip, uv, poetry) | `{{ am.client_python }}` | `pip install {{ am.client_python }}` |
| Go | [Go modules](https://pkg.go.dev) | `{{ am.client_go }}` | `go get {{ am.client_go }}` |
| Rust | [crates.io](https://crates.io) (cargo) | `{{ am.client_rust }}` | `cargo add {{ am.client_rust }}` |
| C#, .NET | [NuGet](https://www.nuget.org) | `{{ am.client_dotnet }}` | `dotnet add package {{ am.client_dotnet }}` |
| Kotlin, Java | [Maven Central](https://central.sonatype.com) (Gradle, Maven) | `{{ am.client_maven_group }}:{{ am.client_maven_artifact }}` | `implementation("{{ am.client_maven_group }}:{{ am.client_maven_artifact }}:{{ am.client_version }}")` |
| PHP | [Packagist](https://packagist.org) (Composer) | `{{ am.client_php }}` | `composer require {{ am.client_php }}` |

What an app writes does not name the package : `from api_maker_client import create_client` in Python, `api_maker_client::` in Rust, `using ApiMaker;` in C#, `dev.apimaker` in Kotlin and Java, `\ApiMaker\Engine` in PHP, `apimaker` in Go.

## Options

The third argument may hold an `apiMaker` block, only when the defaults do not fit :

```ts
createClient(url, key, { apiMaker: { engine: 'auto', project: './api_maker' } })
```

| `engine` | What the client does |
|---|---|
| `auto` (default) | A URL of this machine (`127.0.0.1`, `localhost`) : the engine of the folder, inside the app's process. Another URL : that server. |
| `local` | Always the engine of the folder. |
| `remote` | The URL only : nothing is started. |
| `off` | Plain supabase-js. |

`project` names the api_maker folder (default `./api_maker`, or `API_MAKER_PROJECT`).

`API_MAKER=local` in the environment (4.8.2 or newer) says `local` for every client whose code names no `engine`. `API_MAKER=off` turns the engine off for all of them, whatever the code says.

## Next.js, SvelteKit, Nuxt : sessions in cookies { #ssr }

Apps which render on their server keep the session in cookies, with `@supabase/ssr`. The client brings it under a name of its own. One import changes, and `@supabase/ssr` leaves your `package.json` :

```ts title="lib/supabase/server.ts"
import { createServerClient } from '{{ am.client_js }}/ssr'      // was : '@supabase/ssr'
import { cookies } from 'next/headers'

export async function createClient() {
    const store = await cookies()
    return createServerClient(process.env.NEXT_PUBLIC_SUPABASE_URL!, process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY!, {
        cookies: {
            getAll: () => store.getAll(),
            setAll: all => all.forEach(({ name, value, options }) => store.set(name, value, options)),
        },
    })
}
```

- `createServerClient` and `createBrowserClient` take the arguments of `@supabase/ssr` and give the same clients.
- On the server the engine runs [inside the process of the app](in-process.md), when the URL is one of this machine. `getUser()` in a middleware is then a call of a function. [Zola](zola.md) asks it dozens of times for one page.
- In a browser and on an edge runtime it is `@supabase/ssr` itself.
- **On the Internet** the URL is a public name, the same for the server of the app and the browsers. When the app runs next to its engine, set `API_MAKER=local`, and `API_MAKER_PROJECT` to its `api_maker` folder : the server asks its own process, the browsers ask the name.
- To keep the versions of supabase-js and `@supabase/ssr` your app has, name them in `overrides` of `package.json` (`resolutions` for Yarn, `pnpm.overrides` for pnpm).

This needs {{ am.client_js }} 4.8.2 or newer.

## The engine of the machine

Every client runs the API Maker engine of the machine : one program, whatever the language of the app.

- **JavaScript** : `{{ am.client_js }}` depends on the engine package, `{{ am.client_engine }}` from npm. npm installs the build of your platform with the client, and the client gives `npx api-maker` : [the command line](cli.md).
- **The other languages** : the adapter runs the program `AM_ENGINE_PATH` names, else `api_maker_be` on the `PATH`, else `npx api-maker`. Install the engine package once next to the app : `npm install {{ am.client_engine }}`. Without any of them, the client says so, and names the package to install.

`AM_ENGINE_PATH` names another engine program, in every language : a build of your own, or the program of a server.

The engine can also run inside the app's own process, without the network : [The engine inside your app](in-process.md).

## Shadow mode { #shadow-mode }

While the app still runs on Supabase, `API_MAKER_SHADOW=1` (or `apiMaker: { shadow: true }`) tries each read on the engine too. Supabase answers the app, as before. The same read goes to the engine, and each difference (the statuses, or the first value which differs, as a path like `$[0].title`) is sent to the engine's local address and kept in `api_maker/.run/shadow.log`. Writes are never sent twice. The page **Shadow mode** of the panel lists the differences : when it stays empty while the app is used, the reads are the same.

## `g` : the calls of the code of API Maker { #g }

`{{ am.client_js }}/g` gives your app `g.sys`, the object of API Maker's custom APIs : rows as they arrive, related rows,
SQL of your own, events, locks, secrets, the cache. Each call is made by the engine for the project's
account, on a server : [`g` in your app](g.md). The [cheat sheet](supabase-js-cheat-sheet.md#g) has the calls an app uses most, and [Recipes for your app](/v4/examples/app/g.html) the same in every language.

```ts
import { createG } from '{{ am.client_js }}/g'

const g = createG()
const notes = await g.sys.db.gen.getAllGen({ instance: 'supabase', database: 'postgres', collection: 'public.notes' })
```

## Browsers, workers, serverless

The `browser` and `worker` builds hold no Node.js code : the client is supabase-js against the URL it is given, an API Maker server or Supabase. On a serverless host, where nothing can run beside the app, point `SUPABASE_URL` at an API Maker server.
