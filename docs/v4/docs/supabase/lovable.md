---
title: Self-Host the Backend of a Lovable, Bolt or v0 App
description: "Move the backend of a Lovable, Bolt, v0 or Cursor app to your own server: the same supabase-js code, its migrations, Edge Functions, users and rows."
keywords: vite_supabase_url, vite_supabase_publishable_key, lovable storage limit, lovable supabase storage quota, lovable self host, lovable own backend, lovable supabase migration, export lovable database, lovable cloud alternative, bolt supabase, v0 supabase, cursor supabase, self host ai app, api maker
---

# Lovable, Bolt, v0 and Cursor apps

Apps made with an AI builder mostly talk to Supabase : their code calls supabase-js, and their repository holds the migrations and the Edge Functions in `supabase/`. API Maker answers the same APIs, so such an app keeps its code and gets a backend on your own server. It is free and open source.

!!! abstract "In short"
    - The repository brings the schema and the functions. The export brings the rows and the users, with their passwords.
    - `npx api-maker supabase import --db=fresh` makes the database. `pg_restore` loads the rows.
    - Two variables of the app change : the URL and the publishable key.
    - Calls which run through the builder itself, such as Lovable's AI, need a provider of your own.

## Which apps ? { #which }

| Made with | Its backend | What to read |
|---|---|---|
| Lovable, with the built-in backend (Lovable Cloud) | A Supabase backend which Lovable runs | This page |
| Lovable, with your own Supabase project | supabase.com | [Move a project of supabase.com](hosted.md) |
| Bolt, v0, Cursor, Claude Code… with a Supabase project | supabase.com | [Move a project of supabase.com](hosted.md) |
| Any app whose code calls supabase-js | Supabase | One of the two |

The steps below are for Lovable's built-in backend. The facts about Lovable come from [its own guide](https://docs.lovable.dev/tips-tricks/external-deployment-hosting), read on 29 December 2026.

## The names in the .env { #names }

The `.env` of the repository says which backend the app uses. Change the values, and the app has a new backend. The code stays.

| Name | What it is | Set it to |
|---|---|---|
| `VITE_SUPABASE_URL` | The address of the backend, for the browser | `https://api.example.com`, your server. While you try : `http://127.0.0.1:54321` |
| `VITE_SUPABASE_PUBLISHABLE_KEY` | The key a browser may have | `PUBLISHABLE_KEY` of `npx api-maker supabase status -o env` |
| `SUPABASE_URL`, `SUPABASE_PUBLISHABLE_KEY` | The same two, for the server part of a newer app | The same two values |
| `VITE_SUPABASE_PROJECT_ID` | The name of the project at Supabase | It names no server. Look for it in your code before you remove it |

Values of names which begin with `VITE_` are written into the pages when they are built. After a change, build again : a restart is not enough. They are for everybody to read, so a secret key never goes into one.

## How much may you store ? { #storage }

| Backend | All files together | One file |
|---|---|---|
| Lovable's built-in backend | Its docs name no number. What you store and what visitors load use up credits | No number either |
| Your own project at supabase.com | 1 GB on the free plan. 100 GB on Pro, then $0.0213 for each GB and month | 50 MB on the free plan, up to 500 GB on Pro |
| API Maker on your server | The disk of the server, or [your S3 bucket](storage.md#your-own-s3-bucket) | 50 MiB, unless `[storage] file_size_limit` says more |

From the docs of [Lovable](https://docs.lovable.dev/introduction/plans-and-credits) and [Supabase](https://supabase.com/docs/guides/platform/manage-your-usage/storage-size), read on 29 December 2026.

## 1. Get the code

In Lovable, connect the project to a repository (Git sync, on every plan), then clone it :

```sh
git clone https://github.com/you/my-lovable-app.git
cd my-lovable-app
npm install
```

What kind of app is it ? This line finds nothing in an older one :

```sh
grep -E "tanstack-config|react-start|nitro" package.json
```

- **An older app** is React and Vite : `npm run build` makes plain files, in `dist/`.
- **A newer app** is TanStack Start : it has a server part, a program of Node.js. Its host must run that program.

Then look for the migrations :

- **`supabase/migrations/`** : go on with step 2.
- **`drizzle/migrations/`** : API Maker does not read that folder. Run its SQL files yourself after step 2, in the order of `drizzle/migrations/meta/_journal.json`, with `psql` against the database of step 2.

## 2. Import

```sh
npm install {{ am.client_js }}
npx api-maker supabase import --db=fresh --plan     # what it will do ; nothing changes
npx api-maker supabase import --db=fresh
```

You get the folder `api_maker/`, and a PostgreSQL in Docker with Supabase's schemas and the tables of the app. [The import report](import-report.md) names what a person should look at.

The container of the database is called `am-db-<name>`. The name is `project_id` in the settings of `supabase/` : for a Lovable app, a word of 20 letters. `docker ps` shows it. The commands below say `am-db-my-app`.

## 3. Load the rows and the users

In Lovable : **More → Database → Manage → Settings → Export data**. Lovable mails you when the export is ready. Download it from **More → Storage**. It is an archive of PostgreSQL, `….backup`, and it holds the accounts with their password hashes : keep it out of Git.

```sh
DB=am-db-my-app
docker cp my-export.backup $DB:/tmp/app.backup

# The rows of auth, public and storage, without the lists the services keep for themselves
docker exec $DB sh -c "pg_restore --list /tmp/app.backup \
  | grep -E ' (TABLE DATA|SEQUENCE SET) (auth|public|storage) ' \
  | grep -vE ' (schema_migrations|migrations|buckets_vectors|vector_indexes) ' > /tmp/rows.list"

# The buckets the migrations made are in the export too
docker exec $DB psql -U supabase_admin -d postgres -c 'truncate storage.buckets cascade'

docker exec $DB pg_restore -U supabase_admin -d postgres \
  --data-only --disable-triggers --single-transaction \
  --use-list=/tmp/rows.list /tmp/app.backup
```

All or nothing : when a row fails, nothing stays.

<div class="am-says" markdown>

| When it says | Do this |
|---|---|
| `duplicate key value violates unique constraint` | A migration already wrote that row. Empty that table as the buckets above, and run `pg_restore` again |
| `column … does not exist` in `auth` or `storage` | The export comes from a newer version. Take that table out of `/tmp/rows.list`, with one more word in the second `grep` |

</div>

## 4. The files

In Lovable, download the files of your buckets (**More → Storage**) into a folder per bucket : `files/<bucket>/<path>`. Start the engine, and upload them into the buckets of the same names :

```js
// upload-files.mjs : run with  SUPABASE_SECRET_KEY=… node upload-files.mjs
import { readdir, readFile } from 'node:fs/promises'
import { extname } from 'node:path'
import { createClient } from '@supabase/supabase-js'

const types = {
  '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp',
  '.gif': 'image/gif', '.svg': 'image/svg+xml', '.pdf': 'application/pdf', '.mp4': 'video/mp4',
}
const supabase = createClient('http://127.0.0.1:54321', process.env.SUPABASE_SECRET_KEY)

for (const bucket of await readdir('files')) {
  for (const path of await readdir(`files/${bucket}`, { recursive: true })) {
    const contentType = types[extname(path).toLowerCase()]
    if (!contentType) continue   // a folder, or a type to add above
    const { error } = await supabase.storage.from(bucket)
      .upload(path, await readFile(`files/${bucket}/${path}`), { contentType, upsert: true })
    console.log(error ? `failed    ${bucket}/${path} : ${error.message}` : `uploaded  ${bucket}/${path}`)
  }
}
```

A file uploaded with the secret key has no owner. When your policies look at the owner of a file (`owner_id`), keep the owners aside before the upload, and put them back after :

```sh
# Before
docker exec $DB psql -U supabase_admin -d postgres \
  -c 'create table public.file_owners as select bucket_id, name, owner, owner_id from storage.objects'

# After
docker exec $DB psql -U supabase_admin -d postgres \
  -c 'update storage.objects o set owner = f.owner, owner_id = f.owner_id from public.file_owners f where f.bucket_id = o.bucket_id and f.name = o.name' \
  -c 'drop table public.file_owners'
```

## 5. Secrets, sign-in and AI calls

- **Secrets of the functions** : `npx api-maker supabase secrets set NAME=value`, or `--env-file <file>`. The export does not hold them.
- **Mails of sign-up and password reset** : your own provider sends them from now on. `npx api-maker hook new send-email` writes the function ([Mail and SMS](mail.md#production)). On your computer nothing has to be set.
- **Google, GitHub and other providers** : write them under `auth.external` in the [settings of `supabase/`](project-mode.md#supabase-settings), and add the new callback in the provider's console : `https://<your API>/auth/v1/callback`.
- **AI features and app connectors** run through Lovable. After a move, call a provider of your own : for example from an Edge Function, with its key in the secrets.

## 6. Point the app at it

```sh
npx api-maker dev                      # the engine
npx api-maker supabase status          # its URL and its keys
```

The code of the app stays as it is : it [keeps supabase-js](keep-supabase-js.md). In the `.env` of the app :

```sh
VITE_SUPABASE_URL=http://127.0.0.1:54321
VITE_SUPABASE_PUBLISHABLE_KEY=sb_publishable_…
```

A TanStack Start app also reads `SUPABASE_URL` and `SUPABASE_PUBLISHABLE_KEY` on its server. Values which start with `VITE_` go into the build : build again after a change.

Sign up with a new address first. No mail leaves your computer : it waits in the panel, with its link and its code.

--8<-- "docs/v4/common/screens/sb-mail.html"

Then sign in with an account of the old app : the passwords are the same. People who were signed in sign in once more.

## 7. Go online

[On your own server](production.md) puts the backend online, with keys of its own and HTTPS. The frontend goes wherever you like : a static host, a container, or the same server.

On the same server, one [Caddy](https://caddyserver.com/docs/install) has both, with HTTPS. The two domains point at the server :

=== "An older app : React and Vite"

    ```text title="/etc/caddy/Caddyfile"
    app.example.com {
        root * /var/www/app
        try_files {path} /index.html
        file_server
    }
    api.example.com {
        reverse_proxy 127.0.0.1:54321
    }
    ```

    Build it with `npm run build`, and copy `dist/` to `/var/www/app`.

=== "A newer app : TanStack Start"

    ```text title="/etc/caddy/Caddyfile"
    app.example.com {
        reverse_proxy 127.0.0.1:3000
    }
    api.example.com {
        reverse_proxy 127.0.0.1:54321
    }
    ```

    Build it with `NITRO_PRESET=node-server npm run build`, and run `node .output/server/index.mjs` : it listens on port 3000. Give that program `SUPABASE_URL` and `SUPABASE_PUBLISHABLE_KEY` too.

Before you change the domain, sign in, upload a file and reset a password on the new address. Lovable gives one export every 24 hours : plan the last one, and let nobody write between it and the change.

You may go on building in Lovable. It pushes its changes to your repository : new migrations run with `npx api-maker supabase migration up`.

## Related

- [Supabase alternative for Lovable apps](https://apimaker.dev/supabase-alternative/lovable), on the website.
- [Edge Functions](functions.md) : what of Deno is there.
- [Compatibility](compatibility.md) and [Questions](questions.md).
