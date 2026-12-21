---
title: "Count API: Count Table Rows over REST"
description: Count the rows matching a filter with the count API of API Maker - a find in the body, a number in the answer, on every database.
keywords: count API, count rows, POST count, find, API Maker, schema API, generated API
---

# Count

Answers how many rows match `find`, without reading them.

!!! abstract "In short"
    - `POST /api/schema/<user-path>/<instance>/<database>/<table>/count`
    - Body : `{ "find": {…} }`. `{ "find": {} }` counts the whole table.
    - `data` is the number.

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--post">POST</span> |
| URL | `/api/schema/admin/mysql8/inventory/customers/count` |
| Body | `{ find }` |
| Query params | none |
| Answer | `data` : the number of rows |
| Databases | PostgreSQL, MySQL, MariaDB, MongoDB, TiDB, Percona ; with [Enterprise](/v4/docs/enterprise/index.html) also SQL Server and Oracle |
| Cached | yes, when `enableCaching` is on for the table or the database |
| From code | [`g.sys.db.count`](/v4/examples/sys/db/count.html) |
| API id | `SCHEMA_POST_COUNT` |
| Without a schema | `/api/gen/admin/mysql8/inventory/customers/count` : [below](#without-a-schema) |

</div>

The examples count the table of [get all](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-get-all-api.html#the-url).

## The call

```text
POST /api/schema/admin/mysql8/inventory/customers/count
```

```json title="Body"
{ "find": { "pincode": { "$gte": 382347 } } }
```

```json title="Answer"
{ "success": true, "statusCode": 200, "data": 3 }
```

`find` takes every operator of [find](/v4/docs/apis-all/query-params/find.html), and the keys of related tables :

```json title="The orders of gold customers : orders.customer_id refers to customers"
{ "find": { "customer_id.loyalty_tier": "GOLD" } }
```

## Good to know

- **Types.** The values take the types of the schema : `"pincode": "382345"` counts the number 382345.
- **No related row.** When a filter on a related table matches no row there, `data` is an empty list `[]`, not `0`.
- **A list and its total** in one call : [query](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-query-for-get-data-api.html) with `getTotalCount: true`.
- **Cache.** With caching on, the count answers from Redis until a write changes the table.

## From your code

[`g.sys.db.count`](/v4/examples/sys/db/count.html) makes the same call from custom APIs, hooks, events, schedulers and test cases.

## Without a schema : /api/gen { #without-a-schema }

Every table also answers this operation under `/api/gen`, with or without a schema :

| | |
|---|---|
| URL | `/api/gen/admin/mysql8/inventory/customers/count` |
| API id | `GEN_POST_COUNT` |
| From code | [`g.sys.db.gen.countGen`](/v4/examples/sys/db/count.html#without-a-schema) |

`find` matches the type you send : `"22"` does not match the number `22`. On MongoDB, a text that looks like an ObjectId is turned into one.

--8<-- "docs/v4/common/commonText.md:opFooter"
