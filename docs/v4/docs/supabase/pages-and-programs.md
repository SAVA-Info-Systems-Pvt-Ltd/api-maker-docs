---
title: Pages and Programs Beside a Supabase Backend
description: "API Maker Cloud finds the frontend of your repository, builds it with every push and runs it: Next.js, Vite, SvelteKit, Astro, Nuxt, workers, Docker."
keywords: host next.js with supabase, deploy vite app, self host next.js, vercel alternative, netlify alternative, sveltekit hosting, astro hosting, supabase frontend hosting, api maker cloud
---

# Pages and programs

A repository with a `supabase/` folder mostly has an app beside it. [API Maker Cloud](cloud.md) finds it, builds it with every push, and runs it on the same server as its API. Pages and backend go online together, and go back together.

!!! abstract "In short"
    - Found by itself : framework, package manager, versions, build, result, start, port. Each setting says why, and can be changed.
    - The variables your code reads get the addresses and keys of the new project.
    - Everything is built in a container. Pages are files afterwards, programs stay in a container.
    - A monorepo, several apps, workers and a `Dockerfile` work too.

## What is found { #frameworks }

| | |
|---|---|
| **Pages** | Vite (React, Vue, Svelte, Solid), Create React App, Angular, Astro, Gatsby, Docusaurus, VitePress, Eleventy, plain HTML |
| **Apps with a server** | Next.js, Nuxt, SvelteKit, Remix, React Router, TanStack Start, Astro with a server, Nitro, NestJS, Express, Fastify, Hono, Koa, Elysia |
| **Workers** | Programs which answer no requests, for example with BullMQ |
| **Anything else** | What its `Dockerfile` builds |

npm, pnpm, Yarn and Bun are known by their lock files. One which does not fit `package.json` any more stops no build : the versions are worked out anew, and the log says so. Node.js comes in the version of `.nvmrc`, `.node-version` or `engines`.

In a monorepo each app is a program of its own, and is built again when something it is made of changed. Examples, docs and tests are found as well, and stay off until you turn them on.

## Settings { #settings }

Open **Programs**, and **How it is built** in the menu of one.

| Setting | Example | |
|---|---|---|
| Packages | `npm ci` | From the lock file |
| Node.js | `24` | |
| Test first | `npm test` | Empty, unless you say so. A script with tests which was found is offered. When it fails, nothing goes online |
| Before the build | `npx prisma generate` | In the root of the repository |
| Build | `npm run build` | |
| Result | `dist` | The folder with the finished pages |
| Start | `npm start` | For apps with a server |
| Port | `3000` | Your app gets it as `PORT` too |
| Answers at | `/` | Asked before people are sent to a new version |
| Address begins with | `app` | `app.<your environment>` |

A setting you changed stays yours, whatever a push brings. **As it was found** gives it back.

## Variables { #variables }

`NEXT_PUBLIC_SUPABASE_URL`, `VITE_SUPABASE_ANON_KEY`, or any name your code uses for them : the address and the keys of the new project are filled in. So are `DATABASE_URL`, `REDIS_URL`, the addresses of your other programs, and secrets such as `NEXTAUTH_SECRET` which only have to be random. Auth.js and Better Auth get what their packages read, also when your code names it nowhere.

The names are read out of your code : `process.env.NAME`, `import.meta.env.NAME`, a schema of t3-env, Zod or envalid, `$env/static/public` of SvelteKit, `astro:env`, and the `.env.example` beside it. What a schema demands is asked for before the first deployment.

`VERCEL_ENV` is `production`. An app which asks for `VERCEL` itself does something else at Vercel than anywhere else, often a wrong address on a server of its own : it is listed with the line, and `1` under **Secrets** lets it behave as it does there.

Keys of other services are yours to enter, under **Secrets**. A program which ends because one is missing says which. Names which end up in the browser (`NEXT_PUBLIC_…`, `VITE_…`) are part of the pages, so a new value counts from the next build on.

A build also finds a Git repository with the commit which was fetched. So `git rev-parse HEAD`, `git log -1` and the hooks of husky or lefthook work as on your computer. Older commits and tags are not in it.

!!! warning "Code of a build sees what you give it"
    A build runs the scripts of every package it installs. So it gets the public values, and what its own code reads. It never gets the secret key of the project, the password of the database, or the way to other services of the server.

## Addresses, passwords, cron jobs { #addresses }

- **A domain of your own** : in the menu of a program. Let it lead to your server at the company you have it from. Its certificate comes by itself.
- **A password for visitors** : for an app which is not public yet.
- **An app knows its address** : `request.url` is the one in the browser, as at Vercel, also in Next.js, Astro, React Router and Remix, which know only the inside of their container on a server of their own. An app your `Dockerfile` builds decides for itself ; its redirects to `0.0.0.0` or `localhost` lead to its address all the same.
- `vercel.json`, `netlify.toml`, `_redirects` and `_headers` are read : redirects, rewrites, headers, and cron jobs, which your server calls at their time. What is not taken over is listed.

## Memory for builds { #memory }

Building takes much more memory than running. We know how much from your source files, and measure it with the first build :

| An app of | Takes about | Server |
|---|---|---|
| Vite, 600 files | 0.7 GB | 2 GB |
| Next.js, 250 files | 1.6 GB | 2 GB |
| Next.js, 1,500 files | 4 GB | 4 GB, with some swap |
| Next.js, 3,700 files | 8 GB | 8 GB |

Three ways when it is too little :

- **A larger server.** It is away for some minutes, and can be made smaller again.
- **A server only for builds** : **Settings**, **Server**. It fetches the code, builds, and hands over the result. Your app keeps all the memory of its own. It is charged by the day. A `Dockerfile` is still built where it runs.
- **On your computer** : [`cloud deploy --prebuilt`](cloud-cli.md#prebuilt).

## What is kept { #space }

The last five versions and builds, the packages of the last two weeks, backups of the last days. **Settings** shows what each uses, and lets you change the numbers. What runs, the version before it and the newest backup are never removed.

A program may write to `/tmp` and nowhere else, as at Vercel, and what is there goes with its container. Next.js also keeps the pages it makes anew (`revalidate`, `revalidatePath`), until the next version. Files of people belong into [Storage](storage.md).

## Projects we know { #recipes }

For [Zola](zola.md), [Midday](midday.md), [Grida](grida.md) and [Atomic CRM](atomic-crm.md) we know what they lack to run on their own, for example a migration which is in no file. Paste their GitHub address, and it is added on the way into the build. Your repository is never changed.
