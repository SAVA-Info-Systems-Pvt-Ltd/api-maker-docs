---
title: "Distinct API: Unique Values over REST"
description: List the distinct values of one or several columns with the distinct API of API Maker - fields in the path, an optional find filter, on every database.
keywords: distinct API, distinct values, unique values, GET distinct, order asc desc, API Maker, schema API, generated API
---

# Distinct

Lists the different values of a column, or the different combinations of several columns, in the order you ask.

!!! abstract "In short"
    - `GET /api/schema/<user-path>/<instance>/<database>/<table>/distinct/<column>[/<order>]`
    - Several columns : `distinct/first_name,pincode`.
    - Filter with the query params of get all : `?find={isActive:1}`.

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--get">GET</span> |
| URL | `/api/schema/admin/mysql8/inventory/customers/distinct/:field[/:order]` |
| Body | none |
| Query params | [find](/v4/docs/apis-all/query-params/find.html), [a column](/v4/docs/apis-all/query-params/find.html#a-column-as-a-query-param) |
| Answer | `data` : a list of objects, one for each value or combination |
| Databases | PostgreSQL, MySQL, MariaDB, MongoDB, TiDB, Percona ; with [Enterprise](/v4/docs/enterprise/index.html) also SQL Server and Oracle |
| Cached | yes, when `enableCaching` is on for the table or the database |
| From code | [`g.sys.db.distinct`](/v4/examples/sys/db/distinct.html) |
| API id | `SCHEMA_GET_DISTINCT` |
| Without a schema | `/api/gen/admin/mysql8/inventory/customers/distinct/:field[/:order]` : [below](#without-a-schema) |

</div>

The examples read the table of [get all](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-get-all-api.html#the-url).

## One column

```text
GET /api/schema/admin/mysql8/inventory/customers/distinct/first_name
```

```json
{ "success": true, "statusCode": 200, "data": [ { "first_name": "Alice" }, { "first_name": "Bob" }, { "first_name": "Eve" }, { "first_name": "Mallory" } ] }
```

The order is ascending. For descending, add `desc` : `distinct/first_name/desc`. `-1`, `dsc`, `0` and `false` mean descending too. Anything else is ascending.

## Several columns

```text
GET /api/schema/admin/mysql8/inventory/customers/distinct/first_name,pincode/asc,desc
```

```json
{ "success": true, "statusCode": 200, "data": [ { "first_name": "Alice", "pincode": 382346 }, { "first_name": "Bob", "pincode": 382345 }, { "first_name": "Eve", "pincode": 382349 }, { "first_name": "Eve", "pincode": 382348 }, { "first_name": "Mallory", "pincode": 382347 } ] }
```

One order for each column, in the same place. A missing order is ascending.

## With a filter

```text
GET /api/schema/admin/mysql8/inventory/customers/distinct/pincode?find={first_name:'Eve'}
```

To send the filter in a body, use [distinct with query](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-distinct-with-query-api.html).

## Good to know

- No column : `Please provide field for distinct API.` An unknown column : `Invalid column ['nick_name'] found in your field list.`
- A column the groups of the caller may not read can not be listed.
- When no row has a value in the column, `data` is `[]`.

## From your code

[`g.sys.db.distinct`](/v4/examples/sys/db/distinct.html) makes the same call from custom APIs, hooks, events, schedulers and test cases.

## Without a schema : /api/gen { #without-a-schema }

Every table also answers this operation under `/api/gen`, with or without a schema :

| | |
|---|---|
| URL | `/api/gen/admin/mysql8/inventory/customers/distinct/:field[/:order]` |
| API id | `GEN_GET_DISTINCT` |
| From code | [`g.sys.db.gen.distinctGen`](/v4/examples/sys/db/distinct.html#without-a-schema) |

`find` matches the type you send. On MongoDB, a text that looks like an ObjectId is turned into one.

--8<-- "docs/v4/common/commonText.md:opFooter"
