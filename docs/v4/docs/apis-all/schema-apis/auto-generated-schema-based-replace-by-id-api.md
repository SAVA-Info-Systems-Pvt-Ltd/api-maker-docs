---
title: Replace by ID API
description: Replace a whole MongoDB document with the replace by id API of API Maker - by primary key or any column, with upsert, returnDocument, select and deep.
keywords: replace by id, replace document, PUT, MongoDB, upsert, returnDocument, API Maker, schema API, generated API
---

# Replace by id

Replaces one MongoDB document with the body. A field you do not send is gone. To change some fields only, use [update by id](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-update-by-id-api.html).

!!! abstract "In short"
    - `PUT /api/schema/<user-path>/<instance>/<database>/<collection>/replace-by-id/<id>`
    - MongoDB only. An SQL table answers `400`.
    - The body is the whole new document : the schema checks it like a new row.

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--put">PUT</span> |
| URL | `/api/schema/admin/mongodb/inventory/customers/replace-by-id/:id[/:primaryKey]` |
| Body | the whole new document |
| Query params | [select](/v4/docs/apis-all/query-params/select.html), [deep](/v4/docs/apis-all/query-params/deep.html), [upsert](/v4/docs/apis-all/query-params/query-params.html#upsert), [returnDocument](/v4/docs/apis-all/query-params/query-params.html#returnDocument), [throwErrorIfRecordNotFound](/v4/docs/apis-all/query-params/query-params.html#throwErrorIfRecordNotFound) |
| Answer | `data` : the document after the change, or before it with `returnDocument=before` |
| Databases | MongoDB only |
| Cached | no. It clears the cached answers of the collection. |
| From code | [`g.sys.db.replaceById`](/v4/examples/sys/db/replaceById.html) |
| API id | `SCHEMA_PUT_REPLACE_BY_ID` |
| Without a schema | `/api/gen/admin/mongodb/inventory/customers/replace-by-id/:id[/:primaryKey]` : [below](#without-a-schema) |

</div>

## The call

```text
PUT /api/schema/admin/mongodb/inventory/customers/replace-by-id/60ae24c8c37cd955cc144162
```

```json title="Body"
{ "customer_id": 1, "first_name": "Rex", "last_name": "Nestor", "pincode": 879654, "isActive": 0 }
```

- The document keeps its `_id`, and gets exactly these fields. A field of the old document that is not in the body disappears.
- By another column : `/replace-by-id/4/customer_id`.

## Options

| Option | What it does |
|---|---|
| `?upsert=true` | Inserts the document when the id is not there. |
| `?returnDocument=before` | Answers the old document. |
| `?throwErrorIfRecordNotFound=true` | Answers `404` for an unknown id, in place of `data: null`. |
| `select`, `deep` | Shape the answer. |

## What the schema does

The body is checked like a new row : conversions, defaults, made values and every rule apply. So every `required` field must be there. When the schema has a version field of [optimistic concurrency control](/v4/docs/features/optimistic-concurrency-control.html), it must match the document.

The rows of a [virtual field](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-master-save-api.html#a-list-of-child-rows-virtual-fields) are no field of the document : they are saved in their own collection, with the key of the document.

## On an SQL table

The answer is `400` : `Replace by id API is not supported for instance type 'MYSQL_DB'.` Use [update by id](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-update-by-id-api.html) with every column instead.

## From your code

[`g.sys.db.replaceById`](/v4/examples/sys/db/replaceById.html) makes the same call from custom APIs, hooks, events, schedulers and test cases.

## Without a schema : /api/gen { #without-a-schema }

Every collection also answers this operation under `/api/gen`, with or without a schema :

| | |
|---|---|
| URL | `/api/gen/admin/mongodb/inventory/customers/replace-by-id/:id[/:primaryKey]` |
| API id | `GEN_PUT_REPLACE_BY_ID` |
| From code | [`g.sys.db.gen.replaceByIdGen`](/v4/examples/sys/db/replaceById.html#without-a-schema) |

The document goes in as you send it : nothing is converted or checked. A text that looks like an ObjectId is turned into one.

--8<-- "docs/v4/common/commonText.md:opFooter"
