---
title: "Get All API: List Rows of a Table over REST"
description: Read the rows of a table with the get all API of API Maker - filter, page with skip and limit, sort, select, deep populate, the total count and the cache.
keywords: get all API, list rows, find, skip, limit, sort, select, deep populate, getTotalCount, REST API Maker, schema API, generated API
---

# Get all

Reads the rows of a table. With query params, it is the list API of your screens : filter, sort, pages, columns, related rows.

!!! abstract "In short"
    - `GET /api/schema/<user-path>/<instance>/<database>/<table>`
    - Without `limit`, it returns every row that matches.
    - It takes every query param : `find`, a column, `skip`, `limit`, `sort`, `select`, `deep`, `getTotalCount`.

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--get">GET</span> |
| URL | `/api/schema/admin/mysql8/inventory/customers` |
| Body | none |
| Query params | [find](/v4/docs/apis-all/query-params/find.html), [a column](/v4/docs/apis-all/query-params/find.html#a-column-as-a-query-param), [skip](/v4/docs/apis-all/query-params/query-params.html#skip), [limit](/v4/docs/apis-all/query-params/query-params.html#limit), [sort](/v4/docs/apis-all/query-params/query-params.html#sort), [select](/v4/docs/apis-all/query-params/select.html), [deep](/v4/docs/apis-all/query-params/deep.html), [getTotalCount](/v4/docs/apis-all/query-params/query-params.html#getTotalCount) |
| Answer | `data` : a list of rows. `totalCount` with `getTotalCount=true`. |
| Databases | PostgreSQL, MySQL, MariaDB, MongoDB, TiDB, Percona ; with [Enterprise](/v4/docs/enterprise/index.html) also SQL Server and Oracle |
| Cached | yes, when `enableCaching` is on for the table or the database |
| From code | [`g.sys.db.getAll`](/v4/examples/sys/db/getAll.html) |
| API id | `SCHEMA_GET_ALL` |
| Without a schema | `/api/gen/admin/mysql8/inventory/customers` : [below](#without-a-schema) |

</div>

## The URL

Put your own names in `/api/schema/admin/mysql8/inventory/customers` : the user path of your account (`admin`), the instance (`mysql8`), the database (`inventory`) and the table (`customers`). The examples read this table :

--8<-- "docs/v4/common/c-instance-apis.md:tableStructure"

## Every row

```text
GET /api/schema/admin/mysql8/inventory/customers
```

```json
{
    "success": true,
    "statusCode": 200,
    "data": [
        { "customer_id": 1, "first_name": "Bob", "last_name": "Lin", "last_update": "2022-11-14T04:34:58.000Z", "pincode": 382345, "isActive": 1 },
        { "customer_id": 2, "first_name": "Alice", "last_name": "Page", "last_update": "2022-10-15T02:10:40.000Z", "pincode": 382346, "isActive": 1 }
    ]
}
```

## A page of a list

Page 2 of the active customers : 2 rows a page, in the order of their id, two columns, and the total for the pager.

```text
GET /api/schema/admin/mysql8/inventory/customers?find={isActive:1}&sort=customer_id&skip=2&limit=2&select=first_name,last_name&getTotalCount=true
```

```json
{
    "success": true,
    "statusCode": 200,
    "data": [
        { "customer_id": 3, "first_name": "Mallory", "last_name": "Brown" },
        { "customer_id": 4, "first_name": "Eve", "last_name": "Mathly" }
    ],
    "totalCount": 5
}
```

- `customer_id` comes along : with a schema, the primary key is always in the answer.
- Each param has its page : [find](/v4/docs/apis-all/query-params/find.html), [sort, skip, limit and getTotalCount](/v4/docs/apis-all/query-params/query-params.html), [select](/v4/docs/apis-all/query-params/select.html).

## Short filters

A column name in the URL filters too :

```text
GET /api/schema/admin/mysql8/inventory/customers?first_name=Bob,Alice
GET /api/schema/admin/mysql8/inventory/customers?pincode>=382346
```

See [A column as a query param](/v4/docs/apis-all/query-params/find.html#a-column-as-a-query-param) for every form.

## Related rows with deep

`deep` puts the related rows in the answer. Here, the orders of each customer :

```text
GET /api/schema/admin/mysql8/inventory/customers?deep=[{s_key:'customer_id',t_col:'orders',t_key:'customer_id',isMultiple:true,select:'order_no,total'}]
```

```json
{
    "success": true,
    "statusCode": 200,
    "data": [
        { "customer_id": [ { "order_no": 1001, "total": 12900, "customer_id": 1 } ], "first_name": "Bob", "last_name": "Lin" }
    ]
}
```

The orders take the place of `customer_id`. To keep the id, use a [virtual field](/v4/docs/apis-all/query-params/deep.html#virtual-fields). Every option of `deep` is on its [page](/v4/docs/apis-all/query-params/deep.html).

## Good to know

- **Cache.** With [caching](/v4/docs/features/automatic-caching.html) on, the answer comes from Redis until a write through API Maker changes the table. The groups of the caller are checked first, but the hooks do not run for a cached answer. `x-am-cache-control: reset_cache` reads the database again.
- **Hooks.** A [pre hook](/v4/docs/apis-all/hooks/preHook-api.html) can add conditions to `g.req.query.find`, for example the rows of the person who calls. A [post hook](/v4/docs/apis-all/hooks/postHook-api.html) can change `g.res.output`.
- **Big tables.** To read every row of a big table, use [get all by stream](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-get-all-by-stream-api.html).

## From your code

[`g.sys.db.getAll`](/v4/examples/sys/db/getAll.html) makes the same call from custom APIs, hooks, events, schedulers and test cases.

## Without a schema : /api/gen { #without-a-schema }

Every table also answers this operation under `/api/gen`, with or without a schema :

| | |
|---|---|
| URL | `/api/gen/admin/mysql8/inventory/customers` |
| API id | `GEN_GET_ALL` |
| From code | [`g.sys.db.gen.getAllGen`](/v4/examples/sys/db/getAll.html#without-a-schema) |

A filter matches the value as you send it : `"22"` does not match the number `22`. On MongoDB, a text that looks like an ObjectId is turned into one. `deep` needs its `t_col`, and works from a MongoDB collection only.

--8<-- "docs/v4/common/commonText.md:opFooter"
