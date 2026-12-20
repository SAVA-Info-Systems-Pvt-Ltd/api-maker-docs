---
title: Remove by Query API (generated)
description: Delete every row matching a filter with the generated remove by query API of API Maker - a find in the body, the removed rows, their count and their ids in the answer.
keywords: remove by query, delete many, bulk delete, find, deletedRowsCount, API Maker, generated API
---

# Remove by query (generated API)

Deletes every row matching `find` and answers with the rows removed, their ids and their count. A body without `find` is refused : nothing is ever deleted without a filter.

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--post">POST</span> |
| URL | `/api/gen/admin/mysql8/inventory/customers/query/delete` |
| Body | `{ find, select? }` |
| Query params | none |
| Answer | `data` : `{ deletedRows, deletedRowsCount, ids }` |
| Databases | MongoDB, MySQL, MariaDB, PostgreSQL, SQL Server, Oracle, TiDB, Percona |
| Cached | no (a write ; it resets the cache of the table) |
| From code | [`g.sys.db.gen.removeByQueryGen`](/v1/examples/sys/db/gen/removeByQueryGen.html) |
| API id | `GEN_POST_QUERY_DELETE` (groups, settings, hooks, WebSocket subscriptions) |
| The other family | [Remove by query as a schema API](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-remove-by-query-api.html) |

</div>

!!! info "Schemaless : the data passes as it is"
    The generated APIs never read the [schema](/v1/docs/schema/schema.html) of the table. Nothing is converted, validated, defaulted, encrypted or numbered : what you send is what the database gets, and a filter matches the type you send (`"22"` does not match the number `22`). On MongoDB, strings which look like ObjectIds are converted. Every table has these APIs, with or without a schema ; the same operations under `/api/schema` apply the schema.

## The URL

`/api/gen/admin/mysql8/inventory/customers/query/delete` : replace `admin` with the user path of your account, `mysql8` with your instance, `inventory` with the database and `customers` with the table. The examples use this table :

--8<-- "docs/v1/common/c-instance-apis.md:tableStructure"

## The call

```text
POST /api/gen/admin/mysql8/inventory/customers/query/delete
```

```json title="Body"
{ "find": { "isActive": 0 } }
```

```json title="Answer"
{
    "success": true,
    "statusCode": 200,
    "data": {
        "deletedRows": [ { "customer_id": 7, "first_name": "Old", "last_name": "Row", "isActive": 0 } ],
        "deletedRowsCount": 1,
        "ids": [ 7 ]
    }
}
```

- `find` takes every operator of [find](/v1/docs/apis-all/query-params/find.html), including dotted keys of related tables. `{}` matches everything.
- The rows are read before the delete, so `deletedRows` holds them as they were ; `select` keeps only some of their fields.

## More filters

```json
{ "find": { "customer_id": { "$in": [ 2, 3, 4 ] } } }
```

```json
{ "find": { "$and": [ { "isActive": 0 }, { "last_update": { "$lt": "2022-01-01T00:00:00.000Z" } } ] } }
```

```json
{ "find": { "orders.status": "CANCELLED" } }
```

## Missing find

```json
{ "success": false, "statusCode": 400, "errors": [ { "code": 400, "message": "Please provide 'find' property having query to remove data." } ] }
```

## After the call

- The cache of the table is reset and WebSocket subscribers are notified once. Post hooks receive the answer in `g.res.output`.

## From your code

[`g.sys.db.gen.removeByQueryGen`](/v1/examples/sys/db/gen/removeByQueryGen.html) makes the same call from custom APIs, hooks, events, schedulers and test cases, with the same headers and params. Pass `true` as the second argument to get the whole [response envelope](/v1/docs/apis-all/response-format.html) instead of `data`.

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
