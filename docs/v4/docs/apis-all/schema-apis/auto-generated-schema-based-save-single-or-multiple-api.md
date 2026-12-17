---
title: Save Single or Multiple API
description: Insert one row or many with the save single or multiple API of API Maker - an object or a list in the body, ids made for you, checked by the schema.
keywords: save API, insert rows, bulk insert, POST, save single or multiple, generated ids, returnData, savedRowsCount, API Maker, schema API, generated API
---

# Save single or multiple

Inserts one row (an object) or many (a list). It answers `201` with the saved rows, ids included.

!!! abstract "In short"
    - `POST /api/schema/<user-path>/<instance>/<database>/<table>/save-single-or-multiple`
    - The schema checks every row first. One error, and nothing is saved.
    - `?returnData=false` answers only how many rows were saved : best for imports.

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--post">POST</span> |
| URL | `/api/schema/admin/mysql8/inventory/customers/save-single-or-multiple` |
| Body | one object, or a list of objects |
| Query params | [select](/v4/docs/apis-all/query-params/select.html) and [deep](/v4/docs/apis-all/query-params/deep.html) shape the answer. `returnData=false` : the count only. |
| Answer | `201`. `data` : the saved row, or the list of saved rows. With `returnData=false` : `{ savedRowsCount }`. |
| Databases | PostgreSQL, MySQL, MariaDB, MongoDB, TiDB, Percona ; with [Enterprise](/v4/docs/enterprise/index.html) also SQL Server and Oracle |
| Cached | no. It clears the cached answers of the table. |
| From code | [`g.sys.db.saveSingleOrMultiple`](/v4/examples/sys/db/saveSingleOrMultiple.html) |
| API id | `SCHEMA_POST_BULK_INSERT` |
| Without a schema | `/api/gen/admin/mysql8/inventory/customers/save-single-or-multiple` : [below](#without-a-schema) |

</div>

<!-- am-video: write-apis -->

The examples write the table of [get all](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-get-all-api.html#the-url).

## One row

```text
POST /api/schema/admin/mysql8/inventory/customers/save-single-or-multiple
```

```json title="Body"
{ "first_name": "Bob", "last_name": "Lin", "pincode": 382345 }
```

```json title="Answer"
{
    "success": true,
    "statusCode": 201,
    "data": { "customer_id": 6, "first_name": "Bob", "last_name": "Lin", "pincode": 382345 }
}
```

Send the primary key (`"customer_id": 27`), or leave it out. Then the database or API Maker makes it : `isAutoIncrementByDB`, `isAutoIncrementByAM` or `isAutoGenerateByAM` in the schema, `_id` on MongoDB.

## Many rows

```json title="Body"
[
    { "first_name": "Bob", "last_name": "Lin" },
    { "customer_id": 29, "first_name": "Eve", "last_name": "Page" }
]
```

- The answer is a list, in the same order.
- Rows with and without a primary key can mix.

## What the schema checks

Before anything is written, the [schema](/v4/docs/schema/schema.html) works on every row :

1. A key the schema does not have is refused (`schemaKeyNotFound`).
2. Values take their types, texts are trimmed and cased, `conversionFun` runs.
3. Columns are encrypted or hashed, ids and defaults are filled.
4. The rules and `validatorFun` run.

Every error comes back at once, with `400`, and nothing is saved. A `unique` error names its row with `dataIndex` : its place in the list, from `0`.

## A related row inside the row

A column with a relation in the schema (`table` and `column`) takes a whole object. API Maker saves it to its own table first, then puts its id in the column. If a save fails, the rows saved so far are removed again.

```json title="Body : the state goes to the table states, then the city is saved with its id"
{ "city_name": "Wembley", "state_id": { "state_name": "London", "country_id": 302 } }
```

A [virtual field](/v4/docs/schema/schema.html#relations-and-virtual-fields) takes a list of rows, or one : they are saved in the other table after the row, each with the key of its own row, also when the body is a list of rows. How they are linked is in [master save](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-master-save-api.html#a-list-of-child-rows-virtual-fields).

To update related rows too, use [master save](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-master-save-api.html).

## The answer you want

```text
POST /api/schema/admin/mysql8/inventory/customers/save-single-or-multiple?select=customer_id,first_name
```

`select` keeps some columns of the saved rows. `deep` adds their related rows.

## Only the count : returnData=false

```text
POST /api/schema/admin/mysql8/inventory/customers/save-single-or-multiple?returnData=false
```

```json title="Body"
[ { "first_name": "Bob", "last_name": "Lin" }, { "first_name": "Alice", "last_name": "Ray" } ]
```

```json title="Answer"
{ "success": true, "statusCode": 201, "data": { "savedRowsCount": 2 } }
```

- The saved rows are not read back. So the save costs the insert only : no extra query, no memory for the rows.
- The schema checks the rows as always.
- Without `returnData`, the answer is the saved rows.

## After the save

The cached answers of the table are cleared. Subscribed WebSocket clients get the news, and the events of this API run. Post hooks get the answer in `g.res.output` : the saved rows, or `{ savedRowsCount }`.

## From your code

[`g.sys.db.saveSingleOrMultiple`](/v4/examples/sys/db/saveSingleOrMultiple.html) makes the same call from custom APIs, hooks, events, schedulers and test cases. Pass `returnData: false` next to `saveData` for the count only.

## Without a schema : /api/gen { #without-a-schema }

Every table also answers this operation under `/api/gen`, with or without a schema :

| | |
|---|---|
| URL | `/api/gen/admin/mysql8/inventory/customers/save-single-or-multiple` |
| API id | `GEN_POST_BULK_INSERT` |
| From code | [`g.sys.db.gen.saveSingleOrMultipleGen`](/v4/examples/sys/db/saveSingleOrMultiple.html#without-a-schema) |

The rows go to the database as you send them : nothing is converted, checked, filled, encrypted or numbered. On MongoDB, a text that looks like an ObjectId is turned into one.

- On MongoDB, a nested object stays an embedded document. It is not saved to another collection : that needs the relations of a schema.
- On an SQL table, every key must be a column.
- On SQL, the answer is what the database gives for the insert : the saved rows on PostgreSQL (a list, even for one row), the header of the statement on MySQL and MariaDB (`affectedRows`, `insertId`…), the number of the last row on SQL Server (`[{ "ID": 6 }]`). Without a schema, API Maker knows no column to read the rows back by. `returnData=false` answers `{ savedRowsCount }` here too.

--8<-- "docs/v4/common/commonText.md:opFooter"
