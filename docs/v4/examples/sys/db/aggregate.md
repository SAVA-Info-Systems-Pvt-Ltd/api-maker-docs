---
title: "g.sys.db.aggregate: Aggregate from Code"
description: Perform aggregation operations like count, sum, average, etc., on data within a collection using API Maker.
keywords: aggregate, g.sys.db.aggregate, aggregate from code, code example, API Maker
---

# Aggregate from code

<!-- --8<-- [start:body] -->

`g.sys.db.aggregate` calls the [aggregate schema API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-aggregate-api.html) of any table from your code, with the same headers and query parameters as over HTTP. It returns the data. The whole envelope (`success`, `statusCode`, `data`, `totalCount`, `errors`…) comes back when `true` is passed as the second argument in TypeScript, and through `full` in the other languages : `g.sys.db.full` (`g.Sys.Db.Full` in C# and Go, `$g->sys->db->full` in PHP).

Call it with stages your code writes, and with values of the request you checked, never with stages of the request : [a custom API which does so](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-aggregate-api.html#from-a-custom-api).

Aggregation runs on MongoDB. `aggregateQuery` is a pipeline of MongoDB : every stage and operator of the [MongoDB manual](https://www.mongodb.com/docs/manual/reference/operator/aggregation-pipeline/) works, so this page shows three common shapes.

## Group, filter and count : $group, $match

=== "TypeScript"

    ```typescript title="MongoDB Basic aggregation" linenums="1"
    let aggregate = await g.sys.db.aggregate({
        instance: "mongodb", database: "inventory", collection: "customers",
        aggregateQuery: [
            {
                "$group": {
                    "_id": "$_id",
                    "total": {
                        "$sum": "$customer_id"
                    }
                }
            },
            {
                "$match": {
                    "total": {
                        "$gt": 1
                    }
                }
            },
            {
                "$sort": {
                    "total": -1
                }
            },
            {
                "$count": "CountValue"
            }
        ]
    });
    ```

=== "Python"

    ```python title="MongoDB Basic aggregation" linenums="1"
    aggregate = await g.sys.db.aggregate(
        'mongodb', 'inventory', 'customers',
        aggregate_query=[
            {
                '$group': {
                    '_id': '$_id',
                    'total': {
                        '$sum': '$customer_id',
                    },
                },
            },
            {
                '$match': {
                    'total': {
                        '$gt': 1,
                    },
                },
            },
            {
                '$sort': {
                    'total': -1,
                },
            },
            {
                '$count': 'CountValue',
            },
        ],
    )
    ```

=== "PHP"

    ```php title="MongoDB Basic aggregation" linenums="1"
    $aggregate = $g->sys->db->aggregate(
        'mongodb', 'inventory', 'customers',
        aggregateQuery: [
            [
                '$group' => [
                    '_id' => '$_id',
                    'total' => [
                        '$sum' => '$customer_id',
                    ],
                ],
            ],
            [
                '$match' => [
                    'total' => [
                        '$gt' => 1,
                    ],
                ],
            ],
            [
                '$sort' => [
                    'total' => -1,
                ],
            ],
            [
                '$count' => 'CountValue',
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="MongoDB Basic aggregation" linenums="1"
    var aggregate = await g.Sys.Db.Aggregate(new Aggregate("mongodb", "inventory", "customers")
    {
        AggregateQuery = [
            new JsonObject
            {
                ["$group"] = new JsonObject
                {
                    ["_id"] = "$_id",
                    ["total"] = new JsonObject
                    {
                        ["$sum"] = "$customer_id",
                    },
                },
            },
            new JsonObject
            {
                ["$match"] = new JsonObject
                {
                    ["total"] = new JsonObject
                    {
                        ["$gt"] = 1,
                    },
                },
            },
            new JsonObject
            {
                ["$sort"] = new JsonObject
                {
                    ["total"] = -1,
                },
            },
            new JsonObject
            {
                ["$count"] = "CountValue",
            },
        ],
    });
    ```

=== "Go"

    ```go title="MongoDB Basic aggregation" linenums="1"
    aggregate, err := g.Sys.Db.Aggregate(am.Aggregate{
    	Instance: "mongodb", Database: "inventory", Collection: "customers",
    	AggregateQuery: []any{
    		am.M{
    			"$group": am.M{
    				"_id": "$_id",
    				"total": am.M{
    					"$sum": "$customer_id",
    				},
    			},
    		},
    		am.M{
    			"$match": am.M{
    				"total": am.M{
    					"$gt": 1,
    				},
    			},
    		},
    		am.M{
    			"$sort": am.M{
    				"total": -1,
    			},
    		},
    		am.M{
    			"$count": "CountValue",
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="MongoDB Basic aggregation" linenums="1"
    let aggregate = g.sys.db.aggregate(
        Aggregate::new("mongodb", "inventory", "customers")
            .aggregate_query([
                json!({
                    "$group": {
                        "_id": "$_id",
                        "total": {
                            "$sum": "$customer_id",
                        },
                    },
                }),
                json!({
                    "$match": {
                        "total": {
                            "$gt": 1,
                        },
                    },
                }),
                json!({
                    "$sort": {
                        "total": -1,
                    },
                }),
                json!({
                    "$count": "CountValue",
                }),
            ]),
    )?;
    ```

=== "Java"

    ```java title="MongoDB Basic aggregation" linenums="1"
    var aggregate = g.sys.db.aggregate(new Aggregate("mongodb", "inventory", "customers")
        .aggregateQuery(
            Map.of(
                "$group", Map.of(
                    "_id", "$_id",
                    "total", Map.of(
                        "$sum", "$customer_id"
                    )
                )
            ),
            Map.of(
                "$match", Map.of(
                    "total", Map.of(
                        "$gt", 1
                    )
                )
            ),
            Map.of(
                "$sort", Map.of(
                    "total", -1
                )
            ),
            Map.of(
                "$count", "CountValue"
            )
        ));
    ```

=== "Kotlin"

    ```kotlin title="MongoDB Basic aggregation" linenums="1"
    val aggregate = g.sys.db.aggregate(
        Aggregate("mongodb", "inventory", "customers")
            .aggregateQuery(
                mapOf(
                    "\$group" to mapOf(
                        "_id" to "\$_id",
                        "total" to mapOf(
                            "\$sum" to "\$customer_id",
                        ),
                    ),
                ),
                mapOf(
                    "\$match" to mapOf(
                        "total" to mapOf(
                            "\$gt" to 1,
                        ),
                    ),
                ),
                mapOf(
                    "\$sort" to mapOf(
                        "total" to -1,
                    ),
                ),
                mapOf(
                    "\$count" to "CountValue",
                ),
            ),
    )
    ```

## Several groupings at once : $facet and $bucket

=== "TypeScript"

    ```typescript title="MongoDB $facet with multiple $bucket" linenums="1"
    let aggregate = await g.sys.db.aggregate({
        instance: "mongodb", database: "inventory", collection: "customers",
        aggregateQuery:[
            {
                "$facet": {
                    "price": [
                        {
                            "$bucket": {
                                "groupBy": "$price",
                                "boundaries": [10000,20000,30000,40000,50000,60000,70000,80000],
                                "default": "Other",
                                "output": {
                                    "count": {
                                        "$sum": 1
                                    },
                                    "product_details": {
                                        "$push": {
                                            "name": "$name",
                                            "price": "$price"
                                        }
                                    }
                                }
                            }
                        }
                    ],
                    "categories": [
                        {
                            "$bucket": {
                                "groupBy": "$category_id",
                                "boundaries": [10000,20000,30000,40000,50000,60000,70000,80000],
                                "default": "Other",
                                "output": {
                                    "count": {
                                        "$sum": 1
                                    },
                                    "product_details": {
                                        "$push": {
                                            "name": "$name",
                                            "id": "$id",
                                            "category_id": "$category_id"
                                        }
                                    }
                                }
                            }
                        }
                    ]
                }
            }
        ]
    });
    ```

=== "Python"

    ```python title="MongoDB $facet with multiple $bucket" linenums="1"
    aggregate = await g.sys.db.aggregate(
        'mongodb', 'inventory', 'customers',
        aggregate_query=[
            {
                '$facet': {
                    'price': [
                        {
                            '$bucket': {
                                'groupBy': '$price',
                                'boundaries': [10000, 20000, 30000, 40000, 50000, 60000, 70000, 80000],
                                'default': 'Other',
                                'output': {
                                    'count': {
                                        '$sum': 1,
                                    },
                                    'product_details': {
                                        '$push': {
                                            'name': '$name',
                                            'price': '$price',
                                        },
                                    },
                                },
                            },
                        },
                    ],
                    'categories': [
                        {
                            '$bucket': {
                                'groupBy': '$category_id',
                                'boundaries': [10000, 20000, 30000, 40000, 50000, 60000, 70000, 80000],
                                'default': 'Other',
                                'output': {
                                    'count': {
                                        '$sum': 1,
                                    },
                                    'product_details': {
                                        '$push': {
                                            'name': '$name',
                                            'id': '$id',
                                            'category_id': '$category_id',
                                        },
                                    },
                                },
                            },
                        },
                    ],
                },
            },
        ],
    )
    ```

=== "PHP"

    ```php title="MongoDB $facet with multiple $bucket" linenums="1"
    $aggregate = $g->sys->db->aggregate(
        'mongodb', 'inventory', 'customers',
        aggregateQuery: [
            [
                '$facet' => [
                    'price' => [
                        [
                            '$bucket' => [
                                'groupBy' => '$price',
                                'boundaries' => [10000, 20000, 30000, 40000, 50000, 60000, 70000, 80000],
                                'default' => 'Other',
                                'output' => [
                                    'count' => [
                                        '$sum' => 1,
                                    ],
                                    'product_details' => [
                                        '$push' => [
                                            'name' => '$name',
                                            'price' => '$price',
                                        ],
                                    ],
                                ],
                            ],
                        ],
                    ],
                    'categories' => [
                        [
                            '$bucket' => [
                                'groupBy' => '$category_id',
                                'boundaries' => [10000, 20000, 30000, 40000, 50000, 60000, 70000, 80000],
                                'default' => 'Other',
                                'output' => [
                                    'count' => [
                                        '$sum' => 1,
                                    ],
                                    'product_details' => [
                                        '$push' => [
                                            'name' => '$name',
                                            'id' => '$id',
                                            'category_id' => '$category_id',
                                        ],
                                    ],
                                ],
                            ],
                        ],
                    ],
                ],
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="MongoDB $facet with multiple $bucket" linenums="1"
    var aggregate = await g.Sys.Db.Aggregate(new Aggregate("mongodb", "inventory", "customers")
    {
        AggregateQuery = [
            new JsonObject
            {
                ["$facet"] = new JsonObject
                {
                    ["price"] = new JsonArray
                    {
                        new JsonObject
                        {
                            ["$bucket"] = new JsonObject
                            {
                                ["groupBy"] = "$price",
                                ["boundaries"] = new JsonArray { 10000, 20000, 30000, 40000, 50000, 60000, 70000, 80000 },
                                ["default"] = "Other",
                                ["output"] = new JsonObject
                                {
                                    ["count"] = new JsonObject
                                    {
                                        ["$sum"] = 1,
                                    },
                                    ["product_details"] = new JsonObject
                                    {
                                        ["$push"] = new JsonObject
                                        {
                                            ["name"] = "$name",
                                            ["price"] = "$price",
                                        },
                                    },
                                },
                            },
                        },
                    },
                    ["categories"] = new JsonArray
                    {
                        new JsonObject
                        {
                            ["$bucket"] = new JsonObject
                            {
                                ["groupBy"] = "$category_id",
                                ["boundaries"] = new JsonArray { 10000, 20000, 30000, 40000, 50000, 60000, 70000, 80000 },
                                ["default"] = "Other",
                                ["output"] = new JsonObject
                                {
                                    ["count"] = new JsonObject
                                    {
                                        ["$sum"] = 1,
                                    },
                                    ["product_details"] = new JsonObject
                                    {
                                        ["$push"] = new JsonObject
                                        {
                                            ["name"] = "$name",
                                            ["id"] = "$id",
                                            ["category_id"] = "$category_id",
                                        },
                                    },
                                },
                            },
                        },
                    },
                },
            },
        ],
    });
    ```

=== "Go"

    ```go title="MongoDB $facet with multiple $bucket" linenums="1"
    aggregate, err := g.Sys.Db.Aggregate(am.Aggregate{
    	Instance: "mongodb", Database: "inventory", Collection: "customers",
    	AggregateQuery: []any{
    		am.M{
    			"$facet": am.M{
    				"price": []any{
    					am.M{
    						"$bucket": am.M{
    							"groupBy":    "$price",
    							"boundaries": []any{10000, 20000, 30000, 40000, 50000, 60000, 70000, 80000},
    							"default":    "Other",
    							"output": am.M{
    								"count": am.M{
    									"$sum": 1,
    								},
    								"product_details": am.M{
    									"$push": am.M{
    										"name":  "$name",
    										"price": "$price",
    									},
    								},
    							},
    						},
    					},
    				},
    				"categories": []any{
    					am.M{
    						"$bucket": am.M{
    							"groupBy":    "$category_id",
    							"boundaries": []any{10000, 20000, 30000, 40000, 50000, 60000, 70000, 80000},
    							"default":    "Other",
    							"output": am.M{
    								"count": am.M{
    									"$sum": 1,
    								},
    								"product_details": am.M{
    									"$push": am.M{
    										"name":        "$name",
    										"id":          "$id",
    										"category_id": "$category_id",
    									},
    								},
    							},
    						},
    					},
    				},
    			},
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="MongoDB $facet with multiple $bucket" linenums="1"
    let aggregate = g.sys.db.aggregate(
        Aggregate::new("mongodb", "inventory", "customers")
            .aggregate_query([
                json!({
                    "$facet": {
                        "price": [
                            {
                                "$bucket": {
                                    "groupBy": "$price",
                                    "boundaries": [10000, 20000, 30000, 40000, 50000, 60000, 70000, 80000],
                                    "default": "Other",
                                    "output": {
                                        "count": {
                                            "$sum": 1,
                                        },
                                        "product_details": {
                                            "$push": {
                                                "name": "$name",
                                                "price": "$price",
                                            },
                                        },
                                    },
                                },
                            },
                        ],
                        "categories": [
                            {
                                "$bucket": {
                                    "groupBy": "$category_id",
                                    "boundaries": [10000, 20000, 30000, 40000, 50000, 60000, 70000, 80000],
                                    "default": "Other",
                                    "output": {
                                        "count": {
                                            "$sum": 1,
                                        },
                                        "product_details": {
                                            "$push": {
                                                "name": "$name",
                                                "id": "$id",
                                                "category_id": "$category_id",
                                            },
                                        },
                                    },
                                },
                            },
                        ],
                    },
                }),
            ]),
    )?;
    ```

=== "Java"

    ```java title="MongoDB $facet with multiple $bucket" linenums="1"
    var aggregate = g.sys.db.aggregate(new Aggregate("mongodb", "inventory", "customers")
        .aggregateQuery(
            Map.of(
                "$facet", Map.of(
                    "price", List.of(
                        Map.of(
                            "$bucket", Map.of(
                                "groupBy", "$price",
                                "boundaries", List.of(10000, 20000, 30000, 40000, 50000, 60000, 70000, 80000),
                                "default", "Other",
                                "output", Map.of(
                                    "count", Map.of(
                                        "$sum", 1
                                    ),
                                    "product_details", Map.of(
                                        "$push", Map.of(
                                            "name", "$name",
                                            "price", "$price"
                                        )
                                    )
                                )
                            )
                        )
                    ),
                    "categories", List.of(
                        Map.of(
                            "$bucket", Map.of(
                                "groupBy", "$category_id",
                                "boundaries", List.of(10000, 20000, 30000, 40000, 50000, 60000, 70000, 80000),
                                "default", "Other",
                                "output", Map.of(
                                    "count", Map.of(
                                        "$sum", 1
                                    ),
                                    "product_details", Map.of(
                                        "$push", Map.of(
                                            "name", "$name",
                                            "id", "$id",
                                            "category_id", "$category_id"
                                        )
                                    )
                                )
                            )
                        )
                    )
                )
            )
        ));
    ```

=== "Kotlin"

    ```kotlin title="MongoDB $facet with multiple $bucket" linenums="1"
    val aggregate = g.sys.db.aggregate(
        Aggregate("mongodb", "inventory", "customers")
            .aggregateQuery(
                mapOf(
                    "\$facet" to mapOf(
                        "price" to listOf(
                            mapOf(
                                "\$bucket" to mapOf(
                                    "groupBy" to "\$price",
                                    "boundaries" to listOf(10000, 20000, 30000, 40000, 50000, 60000, 70000, 80000),
                                    "default" to "Other",
                                    "output" to mapOf(
                                        "count" to mapOf(
                                            "\$sum" to 1,
                                        ),
                                        "product_details" to mapOf(
                                            "\$push" to mapOf(
                                                "name" to "\$name",
                                                "price" to "\$price",
                                            ),
                                        ),
                                    ),
                                ),
                            ),
                        ),
                        "categories" to listOf(
                            mapOf(
                                "\$bucket" to mapOf(
                                    "groupBy" to "\$category_id",
                                    "boundaries" to listOf(10000, 20000, 30000, 40000, 50000, 60000, 70000, 80000),
                                    "default" to "Other",
                                    "output" to mapOf(
                                        "count" to mapOf(
                                            "\$sum" to 1,
                                        ),
                                        "product_details" to mapOf(
                                            "\$push" to mapOf(
                                                "name" to "\$name",
                                                "id" to "\$id",
                                                "category_id" to "\$category_id",
                                            ),
                                        ),
                                    ),
                                ),
                            ),
                        ),
                    ),
                ),
            ),
    )
    ```

## Join another collection : $lookup

=== "TypeScript"

    ```typescript title="MongoDB $lookup" linenums="1"
    let aggregate = await g.sys.db.aggregate({
        instance: "mongodb", database: "inventory", collection: "customers",
        aggregateQuery:[
            {
                "$lookup": {
                    "from": "products",
                    "localField": "customer_id",
                    "foreignField": "owner_id",
                    "as": "customer_data"
                }
            }
        ]
    });
    ```

=== "Python"

    ```python title="MongoDB $lookup" linenums="1"
    aggregate = await g.sys.db.aggregate(
        'mongodb', 'inventory', 'customers',
        aggregate_query=[
            {
                '$lookup': {
                    'from': 'products',
                    'localField': 'customer_id',
                    'foreignField': 'owner_id',
                    'as': 'customer_data',
                },
            },
        ],
    )
    ```

=== "PHP"

    ```php title="MongoDB $lookup" linenums="1"
    $aggregate = $g->sys->db->aggregate(
        'mongodb', 'inventory', 'customers',
        aggregateQuery: [
            [
                '$lookup' => [
                    'from' => 'products',
                    'localField' => 'customer_id',
                    'foreignField' => 'owner_id',
                    'as' => 'customer_data',
                ],
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="MongoDB $lookup" linenums="1"
    var aggregate = await g.Sys.Db.Aggregate(new Aggregate("mongodb", "inventory", "customers")
    {
        AggregateQuery = [
            new JsonObject
            {
                ["$lookup"] = new JsonObject
                {
                    ["from"] = "products",
                    ["localField"] = "customer_id",
                    ["foreignField"] = "owner_id",
                    ["as"] = "customer_data",
                },
            },
        ],
    });
    ```

=== "Go"

    ```go title="MongoDB $lookup" linenums="1"
    aggregate, err := g.Sys.Db.Aggregate(am.Aggregate{
    	Instance: "mongodb", Database: "inventory", Collection: "customers",
    	AggregateQuery: []any{
    		am.M{
    			"$lookup": am.M{
    				"from":         "products",
    				"localField":   "customer_id",
    				"foreignField": "owner_id",
    				"as":           "customer_data",
    			},
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="MongoDB $lookup" linenums="1"
    let aggregate = g.sys.db.aggregate(
        Aggregate::new("mongodb", "inventory", "customers")
            .aggregate_query([
                json!({
                    "$lookup": {
                        "from": "products",
                        "localField": "customer_id",
                        "foreignField": "owner_id",
                        "as": "customer_data",
                    },
                }),
            ]),
    )?;
    ```

=== "Java"

    ```java title="MongoDB $lookup" linenums="1"
    var aggregate = g.sys.db.aggregate(new Aggregate("mongodb", "inventory", "customers")
        .aggregateQuery(
            Map.of(
                "$lookup", Map.of(
                    "from", "products",
                    "localField", "customer_id",
                    "foreignField", "owner_id",
                    "as", "customer_data"
                )
            )
        ));
    ```

=== "Kotlin"

    ```kotlin title="MongoDB $lookup" linenums="1"
    val aggregate = g.sys.db.aggregate(
        Aggregate("mongodb", "inventory", "customers")
            .aggregateQuery(
                mapOf(
                    "\$lookup" to mapOf(
                        "from" to "products",
                        "localField" to "customer_id",
                        "foreignField" to "owner_id",
                        "as" to "customer_data",
                    ),
                ),
            ),
    )
    ```

## Multi-tenant
--8<-- "docs/v4/common/commonText.md:multiTenantExample"

=== "TypeScript"

    ```typescript title="Aggregate the customers of the tenant acme (MongoDB)" linenums="1"
    let aggregate = await g.sys.db.aggregate({
        instance: "crm::acme", database: "crm", collection: "customers",
        aggregateQuery: [{
            "$group": {
                "_id": "$city",
                "customers": { "$sum": 1 }
            }
        }]
    });
    ```

=== "Python"

    ```python title="Aggregate the customers of the tenant acme (MongoDB)" linenums="1"
    aggregate = await g.sys.db.aggregate(
        'crm::acme', 'crm', 'customers',
        aggregate_query=[
            {
                '$group': {
                    '_id': '$city',
                    'customers': {'$sum': 1},
                },
            },
        ],
    )
    ```

=== "PHP"

    ```php title="Aggregate the customers of the tenant acme (MongoDB)" linenums="1"
    $aggregate = $g->sys->db->aggregate(
        'crm::acme', 'crm', 'customers',
        aggregateQuery: [
            [
                '$group' => [
                    '_id' => '$city',
                    'customers' => ['$sum' => 1],
                ],
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="Aggregate the customers of the tenant acme (MongoDB)" linenums="1"
    var aggregate = await g.Sys.Db.Aggregate(new Aggregate("crm::acme", "crm", "customers")
    {
        AggregateQuery = [
            new JsonObject
            {
                ["$group"] = new JsonObject
                {
                    ["_id"] = "$city",
                    ["customers"] = new JsonObject { ["$sum"] = 1 },
                },
            },
        ],
    });
    ```

=== "Go"

    ```go title="Aggregate the customers of the tenant acme (MongoDB)" linenums="1"
    aggregate, err := g.Sys.Db.Aggregate(am.Aggregate{
    	Instance: "crm::acme", Database: "crm", Collection: "customers",
    	AggregateQuery: []any{
    		am.M{
    			"$group": am.M{
    				"_id":       "$city",
    				"customers": am.M{"$sum": 1},
    			},
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="Aggregate the customers of the tenant acme (MongoDB)" linenums="1"
    let aggregate = g.sys.db.aggregate(
        Aggregate::new("crm::acme", "crm", "customers")
            .aggregate_query([
                json!({
                    "$group": {
                        "_id": "$city",
                        "customers": { "$sum": 1 },
                    },
                }),
            ]),
    )?;
    ```

=== "Java"

    ```java title="Aggregate the customers of the tenant acme (MongoDB)" linenums="1"
    var aggregate = g.sys.db.aggregate(new Aggregate("crm::acme", "crm", "customers")
        .aggregateQuery(
            Map.of(
                "$group", Map.of(
                    "_id", "$city",
                    "customers", Map.of("$sum", 1)
                )
            )
        ));
    ```

=== "Kotlin"

    ```kotlin title="Aggregate the customers of the tenant acme (MongoDB)" linenums="1"
    val aggregate = g.sys.db.aggregate(
        Aggregate("crm::acme", "crm", "customers")
            .aggregateQuery(
                mapOf(
                    "\$group" to mapOf(
                        "_id" to "\$city",
                        "customers" to mapOf("\$sum" to 1),
                    ),
                ),
            ),
    )
    ```

<!-- --8<-- [end:body] -->

## Without a schema { #without-a-schema }

`g.sys.db.gen.aggregateGen` takes the same arguments and calls the [aggregate generated API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-aggregate-api.html#without-a-schema) : no schema, so the data is read and written as it is in the table, without the conversions, validations and defaults of the schema.

| Language | The call |
|---|---|
| TypeScript | `g.sys.db.gen.aggregateGen(…)` |
| Python | `g.sys.db.gen.aggregate_gen(…)` |
| PHP | `$g->sys->db->gen->aggregateGen(…)` |
| C#, Go | `g.Sys.Db.Gen.AggregateGen(…)` |
| Rust | `g.sys.db.aggregate_gen(Aggregate::new(…))` |
| Java, Kotlin | `g.sys.db.gen.aggregateGen(…)` |

## Related

- [Aggregate API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-aggregate-api.html) · [Generated API from code](/v4/examples/sys/db/aggregate.html#without-a-schema) · [The global object g](/v4/docs/pre-defined-terms/global-object-g.html)
