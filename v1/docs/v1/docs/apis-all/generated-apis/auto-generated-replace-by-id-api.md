---
title: Replace by ID API (generated)
description: Replace a whole MongoDB document with the generated replace by id API of API Maker - by primary key or any column, with upsert, returnDocument, select and deep.
keywords: replace by id, replace document, PUT, MongoDB, upsert, returnDocument, API Maker, generated API
---

# Replace by id (generated API)

Replaces one MongoDB document with the body : fields you do not send are gone. For a partial change, use [update by id](/v1/docs/apis-all/generated-apis/auto-generated-update-by-id-api.html).

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--put">PUT</span> |
| URL | `/api/gen/admin/mongodb/inventory/customers/replace-by-id/:id[/:primaryKey]` |
| Body | the whole new document |
| Query params | [select](/v1/docs/apis-all/query-params/select.html), [deep](/v1/docs/apis-all/query-params/deep.html), [upsert](/v1/docs/apis-all/query-params/upsert.html), [returnDocument](/v1/docs/apis-all/query-params/returnDocument.html), throwErrorIfRecordNotFound |
| Answer | `data` : the document after the change (or before, with `returnDocument=before`) |
| Databases | MongoDB only |
| Cached | no (a write ; it resets the cache of the table) |
| From code | [`g.sys.db.gen.replaceByIdGen`](/v1/examples/sys/db/gen/replaceByIdGen.html) |
| API id | `GEN_PUT_REPLACE_BY_ID` (groups, settings, hooks, WebSocket subscriptions) |
| The other family | [Replace by id as a schema API](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-replace-by-id-api.html) |

</div>

!!! info "Schemaless : the data passes as it is"
    The generated APIs never read the [schema](/v1/docs/schema/schema.html) of the table. Nothing is converted, validated, defaulted, encrypted or numbered : what you send is what the database gets, and a filter matches the type you send (`"22"` does not match the number `22`). On MongoDB, strings which look like ObjectIds are converted. Every table has these APIs, with or without a schema ; the same operations under `/api/schema` apply the schema.

## The URL

`/api/gen/admin/mongodb/inventory/customers/replace-by-id/:id[/:primaryKey]` : replace `admin` with the user path of your account, `mongodb` with your instance, `inventory` with the database and `customers` with the table. The examples use this table :

--8<-- "docs/v1/common/c-instance-apis.md:tableStructure"

## The call

```text
PUT /api/gen/admin/mongodb/inventory/customers/replace-by-id/60ae24c8c37cd955cc144162
```

```json title="Body"
{ "customer_id": 1, "first_name": "Rex", "last_name": "Nestor", "pincode": 879654, "isActive": 0 }
```

- The document keeps its `_id` and gets exactly these fields. A field of the old document which is not in the body disappears.
- By another column : `/replace-by-id/4/customer_id`.

## Options

- `?upsert=true` inserts the document when the id does not exist.
- `?returnDocument=before` answers the old document.
- `?throwErrorIfRecordNotFound=true` answers `404` instead of `data: null` for an unknown id.
- `select` and `deep` shape the answer.

## SQL tables

- Replace by id exists only on MongoDB (`Replace by id API is not supported for instance type …` otherwise). On a SQL table, [update by id](/v1/docs/apis-all/generated-apis/auto-generated-update-by-id-api.html) with every column does the same.

## From your code

[`g.sys.db.gen.replaceByIdGen`](/v1/examples/sys/db/gen/replaceByIdGen.html) makes the same call from custom APIs, hooks, events, schedulers and test cases, with the same headers and params. Pass `true` as the second argument to get the whole [response envelope](/v1/docs/apis-all/response-format.html) instead of `data`.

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
