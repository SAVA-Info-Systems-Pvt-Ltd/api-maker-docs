---
title: Supabase Row Level Security on Your Own Server
description: "Supabase RLS policies work on API Maker as they are: the keys, the roles anon, authenticated and service_role, auth.uid(), and the policies people write most."
keywords: supabase multi tenant, supabase rls test, supabase policy example, pgtap, supabase rls, row level security, supabase policies, rls examples, auth.uid, anon, authenticated, service_role, apikey, x-supabase-authorization, self-hosted, api maker
---

# Row Level Security, keys and roles

Your Row Level Security policies work on API Maker as they are : PostgreSQL applies them to every request. The project's key names the role, a user's JWT makes it `authenticated` with its claims, and the policies of the tables decide the rows. The same callers reach API Maker's own APIs, with the same rules.

!!! abstract "In short"
    - `anon`, `authenticated` and `service_role`, from the `apikey` header and the user's JWT, as Supabase's gateway reads them.
    - PostgreSQL applies the policies : each request runs as the caller's role, with its claims.
    - A project moved from Supabase runs on PostgreSQL only : its tables, policies and functions stay there.

## Keys and roles

| The request carries | It runs as |
|---|---|
| The anon key, or a publishable key (`sb_publishable_…`) | `anon` |
| The service role key, or a secret key (`sb_secret_…`) | `service_role` : every policy passes, as on Supabase |
| A key, and a user's JWT in `Authorization: Bearer …` | the role of the JWT (`authenticated`), with its claims |
| No key | `401`, `No API key found in request` |

`auth.uid()`, `auth.jwt()`, `auth.role()` and `current_setting('request.jwt.claims')` give the caller inside the policies and the functions, as on Supabase.

## API Maker's own APIs

The project's account has a group per role (`anon`, `authenticated`, `service_role`), made by the importer from the `grant`s of the migrations. A request to a generated API, a custom API or a WebSocket event of the account may carry Supabase's credentials instead of an API user's token :

| Header | What |
|---|---|
| `apikey` | a key of the project : its role picks the group |
| `x-supabase-authorization` | `Bearer <user's JWT>` : the role and claims of the user |

The code reads the caller's claims in `g.req.auth.authSupabase` (`role`, `sub`, `email`, `app_metadata`…). The instance of the project's database runs each request as that role (`rowLevelSecurity : { enabled: true }` in its YAML), so the policies of PostgreSQL decide the rows on these APIs too.

These APIs can keep their answers in Redis ([automatic caching](../features/automatic-caching.md)). Each user gets answers of their own, and a write drops the kept answers of the table, over `/rest/v1` too. This needs API Maker 4.8.1 or newer : up to 4.8.0, leave caching off in such a project.

## On PostgreSQL

A project moved from Supabase keeps its database : PostgreSQL, with Supabase's schemas. Its tables, policies and functions stay there, and only PostgreSQL runs them : Supabase's APIs work on PostgreSQL alone.

The engine builds the SQL PostgREST would build and runs it as the caller's role, with the claims of its JWT in `request.jwt.claims`. Policies, `security definer` functions, restrictive policies, `force row level security` : PostgreSQL decides, as on Supabase. The page **Policies** of the panel lists each table and policy as the database has them.

## The policies people write most { #examples }

```sql
alter table public.tasks enable row level security;

-- Everyone reads
create policy "Anyone reads" on public.tasks for select using (true);

-- Each user reads and writes their own rows
create policy "Own rows" on public.tasks for all to authenticated
  using (owner = (select auth.uid())) with check (owner = (select auth.uid()));

-- The members of a team. The function reads the table of members without a policy of its own in the way
create function public.is_member(team bigint) returns boolean
  language sql stable security definer set search_path = ''
  as $$ select exists (select 1 from public.team_members where team_id = team and user_id = (select auth.uid())) $$;

create policy "Team rows" on public.tasks for select to authenticated using (public.is_member(team_id));
```

- `using` decides the rows a request sees, changes or deletes. `with check` decides the rows it may write.
- A table with Row Level Security on and no policy shows nothing, to anyone but the service role.
- `(select auth.uid())`, with its `select`, is worked out once for the query, not once for each row : faster on a large table.
- Refused ? [Error 42501](error-codes.md#42501) says why, and what to change.

## Two teams, one table, step by step { #two-teams }

Two companies use the same app and the same table of tasks. Each must see its own rows only.

**1. Write who may see a row.** One function says whether the caller is in a team. The policies ask it :

```sql
create function public.is_team_member(team bigint) returns boolean
  language sql stable security definer set search_path = ''
  as $$ select exists (select 1 from public.team_members m
                       where m.team_id = team and m.user_id = (select auth.uid())) $$;

alter table public.tasks enable row level security;

create policy "Members see tasks" on public.tasks for select to authenticated
  using (public.is_team_member(team_id));
create policy "Members add tasks" on public.tasks for insert to authenticated
  with check (public.is_team_member(team_id));
create policy "Members change tasks" on public.tasks for update to authenticated
  using (public.is_team_member(team_id)) with check (public.is_team_member(team_id));
```

**2. Look at them as PostgreSQL holds them**, on the page **Supabase → Policies** of the panel. It also says which tables have Row Level Security off :

--8<-- "docs/v4/common/screens/sb-policies.html"

**3. The same call, three callers.** The code of the app has no filter by team, and still nobody sees the rows of others :

```ts
await supabase.from('tasks').select('id, title')
// Maya, of team 1      8 tasks, all of her team
// Lena, of team 2      2 tasks, all of hers
// nobody signed in     []

// Lena writes into team 1
await supabase.from('tasks').insert({ team_id: 1, project_id: 1, title: 'x' })
// 403 42501 : new row violates row-level security policy for table "tasks"

// Lena changes a task of team 1 : it is not hers, so there is nothing to change
await supabase.from('tasks').update({ status: 'done' }).eq('id', 3).select()      // []
```

**4. Test it, so it stays that way.** A policy breaks easily in the next migration. A few lines of pgTAP say what must never happen :

```sql title="supabase/tests/tasks_test.sql"
begin;
select plan(2);
select set_config('request.jwt.claims', json_build_object('role', 'authenticated',
  'sub', (select id from auth.users where email = 'lena@harbor-cafe.example'))::text, true);
set local role authenticated;
select is((select count(*)::int from public.tasks where team_id = 1), 0, 'Lena sees no task of team 1');
select is((select count(*)::int from public.tasks where team_id = 2), 2, 'Lena sees her own');
select * from finish();
rollback;
```

```sh
npx api-maker supabase test db      # All tests successful. Result: PASS
```

## Ask as a user { #as-a-user }

To try a policy, run a query as a user :

```sql
begin;
set local role authenticated;
set local request.jwt.claims = '{"sub": "<user id>", "role": "authenticated"}';
select * from public.tasks;
rollback;
```
