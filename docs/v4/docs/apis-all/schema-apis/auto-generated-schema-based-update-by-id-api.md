---
title: "Update by ID API: Change One Row over REST"
description: Change some fields of one row with the update by id API of API Maker - by primary key or any column, with upsert, returnDocument and a version check.
keywords: update by id, PUT, partial update, upsert, returnDocument, primaryKey, optimistic concurrency, API Maker, schema API, generated API
---

# Update by id

Changes the columns you send on one row, and leaves the others as they are. The row is found by its primary key, or by the column you name.

!!! abstract "In short"
    - `PUT /api/schema/<user-path>/<instance>/<database>/<table>/update-by-id/<id>`
    - The body holds only the columns that change.
    - `?upsert=true` inserts the row when the id is not there.
    - An unknown id changes nothing and answers `data: null`, unless you ask for a `404`.

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--put">PUT</span> |
| URL | `/api/schema/admin/mysql8/inventory/customers/update-by-id/:id[/:primaryKey]` |
| Body | the columns to change |
| Query params | [select](/v4/docs/apis-all/query-params/select.html), [deep](/v4/docs/apis-all/query-params/deep.html), [upsert](/v4/docs/apis-all/query-params/query-params.html#upsert), [returnDocument](/v4/docs/apis-all/query-params/query-params.html#returnDocument), [throwErrorIfRecordNotFound](/v4/docs/apis-all/query-params/query-params.html#throwErrorIfRecordNotFound) |
| Answer | `data` : the row after the change, or before it with `returnDocument=before` |
| Databases | PostgreSQL, MySQL, MariaDB, MongoDB, TiDB, Percona ; with [Enterprise](/v4/docs/enterprise/index.html) also SQL Server and Oracle |
| Cached | no. It clears the cached answers of the table. |
| From code | [`g.sys.db.updateById`](/v4/examples/sys/db/updateById.html) |
| API id | `SCHEMA_PUT_UPDATE_BY_ID` |
| Without a schema | `/api/gen/admin/mysql8/inventory/customers/update-by-id/:id[/:primaryKey]` : [below](#without-a-schema) |

</div>

The examples change the table of [get all](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-get-all-api.html#the-url).

## Change some columns

```text
PUT /api/schema/admin/mysql8/inventory/customers/update-by-id/1
```

```json title="Body"
{ "pincode": 382330 }
```

```json title="Answer"
{
    "success": true,
    "statusCode": 200,
    "data": { "customer_id": 1, "first_name": "Bob", "last_name": "Lin", "last_update": "2022-11-14T04:34:58.000Z", "pincode": 382330, "isActive": 1 }
}
```

- Send only what changes. Several columns at once are fine.
- On MongoDB, a key with dots changes that path only : `"address.city"`.

## Find the row by another column

```text
PUT /api/schema/admin/mysql8/inventory/customers/update-by-id/Mallory/first_name
```

```json title="Body"
{ "first_name": "Alice" }
```

The row whose `first_name` is `Mallory` gets the new name. The column of the URL can be in the body too.

## More options

| Option | What it does |
|---|---|
| `?upsert=true` | No row 999 ? One is inserted, with the id and the body. It is checked like a new row. See [upsert](/v4/docs/apis-all/query-params/query-params.html#upsert). |
| `?returnDocument=before` | The answer holds the row as it was. The update happens all the same. |
| `?throwErrorIfRecordNotFound=true` | An unknown id answers `404` : `Record not found.` |
| `?select=first_name&deep=…` | Shapes the row of the answer. |

## What the schema does

- The columns you send are converted and checked like a save : types, trim, case, `conversionFun`, encryption, rules, `validatorFun`. A key the schema does not have is refused. Every error comes back at once, with `400`.
- `required` is checked for new rows only. An update does not check it.
- A nested object on a column with a relation is saved in its own table, and replaced by its id, as in [master save](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-master-save-api.html).
- The rows of a [virtual field](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-master-save-api.html#a-list-of-child-rows-virtual-fields) are saved in their table with the key of the row : inserted, or updated when they carry their own key. A body with only such rows changes nothing of the row itself. When the id matches no row, they are not saved.
- **Version check.** When the schema has a column with `isConcurrencyControlField`, the body must hold it, with the value the row has. Else the answer is `400` : `Concurrency version mismatch in 'version'. This row/document is already updated.` Nothing changes. See [Optimistic concurrency control](/v4/docs/features/optimistic-concurrency-control.html).

## Only the rows of the caller

Update by id reads no `find` from the URL. A [pre hook](/v4/docs/apis-all/hooks/preHook-api.html) can add one to `g.req.query.find`. The row must then match both the id and that `find`, else nothing changes.

## From your code

[`g.sys.db.updateById`](/v4/examples/sys/db/updateById.html) makes the same call from custom APIs, hooks, events, schedulers and test cases.

## Without a schema : /api/gen { #without-a-schema }

Every table also answers this operation under `/api/gen`, with or without a schema :

| | |
|---|---|
| URL | `/api/gen/admin/mysql8/inventory/customers/update-by-id/:id[/:primaryKey]` |
| API id | `GEN_PUT_UPDATE_BY_ID` |
| From code | [`g.sys.db.gen.updateByIdGen`](/v4/examples/sys/db/updateById.html#without-a-schema) |

On an SQL database, name the key column after the id : `/update-by-id/1/customer_id`. Without a schema API Maker does not look for it, and answers `400` : `Unable to find the primary key of 'customers'. Please provide it after the id, ex : /get-by-id/1/customer_id.` On MongoDB the key is `_id`.

The columns go in as you send them : nothing is converted or checked. On MongoDB, a text that looks like an ObjectId is turned into one.

--8<-- "docs/v4/common/commonText.md:opFooter"
