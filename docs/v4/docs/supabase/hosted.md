---
title: Move a supabase.com Project to Your Own Server
description: "Migrate a hosted Supabase project to API Maker: pull the schema and Edge Functions, dump rows and users, import, copy Storage files, set keys."
keywords: migrate from supabase, supabase to self hosted, supabase db dump, supabase export data, supabase export users, move supabase project, leave supabase, supabase migration guide, api maker
---

# Move a project of supabase.com

A project hosted on supabase.com moves step by step : its schema and functions, its rows, its files, its secrets, then your app. Your users keep their passwords. The hosted project goes on working while you try.

!!! abstract "In short"
    - `supabase pull` brings the schema, the settings and the Edge Functions into your repository.
    - `supabase db dump --data-only` writes the rows, the users of Auth included.
    - `npx api-maker supabase import --db=fresh` makes the new database from your migrations. `psql` loads the rows.
    - `npx api-maker supabase storage pull` copies the files of Storage.
    - Do it once on your computer, then again on [your server](production.md).

!!! tip "Or let API Maker Cloud do it"
    [API Maker Cloud](cloud.md) takes the repository and a connection string, and does all of this page on a server of your own : [the data](cloud-data.md) is synced as often as you like, compared, and switched on a day you choose.

## What you need

- The [Supabase CLI](https://supabase.com/docs/guides/local-development/cli/getting-started) 3.6 or newer (`supabase --version`), signed in (`supabase login`), and the password of your database.
- Docker, `psql` ([PostgreSQL's command line](https://www.postgresql.org/download/)), and Node.js 22 or newer.
- The repository of your app.

## 1. Bring the project into your repository { #pull }

```sh
supabase init                               # only when the repository has no supabase/ folder
supabase link --project-ref <project-ref>
supabase pull                               # settings, migrations, the schema, every Edge Function
```

`supabase pull` writes what changed in the dashboard as a new migration, so the folder `supabase/` holds the whole schema. It asks first, because it also notes that migration in the hosted project's own list. Commit the result.

!!! danger "Update an older CLI first"
    The pull of an older CLI can leave out a right you took away from a function (`revoke execute on function … from anon`). In the new database, everyone could call that function. The current CLI writes each `revoke`, and adds the ones your older migrations miss. So pull once, even when your migrations look complete.

    Does your project keep new tables closed (the switch « Default privileges for new entities » is off) ? The pull closes the ones you have. Set `"auto_expose_new_tables": false` under `"api"` in `supabase/config.jsonc` : API Maker then closes the ones you add later too ([how](migrate.md#closed-tables)).

## 2. Dump the rows { #dump }

```sh
supabase db dump --remote --data-only --use-copy \
  -x storage.buckets_vectors -x storage.vector_indexes \
  -f ../supabase-rows.sql
```

- The file holds every row of your tables, the users of Auth with their password hashes, and the list of your files.
- **Keep it out of Git**, and delete it when you are done : it holds your users.
- The two tables after `-x` belong to a service of Supabase, and only that service writes them.

## 3. Import { #import }

```sh
npm install {{ am.client_js }}
npx api-maker supabase import --db=fresh --plan     # what it will do ; nothing changes
npx api-maker supabase import --db=fresh
```

API Maker makes a PostgreSQL of its own in Docker : Supabase's schemas first, then your migrations. It writes the folder `api_maker/` beside `supabase/`. [The import report](import-report.md) names each statement, and what a person should look at.

Rename `supabase/seed.sql` before the import, when there is one : its rows for tests would stand in the way of the real ones.

## 4. Load the rows { #load }

```sh
psql --single-transaction --variable ON_ERROR_STOP=1 \
  --command 'SET session_replication_role = replica' \
  --file ../supabase-rows.sql \
  --dbname "postgresql://postgres:postgres@127.0.0.1:54322/postgres"
```

- **The engine must not run now** (`npx api-maker stop`) : it would deliver your database webhooks for every row which comes in. Its database runs on its own, in Docker.
- `session_replication_role = replica` keeps the triggers quiet : they ran once already, on Supabase.
- `npx api-maker supabase status` prints the address of the database as `DB URL`.
- All or nothing : when a line fails, nothing stays. Fix it, and run the command again.

| When it stops with | Why | Do this |
|---|---|---|
| `duplicate key value violates unique constraint` | One of your migrations already wrote that row : a bucket, a list of categories | Empty the table in the same command, before the `SET` : `--command 'truncate storage.buckets, public.categories cascade'` |
| `permission denied for table buckets_vectors` | The two tables of step 2 are in the dump | Dump again, with the two `-x` |
| `column … does not exist`, `relation … does not exist` in `auth` or `storage` | supabase.com runs a newer version of Auth or Storage | Remove that `COPY` from the file, from its line to the `\.` below it |
| `unrecognized configuration parameter` | The two PostgreSQL versions differ | Remove that `SET` line |

Look at the result : as many users as on Supabase, and your tables full.

```sh
psql "postgresql://postgres:postgres@127.0.0.1:54322/postgres" \
  -c 'select count(*) from auth.users'
```

Then compare who may call your functions. Run this in the SQL editor of supabase.com, and on the new database. Both lists must be the same :

```sql
select p.oid::regprocedure::text as function, r.name as open_to
from pg_proc p, (values ('anon'), ('authenticated')) r(name)
where p.pronamespace = 'public'::regnamespace
  and has_function_privilege(r.name, p.oid, 'execute')
order by 1, 2;
```

### What a dump does not bring { #by-hand }

| On Supabase | Do this |
|---|---|
| Cron jobs made in the dashboard | They are rows of `cron.job`. Write each one in a migration : `select cron.schedule('name', '0 3 * * *', $$…$$);` |
| Queues (pgmq) | Make each one again in a migration, with its grants and its policies : `select pgmq.create('emails');`. Let your workers empty the old ones first : messages which still wait stay behind |
| Secrets of Vault | They are sealed with a key of that project. Make them again : `select vault.create_secret('the value', 'the name');` |
| Passwords of database roles you made | `alter role my_role with password '…';` |
| Settings of Auth changed in the dashboard | `supabase pull` writes them into the settings of `supabase/` : read their `auth` part once |

## 5. Copy the files of Storage { #files }

The rows name your files. The bytes are still with Supabase :

```sh
SUPABASE_SECRET_KEY=<the secret key of your Supabase project> \
  npx api-maker supabase storage pull --from https://<project-ref>.supabase.co
```

Each file gets a line, `copied`, `missing`, `changed` or `failed`. Run it again at any time : files already here are skipped. [Storage](storage.md#bring-the-files-of-your-supabase-project) has every option.

## 6. Secrets, mails, sign-in providers and keys { #secrets }

**The secrets of the Edge Functions.** Supabase shows their names, never their values. Set them from your own notes :

```sh
npx api-maker supabase secrets set --env-file ./functions.env
```

**The mails and the SMS.** On your server your own provider sends them, and one command writes the function which does it ([every provider](mail.md#production)). The provider you set on supabase.com goes on : take its keys along.

```sh
npx api-maker hook new send-email --provider=resend
npx api-maker hook new send-sms --provider=twilio    # phone sign-in
```

On your computer there is nothing to set : the panel shows every mail and every SMS. A Send Email or Send SMS hook your project has already goes on working.

**The OAuth providers.** Their IDs and secrets are under `auth.external` in the [settings of `supabase/`](project-mode.md#supabase-settings), each secret as `env(NAME)`. In the console of each provider, add the new callback : `https://<your API>/auth/v1/callback`.

**The keys.** Your server gets [keys of its own](production.md#keys). Apps you can not update at once, such as a mobile app behind your own domain, may go on with the old ones : put the publishable key, the secret key and the JWT secret of the hosted project into the variables of that page. Then only the address changes.

## 7. Point your app at it

```sh
npx api-maker dev          # the engine, on the ports Supabase uses on a computer
```

Set `SUPABASE_URL` and the publishable key of your app to the ones `npx api-maker supabase status` prints. The code of the app stays as it is, supabase-js included ([how](keep-supabase-js.md)). Sign in with an account of the hosted project, open a page with rows, upload a file, call a function.

People sign in again after the move : the new server signs its own tokens. Their passwords, their linked accounts and their data are the same.

## The day you switch

1. Put the backend on [your server](production.md), and try it there with a first copy of the rows.
2. Tell your users, and stop the writes to the old project.
3. Empty the database of the server (below), then do steps 2, 4 and 5 again there : the last rows, the last files.
4. Start the engine. Change the URL and the key of your app, and deploy it.
5. Keep the Supabase project for some days before you delete it.

To empty the database of the engine, stop the engine, remove its container and its volume, and start the engine once : it makes a new database from your migrations.

```sh
docker rm -f am-db-my-app          # am-db-<name> : [project] name of api_maker/config.toml
docker volume rm am-db-my-app      # the volume which [db] docker names there
```

!!! danger "This deletes the database of the engine"
    Run it only against a copy you can make again.

## Related

- Your data comes from MySQL, SQL Server, Oracle or MongoDB ? [Its types on PostgreSQL](/v4/docs/databases/data-types.html)
- [On your own server](production.md) : keys, HTTPS, start at boot, backups.
- [Compatibility](compatibility.md) : what works, and what is not done yet.
- Supabase's own guide for its side : [Restore a Platform Project to Self-Hosted](https://supabase.com/docs/guides/self-hosting/restore-from-platform).
