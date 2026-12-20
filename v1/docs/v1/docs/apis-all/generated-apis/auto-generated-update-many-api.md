---
title: Update Many API (generated)
description: Change every row matching a filter in one statement with the generated update many API of API Maker - a find and an updateData in the body, the count of changed rows in the answer.
keywords: update many, bulk update, PUT, find updateData, updatedRowsCount, API Maker, generated API
---

# Update many (generated API)

Applies the same change to every row matching `find`, in one statement of the database, and answers how many rows changed.

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--put">PUT</span> |
| URL | `/api/gen/admin/mysql8/inventory/customers/update-many` |
| Body | `{ find, updateData }` |
| Query params | none |
| Answer | `data` : `{ updatedRowsCount }` |
| Databases | MongoDB, MySQL, MariaDB, PostgreSQL, SQL Server, Oracle, TiDB, Percona |
| Cached | no (a write ; it resets the cache of the table) |
| From code | [`g.sys.db.gen.updateManyGen`](/v1/examples/sys/db/gen/updateManyGen.html) |
| API id | `GEN_UPDATE_MANY` (groups, settings, hooks, WebSocket subscriptions) |
| The other family | [Update many as a schema API](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-update-many-api.html) |

</div>

!!! info "Schemaless : the data passes as it is"
    The generated APIs never read the [schema](/v1/docs/schema/schema.html) of the table. Nothing is converted, validated, defaulted, encrypted or numbered : what you send is what the database gets, and a filter matches the type you send (`"22"` does not match the number `22`). On MongoDB, strings which look like ObjectIds are converted. Every table has these APIs, with or without a schema ; the same operations under `/api/schema` apply the schema.

## The URL

`/api/gen/admin/mysql8/inventory/customers/update-many` : replace `admin` with the user path of your account, `mysql8` with your instance, `inventory` with the database and `customers` with the table. The examples use this table :

--8<-- "docs/v1/common/c-instance-apis.md:tableStructure"

## The call

```text
PUT /api/gen/admin/mysql8/inventory/customers/update-many
```

```json title="Body"
{
    "find": { "customer_id": { "$in": [ 2, 3 ] } },
    "updateData": { "last_name": "Brown" }
}
```

```json title="Answer"
{ "success": true, "statusCode": 200, "data": { "updatedRowsCount": 2 } }
```

- `find` takes every operator of [find](/v1/docs/apis-all/query-params/find.html) : `$in`, `$gt`, `$and`, `$or`, `$like`, dotted keys… `{}` updates every row.
- `updatedRowsCount` counts the rows the database actually changed.

## More filters

```json title="$and"
{ "find": { "$and": [ { "isActive": 1 }, { "pincode": { "$gt": 382345 } } ] }, "updateData": { "isActive": 0 } }
```

```json title="$or"
{ "find": { "$or": [ { "first_name": "Bob" }, { "first_name": "Alice" } ] }, "updateData": { "pincode": 380001 } }
```

```json title="a related table (find and join)"
{ "find": { "orders.status": "CANCELLED" }, "updateData": { "isActive": 0 } }
```

## Good to know

- Nothing is read back : the answer has no rows. Read them with [query](/v1/docs/apis-all/generated-apis/auto-generated-query-for-get-data-api.html) if you need them.
- The cache of the table is reset and WebSocket subscribers are notified once for the call.

## From your code

[`g.sys.db.gen.updateManyGen`](/v1/examples/sys/db/gen/updateManyGen.html) makes the same call from custom APIs, hooks, events, schedulers and test cases, with the same headers and params. Pass `true` as the second argument to get the whole [response envelope](/v1/docs/apis-all/response-format.html) instead of `data`.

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
