---
title: "Aggregate API: Group and Sum over REST"
description: Run a MongoDB aggregation pipeline with the aggregate API of API Maker - $match, $group, $lookup and the other stages, with the permissions of the caller.
keywords: aggregate API, MongoDB aggregation pipeline, $group, $match, $bucket, $facet, $lookup, $merge, $out, permissions, custom API, API Maker, schema API, generated API
---

# Aggregate

Runs a MongoDB aggregation pipeline on a collection. The body is the list of stages. The answer is what the pipeline makes.

!!! abstract "In short"
    - `POST /api/schema/<user-path>/<instance>/<database>/<collection>/aggregate`
    - MongoDB only. An SQL table answers `400` : `This API is only supported for mongodb.`
    - A pipeline sees the columns, the rows and the other tables its caller may read, and nothing else.
    - An application should not send pipelines : [call it from a custom API](#from-a-custom-api).

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--post">POST</span> |
| URL | `/api/schema/admin/mongodb/inventory/customers/aggregate` |
| Body | the pipeline : a list of stages |
| Query params | none |
| Answer | `data` : the documents the pipeline makes |
| Databases | MongoDB only |
| Cached | yes, when `enableCaching` is on for the collection or the database. Never when it writes (`$out`, `$merge`) |
| From code | [`g.sys.db.aggregate`](/v4/examples/sys/db/aggregate.html) |
| API id | `SCHEMA_POST_AGGREGATE` |
| Without a schema | `/api/gen/admin/mongodb/inventory/customers/aggregate` : [below](#without-a-schema) |

</div>

## The call

```text
POST /api/schema/admin/mongodb/inventory/orders/aggregate
```

```json title="Body : the paid orders of each customer, the biggest total first"
[
    { "$match": { "status": "PAID" } },
    { "$group": { "_id": "$customer_id", "orders": { "$sum": 1 }, "total": { "$sum": "$total" } } },
    { "$sort": { "total": -1 } },
    { "$limit": 10 }
]
```

```json title="Answer"
{ "success": true, "statusCode": 200, "data": [ { "_id": 1, "orders": 4, "total": 51600 } ] }
```

A body that is not a list is refused : `Please provide array for aggregate body.`

## Stages

Every stage of your version of MongoDB works. The ones used most :

| Stage | Example |
|---|---|
| `$match` | `{ "$match": { "pincode": { "$gt": 380000 } } }` |
| `$group` | `{ "$group": { "_id": "$pincode", "count": { "$sum": 1 } } }` |
| `$project` | `{ "$project": { "name": { "$toLower": "$first_name" } } }` |
| `$addFields` | `{ "$addFields": { "full_name": { "$concat": [ "$first_name", " ", "$last_name" ] } } }` |
| `$sort`, `$skip`, `$limit` | `{ "$sort": { "total": -1 } }` |
| `$count` | `{ "$count": "customers" }` |
| `$bucket` | `{ "$bucket": { "groupBy": "$price", "boundaries": [ 0, 100, 500 ], "default": "Other", "output": { "count": { "$sum": 1 } } } }` |
| `$facet` | several pipelines in one : `{ "$facet": { "byPrice": [ … ], "byCategory": [ … ] } }` |
| `$lookup` | a join inside MongoDB : `{ "$lookup": { "from": "orders", "localField": "customer_id", "foreignField": "customer_id", "as": "orders" } }` |
| `$unwind` | `{ "$unwind": "$orders" }` |
| `$collStats` | `{ "$collStats": { "storageStats": {}, "count": {} } }` |

## What API Maker adds

- **Values in `$match`** are taken for what they look like : a text that looks like an ObjectId becomes one, an ISO date becomes a date. They do not take the types of the schema.
- **Conditions further inside** are read the same way : the `$match` in the pipeline of a `$lookup`, a `$unionWith` or a `$facet`, the `query` of `$geoNear`, `restrictSearchWithMatch` of `$graphLookup` and the `filter` of `$vectorSearch`. A text that looks like an ObjectId matches the id and the text there.
- **Related tables.** On the schema API, the first `$match` can filter on a column of a related table, as a [find and join](/v4/docs/apis-all/query-params/find.html#find-and-join-fields-of-related-tables) : `{ "$match": { "customer_id.loyalty_tier": "GOLD" } }`.
- **`$like` in `$match`** works as in [find](/v4/docs/apis-all/query-params/find.html#of-api-maker).
- **`$sort` as a text** works too : `{ "$sort": "-total,_id" }`.
- **Stages which have to be first** (`$collStats`, `$geoNear`, `$indexStats`, `$search`…) stay first, whatever API Maker adds for the permissions of the caller.
- Big pipelines may use the disk of MongoDB (`allowDiskUse`).

## What a pipeline may read and write { #permissions }

The permissions of the caller hold for every stage, whatever name it gives a column :

| The pipeline | What its caller needs | Otherwise |
|---|---|---|
| reads its own collection | The columns [the groups](/v4/docs/apis-security/api-group-permission.html) may read, on the schema API. The others are not in the rows the pipeline gets | `403`, `columnNotReadable`, when a stage names one of them |
| reads another table : `$lookup`, `$graphLookup`, `$unionWith` | The query, get all or aggregate API of that table. The pipeline gets its rows with the columns the groups may read, and the rows of the person when the table is [limited to them](/v4/docs/settings/collectionSettings.html#row-access) | `403`, `tableNotOpen` |
| writes with `$merge` | The save and the update many API of that table, and every column of it, to read and to write | `403`, `tableNotOpen` or `columnNotReadable` |
| writes with `$out` | The save and the remove by query API of that table, and every column of it, to read and to write | `403`, `tableNotOpen` or `columnNotReadable` |

- **Rows of persons.** On a collection which is limited to the rows of each person (`rowAccess: 'owner'`), a pipeline starts from the rows of its caller. It reads and writes no other table there, and a stage which has to be first is refused. No pipeline of a person writes into such a table.
- **Hooks.** The hooks of the collection run. The hooks of a table which a stage joins do not : limit that table with its settings (`rowAccess`) or with the columns of the groups.
- **Your code** (`g.sys.db.aggregate`) needs no grant : it reaches every table and every row. Its call carries the tokens of the request, so the columns the groups of the caller close stay closed.

```json title="A table the caller may not read"
{
    "success": false,
    "statusCode": 403,
    "errors": [ {
        "code": 403,
        "message": "You may not read the table \"salaries\", so a pipeline can not join it.",
        "type": "tableNotOpen",
        "action": "Let the group call the query API of that table, or run the pipeline in a custom API and answer what the caller may see."
    } ]
}
```

## Call it from a custom API { #from-a-custom-api }

Who sends a pipeline decides what is computed, under which name it comes back, which tables are joined and how long MongoDB works for it. So leave **Aggregate** off in the groups of your applications, with a schema and without. Write a [custom API](/v4/docs/apis-all/custom-apis/user-created-custom-api.html) for each thing a screen shows :

1. Take the few values its caller may choose : a status, a range of dates, a page.
2. Check each one : a text is a text, a number a number. `{ "$ne": null }` in the place of a text would be an operator.
3. Write every stage in the code, and put the values where the pipeline compares with them.

=== "TypeScript"

    ```typescript title="Orders of a status, counted by city" linenums="1"
    import * as T from 'types';

    async function main(g: T.IAMGlobal) {
        const wanted = g.req.body.status;
        if (typeof wanted !== 'string') {
            g.res.statusCode = T.EStatusCode.BAD_REQUEST;
            throw new Error('Please give the status as a text.');
        }
        return await g.sys.db.aggregate({
            instance: 'mongodb', database: 'shop', collection: 'orders',
            aggregateQuery: [
                { $match: { status: wanted } },
                { $group: { _id: '$city', count: { $sum: 1 } } },
                { $sort: { count: -1 } },
                { $limit: 100 },
            ],
        });
    }
    module.exports = main;
    ```

=== "Python"

    ```python title="Orders of a status, counted by city" linenums="1"
    from am import Errors, G


    async def main(g: G):
        wanted = g.req.body.get('status')
        if not isinstance(wanted, str):
            raise Errors('Please give the status as a text.', code=400)
        return await g.sys.db.aggregate(
            'mongodb', 'shop', 'orders',
            aggregate_query=[
                {'$match': {'status': wanted}},
                {'$group': {'_id': '$city', 'count': {'$sum': 1}}},
                {'$sort': {'count': -1}},
                {'$limit': 100},
            ],
        )
    ```

=== "PHP"

    ```php title="Orders of a status, counted by city" linenums="1"
    <?php
    function main($g)
    {
        $wanted = $g->req->body['status'] ?? null;
        if (!is_string($wanted)) {
            throw new AmErrors('Please give the status as a text.', 400);
        }
        return $g->sys->db->aggregate(
            'mongodb', 'shop', 'orders',
            aggregateQuery: [
                ['$match' => ['status' => $wanted]],
                ['$group' => ['_id' => '$city', 'count' => ['$sum' => 1]]],
                ['$sort' => ['count' => -1]],
                ['$limit' => 100],
            ],
        );
    }
    ```

=== "C#"

    ```csharp title="Orders of a status, counted by city" linenums="1"
    file static class Api
    {
        public static async Task<object?> Main(G g)
        {
            if (g.Req.Body["status"] is not JsonValue given || !given.TryGetValue(out string? wanted))
                throw new AmErrors("Please give the status as a text.", 400);
            return await g.Sys.Db.Aggregate(new Aggregate("mongodb", "shop", "orders")
            {
                AggregateQuery = [
                    new JsonObject { ["$match"] = new JsonObject { ["status"] = wanted } },
                    new JsonObject
                    {
                        ["$group"] = new JsonObject { ["_id"] = "$city", ["count"] = new JsonObject { ["$sum"] = 1 } },
                    },
                    new JsonObject { ["$sort"] = new JsonObject { ["count"] = -1 } },
                    new JsonObject { ["$limit"] = 100 },
                ],
            });
        }
    }
    ```

=== "Go"

    ```go title="Orders of a status, counted by city" linenums="1"
    package code

    import "apimaker/am"

    func Main(g *am.G) (any, error) {
    	wanted, isText := g.Req.Body()["status"].(string)
    	if !isText {
    		return nil, am.Fail(400, "Please give the status as a text.")
    	}
    	return g.Sys.Db.Aggregate(am.Aggregate{
    		Instance: "mongodb", Database: "shop", Collection: "orders",
    		AggregateQuery: []any{
    			am.M{"$match": am.M{"status": wanted}},
    			am.M{"$group": am.M{"_id": "$city", "count": am.M{"$sum": 1}}},
    			am.M{"$sort": am.M{"count": -1}},
    			am.M{"$limit": 100},
    		},
    	})
    }
    ```

=== "Rust"

    ```rust title="Orders of a status, counted by city" linenums="1"
    use am::*;

    pub fn main(g: &mut G) -> Result<Value, Errors> {
        let Some(wanted) = g.req.body()["status"].as_str().map(str::to_owned) else {
            return Err(am::fail(400, "Please give the status as a text."));
        };
        let rows = g.sys.db.aggregate(Aggregate::new("mongodb", "shop", "orders").aggregate_query([
            json!({ "$match": { "status": wanted } }),
            json!({ "$group": { "_id": "$city", "count": { "$sum": 1 } } }),
            json!({ "$sort": { "count": -1 } }),
            json!({ "$limit": 100 }),
        ]))?;
        Ok(json!(rows))
    }
    ```

=== "Java"

    ```java title="Orders of a status, counted by city" linenums="1"
    import am.Aggregate;
    import am.AmErrors;
    import am.G;
    import java.util.Map;

    class Api {
        static Object main(G g) {
            if (!(g.req.getBody().get("status") instanceof String wanted)) {
                throw new AmErrors("Please give the status as a text.", 400);
            }
            return g.sys.db.aggregate(new Aggregate("mongodb", "shop", "orders").aggregateQuery(
                Map.of("$match", Map.of("status", wanted)),
                Map.of("$group", Map.of("_id", "$city", "count", Map.of("$sum", 1))),
                Map.of("$sort", Map.of("count", -1)),
                Map.of("$limit", 100)
            ));
        }
    }
    ```

=== "Kotlin"

    ```kotlin title="Orders of a status, counted by city" linenums="1"
    import am.Aggregate
    import am.AmErrors
    import am.G

    fun main(g: G): Any? {
        val wanted = g.req.body["status"] as? String
            ?: throw AmErrors("Please give the status as a text.", 400)
        return g.sys.db.aggregate(
            Aggregate("mongodb", "shop", "orders").aggregateQuery(
                mapOf("\$match" to mapOf("status" to wanted)),
                mapOf("\$group" to mapOf("_id" to "\$city", "count" to mapOf("\$sum" to 1))),
                mapOf("\$sort" to mapOf("count" to -1)),
                mapOf("\$limit" to 100),
            ),
        )
    }
    ```

Then grant the custom API to the group. The [APIs Security Report](/v4/docs/apis-security/api-security-report-reference.html#what-the-report-finds) finds every group which opens the aggregate API, shows such a custom API for one of its tables, and takes the grant away with one click. It also finds a custom API which hands on the pipeline of its caller.

## Good to know

- **SQL.** For a report on an SQL database, run SQL with [executeQuery](/v4/examples/sys/system/executeQuery.html) from a custom API.
- **Cache.** With caching on, a pipeline answers from Redis until a collection it reads changes : its own, or one of a `$lookup`, `$graphLookup` or `$unionWith`. One which writes (`$out`, `$merge`) runs at each call. Up to 4.8.0 [this is different](/v4/docs/features/automatic-caching.html#system-apis).

## From your code

[`g.sys.db.aggregate`](/v4/examples/sys/db/aggregate.html) makes the same call from custom APIs, hooks, events, schedulers and test cases.

## Without a schema : /api/gen { #without-a-schema }

Every collection also answers this operation under `/api/gen`, with or without a schema :

| | |
|---|---|
| URL | `/api/gen/admin/mongodb/inventory/customers/aggregate` |
| API id | `GEN_POST_AGGREGATE` |
| From code | [`g.sys.db.gen.aggregateGen`](/v4/examples/sys/db/aggregate.html#without-a-schema) |

The same pipeline, without find and join : a key with dots goes to MongoDB as it is. The columns of the groups hold for the other tables it reads, not for its own collection : the generated APIs follow no schema.

--8<-- "docs/v4/common/commonText.md:opFooter"
