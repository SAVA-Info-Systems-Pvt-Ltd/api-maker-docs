---
title: Distinct with Query API
description: List the distinct values of columns for the rows matching a find in the body with the distinct with query API of API Maker.
keywords: distinct with query, POST distinct, find, unique values filtered, API Maker, schema API, generated API
---

# Distinct with query

[Distinct](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-distinct-api.html), with the filter in a JSON body : the different values of a column, among the rows that `find` matches.

!!! abstract "In short"
    - `POST /api/schema/<user-path>/<instance>/<database>/<table>/distinct/<column>[/<order>]`
    - Body : `{ "find": {…} }`. `{ "find": {} }` lists every value.
    - Columns and orders in the URL work as in distinct.

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--post">POST</span> |
| URL | `/api/schema/admin/mysql8/inventory/customers/distinct/:field[/:order]` |
| Body | `{ find }` |
| Query params | none |
| Answer | `data` : a list of objects, one for each value or combination |
| Databases | PostgreSQL, MySQL, MariaDB, MongoDB, TiDB, Percona ; with [Enterprise](/v4/docs/enterprise/index.html) also SQL Server and Oracle |
| Cached | yes, when `enableCaching` is on for the table or the database |
| From code | [`g.sys.db.distinctQuery`](/v4/examples/sys/db/distinctQuery.html) |
| API id | `SCHEMA_POST_DISTINCT_QUERY` |
| Without a schema | `/api/gen/admin/mysql8/inventory/customers/distinct/:field[/:order]` : [below](#without-a-schema) |

</div>

The examples read the table of [get all](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-get-all-api.html#the-url).

## The call

```text
POST /api/schema/admin/mysql8/inventory/customers/distinct/customer_id/asc
```

```json title="Body"
{ "find": { "pincode": { "$in": [ 382345, 382346 ] } } }
```

```json title="Answer"
{ "success": true, "statusCode": 200, "data": [ { "customer_id": 1 }, { "customer_id": 2 } ] }
```

- `find` takes every operator of [find](/v4/docs/apis-all/query-params/find.html) : `{ "first_name": { "$like": "%llory" } }`.
- The values take the types of the schema : `"pincode": "382345"` matches the number.
- The columns of `find` must be ones the groups of the caller may read.

## From your code

[`g.sys.db.distinctQuery`](/v4/examples/sys/db/distinctQuery.html) makes the same call from custom APIs, hooks, events, schedulers and test cases.

## Without a schema : /api/gen { #without-a-schema }

Every table also answers this operation under `/api/gen`, with or without a schema :

| | |
|---|---|
| URL | `/api/gen/admin/mysql8/inventory/customers/distinct/:field[/:order]` |
| API id | `GEN_POST_DISTINCT_QUERY` |
| From code | [`g.sys.db.gen.distinctQueryGen`](/v4/examples/sys/db/distinctQuery.html#without-a-schema) |

`find` matches the type you send. On MongoDB, a text that looks like an ObjectId is turned into one.

--8<-- "docs/v4/common/commonText.md:opFooter"
