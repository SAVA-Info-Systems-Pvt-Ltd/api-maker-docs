---
title: Get All by Stream API (generated)
description: Stream the rows of a table with the generated get all by stream API of API Maker - the same filters as get all, sent as they are read, for exports and large result sets without holding everything in memory.
keywords: stream API, get all by stream, large dataset, export rows, chunked response, API Maker, generated API
---

# Get all by stream (generated API)

The same query as [get all](/v1/docs/apis-all/generated-apis/auto-generated-get-all-api.html), answered as a stream : rows go to the client as the database produces them, so a million rows cost the server a few kilobytes of memory, not the whole result.

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--get">GET</span> |
| URL | `/api/gen/admin/mysql8/inventory/customers/stream` |
| Body | none |
| Query params | the same as get all : find, skip, limit, sort, select, deep, getTotalCount, any column |
| Answer | `data` : an array of rows, streamed |
| Databases | MongoDB, MySQL, MariaDB, PostgreSQL, SQL Server, Oracle, TiDB, Percona |
| Cached | no : streams always come from the database |
| From code | [`g.sys.db.gen.getAllByStreamGen`](/v1/examples/sys/db/gen/getAllByStreamGen.html) |
| API id | `GEN_GET_ALL_STREAM` (groups, settings, hooks, WebSocket subscriptions) |
| The other family | [Get all by stream as a schema API](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-get-all-by-stream-api.html) |

</div>

!!! info "Schemaless : the data passes as it is"
    The generated APIs never read the [schema](/v1/docs/schema/schema.html) of the table. Nothing is converted, validated, defaulted, encrypted or numbered : what you send is what the database gets, and a filter matches the type you send (`"22"` does not match the number `22`). On MongoDB, strings which look like ObjectIds are converted. Every table has these APIs, with or without a schema ; the same operations under `/api/schema` apply the schema.

## The URL

`/api/gen/admin/mysql8/inventory/customers/stream` : replace `admin` with the user path of your account, `mysql8` with your instance, `inventory` with the database and `customers` with the table. The examples use this table :

--8<-- "docs/v1/common/c-instance-apis.md:tableStructure"

## The call

```text
GET /api/gen/admin/mysql8/inventory/customers?find={isActive:1}&sort=customer_id&select=customer_id,first_name
```

```json
{ "data": [
    { "customer_id": 1, "first_name": "Bob" },
    { "customer_id": 2, "first_name": "Alice" }
], "success": true, "statusCode": 200, "meta": {} }
```

- The envelope is the same as [get all](/v1/docs/apis-all/generated-apis/auto-generated-get-all-api.html), but `data` comes first and its rows are written in chunks while the query runs. `success`, `statusCode`, `meta` and `totalCount` close the answer. Parse it as JSON when it is complete, or read it with a streaming JSON parser as it arrives.
- If the database fails while rows were already sent, the answer still ends as valid JSON : `], "success": false, "statusCode": 500, "errors": [...] }`. Read `success` at the end.

## When to use it

- Exports, reports, synchronisations, copies of a table : anything which reads many rows and would not fit a normal answer.
- Every filter of get all works : `find`, `sort`, `select`, `deep`, `skip`, `limit`.
- The answer is never cached, and the rows are never compressed in memory : `x-am-data-source` is always `api`.

## Hooks on a stream

- Pre hooks run before the query and can change it.
- Post hooks run when the stream ends. They can not change what was sent, and `g.res.output` holds only the last chunk of rows, so do not use a post hook to reshape a stream : reshape in a custom API around `g.sys.db.getAllByStream`.

## From your code

In a custom API the same call hands you every row as it arrives, without building the whole array :

```typescript linenums="1"
let count = 0;
await g.sys.db.gen.getAllByStreamGen({
    instance: 'mysql8', database: 'inventory', collection: 'customers',
    queryParams: { find: { isActive: 1 } },
}, (row) => {
    count++; // one object at a time, in order
});
return { count };
```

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
