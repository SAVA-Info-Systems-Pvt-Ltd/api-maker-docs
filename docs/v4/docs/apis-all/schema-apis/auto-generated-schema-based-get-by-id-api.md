---
title: "Get by ID API: Read One Row over REST"
description: Read one row by its primary key or another column with the get by id API of API Maker - select, deep, and a pre hook to keep callers to their own rows.
keywords: get by id, read one row, primary key, primaryKey param, select, deep, API Maker, schema API, generated API
---

# Get by id

Reads one row by its primary key, or by another column. With `select` and `deep`, it fills the detail screen of your app in one call.

!!! abstract "In short"
    - `GET /api/schema/<user-path>/<instance>/<database>/<table>/get-by-id/<id>`
    - Add a column after the id to look in that column : `/get-by-id/Bob/first_name`.
    - It takes `select` and `deep`. No other query param.
    - An unknown id answers `data: null`, with `success: true`.

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--get">GET</span> |
| URL | `/api/schema/admin/mysql8/inventory/customers/get-by-id/:id[/:primaryKey]` |
| Body | none |
| Query params | [select](/v4/docs/apis-all/query-params/select.html), [deep](/v4/docs/apis-all/query-params/deep.html) |
| Answer | `data` : the row, or `null` |
| Databases | PostgreSQL, MySQL, MariaDB, MongoDB, TiDB, Percona ; with [Enterprise](/v4/docs/enterprise/index.html) also SQL Server and Oracle |
| Cached | yes, when `enableCaching` is on for the table or the database |
| From code | [`g.sys.db.getById`](/v4/examples/sys/db/getById.html) |
| API id | `SCHEMA_GET_BY_ID` |
| Without a schema | `/api/gen/admin/mysql8/inventory/customers/get-by-id/:id[/:primaryKey]` : [below](#without-a-schema) |

</div>

The examples read the table of [get all](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-get-all-api.html#the-url).

## By primary key

```text
GET /api/schema/admin/mysql8/inventory/customers/get-by-id/1
```

```json
{
    "success": true,
    "statusCode": 200,
    "data": { "customer_id": 1, "first_name": "Bob", "last_name": "Lin", "last_update": "2022-11-14T04:34:58.000Z", "pincode": 382345, "isActive": 1 }
}
```

The primary key is `_id` on MongoDB, and the primary key column on SQL (`isPrimaryKey` in the schema).

## By another column

Write the column after the id :

```text
GET /api/schema/admin/mysql8/inventory/customers/get-by-id/Bob/first_name
GET /api/schema/admin/mysql8/inventory/customers/get-by-id/382345/pincode
```

- When several rows match, the first one comes back.
- The id takes the type of the column : `382345` is compared as a number. A value that does not fit is refused : `Unable to convert 'abc' to number based on your schema type.`

## Columns and related rows

```text
GET /api/schema/admin/mysql8/inventory/customers/get-by-id/1?select=first_name,last_name
GET /api/schema/admin/mysql8/inventory/customers/get-by-id/1?deep=[{s_key:'customer_id',t_col:'orders',t_key:'customer_id',isMultiple:true}]
```

`deep` works as on [get all](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-get-all-api.html#related-rows-with-deep).

## Only the rows of the caller

Get by id reads no `find` from the URL. A [pre hook](/v4/docs/apis-all/hooks/preHook-api.html) can add one to `g.req.query.find` : the row must then match both the id and that `find`. That is how you keep each person to their own rows : see [Handle role based permissions](/v4/docs/authorization/handle-role-based-permissions.html).

## From your code

[`g.sys.db.getById`](/v4/examples/sys/db/getById.html) makes the same call from custom APIs, hooks, events, schedulers and test cases.

## Without a schema : /api/gen { #without-a-schema }

Every table also answers this operation under `/api/gen`, with or without a schema :

| | |
|---|---|
| URL | `/api/gen/admin/mysql8/inventory/customers/get-by-id/:id[/:primaryKey]` |
| API id | `GEN_GET_BY_ID` |
| From code | [`g.sys.db.gen.getByIdGen`](/v4/examples/sys/db/getById.html#without-a-schema) |

On an SQL database, name the key column after the id : `/get-by-id/1/customer_id`. Without a schema API Maker does not look for it, and answers `400` : `Unable to find the primary key of 'customers'. Please provide it after the id, ex : /get-by-id/1/customer_id.` On MongoDB the key is `_id`.

Without a schema, the id takes the type it looks like : on MongoDB, an id that looks like an ObjectId is one, a number is a number, anything else is a text.

--8<-- "docs/v4/common/commonText.md:opFooter"
