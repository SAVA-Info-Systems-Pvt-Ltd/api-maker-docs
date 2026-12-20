---
title: Update by ID API (schema)
description: Change some fields of one row with the schema update by id API of API Maker - by primary key or any column, with upsert, returnDocument, select and deep, and the version check of optimistic concurrency control.
keywords: update by id, PUT, partial update, upsert, returnDocument, primaryKey, optimistic concurrency, API Maker, schema API
---

# Update by id (schema API)

Changes the fields you send on one row and leaves the others alone. The row is found by its primary key, or by the column you name.

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--put">PUT</span> |
| URL | `/api/schema/admin/mysql8/inventory/customers/update-by-id/:id[/:primaryKey]` |
| Body | the fields to change |
| Query params | [select](/v1/docs/apis-all/query-params/select.html), [deep](/v1/docs/apis-all/query-params/deep.html), [upsert](/v1/docs/apis-all/query-params/upsert.html), [returnDocument](/v1/docs/apis-all/query-params/returnDocument.html), throwErrorIfRecordNotFound, find |
| Answer | `data` : the row after the change (or before, with `returnDocument=before`) |
| Databases | MongoDB, MySQL, MariaDB, PostgreSQL, SQL Server, Oracle, TiDB, Percona |
| Cached | no (a write ; it resets the cache of the table) |
| From code | [`g.sys.db.updateById`](/v1/examples/sys/db/updateById.html) |
| API id | `SCHEMA_PUT_UPDATE_BY_ID` (groups, settings, hooks, WebSocket subscriptions) |
| The other family | [Update by id as a generated API](/v1/docs/apis-all/generated-apis/auto-generated-update-by-id-api.html) |

</div>

--8<-- "docs/v1/common/commonText.md:genVsSchema"

## The URL

`/api/schema/admin/mysql8/inventory/customers/update-by-id/:id[/:primaryKey]` : replace `admin` with the user path of your account, `mysql8` with your instance, `inventory` with the database and `customers` with the table. The examples use this table :

--8<-- "docs/v1/common/c-instance-apis.md:tableStructure"

## Some fields

```text
PUT /api/schema/admin/mysql8/inventory/customers/update-by-id/1
```

```json title="Body"
{ "pincode": 382330 }
```

```json title="Answer"
{
    "success": true,
    "statusCode": 200,
    "data": { "customer_id": 1, "first_name": "Bob", "last_name": "lin", "last_update": "2022-11-14T04:34:58.000Z", "pincode": 382330, "isActive": 1 }
}
```

- Send only what changes. Several fields at once are fine. On MongoDB, a nested key like `"address.city"` updates that path.

## By another column

```text
PUT /api/schema/admin/mysql8/inventory/customers/update-by-id/Bob/first_name
```

- The row whose `first_name` is `Bob` is updated. The column named as the key can itself be in the body : `/update-by-id/Mallory/first_name` with `{ "first_name": "Alice" }` renames her.

## Insert when missing : upsert

```text
PUT /api/schema/admin/mysql8/inventory/customers/update-by-id/999?upsert=true
```

```json title="Body"
{ "first_name": "Daphney", "last_name": "Sonia", "pincode": 980220 }
```

- No row with `customer_id` 999 : one is inserted with the id and the body (the body is validated as a save). A row exists : it is updated. On every database.

## The row before the change

```text
PUT /api/schema/admin/mysql8/inventory/customers/update-by-id/1?returnDocument=before
```

- The answer holds the row as it was ; the update happens all the same. Default : `after`. See [returnDocument](/v1/docs/apis-all/query-params/returnDocument.html).

## Unknown id

- By default an unknown id answers `success: true` with `data: null` and changes nothing. With `?throwErrorIfRecordNotFound=true` it answers `404` and `Record not found.`
- `find` adds conditions the row must match : `?find={isActive:1}`. A pre hook can add the condition for every call.

## Fields and related rows in the answer

```text
PUT /api/schema/admin/mysql8/inventory/customers/update-by-id/1?select=first_name,last_name&deep=[{s_key:'customer_id',t_col:'orders',t_key:'customer_id'}]
```

## What the schema does

- The fields sent are converted and validated like a save (types, trim, case, `conversionFun`, encryption, rules, `validatorFun`) ; unknown keys are refused ; `required` only applies to the fields present. Every error comes back at once with `400`.
- A nested object on a relation field is saved or updated in its table and replaced by its id, as in [master save](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-master-save-api.html).
- **Version check.** When the schema has a field with `isConcurrencyControlField`, the body must carry it and its value must be the one of the row : otherwise `400` with `Concurrency version mismatch in 'version'. This row/document is already updated.` and nothing changes. See [Optimistic concurrency control](/v1/docs/features/optimistic-concurrency-control.html).

## From your code

[`g.sys.db.updateById`](/v1/examples/sys/db/updateById.html) makes the same call from custom APIs, hooks, events, schedulers and test cases, with the same headers and params. Pass `true` as the second argument to get the whole [response envelope](/v1/docs/apis-all/response-format.html) instead of `data`.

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
