---
title: Distinct API (generated)
description: List the distinct values of one or several columns with the generated distinct API of API Maker - fields and their order in the path, an optional find filter, on every database.
keywords: distinct API, distinct values, unique values, GET distinct, order asc desc, API Maker, generated API
---

# Distinct (generated API)

Lists the distinct values of a column, or the distinct combinations of several, sorted the way you ask.

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--get">GET</span> |
| URL | `/api/gen/admin/mysql8/inventory/customers/distinct/:field[/:order]` |
| Body | none |
| Query params | [find](/v1/docs/apis-all/query-params/find.html) |
| Answer | `data` : an array of objects, one per distinct value or combination |
| Databases | MongoDB, MySQL, MariaDB, PostgreSQL, SQL Server, Oracle, TiDB, Percona |
| Cached | yes, with `enableCaching` on the table |
| From code | [`g.sys.db.gen.distinctGen`](/v1/examples/sys/db/gen/distinctGen.html) |
| API id | `GEN_GET_DISTINCT` (groups, settings, hooks, WebSocket subscriptions) |
| The other family | [Distinct as a schema API](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-distinct-api.html) |

</div>

!!! info "Schemaless : the data passes as it is"
    The generated APIs never read the [schema](/v1/docs/schema/schema.html) of the table. Nothing is converted, validated, defaulted, encrypted or numbered : what you send is what the database gets, and a filter matches the type you send (`"22"` does not match the number `22`). On MongoDB, strings which look like ObjectIds are converted. Every table has these APIs, with or without a schema ; the same operations under `/api/schema` apply the schema.

## The URL

`/api/gen/admin/mysql8/inventory/customers/distinct/:field[/:order]` : replace `admin` with the user path of your account, `mysql8` with your instance, `inventory` with the database and `customers` with the table. The examples use this table :

--8<-- "docs/v1/common/c-instance-apis.md:tableStructure"

## One column

```text
GET /api/gen/admin/mysql8/inventory/customers/distinct/pincode
```

```json
{ "success": true, "statusCode": 200, "data": [ { "pincode": 382345 }, { "pincode": 382346 }, { "pincode": 382347 } ] }
```

- Ascending by default. Descending : `/api/gen/admin/mysql8/inventory/customers/distinct/pincode/desc` (also `-1`, `dsc`, `0`, `false` ; ascending is `asc`, `1`, `true`).

## Several columns

```text
GET /api/gen/admin/mysql8/inventory/customers/distinct/first_name,pincode
GET /api/gen/admin/mysql8/inventory/customers/distinct/first_name,pincode/asc,desc
```

```json
{ "success": true, "statusCode": 200, "data": [ { "first_name": "Alice", "pincode": 382346 }, { "first_name": "Bob", "pincode": 382345 }, { "first_name": "Eve", "pincode": 382349 }, { "first_name": "Eve", "pincode": 382348 } ] }
```

- One order per column, in the same position. A missing order is ascending.

## With a filter

```text
GET /api/gen/admin/mysql8/inventory/customers/distinct/pincode?find={isActive:1}
```

- The same `find` as get all. For a filter in the body, use [distinct with query](/v1/docs/apis-all/generated-apis/auto-generated-distinct-with-query-api.html).

## Good to know

- A column which is empty everywhere gives `[]`.
- Field permissions apply : a column the group can not read can not be listed.

## From your code

[`g.sys.db.gen.distinctGen`](/v1/examples/sys/db/gen/distinctGen.html) makes the same call from custom APIs, hooks, events, schedulers and test cases, with the same headers and params. Pass `true` as the second argument to get the whole [response envelope](/v1/docs/apis-all/response-format.html) instead of `data`.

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
