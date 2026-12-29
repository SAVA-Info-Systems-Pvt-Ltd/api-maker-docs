---
title: "Remove by ID API: Delete a Row over REST"
description: Delete one row by its primary key or any column with the remove by id API of API Maker, and get the removed row back, with select and deep.
keywords: remove by id, delete row, DELETE, primary key, throwErrorIfRecordNotFound, API Maker, schema API, generated API
---

# Remove by id

Deletes one row. The answer is the row as it was, so the caller can show or log what is gone.

!!! abstract "In short"
    - `DELETE /api/schema/<user-path>/<instance>/<database>/<table>/<id>`
    - An unknown id deletes nothing and answers `data: null`, unless you ask for a `404`.
    - To delete many rows, use [remove by query](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-remove-by-query-api.html).

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--delete">DELETE</span> |
| URL | `/api/schema/admin/mysql8/inventory/customers/:id[/:primaryKey]` |
| Body | none |
| Query params | [select](/v4/docs/apis-all/query-params/select.html), [deep](/v4/docs/apis-all/query-params/deep.html), [throwErrorIfRecordNotFound](/v4/docs/apis-all/query-params/query-params.html#throwErrorIfRecordNotFound) |
| Answer | `data` : the removed row, or `null` |
| Databases | PostgreSQL, MySQL, MariaDB, MongoDB, TiDB, Percona ; with [Enterprise](/v4/docs/enterprise/index.html) also SQL Server and Oracle |
| Cached | no. It clears the cached answers of the table. |
| From code | [`g.sys.db.removeById`](/v4/examples/sys/db/removeById.html) |
| API id | `SCHEMA_DEL_DELETE_BY_ID` |
| Without a schema | `/api/gen/admin/mysql8/inventory/customers/:id[/:primaryKey]` : [below](#without-a-schema) |

</div>

The examples change the table of [get all](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-get-all-api.html#the-url).

## The call

```text
DELETE /api/schema/admin/mysql8/inventory/customers/1
```

```json title="Answer"
{
    "success": true,
    "statusCode": 200,
    "data": { "customer_id": 1, "first_name": "Bob", "last_name": "Lin", "last_update": "2022-11-14T04:34:58.000Z", "pincode": 382345, "isActive": 1 }
}
```

By another column : `DELETE /api/schema/admin/mysql8/inventory/customers/Bob/first_name` removes the first row whose `first_name` is `Bob`.

## Options

| Option | What it does |
|---|---|
| `?throwErrorIfRecordNotFound=true` | An unknown id answers `404` : `Record not found.` |
| `?select=first_name` | Keeps some columns of the removed row in the answer. |
| `?deep=…` | Adds the related rows of the removed row to the answer. |

## Only the rows of the caller

Remove by id reads no `find` from the URL. A [pre hook](/v4/docs/apis-all/hooks/preHook-api.html) can add one to `g.req.query.find`. The row is then removed only when it matches both the id and that `find`.

## After the call

The cached answers of the table are cleared, and WebSocket subscribers get the news. Post hooks get the removed row in `g.res.output`.

## From your code

[`g.sys.db.removeById`](/v4/examples/sys/db/removeById.html) makes the same call from custom APIs, hooks, events, schedulers and test cases.

## Without a schema : /api/gen { #without-a-schema }

Every table also answers this operation under `/api/gen`, with or without a schema :

| | |
|---|---|
| URL | `/api/gen/admin/mysql8/inventory/customers/:id[/:primaryKey]` |
| API id | `GEN_DEL_DELETE_BY_ID` |
| From code | [`g.sys.db.gen.removeByIdGen`](/v4/examples/sys/db/removeById.html#without-a-schema) |

On an SQL database, name the key column after the id : `/customers/1/customer_id`. Without a schema API Maker does not look for it, and answers `400` : `Unable to find the primary key of 'customers'. Please provide it after the id, ex : /get-by-id/1/customer_id.` On MongoDB the key is `_id`.

Without a schema, the id takes the type it looks like. On MongoDB, an id that looks like an ObjectId is one.

--8<-- "docs/v4/common/commonText.md:opFooter"
