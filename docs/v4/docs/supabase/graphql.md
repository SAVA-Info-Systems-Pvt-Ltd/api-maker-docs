---
title: Supabase GraphQL (pg_graphql) on Your Own Server
description: "/graphql/v1 of API Maker answers Supabase's GraphQL: the same queries and mutations, run as the caller's role, so Row Level Security decides."
keywords: supabase graphql, pg_graphql, graphql v1, graphql_public, postgres graphql api, self-hosted graphql, api maker
---

# GraphQL

`/graphql/v1` answers GraphQL as Supabase does. pg_graphql runs each query inside PostgreSQL, as the caller's role. Row level security decides what each caller reads and writes.

!!! abstract "In short"
    - The same address and the same answers as Supabase : `POST <API_URL>/graphql/v1`.
    - The keys and the user's token work as for `/rest/v1`.
    - Turn pg_graphql on with one line of SQL, as on Supabase.
    - GraphQL clients (Apollo, urql, graphql-request) work unchanged.

## Try a query first { #try }

The page **Supabase → GraphQL** of the panel runs a query before you write a client. A table `tasks` is `tasksCollection`, with `filter`, `orderBy`, `first` and the columns you name :

--8<-- "docs/v4/common/screens/sb-graphql.html"

As a visitor the list is empty here : `{"data": {"tasksCollection": {"edges": []}}}`. The [policies](policies.md) want a signed-in person. That is no error, so look there first when a query of yours answers nothing.

## Turn it on

Supabase keeps pg_graphql off in a new project. Turn it on with a migration :

```sql
create extension if not exists pg_graphql;
```

Or open **Supabase → GraphQL** in the panel and click **Turn it on**.

Until then, `/graphql/v1` answers what Supabase answers :

```json
{ "errors": [{ "message": "pg_graphql extension is not enabled." }] }
```

The extension is in the image `supabase/postgres`, the one `[db] docker` starts. A database made by Supabase has it too. Other PostgreSQL servers may not have it.

## Ask it

```ts
const response = await fetch(`${SUPABASE_URL}/graphql/v1`, {
  method: 'POST',
  headers: {
    apikey: SUPABASE_PUBLISHABLE_KEY,
    Authorization: `Bearer ${session.access_token}`,
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    query: 'query Tasks($first: Int) { tasksCollection(first: $first) { edges { node { id title } } } }',
    variables: { first: 10 },
  }),
})
const { data, errors } = await response.json()
```

- `apikey` : the publishable key (or the legacy anon key). On a server, the secret key.
- `Authorization` : the token of the user who signed in. Row level security then applies as that user.
- `variables` and `operationName` work as in any GraphQL request.

## What is answered

| Part | Done |
|---|---|
| `POST /graphql/v1` : queries, mutations, variables, `operationName` | Yes |
| Collections, filters, ordering, pagination, relations : all of pg_graphql | Yes |
| Row level security and grants | Yes : the caller's role, with the claims of its token |
| Keys : publishable, secret, legacy anon and service_role | Yes |
| Errors : pg_graphql's (in a `200`, as GraphQL answers them), the gateway's (`401` without a key) | Yes |
| `GET /graphql/v1` | As on Supabase : the gateway names no schema for a `GET`, so use `POST` |

## The schema

- The function GraphQL calls is `graphql_public.graphql`. The schema `graphql_public` is exposed by default.
- If you write `[api] schemas` yourself, keep `"graphql_public"` in the list. Without it, `/graphql/v1` answers PostgREST's `PGRST106`, as Supabase does.
- pg_graphql shows the tables of `public`. To give them `camelCase` names, as many apps do :

```sql
comment on schema public is e'@graphql({"inflect_names": true})';
```


## Related

- [Database REST](rest.md) : the same keys, roles and errors.
- [Authorization and policies](policies.md) : who reads what.
- [Queues](queues.md) : the other database extension of Supabase.
