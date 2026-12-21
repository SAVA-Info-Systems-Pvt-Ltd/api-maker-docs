---
title: "Master Save API: Nested Writes in One Call"
description: Save or update a tree of related objects in one call with the master save API of API Maker - nested objects go to their own tables and a failure reverts all.
keywords: master save, save or update, upsert tree, nested objects, one to many, transaction revert, API Maker, schema API, generated API
---

# Master save

Saves a whole tree of related rows in one call : an order with its customer and its items, a city with its state and country. Each row is inserted, or updated when its primary key is already there.

!!! abstract "In short"
    - `POST /api/schema/<user-path>/<instance>/<database>/<table>/master-save`
    - A row with the key of a row that is there updates that row. Any other row is inserted.
    - The relations of the schemas say which table each nested object goes to.
    - If one row fails, every row the call wrote is taken back.

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--post">POST</span> |
| URL | `/api/schema/admin/mysql8/inventory/customers/master-save` |
| Body | one object, or a list of objects, with nested related objects |
| Query params | [select](/v4/docs/apis-all/query-params/select.html) and [deep](/v4/docs/apis-all/query-params/deep.html) shape the answer. `returnData=false` : the count only. |
| Answer | `201`. `data` : the saved rows, with the ids of their related rows. With `returnData=false` : `{ savedRowsCount }`. |
| Databases | PostgreSQL, MySQL, MariaDB, MongoDB, TiDB, Percona ; with [Enterprise](/v4/docs/enterprise/index.html) also SQL Server and Oracle |
| Cached | no. It clears the cached answers of the table. |
| From code | [`g.sys.db.masterSave`](/v4/examples/sys/db/masterSave.html) |
| API id | `SCHEMA_MASTER_SAVE` |
| Without a schema | `/api/gen/admin/mysql8/inventory/customers/master-save` : [below](#without-a-schema) |

</div>

<!-- am-video: master-save -->

## Insert or update

```text
POST /api/schema/admin/mysql8/inventory/customers/master-save
```

```json title="Body : no primary key, so the row is inserted"
{ "first_name": "Bob", "last_name": "Lin" }
```

```json title="Body : customer 27 is there, so only its pincode changes"
{ "customer_id": 27, "pincode": 382330 }
```

- The same rule holds at every level of the tree.
- An update changes only the columns you send.
- A key that matches no row is inserted, with that key.
- A list in the body saves each object, and the answer is a list.

## A tree of rows

Each nested object needs a relation in the schema of its column (`table`, `column`, and `database` or `instance` when they differ). The nested row is saved first, in its own table. Then its id goes into the column of the parent.

```json title="Body : three tables in one call"
{
    "city_name": "Wembley",
    "state_id": {
        "state_name": "London",
        "country_id": { "country_name": "UK" }
    }
}
```

```json title="Answer"
{
    "success": true,
    "statusCode": 201,
    "data": { "id": 107, "city_name": "Wembley", "state_id": 205 }
}
```

The country is saved first, and its id goes into the state. Then the state is saved, and its id goes into the city. The tables can be in other databases and instances : the relation says where.

--8<-- "docs/v4/common/diagrams/master-save-tree.html"

To get the related rows back in the answer, add `deep` : `?deep=[{s_key:'state_id',deep:[{s_key:'country_id'}]}]`.

## A list of child rows : virtual fields

A [virtual field](/v4/docs/schema/schema.html#relations-and-virtual-fields) (`isVirtualField`) takes a list, or one object. Each item is saved in the other table after the parent, with the key of the parent.

```json title="Body : an order and its items"
{
    "order_no": 1001,
    "customer_id": 1,
    "items": [
        { "product_id": "66fa1c9a9b1e4a0012a3c002", "qty": 2 },
        { "id": 55, "qty": 3 }
    ]
}
```

The first item is inserted. The second has its primary key, so it is updated.

- **Which columns link them.** `s_columnVirtualLinker` names the column of the parent, `t_columnVirtualLinker` the column of the item which holds its value. Both can be left out : the primary key of the parent, and the one column of the item's table which points to the parent's table. [deep](/v4/docs/apis-all/query-params/deep.html#virtual-fields) reads the items back the same way.
- **A parent which is there.** Send its primary key with the items : new items are added to it. Send only the key and the items to add items without changing the parent.
- **Items of items.** An item can have virtual fields of its own, at any depth. A column which points to a table that got a row earlier for the same row of the body, and has no value, gets the key of that row : the notes of an item get the `order_id` of the order when they have such a column.
- **`select`.** The answer has the columns you select, and the primary key. The columns which link the items are read all the same.
- **What can not be linked.** No column of the item's table points to the parent's table, two do, or the parent has no value in the column they are linked by : the call is refused with `400`, the error names the field, and nothing is saved.

## When something fails

- Every row the call wrote is taken back when a later row fails. A wrong column in the country of the tree above leaves no city and no state behind.
- The schema checks each row as [save single or multiple](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-save-single-or-multiple-api.html#what-the-schema-checks) does. The errors name the column. A `unique` error also names the row with `dataIndex`.

## Only the count : returnData=false

`POST .../master-save?returnData=false` answers `{ "savedRowsCount": 2 }` : how many rows of the body were saved, nested rows not counted. The nested rows are saved and linked as always.

## Optimistic concurrency control

A table whose schema has a version column (`isConcurrencyControlField`) needs the version in every update. An old version is refused with `400`. See [Optimistic concurrency control](/v4/docs/features/optimistic-concurrency-control.html).

## From your code

[`g.sys.db.masterSave`](/v4/examples/sys/db/masterSave.html) makes the same call from custom APIs, hooks, events, schedulers and test cases. Pass `returnData: false` next to `saveData` for the count only.

## Without a schema : /api/gen { #without-a-schema }

Every table also answers this operation under `/api/gen`, with or without a schema :

| | |
|---|---|
| URL | `/api/gen/admin/mysql8/inventory/customers/master-save` |
| API id | `GEN_MASTER_SAVE` |
| From code | [`g.sys.db.gen.masterSaveGen`](/v4/examples/sys/db/masterSave.html#without-a-schema) |

Without a schema, nothing says which rows belong to other tables. So master save works like [save single or multiple](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-save-single-or-multiple-api.html#without-a-schema) : every row is inserted as you send it, nothing is updated. On MongoDB, a nested object stays an embedded document.

--8<-- "docs/v4/common/commonText.md:opFooter"
