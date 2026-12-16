---
title: All APIs at a Glance
description: Every API of API Maker on one page - the 17 operations of a table (14 on SQL), custom APIs, hooks, events, schedulers, the 23 system APIs, params and headers.
keywords: API Maker APIs, REST endpoints, get all, get by id, save, master save, update, remove, query, count, distinct, aggregate, system APIs, custom APIs, API ids
---

# All APIs at a glance

API Maker gives every table of your databases ready-made APIs. You add your own APIs in code. This page is the map : each API has its own page, with examples.

!!! abstract "In short"
    - Every table of every database you connect gets ready-made APIs : 17 on MongoDB, 14 on SQL tables.
    - **Schema APIs** (`/api/schema/…`) check each write against the schema of the table. **Generated APIs** (`/api/gen/…`) do not.
    - Your own APIs are **custom APIs** (`/api/custom-api/…`). Ready-made tools are **system APIs** (`/api/system-api/…`).
    - Every call sends a token in `x-am-authorization`, and gets `{ success, statusCode, data }` back.

--8<-- "docs/v4/common/screens/ref-apis.html"

--8<-- "docs/v4/common/diagrams/api-families.html"

<!-- am-video: generated-apis-tour -->

## The URL of a table

--8<-- "docs/v4/common/diagrams/url-anatomy.html"

--8<-- "docs/v4/common/commonText.md:pathLegend"

--8<-- "docs/v4/common/commonText.md:genVsSchema"

## Instances, databases and tables { #instances }

<!-- am-video: connect-databases -->

**Development → Instance API (DB API)** has four columns, left to right : instances, databases, tables, APIs. Pick one in each, and the next column fills.

- **Instance** : one database server that API Maker connects to. PostgreSQL, MySQL (also TiDB and Percona), MariaDB or MongoDB ; with [API Maker Enterprise](/v4/docs/enterprise/index.html) also SQL Server and Oracle. Its connection string stays in the [secret](/v4/docs/secrets/secrets.html).
- **Database** and **table** : what that connection sees, with their [settings](/v4/docs/settings/databaseSettings.html) and [schemas](/v4/docs/schema/schema.html).
- **API** : one of the operations below, with its [settings](/v4/docs/settings/apiSettings.html) and a **Test API** button.

The name of an instance is part of every URL of its APIs. You can rename it, but then every one of those URLs changes.

Each button of these columns is explained on the [table designer](/v4/docs/schema/table-designer.html#panels) page.

## The 17 operations of a table { #the-17-operations-of-a-table }

A MongoDB collection has all 17. A table of an SQL database has 14.

Each path below comes after `/api/schema/<user-path>/<instance>/<database>/<table>`, or the same under `/api/gen`. `[/:primaryKey]` is optional : it names the column to find the id in, when it is not the primary key.

| Operation | Method and path | Body | Page |
|---|---|---|---|
| Get all | <span class="am-method am-method--get">GET</span> `/` | query params | [Get all](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-get-all-api.html) |
| Get all by stream | <span class="am-method am-method--get">GET</span> `/stream` | query params | [Get all by stream](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-get-all-by-stream-api.html) |
| Get by id | <span class="am-method am-method--get">GET</span> `/get-by-id/:id[/:primaryKey]` | | [Get by id](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-get-by-id-api.html) |
| Save single or multiple | <span class="am-method am-method--post">POST</span> `/save-single-or-multiple` | one object or an array ; `?returnData=false` | [Save single or multiple](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-save-single-or-multiple-api.html) |
| Master save | <span class="am-method am-method--post">POST</span> `/master-save` | objects with nested related objects ; `?returnData=false` | [Master save](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-master-save-api.html) |
| Update by id | <span class="am-method am-method--put">PUT</span> `/update-by-id/:id[/:primaryKey]` | the fields to change | [Update by id](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-update-by-id-api.html) |
| Update many | <span class="am-method am-method--put">PUT</span> `/update-many` | `{ find, updateData, returnData? }` | [Update many](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-update-many-api.html) |
| Replace by id <span class="am-pill am-pill--green">MongoDB</span> | <span class="am-method am-method--put">PUT</span> `/replace-by-id/:id[/:primaryKey]` | the whole document | [Replace by id](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-replace-by-id-api.html) |
| Array operations <span class="am-pill am-pill--green">MongoDB</span> | <span class="am-method am-method--put">PUT</span> `/array-operations` | `{ find, operations }` | [Array operations](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-array-operations-api.html) |
| Remove by id | <span class="am-method am-method--delete">DELETE</span> `/:id[/:primaryKey]` | | [Remove by id](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-remove-by-id-api.html) |
| Remove by query | <span class="am-method am-method--post">POST</span> `/query/delete` | `{ find, returnData? }` | [Remove by query](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-remove-by-query-api.html) |
| Query for get data | <span class="am-method am-method--post">POST</span> `/query` | `{ find, select, sort, skip, limit, deep, getTotalCount }` | [Query for get data](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-query-for-get-data-api.html) |
| Query for get data by stream | <span class="am-method am-method--post">POST</span> `/query-stream` | same as query | [Query for get data by stream](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-query-for-get-data-by-stream-api.html) |
| Aggregate <span class="am-pill am-pill--green">MongoDB</span> | <span class="am-method am-method--post">POST</span> `/aggregate` | a pipeline array | [Aggregate](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-aggregate-api.html) |
| Count | <span class="am-method am-method--post">POST</span> `/count` | `{ find }` | [Count](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-count-api.html) |
| Distinct | <span class="am-method am-method--get">GET</span> `/distinct/:field[/:order]` | | [Distinct](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-distinct-api.html) |
| Distinct with query | <span class="am-method am-method--post">POST</span> `/distinct/:field[/:order]` | `{ find }` | [Distinct with query](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-distinct-with-query-api.html) |

- **Replace by id, array operations and aggregate are for MongoDB only.** On an SQL table they answer `400` : `This API is only supported for mongodb.` (replace by id says `Replace by id API is not supported for instance type 'MYSQL_DB'.`).
- **A schema API needs a [schema](/v4/docs/schema/schema.html).** On a table without one, it answers `400` : `Schema is not defined for this collection 'products'. You can define schema or please try /api/gen version of the api.` The generated APIs work on every table.
- **Each operation has an id** : `SCHEMA_GET_ALL`, `GEN_POST_BULK_INSERT`… Settings, groups, hooks and WebSocket events use it. See [API ids](#api-ids).

## What a write answers : returnData { #return-data }

A write that touches many rows answers a count by default. It reads the rows back only when you ask for them.

| API | Answer by default | With `returnData` |
|---|---|---|
| Save single or multiple, master save | the saved rows | `?returnData=false` : `{ savedRowsCount }`, and the rows are not read back |
| Update many | `{ updatedRowsCount }` | `"returnData": true` in the body : `updatedRows` too, as they are after the update |
| Remove by query | `{ deletedRowsCount }` | `"returnData": true` in the body : `deletedRows` and `ids` too, read before they go |

From code, `returnData` is a key of the `g.sys.db` call in every language : `return_data` in Python and Rust, `ReturnData` in C# and Go.

## Shared by every read

| | |
|---|---|
| [Query params](/v4/docs/apis-all/query-params/query-params.html) | `find`, `skip`, `limit`, `sort`, `select`, `deep`, `getTotalCount`, and any column name as a filter. In the body for the query APIs. |
| [Request headers](/v4/docs/apis-all/header/requestHeader.html) | Tokens, `x-am-response-case`, `x-am-content-type-response`, `x-am-response-object-type`, `x-am-cache-control`, `x-am-get-encrypted-data`, `x-am-internationalization`, `x-am-tenant-username`… |
| [Response format](/v4/docs/apis-all/response-format.html) | `{ success, statusCode, data, totalCount, errors, warnings, logs, meta }` |

## Your own APIs

| Family | Method and path | Page |
|---|---|---|
| Custom API | <span class="am-method am-method--get">GET</span> <span class="am-method am-method--post">POST</span> <span class="am-method am-method--put">PUT</span> <span class="am-method am-method--delete">DELETE</span> `/api/custom-api/<user-path>/<path>` : the method and path you give it | [Custom APIs](/v4/docs/apis-all/custom-apis/user-created-custom-api.html) |
| Pre and post hooks | Your code that runs before or after an API. | [Pre hook](/v4/docs/apis-all/hooks/preHook-api.html) · [Post hook](/v4/docs/apis-all/hooks/postHook-api.html) |
| Events | Your code that runs after a successful call of the APIs you pick, or when code emits the event. | [Events](/v4/docs/apis-all/events/user-created-events-api.html) |
| WebSocket events | Messages pushed to the clients that subscribed. | [WebSocket events](/v4/docs/pages/web-socket-event-page.html) |
| Schedulers | Your code that runs at intervals or on a cron. | [Schedulers](/v4/docs/apis-all/schedulers/user-created-schedulers-api.html) |
| Utility classes | Code shared by all of the above : `import * as Tax from 'utils/Tax'`. | [Utility classes](/v4/docs/utility-class/utility-class.html) |

## System APIs

Ready-made tools : 23 APIs under `/api/system-api/<user-path>/…`. All are <span class="am-method am-method--post">POST</span>. Your code calls the same tools through `g.sys.system` and `g.sys.cache`.

| Group | APIs |
|---|---|
| Security | [`/token`](/v4/docs/apis-all/system-apis/system-generated-token-api.html) · [`/encrypt-data`](/v4/docs/apis-all/system-apis/system-generated-encrypt-data-api.html) · [`/decrypt-data`](/v4/docs/apis-all/system-apis/system-generated-decrypt-data-api.html) · [`/hash-data`](/v4/docs/apis-all/system-apis/system-generated-hash-data-api.html) · [`/get-secret-by-name`](/v4/docs/apis-all/system-apis/system-generated-get-secret-by-name-api.html) |
| Redis and cache | [`/get-redis-key`](/v4/docs/apis-all/system-apis/system-generated-get-redis-key-api.html) · [`/set-redis-key`](/v4/docs/apis-all/system-apis/system-generated-set-redis-key-api.html) · [`/remove-redis-key`](/v4/docs/apis-all/system-apis/system-generated-remove-redis-key-api.html) · [`/reset-redis-cache-db`](/v4/docs/apis-all/system-apis/system-generated-reset-redis-cache-db-api.html) · [`/reset-redis-cache-custom-apis`](/v4/docs/apis-all/system-apis/system-generated-reset-redis-cache-custom-api.html) · [`/reset-redis-cache-system-apis`](/v4/docs/apis-all/system-apis/system-generated-reset-redis-cache-system-api.html) |
| Databases | [`/get-table-meta`](/v4/docs/apis-all/system-apis/system-generated-get-table-meta-api.html) · [`/create-indexes`](/v4/docs/apis-all/system-apis/system-generated-create-indexes-api.html) · [`/drop-indexes`](/v4/docs/apis-all/system-apis/system-generated-drop-indexes-api.html) · [`/get-indexes`](/v4/docs/apis-all/system-apis/system-generated-get-indexes-api.html) · [`/multi-tenant-instance-updated`](/v4/docs/apis-all/system-apis/system-generated-multi-tenant-instance-updated-api.html) · [`/execute-plain-query`](/v4/docs/apis-all/system-apis/system-generated-execute-plain-query-api.html) · `executeQuery` from [code](/v4/examples/sys/system/executeQuery.html) |
| Events | [`/emit-event`](/v4/docs/apis-all/system-apis/system-generated-emit-event-api.html) · [`/emit-event-ws`](/v4/docs/apis-all/system-apis/system-generated-emit-event-ws-api.html) |
| Validation | [`/is-valid-data-for-table`](/v4/docs/apis-all/system-apis/system-generated-is-valid-data-for-table-api.html) · [`/is-valid-data-for-custom-api`](/v4/docs/apis-all/system-apis/system-generated-is-valid-data-for-custom-api.html) · [`/is-valid-connection-string`](/v4/docs/apis-all/system-apis/system-generated-is-valid-connection-string-api.html) |
| Outside | [`/call-external-api`](/v4/docs/apis-all/system-apis/system-generated-call-external-api.html) |

## From your code

Every API above is a method of the [global object `g`](/v4/docs/pre-defined-terms/global-object-g.html) : `g.sys.db.getAll`, `g.sys.db.gen.queryGen`, `g.sys.system.encrypt`, `g.sys.cache.setKey`… with the same headers and query params, and [an example for each one](/v4/examples/index.html).

=== "TypeScript"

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

=== "Python"

    ```python linenums="1"
    from am import DeepItem, G


    async def main(g: G):
        products = await g.sys.db.get_all('mongodb', 'shop', 'products', find={'status': 'ACTIVE'}, limit=10, deep=[DeepItem('category')])
        return products
    ```

=== "PHP"

    ```php linenums="1"
    <?php
    function main(AmG $g)
    {
        $products = $g->sys->db->getAll('mongodb', 'shop', 'products', find: ['status' => 'ACTIVE'], limit: 10, deep: [new DeepItem('category')]);
        return $products;
    }
    ```

=== "C#"

    ```csharp linenums="1"
    file static class Api
    {
        public static async Task<object?> Main(G g)
        {
            var products = await g.Sys.Db.GetAll(new GetAll("mongodb", "shop", "products")
            {
                Find = new JsonObject { ["status"] = "ACTIVE" }, Limit = 10, Deep = new[] { new DeepItem("category") },
            });
            return products;
        }
    }
    ```

=== "Go"

    ```go linenums="1"
    package code

    import "apimaker/am"

    func Main(g *am.G) (any, error) {
    	products, err := g.Sys.Db.GetAll(am.GetAll{
    		Instance: "mongodb", Database: "shop", Collection: "products",
    		Find: am.M{"status": "ACTIVE"}, Limit: 10, Deep: []am.DeepItem{am.DeepItem{SKey: "category"}},
    	})
    	return products, err
    }
    ```

=== "Rust"

    ```rust linenums="1"
    use am::{DeepItem, Errors, G, GetAll, Value, json};

    pub fn main(g: &mut G) -> Result<Value, Errors> {
        let products = g.sys.db.get_all(
            GetAll::new("mongodb", "shop", "products").find(json!({ "status": "ACTIVE" })).limit(10).deep(vec![DeepItem::new("category")]),
        )?;
        Ok(json!(products))
    }
    ```

=== "Java"

    ```java linenums="1"
    import am.DeepItem;
    import am.G;
    import am.GetAll;
    import am.JsonObject;
    import java.util.List;
    import java.util.Map;

    class Api {
        static Object main(G g) {
            List<JsonObject> products = g.sys.db.getAll(new GetAll("mongodb", "shop", "products")
                .find(Map.of("status", "ACTIVE")).limit(10).deep(List.of(new DeepItem("category"))));
            return products;
        }
    }
    ```

=== "Kotlin"

    ```kotlin linenums="1"
    import am.DeepItem
    import am.G
    import am.GetAll

    fun main(g: G): Any? {
        val products = g.sys.db.getAll(
            GetAll("mongodb", "shop", "products").find(mapOf("status" to "ACTIVE")).limit(10).deep(listOf(DeepItem("category"))),
        )
        return products
    }
    ```

## API ids { #api-ids }

The ids used in groups, settings, hooks, events and WebSocket subscriptions.

--8<-- "docs/v4/common/commonText.md:EAPIId"
