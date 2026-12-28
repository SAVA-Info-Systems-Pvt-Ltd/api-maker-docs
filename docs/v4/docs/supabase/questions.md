---
title: "Supabase on Your Own Server: Questions and Answers"
description: Is API Maker a drop-in replacement for Supabase? Is it free? Do users keep their passwords? What is not done yet? Short, true answers before you move.
keywords: supabase alternative faq, self host supabase faq, is supabase open source, drop-in replacement for supabase, supabase free self hosted, supabase without docker, supabase own database, api maker
faq: true
---

# Questions

Short answers to what people ask before they move a Supabase app to API Maker.

## Before you decide { #decide }

### Is API Maker a drop-in replacement for Supabase ?

For an app which calls Supabase's APIs, yes. The app keeps supabase-js and its `.env`, and changes one import, or none. API Maker answers the REST, Auth, Storage, Realtime, Edge Functions and GraphQL APIs on the same paths. [Compatibility](compatibility.md) lists every part, and what is not done yet.

### Is it free ?

Yes. API Maker is free and open source, under the Apache License 2.0, for private and for commercial use. You host it yourself, so you pay for your server only : there is no plan, and no price per user, per row or per gigabyte of traffic.

### Is API Maker made by Supabase ?

No. API Maker is made by SAVA Info Systems. It is an independent product, and Supabase does not endorse it. Supabase is a trademark of its owner.

### Why not host Supabase itself ?

You can : Supabase is open source too. Its Docker setup runs a set of services, and its guide asks for 4 GB of memory and 2 CPU cores at least. API Maker answers the same APIs as one program, beside PostgreSQL and Redis. Our [benchmark](https://apimaker.dev/compare/supabase) measured both on the same servers.

### How does it compare with other Supabase alternatives ?

The first difference is your code. API Maker and self-hosted Supabase answer Supabase's APIs, so the app keeps supabase-js. Firebase, Appwrite, PocketBase, Neon, Convex and Nhost have SDKs of their own, so moving to them means new client code. The comparisons, with their sources : [all Supabase alternatives](https://apimaker.dev/compare/supabase-alternatives) · [Supabase vs Firebase](https://apimaker.dev/compare/supabase-vs-firebase) · [Supabase vs Appwrite](https://apimaker.dev/compare/supabase-vs-appwrite) · [Supabase vs PocketBase](https://apimaker.dev/compare/supabase-vs-pocketbase) · [Supabase vs Neon](https://apimaker.dev/compare/supabase-vs-neon) · [Supabase vs Convex](https://apimaker.dev/compare/supabase-vs-convex) · [Supabase vs Nhost](https://apimaker.dev/compare/supabase-vs-nhost) · [Supabase vs Hasura](https://apimaker.dev/compare/supabase-vs-hasura) · [Supabase vs PlanetScale](https://apimaker.dev/compare/supabase-vs-planetscale) · [Supabase vs MongoDB](https://apimaker.dev/compare/supabase-vs-mongodb) · [Supabase vs AWS Amplify](https://apimaker.dev/compare/supabase-vs-amplify).

### What does not work yet ?

- In Auth : a phone as the second factor, codes by WhatsApp, Web3 wallets, sign-in with X, CAPTCHA and the rate limits of its settings.
- In Edge Functions : `Deno.openKv` and `Deno.cron`.
- `explain()`, `geojson()` and `listV2()` of supabase-js.
- Branching, and Supabase's Management API.

[Compatibility](compatibility.md) has the whole list.

## Your app and your data { #data }

### Do I have to change my code ?

No. Your app may keep supabase-js, with every import and every call : it sends its requests to the engine's URL. [Keep supabase-js](keep-supabase-js.md) shows it with a small example.

Or change one import : `import { createClient } from '{{ am.client_js }}'` gives the client of supabase-js, and starts the engine on your computer.

### Do my users keep their passwords ?

Yes. Users stay in `auth.users`, with their password hashes. After a move from supabase.com, people sign in once more, because the new server signs its own tokens.

### Does the move change my Supabase project ?

No. A project of your computer is moved on a copy : its Supabase database is only read, and a restore point is made first. A project of supabase.com goes on working while you try.

### Can I go back ?

Yes. `npx api-maker supabase restore` puts a project of your computer back as it was. `API_MAKER=off` makes the client plain supabase-js again. Your data is in a normal PostgreSQL, so `pg_dump` takes it anywhere.

### Can I try it while Supabase still answers my app ?

Yes, on your computer : [shadow mode](client.md#shadow-mode) lets Supabase answer, sends each read to API Maker too, and lists every answer which differs.

### Can I move a project of supabase.com ?

Yes : its schema, its rows with the users, its functions, its files. [Move a project of supabase.com](hosted.md) gives each command.

## The database { #database }

### Which database does it need ?

PostgreSQL with Supabase's schemas and roles. API Maker starts one for you in Docker, from the image `supabase/postgres`. Or give it the URL of a database a Supabase project made.

### Can I use MySQL or MongoDB ?

Not behind Supabase's APIs : they work on PostgreSQL only, as on Supabase. [API Maker's own APIs](/v4/docs/apis-all/overview.html) serve MySQL, MariaDB, MongoDB and PostgreSQL, in the same installation.

### Who sends the mails and the SMS ?

Your own provider : Resend, SendGrid, Postmark, any SMTP server, Twilio, MessageBird, Vonage, Textlocal, or an API of yours. One command writes the function which does it. On your computer you need no provider : you read every mail and every SMS in the panel. [Mail and SMS](mail.md).

An app with real users needs a provider on supabase.com too. Its built-in mail server sends [2 mails an hour, to the members of your team only](https://supabase.com/docs/guides/auth/auth-smtp).

### Do my policies, triggers and cron jobs work ?

Yes. Row Level Security, triggers, SQL functions, pg_cron, Vault, pgvector and pgmq stay in PostgreSQL, which runs them as before.

## Running it { #run }

### Do I need Docker ?

Only for what runs in it : the PostgreSQL and the Redis which API Maker starts for you. With `[db] url` and `[redis] url` it uses yours, and the engine itself is one program.

### What does a server need ?

Linux (Ubuntu 22.04, Debian 12, Fedora 39 or newer), PostgreSQL and Redis. Node.js 22 or newer installs the engine, which is an npm package. The Edge Functions run in Deno, in a sandbox of Docker. Without Docker the engine brings Deno itself. [On your own server](production.md) goes from an empty server to HTTPS.

### Can it run on several servers ?

Yes. They share the database, Redis, the keys and the files : [the list](production.md#several-servers).

### Which languages can call it ?

Every language with a Supabase SDK : JavaScript, Flutter, Swift, Python, C#, Kotlin, and others. The engine answers over HTTP, on Supabase's paths. [From other languages](languages.md).

### Can the code of my server do more than supabase-js ?

Yes, on API Maker. `g` of the client gives your server the calls of API Maker's code : big tables read row by row, SQL of your own, locks across servers, rate limits, events to the browsers, secrets, the cache. In JavaScript, Python, Go, Rust, C#, Java, Kotlin and PHP : [`g` in your app](g.md), and [the cheat sheet](supabase-js-cheat-sheet.md#g).

### Is there a Studio ?

The admin panel of API Maker has a [Supabase section](panel.md) : users, buckets, policies, functions, queues, mails, webhooks and GraphQL.

### Does it send data to anyone ?

No. Your data, your logs and your files stay on your machines, and API Maker reports no usage to us. It asks npm for the newest version, and downloads Deno, the packages and the images you use.

## Still a question ?

Write to [{{ am.contact }}](mailto:{{ am.contact }}).
