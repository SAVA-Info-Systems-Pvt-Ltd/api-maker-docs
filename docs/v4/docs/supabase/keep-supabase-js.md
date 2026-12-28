---
title: "Keep supabase-js: Use It with API Maker, No Code Change"
description: "Keep @supabase/supabase-js in your app and run its backend on API Maker. No import changes: only the URL and the key decide who answers. With a small example."
keywords: keep supabase-js, supabase-js self hosted, supabase-js own backend, supabase-js without supabase, supabase client custom url, supabase alternative same code, @supabase/supabase-js, createClient, api maker
---

# Keep supabase-js in your app

Your app can keep the library `@supabase/supabase-js`, and work with API Maker. You change no import and no call. This page shows how, with a small example.

!!! abstract "In short"
    - supabase-js sends each call to the URL you give it. It does not ask who answers there.
    - API Maker answers on the same paths as Supabase, in the same form.
    - So **your code stays as it is**. Only the URL and the key decide who answers.
    - You start API Maker yourself, with `npx api-maker dev`.

## How it works { #how }

supabase-js is a client : it turns your call into an HTTP request.

```text
Before   app → supabase-js → Supabase
After    app → supabase-js → API Maker
```

One part changes : the server behind the URL. Your data stays in PostgreSQL. This is what happens when your app reads its tasks :

1. supabase-js sends `GET <SUPABASE_URL>/rest/v1/tasks?select=id,title&status=eq.todo`.
2. API Maker checks the key, and the token of the person who is signed in.
3. PostgreSQL runs the query. Your policies (Row Level Security) decide which rows come back.
4. API Maker sends the rows in the form supabase-js expects. Your app gets `data` and `error`, as before.

## A small example { #example }

This is the code of an app. It is the same before and after the move :

```ts title="tasks.ts"
import { createClient } from '@supabase/supabase-js'      // stays

const supabase = createClient(process.env.SUPABASE_URL!, process.env.SUPABASE_ANON_KEY!)

const { data, error } = await supabase
    .from('tasks')
    .select('id, title')
    .eq('status', 'todo')
```

The steps below are for a project of your computer, with a folder `supabase/`. You need Node.js and Docker. Is your project on supabase.com ? [Move a project of supabase.com](hosted.md) takes the place of steps 1 and 2.

### 1. Install API Maker { #install }

In the folder of your app :

```sh
npm install {{ am.client_engine }}
```

This is the engine alone : the server, and the command `npx api-maker`. supabase-js stays in your `package.json`.

### 2. Move the project { #import }

```sh
npx api-maker supabase import --plan     # what it will do ; nothing changes
npx api-maker supabase import
```

The command reads your folder `supabase/`, and writes a folder `api_maker/` beside it. API Maker works on its own copy of the database, so Supabase's own data stays as it is.

It may ask you something first, for example to stop Supabase, which uses the same ports. It names the option which answers : [the list](migrate.md#what-to-answer-first).

### 3. Start API Maker { #run }

```sh
npx api-maker dev
```

Leave it running, and start your app in another terminal, as always.

### 4. Look at the URL and the key { #env }

```sh
npx api-maker supabase status -o env
```

Compare what it prints with the `.env` of your app :

| It prints | In your `.env` it is often called |
|---|---|
| `API_URL` | `SUPABASE_URL`, `NEXT_PUBLIC_SUPABASE_URL`, `VITE_SUPABASE_URL` |
| `ANON_KEY` | `SUPABASE_ANON_KEY`, `NEXT_PUBLIC_SUPABASE_ANON_KEY` |
| `PUBLISHABLE_KEY` | `SUPABASE_PUBLISHABLE_KEY`, `VITE_SUPABASE_PUBLISHABLE_KEY` |
| `SERVICE_ROLE_KEY`, `SECRET_KEY` | `SUPABASE_SERVICE_ROLE_KEY`, `SUPABASE_SECRET_KEY` : for your server only, never in a browser |

Do you have to change your `.env` ?

| Your app used | What changes |
|---|---|
| Supabase on your computer (`supabase start`) | **Nothing.** API Maker keeps the ports and the keys of the project |
| supabase.com | The URL and the key : write the ones of API Maker |
| API Maker [on your own server](production.md) | The URL, such as `https://api.example.com`, and the [keys you made there](production.md#keys) |

Names which start with `NEXT_PUBLIC_` or `VITE_` go into the build of the app. Build the app again after you change them.

That is all. Open your app : sign-in, tables, files, live updates and Edge Functions are answered by API Maker.

## What stays the same { #same }

| Call of supabase-js | Path | More |
|---|---|---|
| `supabase.from(…)`, `supabase.rpc(…)` | `/rest/v1` | [Database REST](rest.md) |
| `supabase.auth` | `/auth/v1` | [Auth](auth.md) |
| `supabase.storage` | `/storage/v1` | [Storage](storage.md) |
| `supabase.channel(…)` | `/realtime/v1` | [Realtime](realtime.md) |
| `supabase.functions.invoke(…)` | `/functions/v1` | [Edge Functions](functions.md) |

- `@supabase/ssr` (Next.js, SvelteKit, Nuxt) stays too : it uses supabase-js.
- The Supabase libraries of other languages work the same way, with the URL and the key : [From other languages](languages.md).
- A few parts of Supabase are not there yet. Look at [the list](compatibility.md#not-yet) before you move.

## Keep supabase-js, or take API Maker's client ? { #which }

API Maker has a client of its own, [`{{ am.client_js }}`](client.md). It is supabase-js with a few things added. Both are fine, and you can change later : it is one import line.

| | Keep `@supabase/supabase-js` | Take `{{ am.client_js }}` |
|---|---|---|
| What changes in your code | Nothing | The name in the import line |
| Who starts API Maker on your computer | You : `npx api-maker dev` | The client, in Node.js with a local URL : it runs [inside your app](in-process.md) |
| How a call travels | HTTP | On your computer in Node.js, inside the process, without the network. Else HTTP |
| Compare the answers with Supabase first | No | [Shadow mode](client.md#shadow-mode) |
| [`g`](g.md), the calls of API Maker's own code | No | Yes, on your server |
| Go back to Supabase | Write the old URL and key again | `API_MAKER=off`, with Supabase's URL and key |

**Start with supabase-js.** You see your app on API Maker without a change in its code. Take the client later, when you want one of the things on the right.

## Go back to Supabase { #back }

Your code did not change, so there is nothing to undo in it.

- **Your app used Supabase on your computer** : `npx api-maker supabase restore --start-supabase` stops API Maker, puts the folder back as it was, and starts Supabase again. [What it does](migrate.md#going-back).
- **Your app used supabase.com** : write the old URL and the old key into `.env`.

Rows which were written on API Maker stay in API Maker's database.

## When something does not work { #problems }

| What you see | Why, and what to do |
|---|---|
| `fetch failed`, `ECONNREFUSED` | API Maker does not run. Start it : `npx api-maker dev` |
| The app still shows the data of supabase.com | The app still has the old URL. Look at `.env`, then build or start the app again |
| `401`, or an error about the key | The key belongs to another server. Take the one of `npx api-maker supabase status` |
| An empty list, and no error | A policy hides the rows, as on Supabase. Is the person signed in ? After a move from supabase.com, people sign in once more |
| Another error code | [Error codes](error-codes.md) says what each one means |

## Next

- [Move a project of your computer, and go back](migrate.md) : every option of the move.
- [On your own server](production.md) : your own keys, HTTPS, backups.
- [supabase-js cheat sheet](supabase-js-cheat-sheet.md) : the calls an app uses most.
- [Zola](zola.md), [Grida](grida.md) and [Atomic CRM](atomic-crm.md) : real apps, tested with supabase-js as it is.
