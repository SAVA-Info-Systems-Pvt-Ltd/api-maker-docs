---
title: Supabase REST API (PostgREST) on Your Own Server
description: "/rest/v1 of API Maker answers PostgREST's grammar: select, filters, joins, sum and avg, insert, upsert, RPC, counts and errors, as Supabase does."
keywords: supabase rest api, postgrest, postgrest alternative, rest v1, supabase rpc, supabase aggregate functions, sum, avg, group by, row level security, select, embed, upsert, supabase-js, self-hosted, api maker
---

# The REST API of your tables

`/rest/v1` is the REST API Supabase gives every table. API Maker answers its requests as Supabase does (PostgREST) : the same rows, the same JSON, the same headers, the same errors. supabase-js's `from()` and `rpc()` work unchanged.

!!! abstract "In short"
    - The engine builds the SQL PostgREST would build, and runs it as the caller's role with the claims of its JWT.
    - So the policies of PostgreSQL decide the rows, for every request.
    - The schema cache is read at start, and again when a request names something it does not know.

## What is answered

| Part | Done |
|---|---|
| `select` : columns, renames, casts, JSON paths (`->`, `->>`), embedded resources (many to one, one to many, many to many, views), `!inner`, spreads, counts of embeds | Yes |
| Aggregates : `count()`, `sum()`, `avg()`, `min()`, `max()`, with groups, casts and embedded tables | Yes, [once you turn them on](#aggregates) |
| Filters : `eq`, `neq`, `gt`, `gte`, `lt`, `lte`, `like`, `ilike`, `match`, `imatch`, `in`, `is`, `isdistinct`, `fts`, `plfts`, `phfts`, `wfts`, `cs`, `cd`, `ov`, `sl`, `sr`, `nxl`, `nxr`, `adj`, `not.`, `or`, `and`, `any`/`all` | Yes |
| `order`, `limit`, `offset`, `Range`, embedded order and limit | Yes |
| `Prefer` : [`count=exact|planned|estimated`](#counts), `return=minimal|representation|headers-only`, `resolution=merge-duplicates|ignore-duplicates`, `missing=default`, `tx=rollback`, `max-affected` | Yes |
| Insert, bulk insert, upsert (`on_conflict`), update, delete, `PUT` | Yes |
| `Accept` : JSON, single object (`application/vnd.pgrst.object+json`), without the empty fields (`nulls=stripped`), CSV, GeoJSON (`.geojson()`, with PostGIS), the kinds your own functions make | Yes |
| `.explain()` : the plan of a request | Yes, [once you turn it on](#explain) |
| Schemas : `Accept-Profile`, `Content-Profile` | Yes |
| RPC : `GET` and `POST`, scalar, set and void results, named arguments | Yes |
| Errors : PostgREST's codes (`PGRST…`) and PostgreSQL's (`23505`, `42501`…), with their statuses | Yes |
| The OpenAPI document at `/rest/v1/` | [Yes](#openapi) |

## The OpenAPI document { #openapi }

`GET /rest/v1/` describes the tables, the views and the functions of a schema, as PostgREST does : a Swagger 2.0 document. Another tool reads it to know your tables, as Grida does when somebody connects a Supabase project to a form.

```sh
curl "$API_URL/rest/v1/" -H "apikey: $SECRET_KEY"

# Another schema
curl "$API_URL/rest/v1/" -H "apikey: $SECRET_KEY" -H "Accept-Profile: reporting"
```

It names what the role of the key may use : with the publishable key, what a visitor may. The comments of the tables, the columns and the functions are its descriptions.

## How many rows there are { #counts }

```ts
const { data, count } = await supabase
    .from('orders')
    .select('*', { count: 'estimated' })
    .range(0, 19)
```

- `exact` counts every row the policies let the user see. On a large table that takes a while.
- `estimated` counts no further than the rows a page may have (`max_rows`, 1,000 at first). When there are more, PostgreSQL's planner says how many it thinks there are. Use this one for the pages of a long list.
- `planned` always asks the planner.

## Sums, averages and groups { #aggregates }

`count()`, `sum()`, `avg()`, `min()` and `max()` work in `select`. The other columns of the `select` are the groups :

```ts
// Every row : one answer
await supabase.from('orders').select('count(), amount.sum(), average:amount.avg()')

// One row per status
await supabase.from('orders').select('status, count(), amount.sum()')

// In a joined table : one sum per customer
await supabase.from('customers').select('name, orders(count(), amount.sum())')
```

The policies decide which rows are counted : each user gets the sum of their own rows.

They are off until you turn them on, as on Supabase. Use one of the two :

=== "api_maker/config.toml"

    ```toml
    [api]
    aggregates = true
    ```

=== "A migration, as on Supabase"

    ```sql
    alter role authenticator set pgrst.db_aggregates_enabled = 'true';
    notify pgrst, 'reload config';
    ```

While they are off, the answer is `400`, `PGRST123`. A sum over a large table reads every row of it : keep an index on the columns you filter by.

## Why is a request slow ? { #explain }

`.explain()` answers with the plan PostgreSQL makes for the request, in the place of the rows :

```ts
const { data } = await supabase.from('orders').select('*').eq('status', 'open').explain({ analyze: true })
```

It is off until you turn it on, as on Supabase : a plan tells a stranger about your tables. Turn it on where you build :

```sql
alter role authenticator set pgrst.db_plan_enabled = 'true';
notify pgrst, 'reload config';
```

## SQL of your own { #sql }

Some questions need more than `select` : a window function, a `with` query, a report over several tables. Keep your SQL as it is, and choose where it lives.

**In the database : a SQL function.** The browser and the server call it with `rpc()`, as on Supabase :

```ts
await supabase.rpc('sales_by_month', { year: 2026 })
```

**In your server code : the SQL itself.** API Maker runs any SQL with [Execute plain query](/v4/docs/apis-all/system-apis/system-generated-execute-plain-query-api.html). In a [custom API](/v4/docs/apis-all/custom-apis/user-created-custom-api.html) of the project's account :

```ts
// The instance "supabase" is your database : the import makes it
const rows = await g.sys.system.executeQuery({
    instance: 'supabase',
    database: 'postgres',
    query: {
        text: `select date_trunc('month', created_at) as month, sum(amount) as total
               from public.orders where created_at >= $1 group by 1 order by 1`,
        values: ['2026-01-01'],
    },
})
```

- `values` keeps the values apart from the SQL : nobody can write SQL into your query.
- **It runs as the caller.** A call which brings a key of the project and a user's JWT ([the headers](policies.md#api-makers-own-apis)) sees the rows the policies give that user, also in a sum. A call without them, such as a scheduler, sees every row.
- **In the code of your app's server : the same call.** `g` of the client gives your app `g.sys.system.executeQuery`, with the same arguments. It runs for the project's account : every row. See [`g` in your app](g.md).
- A server of yours may send its SQL with the secret key too, to the same system API. That is off until you allow it : `api_maker/src/groups/service_role/service_role.yaml` says how. Never do it from a browser.

## Keys and roles

The `apikey` header (or `Authorization`) names the key : the anon or publishable key runs as `anon`, the service role or secret key as `service_role`, a user's JWT as `authenticated` with its claims. `auth.uid()`, `auth.jwt()` and `auth.role()` give the caller inside the policies and the functions, as on Supabase.

## Types

`npx api-maker supabase gen types typescript` writes the `Database` type supabase-js reads, byte for byte as the Supabase CLI writes it.

## Related

- [Every error code of PostgreSQL, with the status this API answers](/v4/docs/databases/postgresql-error-codes.html)
- [supabase-js cheat sheet](supabase-js-cheat-sheet.md) : selects, joins, filters and writes, ready to copy.
- [Supabase error codes](error-codes.md) : `PGRST116`, `42501`, `23505`… and their fix.
- [Row Level Security](policies.md) : who reads which row.
