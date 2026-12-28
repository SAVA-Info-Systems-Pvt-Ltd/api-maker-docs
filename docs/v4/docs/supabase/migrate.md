---
title: Migrate from Supabase to API Maker in One Command, and Back
description: "npx api-maker supabase import moves a Supabase project: a restore point first, your data copied, the engine started. supabase restore brings it back."
keywords: migrate from supabase, supabase migration, supabase to api maker, leave supabase, restore point, rollback, supabase import, supabase restore, api maker launchpad
---

# Move a project of your computer, and go back

`npx api-maker supabase import` moves a Supabase project of your computer to API Maker in one go, and `npx api-maker supabase restore` brings it back exactly as it was. API Maker Launchpad does the same from its page **Supabase To API Maker**, with every step on screen. Your project is on supabase.com ? [Move a project of supabase.com](hosted.md).

!!! abstract "In short"
    - A **restore point** comes first : the commit of your code, and an archive of Supabase's database.
    - API Maker gets **its own copy** of the database : Supabase's own data is read, never written.
    - `api_maker/` is written from `supabase/`, and committed on a branch of its own when you ask.
    - **Going back** puts your code back on its commit, moves `api_maker/` away and, when you ask, puts Supabase's database back from its archive.

## With API Maker Launchpad

Open **Supabase To API Maker** in the sidebar of Local mode, then **Add a Supabase project** : the folder of your app, the one that holds the folder `supabase`. Nothing in it changes yet. Each project is a tile : Supabase's ports and containers, and once moved, API Maker's addresses, its database and Redis, the compatibility of the import and the restore point.

**Migrate to API Maker** opens four screens :

1. **Check** : Docker, git, Supabase's containers and volumes, the ports. What must be answered first is said with a button that answers it : uncommitted changes open the commit dialog (a message, the current branch or a new one), a folder without git becomes a repository, Supabase's running containers are stopped.
2. **Choices** : the database (a copy of Supabase's data, a fresh one with your migrations and seed, or an existing PostgreSQL), Redis, the ports, the archive, the branch of `api_maker/`, and whether API Maker starts at the end.
3. **Review** : the steps, in order.
4. **Migrate** : each step as API Maker does it, with its log. At the end, the addresses of the API and of the admin panel.

**Back to Supabase** on the tile says what will happen, commits your uncommitted changes first (so they are kept), and goes back. **Logs** shows the steps of the last operation, its log, API Maker's own log and the restore points.

The page runs the newest version of API Maker, installed once in the cache of the app. Another version can be chosen at the top of the page.

## With the command line

```sh
npx api-maker supabase import --plan                           # what it would do, what to answer first ; nothing changes
npx api-maker supabase import --stop-supabase --branch --start
```

| Step | What it does |
|---|---|
| Check | The [settings of `supabase/`](project-mode.md#supabase-settings), Docker, git, the ports. Nothing changes before everything is answered. |
| Restore point | The commit of your code (your changes committed first with `--commit=<message>`), kept with the time of the move. |
| Supabase's containers | Stopped and removed when they hold the database or the ports, as `supabase stop` does : their data stays in their volumes. |
| Archive | A gzipped copy of Supabase's database volume, with its SHA-256, in the restore point. |
| `api_maker/` | Written from `supabase/` (the files you changed are kept), its settings pointing at API Maker's database and Redis. |
| Database | `copy` : a new volume, file for file the database of Supabase. `fresh` : Supabase's schemas, then [what the settings give a new database](#new-database), your migrations and your seed. `url` : a PostgreSQL of its URL. |
| Types | `api_maker/types/database.types.ts`, read from the database. |
| Storage | The files of Supabase Storage, copied into `api_maker/data/storage`. |
| Commit | `api_maker/` committed on its own branch (`--branch`, by default `api-maker`) : your branch does not change. |
| Start | The engine of the project, on Supabase's ports. |

| Option | |
|---|---|
| `--plan` (`-o json`) | The plan : what is there, each step, what to answer first. |
| `--db=copy\|fresh\|url` | API Maker's database. `--db-image=<image>`, `--db-port=N`, `--db-url=<postgresql://…>` (kept in `api_maker/.env.secrets`). |
| `--redis=docker\|url` | API Maker's Redis. `--redis-port=N`, `--redis-url=<redis://…>`. |
| `--api-port=N`, `--panel-port=N` | Other ports than Supabase's. |
| `--commit=<message>`, `--commit-branch=<name>` | Commit your changes first, on your branch or on a new one. |
| `--git-init`, `--no-git` | A folder without git : make a repository, or go on without a restore point of the code. |
| `--stop-supabase` | Stop Supabase's containers when they are in the way. |
| `--branch[=<name>]` | Commit `api_maker/` on a branch of its own. |
| `--no-archive`, `--no-storage`, `--copy-again` | No archive ; no copy of Storage ; copy Supabase's database again over API Maker's copy. |
| `--start` | Start API Maker at the end. |
| `--progress=json` | One JSON object a line : what API Maker Launchpad reads. |
| `--convert-only` | Only `api_maker/` written from `supabase/` : no restore point, no database, no commit. `--dry-run` : its report, nothing written. |

### What a new database gets { #new-database }

A new database (`--db=fresh`, or `[db] docker` at its first start) is made as `supabase start` makes one, in this order :

1. Supabase's own schemas : `auth`, `storage`, `realtime` and the others.
2. `"auto_expose_new_tables": false` in the settings : new tables are closed ([below](#closed-tables)).
3. The secrets of `[db.vault]`, written into Vault. A secret of the same name gets the new value.
4. `supabase/roles.sql`, when the file is there : your own roles.
5. Your migrations, in order.
6. The seed, unless `[db.seed] enabled = false` : the files of `sql_paths` (`./seed.sql` unless said). A path may be a file, a folder (its `.sql` files) or a pattern such as `./seeds/*.sql`. Each file runs once, and `supabase_migrations.seed_files` keeps its SHA-256, as Supabase keeps it.

What each step did is said as it runs. `[storage.buckets]` are made when the engine starts ([Storage](storage.md#buckets-of-the-settings)).

### Are new tables closed in your project ? { #closed-tables }

`"auto_expose_new_tables": false` in the settings of `supabase/` gives the keys of your app no right on a new table. A new database of API Maker follows it, as `supabase start` does. Before your migrations, `anon`, `authenticated` and `service_role` lose the rights they get by default on the tables, views and sequences which `postgres` makes in `public`. A table is open to them only after a `grant`.

A function stays open to everyone (`PUBLIC`), as in PostgreSQL and on Supabase. Close one with `revoke execute on function … from public` in its migration.

A copy of Supabase's database (`--db=copy`) keeps every right as it is.

### What to answer first

What has to be answered first is said with the option that answers it :

| Said | Answer |
|---|---|
| Changes are not committed | `--commit=<message>` (`--commit-branch=<name>`) |
| Not a git repository | `--git-init`, or `--no-git` |
| Supabase runs | `--stop-supabase` |
| A port is used by another program | `--api-port`, `--panel-port`, `--db-port` or `--redis-port` |
| No database volume to copy | `--db=fresh` |
| No image of Supabase's PostgreSQL | `--db-image=<image>` : the one `supabase start` used |
| Docker does not answer | Start Docker |

Run `import` again after a change of `supabase/` : a new restore point, `api_maker/` brought up to date (the files you changed are kept, the new version beside them), API Maker's copy of the database kept as it is (`--copy-again` copies Supabase's database again). `npx api-maker supabase migrate` is the same command under another name : API Maker Launchpad runs it.

## Going back

```sh
npx api-maker supabase restore --list
npx api-maker supabase restore                       # the newest restore point
npx api-maker supabase restore --database --start-supabase
```

- API Maker's engine stops, and its database and Redis containers (`--delete-copy` deletes them, and the volume the migration made).
- Your code goes back to the commit of the restore point, on its branch. Whatever was committed since stays on its branch, or on a new branch `api-maker-saved-<time>` : nothing is lost. Uncommitted changes are committed first with `--commit=<message>`.
- `api_maker/`, when the migration made it, is moved into the restore point with API Maker's local data, so the folder is exactly as before.
- `--database` puts Supabase's database volume back from the archive, after its SHA-256 is checked. Supabase's database was never written by the migration : this is for a database that changed since.
- `--start-supabase` runs `supabase start` of your project.

Restore points are kept outside your project : `~/Library/Application Support/api-maker/restore-points` on macOS, `%LOCALAPPDATA%\api-maker\restore-points` on Windows, `~/.local/share/api-maker/restore-points` on Linux (`AM_RESTORE_POINTS` names another folder). `restore --delete=<id>` deletes one.

Exit codes : `0` done, `1` something must be answered first (nothing was changed), `2` a step failed : the restore point is there, `npx api-maker supabase restore` goes back.

## Next

- [Keep supabase-js](keep-supabase-js.md) : your app on API Maker without a change in its code.
- [On your own server](production.md) : keys of your own, HTTPS, start at boot, backups.
- [Mail and SMS](mail.md) : nothing to set on your computer, your own provider on the Internet.
- [The import report](import-report.md) : what each statement of your migrations became.
- [The api_maker folder](project-mode.md) : its settings.
- [`g` in your app](g.md) : the calls of API Maker's code from your server, beside supabase-js.
