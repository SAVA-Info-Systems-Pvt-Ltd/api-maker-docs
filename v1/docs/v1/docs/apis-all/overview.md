---
title: All APIs at a Glance
description: Every API of API Maker on one page - the 17 operations of a table under /api/schema and /api/gen with their method and URL, the custom, system and third party APIs, the query params and headers they share, and how to call them from your code.
keywords: API Maker APIs, REST endpoints, get all, get by id, save, master save, update, remove, query, count, distinct, aggregate, system APIs, custom APIs
---

# All APIs at a glance

Everything API Maker serves sits behind one base URL and the same token header. This page is the map ; every operation has its own page with examples.

--8<-- "docs/v1/common/diagrams/api-families.html"

## The URL of a table

--8<-- "docs/v1/common/diagrams/url-anatomy.html"

--8<-- "docs/v1/common/commonText.md:pathLegend"

--8<-- "docs/v1/common/commonText.md:genVsSchema"

## Instances, databases and tables { #instances }

`API Info → DB API` has four panels, left to right : instances, databases, tables, APIs. Pick one in each and the next panel fills.

| Panel | What it holds |
|---|---|
| Instances | A connection to a database server : MongoDB, MySQL (TiDB, Percona), MariaDB, SQL Server, PostgreSQL, Oracle. **Add New** takes the database type, a unique **Instance Name** (used in every URL and in code, it can not change later), the **Connection String** picked among the keys of the [secret](/v1/docs/secrets/secrets.html) and **Max Pool Connections** ; Oracle adds the username, the password and the privilege. Saving tests the connection first : an instance which can not connect is not saved. |
| Databases | The databases the connection sees, with their [settings](/v1/docs/settings/databaseSettings.html). **Bulk Schema Creation** generates the schema of every table at once ; **Compact Database** reclaims space on MongoDB. |
| Tables | The tables or collections, with their [schema](/v1/docs/schema/schema.html), their indexes and their [settings](/v1/docs/settings/collectionSettings.html). **Structure changed** appears when the columns of a table differ from its schema : click to compare and update. |
| APIs | The operations below, each with its [settings](/v1/docs/settings/apiSettings.html) and **Test API**, which opens the [API testing page](/v1/docs/features/developer-tools.html#api-testing-page) on it. |

- **Connection String Sandbox** : another string for the code which runs in the sandbox, when the sandbox reaches the database through another address. Empty, the main one is used.
- **Is Multi Tenant Structure Instance** and **Connection String Multi Tenant** make a [multi-tenant](/v1/docs/features/multi-tenant.html) instance ; **Select tenant** then loads the databases of one tenant.

## The 17 operations of a table

The paths below follow `/api/schema/<user-path>/<instance>/<database>/<table>` (and the same under `/api/gen`). `[/:primaryKey]` names another column to use as the key.

| Operation | Method and path | Body | Page (schema · gen) |
|---|---|---|---|
| Get all | <span class="am-method am-method--get">GET</span> `/` | query params | [schema](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-get-all-api.html) · [gen](/v1/docs/apis-all/generated-apis/auto-generated-get-all-api.html) |
| Get all by stream | <span class="am-method am-method--get">GET</span> `/stream` | query params | [schema](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-get-all-by-stream-api.html) · [gen](/v1/docs/apis-all/generated-apis/auto-generated-get-all-by-stream-api.html) |
| Get by id | <span class="am-method am-method--get">GET</span> `/get-by-id/:id[/:primaryKey]` | | [schema](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-get-by-id-api.html) · [gen](/v1/docs/apis-all/generated-apis/auto-generated-get-by-id-api.html) |
| Save single or multiple | <span class="am-method am-method--post">POST</span> `/save-single-or-multiple` | one object or an array | [schema](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-save-single-or-multiple-api.html) · [gen](/v1/docs/apis-all/generated-apis/auto-generated-save-single-or-multiple-api.html) |
| Master save | <span class="am-method am-method--post">POST</span> `/master-save` | objects with nested related objects | [schema](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-master-save-api.html) · [gen](/v1/docs/apis-all/generated-apis/auto-generated-master-save-api.html) |
| Update by id | <span class="am-method am-method--put">PUT</span> `/update-by-id/:id[/:primaryKey]` | the fields to change | [schema](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-update-by-id-api.html) · [gen](/v1/docs/apis-all/generated-apis/auto-generated-update-by-id-api.html) |
| Update many | <span class="am-method am-method--put">PUT</span> `/update-many` | `{ find, updateData }` | [schema](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-update-many-api.html) · [gen](/v1/docs/apis-all/generated-apis/auto-generated-update-many-api.html) |
| Replace by id <span class="am-pill am-pill--green">MongoDB</span> | <span class="am-method am-method--put">PUT</span> `/replace-by-id/:id[/:primaryKey]` | the whole document | [schema](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-replace-by-id-api.html) · [gen](/v1/docs/apis-all/generated-apis/auto-generated-replace-by-id-api.html) |
| Array operations <span class="am-pill am-pill--green">MongoDB</span> | <span class="am-method am-method--put">PUT</span> `/array-operations` | `{ find, operations }` | [schema](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-array-operations-api.html) · [gen](/v1/docs/apis-all/generated-apis/auto-generated-array-operations-api.html) |
| Remove by id | <span class="am-method am-method--delete">DELETE</span> `/:id[/:primaryKey]` | | [schema](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-remove-by-id-api.html) · [gen](/v1/docs/apis-all/generated-apis/auto-generated-remove-by-id-api.html) |
| Remove by query | <span class="am-method am-method--post">POST</span> `/query/delete` | `{ find }` | [schema](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-remove-by-query-api.html) · [gen](/v1/docs/apis-all/generated-apis/auto-generated-remove-by-query-api.html) |
| Query for get data | <span class="am-method am-method--post">POST</span> `/query` | `{ find, select, sort, skip, limit, deep, getTotalCount }` | [schema](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-query-for-get-data-api.html) · [gen](/v1/docs/apis-all/generated-apis/auto-generated-query-for-get-data-api.html) |
| Query for get data by stream | <span class="am-method am-method--post">POST</span> `/query-stream` | same as query | [schema](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-query-for-get-data-by-stream-api.html) · [gen](/v1/docs/apis-all/generated-apis/auto-generated-query-for-get-data-by-stream-api.html) |
| Aggregate <span class="am-pill am-pill--green">MongoDB</span> | <span class="am-method am-method--post">POST</span> `/aggregate` | a pipeline array | [schema](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-aggregate-api.html) · [gen](/v1/docs/apis-all/generated-apis/auto-generated-aggregate-api.html) |
| Count | <span class="am-method am-method--post">POST</span> `/count` | `{ find }` | [schema](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-count-api.html) · [gen](/v1/docs/apis-all/generated-apis/auto-generated-count-api.html) |
| Distinct | <span class="am-method am-method--get">GET</span> `/distinct/:field[/:order]` | | [schema](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-distinct-api.html) · [gen](/v1/docs/apis-all/generated-apis/auto-generated-distinct-api.html) |
| Distinct with query | <span class="am-method am-method--post">POST</span> `/distinct/:field[/:order]` | `{ find }` | [schema](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-distinct-with-query-api.html) · [gen](/v1/docs/apis-all/generated-apis/auto-generated-distinct-with-query-api.html) |

- **MongoDB** gets all 17. **MySQL, MariaDB, SQL Server, PostgreSQL, Oracle, TiDB and Percona** get 14 : replace by id, array operations and aggregate are MongoDB only.
- The schema operations exist for a table only once it has an active [schema](/v1/docs/schema/schema.html). The generated ones are always there.
- Their id in settings, groups, hooks and WebSocket subscriptions is `SCHEMA_GET_ALL`, `GEN_POST_BULK_INSERT`… : the full list is under [API ids](#api-ids).

## Shared by every read

| | |
|---|---|
| [Query params](/v1/docs/apis-all/query-params/query-params.html) | `find`, `skip`, `limit`, `sort`, `select`, `deep`, `getTotalCount`, and any column name as a filter. In the body for the query APIs. |
| [Request headers](/v1/docs/apis-all/header/requestHeader.html) | Tokens, `x-am-response-case`, `x-am-content-type-response`, `x-am-response-object-type`, `x-am-cache-control`, `x-am-get-encrypted-data`, `x-am-internationalization`, `x-am-tenant-username`… |
| [Response format](/v1/docs/apis-all/response-format.html) | `{ success, statusCode, data, totalCount, errors, warnings, logs, meta }` |

## Your own APIs

| Family | Method and path | Page |
|---|---|---|
| Custom API | <span class="am-method am-method--any">ANY</span> `/api/custom-api/<user-path>/<path>` : the method and path of its settings | [Custom APIs](/v1/docs/apis-all/custom-apis/user-created-custom-api.html) |
| Pre and post hooks | run around every API of the account | [Pre hook](/v1/docs/apis-all/hooks/preHook-api.html) · [Post hook](/v1/docs/apis-all/hooks/postHook-api.html) |
| Events | emitted by an API hit or by code, with listeners | [Events](/v1/docs/apis-all/events/user-created-events-api.html) |
| WebSocket events | pushed to subscribed clients | [WebSocket events](/v1/docs/pages/web-socket-event-page.html) |
| Schedulers | intervals and cron | [Schedulers](/v1/docs/apis-all/schedulers/user-created-schedulers-api.html) |
| Utility classes | shared code, `import * as x from 'utils/X'` | [Utility classes](/v1/docs/utility-class/utility-class.html) |

## System APIs

All under `/api/system-api/<user-path>/…`, all <span class="am-method am-method--post">POST</span>, and all available in code as `g.sys.system.*` or `g.sys.cache.*`.

| Group | APIs |
|---|---|
| Security | [`/token`](/v1/docs/apis-all/system-apis/system-generated-token-api.html) · [`/encrypt-data`](/v1/docs/apis-all/system-apis/system-generated-encrypt-data-api.html) · [`/decrypt-data`](/v1/docs/apis-all/system-apis/system-generated-decrypt-data-api.html) · [`/hash-data`](/v1/docs/apis-all/system-apis/system-generated-hash-data-api.html) · [`/get-secret-by-name`](/v1/docs/apis-all/system-apis/system-generated-get-secret-by-name-api.html) |
| Redis and cache | [`/get-redis-key`](/v1/docs/apis-all/system-apis/system-generated-get-redis-key-api.html) · [`/set-redis-key`](/v1/docs/apis-all/system-apis/system-generated-set-redis-key-api.html) · [`/remove-redis-key`](/v1/docs/apis-all/system-apis/system-generated-remove-redis-key-api.html) · [`/reset-redis-cache-db`](/v1/docs/apis-all/system-apis/system-generated-reset-redis-cache-db-api.html) · [`/reset-redis-cache-custom-apis`](/v1/docs/apis-all/system-apis/system-generated-reset-redis-cache-custom-api.html) · [`/reset-redis-cache-system-apis`](/v1/docs/apis-all/system-apis/system-generated-reset-redis-cache-system-api.html) · [`/reset-redis-cache-third-party-apis`](/v1/docs/apis-all/system-apis/system-generated-reset-redis-cache-third-party-api.html) |
| Databases | [`/get-table-meta`](/v1/docs/apis-all/system-apis/system-generated-get-table-meta-api.html) · [`/create-indexes`](/v1/docs/apis-all/system-apis/system-generated-create-indexes-api.html) · [`/drop-indexes`](/v1/docs/apis-all/system-apis/system-generated-drop-indexes-api.html) · [`/get-indexes`](/v1/docs/apis-all/system-apis/system-generated-get-indexes-api.html) · [`/multi-tenant-instance-updated`](/v1/docs/apis-all/system-apis/system-generated-multi-tenant-instance-updated-api.html) · `executeQuery` from [code](/v1/examples/sys/system/executeQuery.html) |
| Events | [`/emit-event`](/v1/docs/apis-all/system-apis/system-generated-emit-event-api.html) · [`/emit-event-ws`](/v1/docs/apis-all/system-apis/system-generated-emit-event-ws-api.html) |
| Validation | [`/is-valid-data-for-table`](/v1/docs/apis-all/system-apis/system-generated-is-valid-data-for-table-api.html) · [`/is-valid-data-for-custom-api`](/v1/docs/apis-all/system-apis/system-generated-is-valid-data-for-custom-api.html) · [`/is-valid-data-for-third-party-api`](/v1/docs/apis-all/system-apis/system-generated-is-valid-data-for-third-party-api.html) |
| Outside | [`/call-external-api`](/v1/docs/apis-all/system-apis/system-generated-call-external-api.html) |

## From your code

Every API above is a method of the [global object `g`](/v1/docs/pre-defined-terms/global-object-g.html) : `g.sys.db.getAll`, `g.sys.db.gen.queryGen`, `g.sys.system.encrypt`, `g.sys.cache.setKey`… with the same headers and query params, and [an example for each one](/v1/examples/index.html).

```typescript linenums="1"
import * as T from 'types';
import * as db from 'db-interfaces';

async function main(g: T.IAMGlobal) {
    const products = await g.sys.db.getAll<db.mongodb.shop.IProducts>({
        instance: 'mongodb', database: 'shop', collection: 'products',
        queryParams: { find: { status: 'ACTIVE' }, limit: 10, deep: [{ s_key: 'category' }] },
    });
    return products;
}
module.exports = main;
```

## API ids { #api-ids }

The ids used in groups, settings, hooks, events and WebSocket subscriptions.

--8<-- "docs/v1/common/commonText.md:EAPIId"
