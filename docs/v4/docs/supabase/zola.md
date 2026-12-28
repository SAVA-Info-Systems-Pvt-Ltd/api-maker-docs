---
title: Zola on API Maker, an Open Source AI Chat without Supabase
description: "Self-host Zola, the open source AI chat built on Supabase, on API Maker: its tables, policies and settings, 9 import lines changed, Ollama or any model."
keywords: zola ai chat self host, self-host zola, zola supabase, open source ai chat, open source chatgpt ui, private ai chat, ollama chat ui, chat history postgresql, next.js supabase ssr, supabase alternative, api maker
---

# Zola, a real app moved

[Zola](https://github.com/ibelick/zola) is an open source AI chat for many language models : OpenAI, Claude, Gemini, Mistral, everything on OpenRouter, and models of your own computer with Ollama. It is a Next.js app, and Supabase keeps its accounts, chats and files. This page shows how it runs on API Maker, with its own code, and how that was checked. The results and the benchmark are on [apimaker.dev/supabase-compatible-projects/zola](https://apimaker.dev/supabase-compatible-projects/zola).

!!! abstract "In short"
    - Zola has a guide and no migrations. Three files make its project : its settings, the SQL of its guide, and the policies the guide leaves to you.
    - `api-maker supabase import --start` makes the database and starts API Maker.
    - 9 import lines of Zola change, each the name of one library, to [use API Maker's client](#swap). If it keeps supabase-js, none of its code changes.
    - 66 tests of Zola's own functions pass on API Maker, with the answers Supabase gave.
    - Use API Maker 4.8.2 or newer.

<!-- am-video: zola-on-api-maker -->

## What Zola uses of Supabase { #uses }

| Part | What Zola does with it |
|---|---|
| [Database REST](rest.md) | Eight tables : people, chats, messages, projects, files, settings, feedback, and keys of model providers, which Zola encrypts first. |
| [Auth](auth.md) | Google, and guests who ask before they sign up (anonymous sign-ins). The session is in cookies, with `@supabase/ssr`. |
| [Row Level Security](policies.md) | A person reads their own chats. Everybody reads a chat which was shared. |
| [Storage](storage.md) | Two public buckets : files of a question, profile pictures. |
| [Realtime](realtime.md) | A change of the profile shows in every open window. |

The language models are not part of this : Zola speaks to them itself, with your keys or with Ollama.

## 1. Its project { #project }

You need Docker and Node.js. In a new folder :

```sh
git clone https://github.com/ibelick/zola.git
cd zola
npm install
mkdir -p supabase/migrations
```

**The settings.** Write `supabase/config.toml`. The two values of Google come from your environment ; without them, leave the block out, and Zola still takes guests.

```toml title="supabase/config.toml"
project_id = "zola"

[auth]
site_url = "http://localhost:3000"
additional_redirect_urls = ["http://localhost:3000/**"]
enable_anonymous_sign_ins = true          # guests ask before they sign up

[auth.external.google]
enabled = true
client_id = "env(GOOGLE_CLIENT_ID)"
secret = "env(GOOGLE_CLIENT_SECRET)"

[storage.buckets.chat-attachments]
public = true
file_size_limit = "10MiB"

[storage.buckets.avatars]
public = true
file_size_limit = "5MiB"
```

**The tables.** They are the SQL under « Database Schema » of Zola's `INSTALL.md`. This command copies it into a migration :

```sh
sed -n '/^### Database Schema/,/^### Storage Setup/p' INSTALL.md \
  | sed -n '/^```sql/,/^```$/p' | sed '1d;$d' \
  > supabase/migrations/20251211000000_zola.sql
```

**Who may read what.** Zola's guide asks for row level security and leaves the policies to you. These are the ones we tested, with the indexes its lists need. They work on Supabase too.

??? example "supabase/migrations/20251211000001_access.sql"

    ```sql
    -- ── What each role may ask for (explicit : new Supabase projects give the tables of `public` to nobody) ──
    grant usage on schema public to anon, authenticated, service_role;
    grant all on all tables in schema public to service_role;
    grant usage, select on all sequences in schema public to authenticated, service_role;
    grant select on public.chats, public.messages to anon;
    grant select, update on public.users to authenticated;
    grant select, insert, update, delete on public.projects, public.chats, public.messages, public.chat_attachments, public.user_keys, public.user_preferences to authenticated;
    grant insert on public.feedback to authenticated;

    -- ── Row level security ──
    alter table public.users enable row level security;
    alter table public.projects enable row level security;
    alter table public.chats enable row level security;
    alter table public.messages enable row level security;
    alter table public.chat_attachments enable row level security;
    alter table public.feedback enable row level security;
    alter table public.user_keys enable row level security;
    alter table public.user_preferences enable row level security;

    create policy "Users can view their own data." on public.users for select to authenticated using ((select auth.uid()) = id);
    create policy "Users can update their own data." on public.users for update to authenticated using ((select auth.uid()) = id) with check ((select auth.uid()) = id);

    create policy "People manage their own projects." on public.projects for all to authenticated
      using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id);

    create policy "People manage their own chats." on public.chats for all to authenticated
      using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id);
    create policy "Everybody reads a public chat." on public.chats for select to anon, authenticated using (public);

    create policy "People manage the messages of their own chats." on public.messages for all to authenticated
      using (exists (select 1 from public.chats c where c.id = chat_id and c.user_id = (select auth.uid())))
      with check (exists (select 1 from public.chats c where c.id = chat_id and c.user_id = (select auth.uid())));
    create policy "Everybody reads the messages of a public chat." on public.messages for select to anon, authenticated
      using (exists (select 1 from public.chats c where c.id = chat_id and c.public));

    create policy "People manage their own files." on public.chat_attachments for all to authenticated
      using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id);
    create policy "People send feedback in their own name." on public.feedback for insert to authenticated with check ((select auth.uid()) = user_id);
    create policy "People manage their own keys." on public.user_keys for all to authenticated
      using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id);
    create policy "People manage their own preferences." on public.user_preferences for all to authenticated
      using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id);

    -- ── Files ── (both buckets are public : reading needs no policy. Zola writes to `uploads/`, lib/file-handling.ts)
    create policy "People attach files to their chats." on storage.objects for insert to authenticated
      with check (bucket_id = 'chat-attachments' and (storage.foldername(name))[1] = 'uploads');

    -- ── Live updates ── (lib/user-store/api.ts listens for the changes of one's own row of `users`)
    alter publication supabase_realtime add table public.users;

    -- ── Indexes ── (the columns the lists and the policies ask by : what Supabase's Performance Advisor names for these tables)
    create index chats_user_id_updated_at_idx on public.chats (user_id, updated_at desc);
    create index chats_project_id_idx on public.chats (project_id);
    create index messages_chat_id_created_at_idx on public.messages (chat_id, created_at);
    create index messages_user_id_idx on public.messages (user_id);
    create index projects_user_id_idx on public.projects (user_id);
    create index chat_attachments_user_id_created_at_idx on public.chat_attachments (user_id, created_at);
    create index chat_attachments_chat_id_idx on public.chat_attachments (chat_id);
    create index feedback_user_id_idx on public.feedback (user_id);
    ```

## 2. Start it { #start }

```sh
# In the place of `supabase start`
npx --package={{ am.client_js }} api-maker supabase import --start
```

The program comes from npm, and Zola's packages stay as they are. `--plan` in the place of `--start` says what the import will do, and changes nothing. You have a Supabase project of Zola already ? Then its `supabase/` folder is enough, and its database comes along : [move a project](migrate.md). One on supabase.com : [these steps](hosted.md).

## 3. Its settings { #settings }

Zola reads `.env.local`. Ask API Maker for the address and the keys :

```sh
npx --package={{ am.client_js }} api-maker supabase status -o env
```

| Zola's setting | Value |
|---|---|
| `NEXT_PUBLIC_SUPABASE_URL` | `API_URL` |
| `NEXT_PUBLIC_SUPABASE_ANON_KEY` | `ANON_KEY` |
| `SUPABASE_SERVICE_ROLE` | `SERVICE_ROLE_KEY` : for the server only |
| `CSRF_SECRET` | `openssl rand -hex 32` |
| `ENCRYPTION_KEY` | `openssl rand -base64 32` : it locks the keys people bring. Keep a copy of it |
| `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`… | Your own keys, one or more. None with Ollama |

Then start it. Zola finds the models of Ollama by itself :

```sh
npm run dev      # Zola, at http://localhost:3000
```

A guest may ask at once, five questions a day. Zola counts them with the rights of the person who asks, so its daily limits are a courtesy and not a lock.

## 4. On your own server { #server }

[On your own server](production.md) has the keys, HTTPS, the start at boot and the backups. Three things are Zola's own, whichever backend it has :

- **HTTPS.** Zola's security headers let a browser reach its backend live over `wss://` only. So give API Maker a name with a certificate, such as `https://api.example.com`.
- **Pictures.** `next.config.ts` names the hosts whose pictures Zola may show, and it knows `*.supabase.co` only. Add yours to `images.remotePatterns` :

    ```ts title="next.config.ts"
    {
      protocol: "https",
      hostname: "api.example.com",
      pathname: "/storage/v1/object/public/**",
    },
    ```

- **Google.** The address Google sends people back to is `https://api.example.com/auth/v1/callback`. Write your site into `site_url` and `additional_redirect_urls` too.

## The 9 import lines { #swap }

To use API Maker's client in the place of supabase-js and `@supabase/ssr`, one import line changes in each of nine files. There are two kinds :

```ts
// lib/supabase/server.ts, lib/supabase/server-guest.ts, utils/supabase/middleware.ts,
// and lib/supabase/client.ts, where the function is createBrowserClient
// Before
import { createServerClient } from "@supabase/ssr"
// After
import { createServerClient } from "@sava-info-systems/api-maker-client/ssr"

// lib/api.ts, lib/usage.ts, lib/file-handling.ts, app/types/api.types.ts, app/api/chat/db.ts
// Before
import { SupabaseClient } from "@supabase/supabase-js"
// After
import { SupabaseClient } from "@sava-info-systems/api-maker-client"
```

In `package.json` the client takes the place of `@supabase/ssr`. `overrides` keeps the versions of the two libraries Zola was written with :

```json
"dependencies": {
  "@sava-info-systems/api-maker-client": "^4.8.2"
},
"overrides": {
  "@supabase/ssr": "0.5.2",
  "@supabase/supabase-js": "2.50.0"
}
```

What you gain : the engine runs [inside the process of Zola](in-process.md). Zola asks its backend dozens of times for one page, and then those questions are calls of a function, not requests. The browser goes on as before, over HTTP.

On your computer this works at once. On a server, where the address is a public name, tell Zola's process where its engine is :

```sh
API_MAKER=local
API_MAKER_PROJECT=/srv/zola/api_maker
```

## 5. Add to it { #add }

Zola keeps its calls. Beside them, the project can hold what Supabase has no place for, as files in `api_maker/src` ([items as files](../ai/items-as-files.md)). Each of these was tried on this project :

- **Another database** : an instance of MySQL, MariaDB or MongoDB, and its tables have REST APIs. A new instance is closed until a group names it : add its name to `instanceNames` in `src/groups/service_role/service_role.yaml`.
- **API Maker's own REST API for Zola's tables**, as the signed-in person : `x-supabase-authorization` carries the token, and [the policies](policies.md) decide the rows.
- **Cached answers** : `enableCaching: true` in the settings of a table keeps the answers of that API in Redis. Every write of Zola drops them ([automatic caching](../features/automatic-caching.md)).
- **An API of your own**, in TypeScript, which reads PostgreSQL and MySQL together, and **a hook** which cleans a row before it is saved.

## How it was checked { #tests }

Zola's repository has no tests. So each check was written for it, ran on Supabase first, then on API Maker, with the same code :

- **66 tests of Zola's own functions** : guests, Google sign-in up to Google's own page and back, chats, projects, messages, the daily limits, files, settings, live updates. The 175 answers Supabase gave were recorded. API Maker gives the same ones.
- **24 pages and dialogs** of its production build, opened in a browser, on a phone too.
- **A day of use**, 22 things people do : from the first question of a guest to the sign-out.
- **The same pages and the same day with API Maker's client** in the place of supabase-js. Zola's type check finds no error.
- **Its screens under load**, on two equal virtual machines of 2 vCPUs and 4 GB, with 2,000 people and 800,000 messages.

The numbers of each are on [apimaker.dev/supabase-compatible-projects/zola](https://apimaker.dev/supabase-compatible-projects/zola). The language models were a stand-in, which gives both sides the same words.

## Next { #next }

- [On your own server](production.md)
- [The engine inside your app](in-process.md)
- [Row Level Security](policies.md)
- [Compatibility](compatibility.md)
