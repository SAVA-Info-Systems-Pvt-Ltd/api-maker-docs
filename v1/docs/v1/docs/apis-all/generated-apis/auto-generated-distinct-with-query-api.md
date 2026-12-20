---
title: Distinct with Query API (generated)
description: List the distinct values of columns for the rows matching a find in the body with the generated distinct with query API of API Maker.
keywords: distinct with query, POST distinct, find, unique values filtered, API Maker, generated API
---

# Distinct with query (generated API)

[Distinct](/v1/docs/apis-all/generated-apis/auto-generated-distinct-api.html) with the filter in the body : the distinct values of a column among the rows matching `find`.

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--post">POST</span> |
| URL | `/api/gen/admin/mysql8/inventory/customers/distinct/:field[/:order]` |
| Body | `{ find }` |
| Query params | none |
| Answer | `data` : an array of objects, one per distinct value or combination |
| Databases | MongoDB, MySQL, MariaDB, PostgreSQL, SQL Server, Oracle, TiDB, Percona |
| Cached | yes, with `enableCaching` on the table |
| From code | [`g.sys.db.gen.distinctQueryGen`](/v1/examples/sys/db/gen/distinctQueryGen.html) |
| API id | `GEN_POST_DISTINCT_QUERY` (groups, settings, hooks, WebSocket subscriptions) |
| The other family | [Distinct with query as a schema API](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-distinct-with-query-api.html) |

</div>

!!! info "Schemaless : the data passes as it is"
    The generated APIs never read the [schema](/v1/docs/schema/schema.html) of the table. Nothing is converted, validated, defaulted, encrypted or numbered : what you send is what the database gets, and a filter matches the type you send (`"22"` does not match the number `22`). On MongoDB, strings which look like ObjectIds are converted. Every table has these APIs, with or without a schema ; the same operations under `/api/schema` apply the schema.

## The URL

`/api/gen/admin/mysql8/inventory/customers/distinct/:field[/:order]` : replace `admin` with the user path of your account, `mysql8` with your instance, `inventory` with the database and `customers` with the table. The examples use this table :

--8<-- "docs/v1/common/c-instance-apis.md:tableStructure"

## The call

```text
POST /api/gen/admin/mysql8/inventory/customers/distinct/customer_id/asc
```

```json title="Body"
{ "find": { "pincode": { "$in": [ 382345, 382346 ] } } }
```

```json title="Answer"
{ "success": true, "statusCode": 200, "data": [ { "customer_id": 1 }, { "customer_id": 2 } ] }
```

- Fields and orders in the path work as in [distinct](/v1/docs/apis-all/generated-apis/auto-generated-distinct-api.html) : `first_name,pincode/asc,desc`.
- `{ "find": {} }` lists every distinct value.

## Examples

```json
{ "find": { "pincode": { "$gte": 382347 } } }
```

```json
{ "find": { "$or": [ { "pincode": 382345 }, { "customer_id": 4 } ] } }
```

```json
{ "find": { "first_name": { "$like": "%llory" } } }
```

## Types in the filter

- Nothing is converted : `"pincode": "382350"` looks for a string and matches no number.

## From your code

[`g.sys.db.gen.distinctQueryGen`](/v1/examples/sys/db/gen/distinctQueryGen.html) makes the same call from custom APIs, hooks, events, schedulers and test cases, with the same headers and params. Pass `true` as the second argument to get the whole [response envelope](/v1/docs/apis-all/response-format.html) instead of `data`.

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
