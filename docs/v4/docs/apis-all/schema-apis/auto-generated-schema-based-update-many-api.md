---
title: "Update Many API: Bulk Updates over REST"
description: Change every row matching a filter in one statement with the update many API of API Maker - find and updateData in the body, and the count of changed rows.
keywords: update many, bulk update, PUT, find updateData, updatedRowsCount, returnData, API Maker, schema API, generated API
---

# Update many

Makes the same change to every row that `find` matches, in one statement of the database. It answers how many rows changed. With `returnData: true`, it answers the rows too.

!!! abstract "In short"
    - `PUT /api/schema/<user-path>/<instance>/<database>/<table>/update-many`
    - Body : `{ "find": {…}, "updateData": {…} }`. `"find": {}` changes every row.
    - The answer is `{ updatedRowsCount }`.
    - No version check of optimistic concurrency control here.

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--put">PUT</span> |
| URL | `/api/schema/admin/mysql8/inventory/customers/update-many` |
| Body | `{ find, updateData, returnData? }` |
| Query params | none |
| Answer | `data` : `{ updatedRowsCount }`. With `returnData: true` : `{ updatedRowsCount, updatedRows }`. |
| Databases | PostgreSQL, MySQL, MariaDB, MongoDB, TiDB, Percona ; with [Enterprise](/v4/docs/enterprise/index.html) also SQL Server and Oracle |
| Cached | no. It clears the cached answers of the table. |
| From code | [`g.sys.db.updateMany`](/v4/examples/sys/db/updateMany.html) |
| API id | `SCHEMA_UPDATE_MANY` |
| Without a schema | `/api/gen/admin/mysql8/inventory/customers/update-many` : [below](#without-a-schema) |

</div>

The examples change the table of [get all](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-get-all-api.html#the-url).

## The call

```text
PUT /api/schema/admin/mysql8/inventory/customers/update-many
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

- `find` takes every operator of [find](/v4/docs/apis-all/query-params/find.html) : `$in`, `$gt`, `$and`, `$or`, `$like`, keys with dots…
- `updatedRowsCount` counts the rows the database really changed.

## The changed rows : returnData

```json title="Body"
{
    "find": { "customer_id": { "$in": [ 2, 3 ] } },
    "updateData": { "last_name": "Brown" },
    "returnData": true
}
```

```json title="Answer"
{
    "success": true,
    "statusCode": 200,
    "data": {
        "updatedRowsCount": 2,
        "updatedRows": [
            { "customer_id": 2, "first_name": "Alice", "last_name": "Brown", "last_update": "2022-10-15T02:10:40.000Z", "pincode": 382346, "isActive": 1 },
            { "customer_id": 3, "first_name": "Mallory", "last_name": "Brown", "last_update": "2022-09-13T03:44:05.000Z", "pincode": 382347, "isActive": 1 }
        ]
    }
}
```

- API Maker reads the keys of the matching rows first, then the rows after the change. So a change to the very columns `find` looks at still finds them.
- That costs two reads more than the update. Ask for the rows only when you use them.

## More filters

```json title="Two conditions : $and"
{ "find": { "$and": [ { "isActive": 1 }, { "pincode": { "$gt": 382345 } } ] }, "updateData": { "isActive": 0 } }
```

```json title="A related table : the orders of one customer (orders.customer_id refers to customers)"
{ "find": { "customer_id.email": "gone@example.com" }, "updateData": { "status": "CANCELLED" } }
```

## What the schema does

- `updateData` is converted and checked like an update : types, `conversionFun`, encryption, rules. `find` is converted like a query.
- `updateData` holds columns with their new values. The operators of MongoDB (`$inc`, `$push`…) and an update by a pipeline work on [the generated API](#without-a-schema) : a key the schema does not have, `$inc` as well, is refused here with `400`.
- The [version check](/v4/docs/features/optimistic-concurrency-control.html) does not apply : the rows are changed in the database without being read first.
- The columns of `updateData` must be ones the groups of the caller may write.

## Good to know

- Without `returnData`, no row is read back.
- The cached answers of the table are cleared, and WebSocket subscribers get the news once for the call.

## From your code

[`g.sys.db.updateMany`](/v4/examples/sys/db/updateMany.html) makes the same call from custom APIs, hooks, events, schedulers and test cases. Add `returnData: true` next to `find` and `updateData` for the changed rows.

## Without a schema : /api/gen { #without-a-schema }

Every table also answers this operation under `/api/gen`, with or without a schema :

| | |
|---|---|
| URL | `/api/gen/admin/mysql8/inventory/customers/update-many` |
| API id | `GEN_UPDATE_MANY` |
| From code | [`g.sys.db.gen.updateManyGen`](/v4/examples/sys/db/updateMany.html#without-a-schema) |

On MongoDB, `updateData` also takes every update operator and an update by a pipeline :

```json title="One order more for each gold customer, and a tag"
{ "find": { "tier": "GOLD" }, "updateData": { "$inc": { "orders": 1 }, "$addToSet": { "tags": "2026" } } }
```

```json title="A column worked out from others"
{ "find": { "tier": "GOLD" }, "updateData": [ { "$set": { "total": { "$multiply": [ "$price", "$qty" ] } } } ] }
```

The values go in as you send them, and `find` matches the type you send. On MongoDB, a text that looks like an ObjectId is turned into one. On SQL without a schema, API Maker knows no primary key : with `returnData: true`, `updatedRows` are the rows that `find` matches after the update.

--8<-- "docs/v4/common/commonText.md:opFooter"
