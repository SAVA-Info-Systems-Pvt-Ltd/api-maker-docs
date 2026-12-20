---
title: Count API (generated)
description: Count the rows matching a filter with the generated count API of API Maker - a find in the body, a number in the answer, on every database.
keywords: count API, count rows, POST count, find, API Maker, generated API
---

# Count (generated API)

Answers how many rows match `find`, without reading them.

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--post">POST</span> |
| URL | `/api/gen/admin/mysql8/inventory/customers/count` |
| Body | `{ find }` |
| Query params | none |
| Answer | `data` : the number of rows |
| Databases | MongoDB, MySQL, MariaDB, PostgreSQL, SQL Server, Oracle, TiDB, Percona |
| Cached | yes, with `enableCaching` on the table |
| From code | [`g.sys.db.gen.countGen`](/v1/examples/sys/db/gen/countGen.html) |
| API id | `GEN_POST_COUNT` (groups, settings, hooks, WebSocket subscriptions) |
| The other family | [Count as a schema API](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-count-api.html) |

</div>

!!! info "Schemaless : the data passes as it is"
    The generated APIs never read the [schema](/v1/docs/schema/schema.html) of the table. Nothing is converted, validated, defaulted, encrypted or numbered : what you send is what the database gets, and a filter matches the type you send (`"22"` does not match the number `22`). On MongoDB, strings which look like ObjectIds are converted. Every table has these APIs, with or without a schema ; the same operations under `/api/schema` apply the schema.

## The URL

`/api/gen/admin/mysql8/inventory/customers/count` : replace `admin` with the user path of your account, `mysql8` with your instance, `inventory` with the database and `customers` with the table. The examples use this table :

--8<-- "docs/v1/common/c-instance-apis.md:tableStructure"

## The call

```text
POST /api/gen/admin/mysql8/inventory/customers/count
```

```json title="Body"
{ "find": { "isActive": 1 } }
```

```json title="Answer"
{ "success": true, "statusCode": 200, "data": 5 }
```

- `find` takes every operator of [find](/v1/docs/apis-all/query-params/find.html) : `$gt`, `$in`, `$and`, `$or`, `$like`, dotted keys of related tables… `{ "find": {} }` counts the table.

## Examples

```json
{ "find": { "pincode": { "$gte": 382345 } } }
```

```json
{ "find": { "$or": [ { "first_name": "Bob" }, { "first_name": "Alice" } ] } }
```

```json
{ "find": { "first_name": { "$like": "%all%" } } }
```

```json title="rows whose orders are paid"
{ "find": { "orders.status": "PAID" } }
```

## Types in the filter

- Nothing is converted : `"pincode": "100050"` counts the string and finds no number. Send the type the column has.

## Good to know

- For a list with its total in one call, [query](/v1/docs/apis-all/generated-apis/auto-generated-query-for-get-data-api.html) with `getTotalCount: true` saves the second request.
- With caching on, the count answers from Redis until a write changes the table.

## From your code

[`g.sys.db.gen.countGen`](/v1/examples/sys/db/gen/countGen.html) makes the same call from custom APIs, hooks, events, schedulers and test cases, with the same headers and params. Pass `true` as the second argument to get the whole [response envelope](/v1/docs/apis-all/response-format.html) instead of `data`.

## Headers

Every call takes the [request headers](/v1/docs/apis-all/header/requestHeader.html) : the tokens, `x-am-response-case`, `x-am-content-type-response` (JSON, XML, YAML…), `x-am-response-object-type: make_flat`, `x-am-cache-control`, `x-am-get-encrypted-data`, `x-am-internationalization`, `x-am-tenant-username`, `x-am-meta`.

## Errors

| Code | When |
|---|---|
| `401` | The token in `x-am-authorization` is missing or invalid. |
| `403` | No group of the API user grants this API of this table, or a field of the request. |
| `404` | The instance, database or table of the URL does not exist. |
| `400` | The query or the body is wrong : the [error messages](/v1/docs/apis-all/error-codes.html) say which key and why. |

## Related

- [All APIs at a glance](/v1/docs/apis-all/overview.html) · [Query params](/v1/docs/apis-all/query-params/query-params.html) · [Response format](/v1/docs/apis-all/response-format.html) · [Pre hooks](/v1/docs/apis-all/hooks/preHook-api.html) and [post hooks](/v1/docs/apis-all/hooks/postHook-api.html) · [Automatic caching](/v1/docs/features/automatic-caching.html)
