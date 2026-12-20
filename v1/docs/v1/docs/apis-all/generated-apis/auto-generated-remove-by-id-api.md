---
title: Remove by ID API (generated)
description: Delete one row by its primary key or any column with the generated remove by id API of API Maker, and get the removed row back, with select and deep.
keywords: remove by id, delete row, DELETE, primary key, throwErrorIfRecordNotFound, API Maker, generated API
---

# Remove by id (generated API)

Deletes one row and answers with the row as it was, so the caller can show or log what disappeared.

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--delete">DELETE</span> |
| URL | `/api/gen/admin/mysql8/inventory/customers/:id[/:primaryKey]` |
| Body | none |
| Query params | [select](/v1/docs/apis-all/query-params/select.html), [deep](/v1/docs/apis-all/query-params/deep.html), throwErrorIfRecordNotFound, find |
| Answer | `data` : the removed row, or `null` when no row matched |
| Databases | MongoDB, MySQL, MariaDB, PostgreSQL, SQL Server, Oracle, TiDB, Percona |
| Cached | no (a write ; it resets the cache of the table) |
| From code | [`g.sys.db.gen.removeByIdGen`](/v1/examples/sys/db/gen/removeByIdGen.html) |
| API id | `GEN_DEL_DELETE_BY_ID` (groups, settings, hooks, WebSocket subscriptions) |
| The other family | [Remove by id as a schema API](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-remove-by-id-api.html) |

</div>

!!! info "Schemaless : the data passes as it is"
    The generated APIs never read the [schema](/v1/docs/schema/schema.html) of the table. Nothing is converted, validated, defaulted, encrypted or numbered : what you send is what the database gets, and a filter matches the type you send (`"22"` does not match the number `22`). On MongoDB, strings which look like ObjectIds are converted. Every table has these APIs, with or without a schema ; the same operations under `/api/schema` apply the schema.

## The URL

`/api/gen/admin/mysql8/inventory/customers/:id[/:primaryKey]` : replace `admin` with the user path of your account, `mysql8` with your instance, `inventory` with the database and `customers` with the table. The examples use this table :

--8<-- "docs/v1/common/c-instance-apis.md:tableStructure"

## The call

```text
DELETE /api/gen/admin/mysql8/inventory/customers/1
```

```json title="Answer"
{
    "success": true,
    "statusCode": 200,
    "data": { "customer_id": 1, "first_name": "Bob", "last_name": "lin", "pincode": 382345, "isActive": 1 }
}
```

- The id is the primary key. `DELETE /api/gen/admin/mysql8/inventory/customers/Bob/first_name` removes the first row whose `first_name` is `Bob`.

## Options

- `?select=first_name` and `?deep=[…]` shape the returned row (deep populates it before it is removed).
- `?throwErrorIfRecordNotFound=true` answers `404` and `Record not found.` for an unknown id ; the default is `data: null`.
- `?find={isActive:0}` adds a condition : the row is removed only when it matches. A pre hook can add such a condition to keep callers to their own rows.

## After the call

- The cache of the table is reset, WebSocket subscribers are notified, post hooks receive the removed row in `g.res.output`.
- To remove many rows at once, use [remove by query](/v1/docs/apis-all/generated-apis/auto-generated-remove-by-query-api.html).

## From your code

[`g.sys.db.gen.removeByIdGen`](/v1/examples/sys/db/gen/removeByIdGen.html) makes the same call from custom APIs, hooks, events, schedulers and test cases, with the same headers and params. Pass `true` as the second argument to get the whole [response envelope](/v1/docs/apis-all/response-format.html) instead of `data`.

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
