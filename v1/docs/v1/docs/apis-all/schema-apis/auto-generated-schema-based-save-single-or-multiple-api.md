---
title: Save Single or Multiple API (schema)
description: Insert one row or many with the schema save single or multiple API of API Maker - one object or an array in the body, generated ids, and select or deep on the answer.
keywords: save API, insert rows, bulk insert, POST, save single or multiple, generated ids, API Maker, schema API
---

# Save single or multiple (schema API)

Inserts one row (an object) or many (an array) and answers `201` with what was saved, ids included.

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--post">POST</span> |
| URL | `/api/schema/admin/mysql8/inventory/customers/save-single-or-multiple` |
| Body | one object, or an array of objects |
| Query params | [select](/v1/docs/apis-all/query-params/select.html), [deep](/v1/docs/apis-all/query-params/deep.html) : applied to the answer |
| Answer | `201` and `data` : the saved row, or the array of saved rows |
| Databases | MongoDB, MySQL, MariaDB, PostgreSQL, SQL Server, Oracle, TiDB, Percona |
| Cached | no (a write ; it resets the cache of the table) |
| From code | [`g.sys.db.saveSingleOrMultiple`](/v1/examples/sys/db/saveSingleOrMultiple.html) |
| API id | `SCHEMA_POST_BULK_INSERT` (groups, settings, hooks, WebSocket subscriptions) |
| The other family | [Save single or multiple as a generated API](/v1/docs/apis-all/generated-apis/auto-generated-save-single-or-multiple-api.html) |

</div>

--8<-- "docs/v1/common/commonText.md:genVsSchema"

## The URL

`/api/schema/admin/mysql8/inventory/customers/save-single-or-multiple` : replace `admin` with the user path of your account, `mysql8` with your instance, `inventory` with the database and `customers` with the table. The examples use this table :

--8<-- "docs/v1/common/c-instance-apis.md:tableStructure"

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

- The primary key can be sent (`"customer_id": 27`) or left out : the database or API Maker generates it (`isAutoIncrementByDB`, `isAutoIncrementByAM`, `isAutoGenerateByAM` in the schema, `_id` on MongoDB).

## Many rows

```json title="Body"
[
    { "first_name": "Bob", "last_name": "Lin" },
    { "customer_id": 29, "first_name": "Eve", "last_name": "Page" }
]
```

- The answer is an array in the same order. Objects with and without a primary key can mix.
- Every row is checked before anything is written ; an error names the object with `dataIndex`.

## What the schema does to each row

- Unknown keys are refused, values converted to their types, strings trimmed and cased, `conversionFun` run, fields encrypted or hashed, ids and defaults filled, then the rules and `validatorFun` run. Every error is returned at once with `400` and nothing is saved. See [Table schema](/v1/docs/schema/schema.html).
- A field with a relation (`collection` and `column` in the schema) accepts a nested object : it is saved to its table first and replaced by its id. A failure reverts the rows saved so far. For nested updates and arrays, see [master save](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-master-save-api.html).

```json title="Body : the state is saved to the states table, then the city"
{ "city_name": "Wembley", "state_id": { "state_name": "London", "country_id": 302 } }
```

## The answer you want

```text
POST /api/schema/admin/mysql8/inventory/customers/save-single-or-multiple?select=customer_id,first_name
POST /api/schema/admin/mysql8/inventory/customers/save-single-or-multiple?deep=[{s_key:'shipping_id',t_col:'shippings',t_key:'id'}]
```

- `select` keeps only some fields of the saved rows in the answer ; `deep` populates their relations.

## After the save

- The cache of the table is reset, subscribed WebSocket clients are notified, events with an automatic trigger on this API run, and post hooks get the saved rows in `g.res.output`.

## From your code

[`g.sys.db.saveSingleOrMultiple`](/v1/examples/sys/db/saveSingleOrMultiple.html) makes the same call from custom APIs, hooks, events, schedulers and test cases, with the same headers and params. Pass `true` as the second argument to get the whole [response envelope](/v1/docs/apis-all/response-format.html) instead of `data`.

## Headers

Every call takes the [request headers](/v1/docs/apis-all/header/requestHeader.html) : the tokens, `x-am-response-case`, `x-am-content-type-response` (JSON, XML, YAML…), `x-am-response-object-type: make_flat`, `x-am-cache-control`, `x-am-get-encrypted-data`, `x-am-internationalization`, `x-am-tenant-username`, `x-am-meta`.

## Errors

| Code | When |
|---|---|
| `401` | The token in `x-am-authorization` is missing or invalid. |
| `403` | No group of the API user grants this API of this table, or a field of the request. |
| `404` | The instance, database or table of the URL does not exist, or the table has no schema (use `/api/gen`). |
| `400` | The query or the body is wrong : the [error messages](/v1/docs/apis-all/error-codes.html) say which key and why. |

## Related

- [All APIs at a glance](/v1/docs/apis-all/overview.html) · [Query params](/v1/docs/apis-all/query-params/query-params.html) · [Response format](/v1/docs/apis-all/response-format.html) · [Pre hooks](/v1/docs/apis-all/hooks/preHook-api.html) and [post hooks](/v1/docs/apis-all/hooks/postHook-api.html) · [Automatic caching](/v1/docs/features/automatic-caching.html)
- [Table schema](/v1/docs/schema/schema.html) : what the conversions and validations do to every write.
