---
title: Master Save API (schema)
description: Save or update a tree of related objects in one call with the schema master save API of API Maker - each object is inserted or updated by its primary key, nested objects go to their own tables, arrays fill one-to-many relations, and a failure reverts everything.
keywords: master save, save or update, upsert tree, nested objects, one to many, transaction revert, API Maker, schema API
---

# Master save (schema API)

One call which saves or updates a whole object graph : each object is inserted when it has no primary key and updated when it has one, at every level of nesting, across tables and even databases.

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--post">POST</span> |
| URL | `/api/schema/admin/mysql8/inventory/customers/master-save` |
| Body | one object, or an array of objects, with nested related objects |
| Query params | [select](/v1/docs/apis-all/query-params/select.html), [deep](/v1/docs/apis-all/query-params/deep.html) : applied to the answer |
| Answer | `201` and `data` : the saved object(s), with the ids of the nested rows |
| Databases | MongoDB, MySQL, MariaDB, PostgreSQL, SQL Server, Oracle, TiDB, Percona |
| Cached | no (a write ; it resets the cache of the table) |
| From code | [`g.sys.db.masterSave`](/v1/examples/sys/db/masterSave.html) |
| API id | `SCHEMA_MASTER_SAVE` (groups, settings, hooks, WebSocket subscriptions) |
| The other family | [Master save as a generated API](/v1/docs/apis-all/generated-apis/auto-generated-master-save-api.html) |

</div>

--8<-- "docs/v1/common/commonText.md:genVsSchema"

## The URL

`/api/schema/admin/mysql8/inventory/customers/master-save` : replace `admin` with the user path of your account, `mysql8` with your instance, `inventory` with the database and `customers` with the table. The examples use this table :

--8<-- "docs/v1/common/c-instance-apis.md:tableStructure"

## Save or update

```text
POST /api/schema/admin/mysql8/inventory/customers/master-save
```

```json title="Body : no primary key, inserted"
{ "first_name": "Bob", "last_name": "Lin" }
```

```json title="Body : a primary key which exists, updated with these fields"
{ "customer_id": 27, "pincode": 382330 }
```

- The rule is the same at every level : **primary key present, the row is read and updated ; absent, the row is inserted.** An update sends only the fields you give.
- An array in the body saves or updates each object and answers an array.

## A tree of objects

With relations in the schemas (`collection`, `column`, `database`, `instance` on a field), a nested object is saved or updated in its own table first and its id is written in the parent :

```json title="Body : three tables, one call"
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

- The country is saved first, its id goes into the state, the state is saved, its id goes into the city. The tables can be in different databases and instances : the relation says where.
- `deep` on the call gives the nested rows back populated : `?deep=[{s_key:'state_id',deep:[{s_key:'country_id'}]}]`.

## One to many with virtual fields

A [virtual field](/v1/docs/schema/schema.html) (`isVirtualField` with `s_columnVirtualLinker` and `t_columnVirtualLinker`) takes an array : each item is saved or updated in the target table with the key of the parent.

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

- The first item is inserted, the second (it has its primary key) is updated.

## When something fails

- Every row written by the call is reverted when a later one fails : a wrong field in the country of the example above leaves no city and no state behind.
- The errors name the object and the field, with `dataIndex` for arrays.

## Optimistic concurrency control

- A table whose schema has a version field (`isConcurrencyControlField`) requires the version in every update of master save, and refuses a stale one with `400`. See [Optimistic concurrency control](/v1/docs/features/optimistic-concurrency-control.html).

## From your code

[`g.sys.db.masterSave`](/v1/examples/sys/db/masterSave.html) makes the same call from custom APIs, hooks, events, schedulers and test cases, with the same headers and params. Pass `true` as the second argument to get the whole [response envelope](/v1/docs/apis-all/response-format.html) instead of `data`.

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
