---
title: Host a Supabase Project in API Maker Cloud
description: "Give a Git address or a .zip: your Supabase project runs on a server of its own, with its database, Auth, Storage, Edge Functions and your pages."
keywords: supabase hosting, host supabase project, supabase alternative hosting, managed supabase alternative, deploy supabase project, supabase next.js hosting, move supabase to own server, api maker cloud
---

# Host a Supabase project in API Maker Cloud

[API Maker Cloud]({{ am.cloud }}) runs a Supabase project on a server which is yours alone : the database, Auth, Storage, Realtime, Edge Functions, and **your pages beside them**. You give a repository, a folder or a `.zip`, and every push deploys it. Your code keeps supabase-js.

!!! abstract "In short"
    - Three steps : your project, what we found in it, its server. The check runs in your browser, before you pay for anything.
    - A push builds your pages, runs the new migrations and brings both online together. When something stops, what runs goes on.
    - [The data comes from Supabase](cloud-data.md) : tables, people with their passwords, files, cron jobs, secrets of Vault. Your project there goes on until you switch.
    - Next.js, Vite, SvelteKit, Astro, Nuxt and others are [built and run beside the API](pages-and-programs.md).
    - You pay for the server, by the day. There is no price for users, rows or requests.

## Three steps { #steps }

Open **Projects**, **New environment**, **Do you have a Supabase project ?**

1. **Your project.** A repository at GitHub, any other Git address, a folder or a `.zip` of your computer. Or no code yet, and only the data of a project.
2. **What we found.** How much works as on Supabase, and every point which needs you : a value, a mail server, an address at a sign-in provider. What does not work here holds the deployment until you say that you know.
3. **Your server.** Its place, its size and the price. The suggested size comes from the number of your source files.

After **Deploy** it takes some minutes : the server is made, API Maker and PostgreSQL are installed, your code is fetched, built and put online.

!!! note "Where the check runs"
    A public repository, one you connected with the GitHub button, a folder and a `.zip` are read by your browser. Nothing of them reaches us. Any other Git address is looked at by your own server, which waits for your answer when it has to.

## What runs on the server { #server }

| | |
|---|---|
| PostgreSQL 17 or 15 | The image of Supabase, with its schemas, extensions and roles. Your migrations run on it as they are |
| Auth, REST, Storage, Realtime, GraphQL, Edge Functions | [API Maker Enterprise](/v4/docs/enterprise/index.html), which answers Supabase's APIs |
| Your pages and programs | Built on the server, each in a container |
| A web server with HTTPS | `app.…` for your app, `api.…` for supabase-js, `admin.…` for the panel, and domains of your own |
| Valkey, the log, the backups | Every day, and one before each deployment with migrations |

It is a whole server with a terminal, files and logs of its own. Somebody who changes something on it by hand breaks nothing for long : every ten minutes, and before every deployment, what belongs to the project is compared and put back. Your databases, files and secrets are never overwritten.

## A deployment { #deployment }

| Step | What it does | When it stops |
|---|---|---|
| Ready ? | Looks at the server, and puts back what somebody removed | |
| Fetch | The commit, or the archive | Your app goes on |
| Check | The same look as in the form. A new point which does not work here waits for you | It asks |
| Build | Each page and program of which something changed | Your app goes on, and the database was not touched |
| Back up | The whole database, when there are new migrations | |
| Migrate | Each new file of `supabase/migrations`, in a transaction of its own | It says which file and which line. The old pages go on |
| Switch | Functions, settings, pages and programs, all at once | The version before comes back |
| Look | Asks every address | |

- **Go back** : every version of the last ones stays on the server. Going back takes some seconds, and leaves the database as it is.
- **Migrations before the build** : for pages which read a table while they are built. It is a switch under **Settings**, and a run which stops because of it offers it.
- **A migration somebody ran by hand** fails, because its table is there already. **It is there already** notes it as done, and goes on with the next one. **Show the SQL** opens the file which failed.
- **Steps of your own** : commands before the build or after it is online, in any image, such as your tests.
- **Too little memory for a build** : the run says how much it takes, and offers a larger server, more swap, [a server only for builds](pages-and-programs.md#memory), or [a build on your computer](cloud-cli.md#prebuilt).

### Pushes { #pushes }

- **The GitHub button** tells us of every push, and opens private repositories. You choose which ones at GitHub.
- **Any other Git host** : enter the webhook address from **Settings**. Without it your server looks for a new commit every few minutes.
- **An archive** is deployed when you send one, also [from the command line](cloud-cli.md).

### An environment for each branch { #previews }

With the GitHub button, a pull request or a branch gets a server, a database and an address of its own, and loses them again when it is merged or nobody pushed for some days. Its database has what your migrations and `seed.sql` make, never the data of your people. Each costs what its server costs, by the day, so you set how many there may be.

## The new addresses { #addresses }

The part **Guide** opens by itself after the first deployment, and comes as a mail. It lists every address, the old one and the new one, and what has to be changed somewhere else : the callback of each sign-in provider which is on, webhooks of Stripe and others, places in your code, secrets of GitHub Actions. A light turns green once somebody asked there.

- **Copy for your AI assistant** gives Claude Code, Cursor or Codex a text with the places and the new values. No secret is in it.
- **Test everything** signs a person up, reads a table, sends a file, joins Realtime, asks every function and opens each page. It leaves nothing behind.

With another domain the guide is back : every light is off, and what is open then is listed again.

!!! tip "People stay signed in"
    Their sessions come along. But a browser keeps its session under a name made from the address of the project, and does not find it at a new one. The guide has the line for `createClient` which keeps everybody signed in.

### Keep the old keys { #keys }

In the first step you can enter the JWT secret and the keys your project had at Supabase. Then people stay signed in, and an app on a phone needs no new key. Apps which have `https://<ref>.supabase.co` built in need a domain of your own first : put one in front of your old project, wait until people updated, then let it lead here.

## Secrets { #secrets }

Values of Edge Functions, `env(NAME)` of `config.toml` and variables of your pages are entered under **Secrets**. They are kept encrypted, and no page shows one again. What we know ourselves is filled in : the address of the API, its keys, the database, Valkey, the addresses of your programs, and secrets which only have to be random.

Nobody can read secrets out of a project at Supabase, so you enter them once. You can paste a whole `.env`. What a function or the settings read counts at once, also a secret of Vault and the one of a sign-in provider. A program starts again with its new values, and pages which have one built in are built again.

`supabase/functions/.env` in your repository is for your computer. As at Supabase, no function reads it online : it has addresses of `127.0.0.1`, and passwords everybody knows who reads the repository. The report asks for each name from it which your functions need. Names which mean the project itself, such as `SB_PUBLISHABLE_KEY`, are filled in.

## What it costs { #costs }

The server, by its size, and its daily backup. It is charged by the day, so a day of trying costs a fraction of a month. There is no price per user, per row, per function call or per build. See [the prices]({{ am.cloud }}/pricing).

## What is not the same { #differences }

[Compatibility](compatibility.md) lists every part. What people ask about most :

- **Mails** need a mail server of your own, as they do for a real project at Supabase.
- **One server** is one place. For more traffic, take a larger one, or several API Maker servers with their files in S3 storage.
- **The Edge network** : functions run on your server, not near every visitor.
- **Vercel's own services** (KV, Blob, Edge Config) have no counterpart. Next.js makes its pictures smaller itself, as it does everywhere. What `vercel.json` says about headers, redirects, rewrites and cron jobs is taken over.

After an update of API Maker your project is looked at once more, and a mail says what works now and did not before.

**Something behaves differently than on Supabase, and is not listed ?** Open the report of your project and press **Tell us**. The ticket knows the version already. What is right becomes a test, so it can not come back.

Supabase is a trademark of Supabase Inc. API Maker Cloud is not connected to it.

## Read on { #next }

- [Bring the data, and switch](cloud-data.md)
- [Pages and programs](pages-and-programs.md)
- [The command line](cloud-cli.md)
- [On a server you look after yourself](production.md)
