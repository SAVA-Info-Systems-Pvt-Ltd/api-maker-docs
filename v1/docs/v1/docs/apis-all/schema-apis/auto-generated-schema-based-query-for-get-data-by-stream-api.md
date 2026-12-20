---
title: Query for Get Data by Stream API (schema)
description: Stream the rows of a JSON query with the schema query by stream API of API Maker - the body of the query API, the answer of get all by stream, for exports and big result sets.
keywords: query stream, query-stream, streamed rows, large export, find, API Maker, schema API
---

# Query for get data by stream (schema API)

The body of [query for get data](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-query-for-get-data-api.html) with the answer of [get all by stream](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-get-all-by-stream-api.html) : rows are sent as the database produces them.

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--post">POST</span> |
| URL | `/api/schema/admin/mysql8/inventory/customers/query-stream` |
| Body | `{ find, select, sort, skip, limit, deep, getTotalCount }` |
| Query params | none |
| Answer | `data` : an array of rows, streamed |
| Databases | MongoDB, MySQL, MariaDB, PostgreSQL, SQL Server, Oracle, TiDB, Percona |
| Cached | no : streams always come from the database |
| From code | [`g.sys.db.queryByStream`](/v1/examples/sys/db/queryByStream.html) |
| API id | `SCHEMA_POST_QUERY_STREAM` (groups, settings, hooks, WebSocket subscriptions) |
| The other family | [Query for get data by stream as a generated API](/v1/docs/apis-all/generated-apis/auto-generated-query-for-get-data-by-stream-api.html) |

</div>

--8<-- "docs/v1/common/commonText.md:genVsSchema"

## The URL

`/api/schema/admin/mysql8/inventory/customers/query-stream` : replace `admin` with the user path of your account, `mysql8` with your instance, `inventory` with the database and `customers` with the table. The examples use this table :

--8<-- "docs/v1/common/c-instance-apis.md:tableStructure"

## The call

```text
POST /api/schema/admin/mysql8/inventory/customers/query-stream
```

```json title="Body"
{ "find": { "isActive": 1 }, "sort": "customer_id", "select": "customer_id,first_name" }
```

```json title="Answer, written in chunks"
{ "data": [ { "customer_id": 1, "first_name": "Bob" }, { "customer_id": 2, "first_name": "Alice" } ], "success": true, "statusCode": 200, "meta": {} }
```

- Same keys and operators as the query API, find and join and deep included. Read `success` at the end : an error after the first rows closes the answer with `"success": false` and the errors.
- Never cached ; post hooks can not change what was sent.

## From your code

```typescript linenums="1"
const out: any[] = [];
await g.sys.db.queryByStream({
    instance: 'mysql8', database: 'inventory', collection: 'customers',
    find: { isActive: 1 }, select: 'customer_id,first_name',
}, (row) => out.push(row));
```

## Headers

Every call takes the [request headers](/v1/docs/apis-all/header/requestHeader.html) : the tokens, `x-am-response-case`, `x-am-content-type-response` (JSON, XML, YAML…), `x-am-response-object-type: make_flat`, `x-am-cache-control`, `x-am-get-encrypted-data`, `x-am-internationalization`, `x-am-tenant-username`, `x-am-meta`.

## Errors

| Code | When |
|---|---|
| `401` | The token in `x-am-authorization` is missing or invalid. |
| `403` | No group of the API user grants this API of this table, or a field of the request. |
| `404` | The instance, database or table of the URL does not exist, or the table has no schema (use `/api/gen`). |
| `400` | The query or the body is wrong : the [error messages](/v1/docs/apis-all/error-codes.html) say which key and why. |

## Related

- [All APIs at a glance](/v1/docs/apis-all/overview.html) · [Query params](/v1/docs/apis-all/query-params/query-params.html) · [Response format](/v1/docs/apis-all/response-format.html) · [Pre hooks](/v1/docs/apis-all/hooks/preHook-api.html) and [post hooks](/v1/docs/apis-all/hooks/postHook-api.html) · [Automatic caching](/v1/docs/features/automatic-caching.html)
- [Table schema](/v1/docs/schema/schema.html) : what the conversions and validations do to every write.
