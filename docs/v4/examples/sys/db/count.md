---
title: "g.sys.db.count: Count Rows from Code"
description: Get the total number of records in a collection or matching a specific query using API Maker's g.sys.db.count method.
keywords: count, g.sys.db.count, count from code, code example, API Maker
---

# Count rows from code

<!-- --8<-- [start:body] -->

`g.sys.db.count` calls the [count schema API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-count-api.html) of any table from your code, with the same headers and query parameters as over HTTP. It returns the data. The whole envelope (`success`, `statusCode`, `data`, `totalCount`, `errors`…) comes back when `true` is passed as the second argument in TypeScript, and through `full` in the other languages : `g.sys.db.full` (`g.Sys.Db.Full` in C# and Go, `$g->sys->db->full` in PHP).


## Simple get count

=== "TypeScript"

    ```typescript title="Simple get count" linenums="1"
    let count = await g.sys.db.count({
        instance: "mysql_8", database: "inventory", collection: "customers",
    });
    ```

=== "Python"

    ```python title="Simple get count" linenums="1"
    count = await g.sys.db.count(
        'mysql_8', 'inventory', 'customers',
    )
    ```

=== "PHP"

    ```php title="Simple get count" linenums="1"
    $count = $g->sys->db->count(
        'mysql_8', 'inventory', 'customers',
    );
    ```

=== "C#"

    ```csharp title="Simple get count" linenums="1"
    var count = await g.Sys.Db.Count(new Count("mysql_8", "inventory", "customers"));
    ```

=== "Go"

    ```go title="Simple get count" linenums="1"
    count, err := g.Sys.Db.Count(am.Count{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="Simple get count" linenums="1"
    let count = g.sys.db.count(Count::new("mysql_8", "inventory", "customers"))?;
    ```

=== "Java"

    ```java title="Simple get count" linenums="1"
    var count = g.sys.db.count(new Count("mysql_8", "inventory", "customers"));
    ```

=== "Kotlin"

    ```kotlin title="Simple get count" linenums="1"
    val count = g.sys.db.count(Count("mysql_8", "inventory", "customers"))
    ```

## get count [headers]

=== "TypeScript"

    ```typescript title="get count with headers" linenums="1"
    let count = await g.sys.db.count({
        instance: "mysql_8", database: "inventory", collection: "customers",
        headers: {
            "x-am-response-case": "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        },
    });
    ```

=== "Python"

    ```python title="get count with headers" linenums="1"
    count = await g.sys.db.count(
        'mysql_8', 'inventory', 'customers',
        headers={
            'x-am-response-case': 'capitalCase',  # noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        },
    )
    ```

=== "PHP"

    ```php title="get count with headers" linenums="1"
    $count = $g->sys->db->count(
        'mysql_8', 'inventory', 'customers',
        headers: [
            'x-am-response-case' => 'capitalCase', // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        ],
    );
    ```

=== "C#"

    ```csharp title="get count with headers" linenums="1"
    var count = await g.Sys.Db.Count(new Count("mysql_8", "inventory", "customers")
    {
        Headers = new JsonObject
        {
            ["x-am-response-case"] = "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        },
    });
    ```

=== "Go"

    ```go title="get count with headers" linenums="1"
    count, err := g.Sys.Db.Count(am.Count{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Headers: am.M{
    		"x-am-response-case": "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="get count with headers" linenums="1"
    let count = g.sys.db.count(
        Count::new("mysql_8", "inventory", "customers")
            .headers(json!({
                "x-am-response-case": "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
            })),
    )?;
    ```

=== "Java"

    ```java title="get count with headers" linenums="1"
    var count = g.sys.db.count(new Count("mysql_8", "inventory", "customers")
        .headers(Map.of(
            "x-am-response-case", "capitalCase" // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        )));
    ```

=== "Kotlin"

    ```kotlin title="get count with headers" linenums="1"
    val count = g.sys.db.count(
        Count("mysql_8", "inventory", "customers")
            .headers(mapOf(
                "x-am-response-case" to "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
            )),
    )
    ```

## get count [find]

=== "TypeScript"

    ```typescript title="Simple find" linenums="1"
    let count = await g.sys.db.count({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find:{
            "first_name": "Bob"
        }
    });
    ```

=== "Python"

    ```python title="Simple find" linenums="1"
    count = await g.sys.db.count(
        'mysql_8', 'inventory', 'customers',
        find={
            'first_name': 'Bob',
        },
    )
    ```

=== "PHP"

    ```php title="Simple find" linenums="1"
    $count = $g->sys->db->count(
        'mysql_8', 'inventory', 'customers',
        find: [
            'first_name' => 'Bob',
        ],
    );
    ```

=== "C#"

    ```csharp title="Simple find" linenums="1"
    var count = await g.Sys.Db.Count(new Count("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["first_name"] = "Bob",
        },
    });
    ```

=== "Go"

    ```go title="Simple find" linenums="1"
    count, err := g.Sys.Db.Count(am.Count{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"first_name": "Bob",
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="Simple find" linenums="1"
    let count = g.sys.db.count(
        Count::new("mysql_8", "inventory", "customers")
            .find(json!({
                "first_name": "Bob",
            })),
    )?;
    ```

=== "Java"

    ```java title="Simple find" linenums="1"
    var count = g.sys.db.count(new Count("mysql_8", "inventory", "customers")
        .find(Map.of(
            "first_name", "Bob"
        )));
    ```

=== "Kotlin"

    ```kotlin title="Simple find" linenums="1"
    val count = g.sys.db.count(
        Count("mysql_8", "inventory", "customers")
            .find(mapOf(
                "first_name" to "Bob",
            )),
    )
    ```

## $gt

=== "TypeScript"

    ```typescript title="$gt" linenums="1"
    let count = await g.sys.db.count({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "customer_id": {
                "$gt": 4
            }
        }
    });
    ```

=== "Python"

    ```python title="$gt" linenums="1"
    count = await g.sys.db.count(
        'mysql_8', 'inventory', 'customers',
        find={
            'customer_id': {
                '$gt': 4,
            },
        },
    )
    ```

=== "PHP"

    ```php title="$gt" linenums="1"
    $count = $g->sys->db->count(
        'mysql_8', 'inventory', 'customers',
        find: [
            'customer_id' => [
                '$gt' => 4,
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="$gt" linenums="1"
    var count = await g.Sys.Db.Count(new Count("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["customer_id"] = new JsonObject
            {
                ["$gt"] = 4,
            },
        },
    });
    ```

=== "Go"

    ```go title="$gt" linenums="1"
    count, err := g.Sys.Db.Count(am.Count{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"customer_id": am.M{
    			"$gt": 4,
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$gt" linenums="1"
    let count = g.sys.db.count(
        Count::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$gt": 4,
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="$gt" linenums="1"
    var count = g.sys.db.count(new Count("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$gt", 4
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="$gt" linenums="1"
    val count = g.sys.db.count(
        Count("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$gt" to 4,
                ),
            )),
    )
    ```

## $gte

=== "TypeScript"

    ```typescript title="$gte" linenums="1"
    let count = await g.sys.db.count({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "customer_id": {
                "$gte": 4
            }
        }
    });
    ```

=== "Python"

    ```python title="$gte" linenums="1"
    count = await g.sys.db.count(
        'mysql_8', 'inventory', 'customers',
        find={
            'customer_id': {
                '$gte': 4,
            },
        },
    )
    ```

=== "PHP"

    ```php title="$gte" linenums="1"
    $count = $g->sys->db->count(
        'mysql_8', 'inventory', 'customers',
        find: [
            'customer_id' => [
                '$gte' => 4,
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="$gte" linenums="1"
    var count = await g.Sys.Db.Count(new Count("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["customer_id"] = new JsonObject
            {
                ["$gte"] = 4,
            },
        },
    });
    ```

=== "Go"

    ```go title="$gte" linenums="1"
    count, err := g.Sys.Db.Count(am.Count{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"customer_id": am.M{
    			"$gte": 4,
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$gte" linenums="1"
    let count = g.sys.db.count(
        Count::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$gte": 4,
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="$gte" linenums="1"
    var count = g.sys.db.count(new Count("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$gte", 4
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="$gte" linenums="1"
    val count = g.sys.db.count(
        Count("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$gte" to 4,
                ),
            )),
    )
    ```

## $lt

=== "TypeScript"

    ```typescript title="$lt" linenums="1"
    let count = await g.sys.db.count({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "customer_id": {
                "$lt": 4
            }
        }
    });
    ```

=== "Python"

    ```python title="$lt" linenums="1"
    count = await g.sys.db.count(
        'mysql_8', 'inventory', 'customers',
        find={
            'customer_id': {
                '$lt': 4,
            },
        },
    )
    ```

=== "PHP"

    ```php title="$lt" linenums="1"
    $count = $g->sys->db->count(
        'mysql_8', 'inventory', 'customers',
        find: [
            'customer_id' => [
                '$lt' => 4,
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="$lt" linenums="1"
    var count = await g.Sys.Db.Count(new Count("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["customer_id"] = new JsonObject
            {
                ["$lt"] = 4,
            },
        },
    });
    ```

=== "Go"

    ```go title="$lt" linenums="1"
    count, err := g.Sys.Db.Count(am.Count{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"customer_id": am.M{
    			"$lt": 4,
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$lt" linenums="1"
    let count = g.sys.db.count(
        Count::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$lt": 4,
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="$lt" linenums="1"
    var count = g.sys.db.count(new Count("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$lt", 4
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="$lt" linenums="1"
    val count = g.sys.db.count(
        Count("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$lt" to 4,
                ),
            )),
    )
    ```

## $lte

=== "TypeScript"

    ```typescript title="$lte" linenums="1"
    let count = await g.sys.db.count({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "customer_id": {
                "$lte": 4
            }
        }
    });
    ```

=== "Python"

    ```python title="$lte" linenums="1"
    count = await g.sys.db.count(
        'mysql_8', 'inventory', 'customers',
        find={
            'customer_id': {
                '$lte': 4,
            },
        },
    )
    ```

=== "PHP"

    ```php title="$lte" linenums="1"
    $count = $g->sys->db->count(
        'mysql_8', 'inventory', 'customers',
        find: [
            'customer_id' => [
                '$lte' => 4,
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="$lte" linenums="1"
    var count = await g.Sys.Db.Count(new Count("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["customer_id"] = new JsonObject
            {
                ["$lte"] = 4,
            },
        },
    });
    ```

=== "Go"

    ```go title="$lte" linenums="1"
    count, err := g.Sys.Db.Count(am.Count{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"customer_id": am.M{
    			"$lte": 4,
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$lte" linenums="1"
    let count = g.sys.db.count(
        Count::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$lte": 4,
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="$lte" linenums="1"
    var count = g.sys.db.count(new Count("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$lte", 4
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="$lte" linenums="1"
    val count = g.sys.db.count(
        Count("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$lte" to 4,
                ),
            )),
    )
    ```

## $eq

=== "TypeScript"

    ```typescript title="$eq" linenums="1"
    let count = await g.sys.db.count({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "first_name": {
                "$eq": "Bob"
            }
        }
    });
    ```

=== "Python"

    ```python title="$eq" linenums="1"
    count = await g.sys.db.count(
        'mysql_8', 'inventory', 'customers',
        find={
            'first_name': {
                '$eq': 'Bob',
            },
        },
    )
    ```

=== "PHP"

    ```php title="$eq" linenums="1"
    $count = $g->sys->db->count(
        'mysql_8', 'inventory', 'customers',
        find: [
            'first_name' => [
                '$eq' => 'Bob',
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="$eq" linenums="1"
    var count = await g.Sys.Db.Count(new Count("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["first_name"] = new JsonObject
            {
                ["$eq"] = "Bob",
            },
        },
    });
    ```

=== "Go"

    ```go title="$eq" linenums="1"
    count, err := g.Sys.Db.Count(am.Count{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"first_name": am.M{
    			"$eq": "Bob",
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$eq" linenums="1"
    let count = g.sys.db.count(
        Count::new("mysql_8", "inventory", "customers")
            .find(json!({
                "first_name": {
                    "$eq": "Bob",
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="$eq" linenums="1"
    var count = g.sys.db.count(new Count("mysql_8", "inventory", "customers")
        .find(Map.of(
            "first_name", Map.of(
                "$eq", "Bob"
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="$eq" linenums="1"
    val count = g.sys.db.count(
        Count("mysql_8", "inventory", "customers")
            .find(mapOf(
                "first_name" to mapOf(
                    "\$eq" to "Bob",
                ),
            )),
    )
    ```

## $ne

=== "TypeScript"

    ```typescript title="$ne" linenums="1"
    let count = await g.sys.db.count({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "first_name": {
                "$ne": "Bob"
            }
        }
    });
    ```

=== "Python"

    ```python title="$ne" linenums="1"
    count = await g.sys.db.count(
        'mysql_8', 'inventory', 'customers',
        find={
            'first_name': {
                '$ne': 'Bob',
            },
        },
    )
    ```

=== "PHP"

    ```php title="$ne" linenums="1"
    $count = $g->sys->db->count(
        'mysql_8', 'inventory', 'customers',
        find: [
            'first_name' => [
                '$ne' => 'Bob',
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="$ne" linenums="1"
    var count = await g.Sys.Db.Count(new Count("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["first_name"] = new JsonObject
            {
                ["$ne"] = "Bob",
            },
        },
    });
    ```

=== "Go"

    ```go title="$ne" linenums="1"
    count, err := g.Sys.Db.Count(am.Count{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"first_name": am.M{
    			"$ne": "Bob",
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$ne" linenums="1"
    let count = g.sys.db.count(
        Count::new("mysql_8", "inventory", "customers")
            .find(json!({
                "first_name": {
                    "$ne": "Bob",
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="$ne" linenums="1"
    var count = g.sys.db.count(new Count("mysql_8", "inventory", "customers")
        .find(Map.of(
            "first_name", Map.of(
                "$ne", "Bob"
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="$ne" linenums="1"
    val count = g.sys.db.count(
        Count("mysql_8", "inventory", "customers")
            .find(mapOf(
                "first_name" to mapOf(
                    "\$ne" to "Bob",
                ),
            )),
    )
    ```

## $in

=== "TypeScript"

    ```typescript title="$in" linenums="1"
    let count = await g.sys.db.count({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "customer_id": {
                "$in": [1, 2]
            }
        }
    });
    ```

=== "Python"

    ```python title="$in" linenums="1"
    count = await g.sys.db.count(
        'mysql_8', 'inventory', 'customers',
        find={
            'customer_id': {
                '$in': [1, 2],
            },
        },
    )
    ```

=== "PHP"

    ```php title="$in" linenums="1"
    $count = $g->sys->db->count(
        'mysql_8', 'inventory', 'customers',
        find: [
            'customer_id' => [
                '$in' => [1, 2],
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="$in" linenums="1"
    var count = await g.Sys.Db.Count(new Count("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["customer_id"] = new JsonObject
            {
                ["$in"] = new JsonArray { 1, 2 },
            },
        },
    });
    ```

=== "Go"

    ```go title="$in" linenums="1"
    count, err := g.Sys.Db.Count(am.Count{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"customer_id": am.M{
    			"$in": []any{1, 2},
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$in" linenums="1"
    let count = g.sys.db.count(
        Count::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$in": [1, 2],
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="$in" linenums="1"
    var count = g.sys.db.count(new Count("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$in", List.of(1, 2)
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="$in" linenums="1"
    val count = g.sys.db.count(
        Count("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$in" to listOf(1, 2),
                ),
            )),
    )
    ```

## $nin

=== "TypeScript"

    ```typescript title="$nin" linenums="1"
    let count = await g.sys.db.count({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "customer_id": {
                "$nin": [1, 2]
            }
        }
    });
    ```

=== "Python"

    ```python title="$nin" linenums="1"
    count = await g.sys.db.count(
        'mysql_8', 'inventory', 'customers',
        find={
            'customer_id': {
                '$nin': [1, 2],
            },
        },
    )
    ```

=== "PHP"

    ```php title="$nin" linenums="1"
    $count = $g->sys->db->count(
        'mysql_8', 'inventory', 'customers',
        find: [
            'customer_id' => [
                '$nin' => [1, 2],
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="$nin" linenums="1"
    var count = await g.Sys.Db.Count(new Count("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["customer_id"] = new JsonObject
            {
                ["$nin"] = new JsonArray { 1, 2 },
            },
        },
    });
    ```

=== "Go"

    ```go title="$nin" linenums="1"
    count, err := g.Sys.Db.Count(am.Count{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"customer_id": am.M{
    			"$nin": []any{1, 2},
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$nin" linenums="1"
    let count = g.sys.db.count(
        Count::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$nin": [1, 2],
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="$nin" linenums="1"
    var count = g.sys.db.count(new Count("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$nin", List.of(1, 2)
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="$nin" linenums="1"
    val count = g.sys.db.count(
        Count("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$nin" to listOf(1, 2),
                ),
            )),
    )
    ```

## $and

=== "TypeScript"

    ```typescript title="$and" linenums="1"
    let count = await g.sys.db.count({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "$and": [
                {
                    "employee_Details.emp_Id": 1
                },
                {
                    "city": "Baroda"
                }
            ]
        }
    });
    ```

=== "Python"

    ```python title="$and" linenums="1"
    count = await g.sys.db.count(
        'mysql_8', 'inventory', 'customers',
        find={
            '$and': [
                {
                    'employee_Details.emp_Id': 1,
                },
                {
                    'city': 'Baroda',
                },
            ],
        },
    )
    ```

=== "PHP"

    ```php title="$and" linenums="1"
    $count = $g->sys->db->count(
        'mysql_8', 'inventory', 'customers',
        find: [
            '$and' => [
                [
                    'employee_Details.emp_Id' => 1,
                ],
                [
                    'city' => 'Baroda',
                ],
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="$and" linenums="1"
    var count = await g.Sys.Db.Count(new Count("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["$and"] = new JsonArray
            {
                new JsonObject
                {
                    ["employee_Details.emp_Id"] = 1,
                },
                new JsonObject
                {
                    ["city"] = "Baroda",
                },
            },
        },
    });
    ```

=== "Go"

    ```go title="$and" linenums="1"
    count, err := g.Sys.Db.Count(am.Count{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"$and": []any{
    			am.M{
    				"employee_Details.emp_Id": 1,
    			},
    			am.M{
    				"city": "Baroda",
    			},
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$and" linenums="1"
    let count = g.sys.db.count(
        Count::new("mysql_8", "inventory", "customers")
            .find(json!({
                "$and": [
                    {
                        "employee_Details.emp_Id": 1,
                    },
                    {
                        "city": "Baroda",
                    },
                ],
            })),
    )?;
    ```

=== "Java"

    ```java title="$and" linenums="1"
    var count = g.sys.db.count(new Count("mysql_8", "inventory", "customers")
        .find(Map.of(
            "$and", List.of(
                Map.of(
                    "employee_Details.emp_Id", 1
                ),
                Map.of(
                    "city", "Baroda"
                )
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="$and" linenums="1"
    val count = g.sys.db.count(
        Count("mysql_8", "inventory", "customers")
            .find(mapOf(
                "\$and" to listOf(
                    mapOf(
                        "employee_Details.emp_Id" to 1,
                    ),
                    mapOf(
                        "city" to "Baroda",
                    ),
                ),
            )),
    )
    ```

## $or

=== "TypeScript"

    ```typescript title="$or" linenums="1"
    let count = await g.sys.db.count({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "$or": [
                {
                    "state": "Gujarat"
                },
                {
                    "city": "Baroda"
                }
            ]
        }
    });
    ```

=== "Python"

    ```python title="$or" linenums="1"
    count = await g.sys.db.count(
        'mysql_8', 'inventory', 'customers',
        find={
            '$or': [
                {
                    'state': 'Gujarat',
                },
                {
                    'city': 'Baroda',
                },
            ],
        },
    )
    ```

=== "PHP"

    ```php title="$or" linenums="1"
    $count = $g->sys->db->count(
        'mysql_8', 'inventory', 'customers',
        find: [
            '$or' => [
                [
                    'state' => 'Gujarat',
                ],
                [
                    'city' => 'Baroda',
                ],
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="$or" linenums="1"
    var count = await g.Sys.Db.Count(new Count("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["$or"] = new JsonArray
            {
                new JsonObject
                {
                    ["state"] = "Gujarat",
                },
                new JsonObject
                {
                    ["city"] = "Baroda",
                },
            },
        },
    });
    ```

=== "Go"

    ```go title="$or" linenums="1"
    count, err := g.Sys.Db.Count(am.Count{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"$or": []any{
    			am.M{
    				"state": "Gujarat",
    			},
    			am.M{
    				"city": "Baroda",
    			},
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$or" linenums="1"
    let count = g.sys.db.count(
        Count::new("mysql_8", "inventory", "customers")
            .find(json!({
                "$or": [
                    {
                        "state": "Gujarat",
                    },
                    {
                        "city": "Baroda",
                    },
                ],
            })),
    )?;
    ```

=== "Java"

    ```java title="$or" linenums="1"
    var count = g.sys.db.count(new Count("mysql_8", "inventory", "customers")
        .find(Map.of(
            "$or", List.of(
                Map.of(
                    "state", "Gujarat"
                ),
                Map.of(
                    "city", "Baroda"
                )
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="$or" linenums="1"
    val count = g.sys.db.count(
        Count("mysql_8", "inventory", "customers")
            .find(mapOf(
                "\$or" to listOf(
                    mapOf(
                        "state" to "Gujarat",
                    ),
                    mapOf(
                        "city" to "Baroda",
                    ),
                ),
            )),
    )
    ```

## $like

=== "TypeScript"

    ```typescript title="$like" linenums="1"
    let count = await g.sys.db.count({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "first_name": {
                "$like": "%Mall%"
            }
        }
    });
    ```

=== "Python"

    ```python title="$like" linenums="1"
    count = await g.sys.db.count(
        'mysql_8', 'inventory', 'customers',
        find={
            'first_name': {
                '$like': '%Mall%',
            },
        },
    )
    ```

=== "PHP"

    ```php title="$like" linenums="1"
    $count = $g->sys->db->count(
        'mysql_8', 'inventory', 'customers',
        find: [
            'first_name' => [
                '$like' => '%Mall%',
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="$like" linenums="1"
    var count = await g.Sys.Db.Count(new Count("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["first_name"] = new JsonObject
            {
                ["$like"] = "%Mall%",
            },
        },
    });
    ```

=== "Go"

    ```go title="$like" linenums="1"
    count, err := g.Sys.Db.Count(am.Count{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"first_name": am.M{
    			"$like": "%Mall%",
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$like" linenums="1"
    let count = g.sys.db.count(
        Count::new("mysql_8", "inventory", "customers")
            .find(json!({
                "first_name": {
                    "$like": "%Mall%",
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="$like" linenums="1"
    var count = g.sys.db.count(new Count("mysql_8", "inventory", "customers")
        .find(Map.of(
            "first_name", Map.of(
                "$like", "%Mall%"
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="$like" linenums="1"
    val count = g.sys.db.count(
        Count("mysql_8", "inventory", "customers")
            .find(mapOf(
                "first_name" to mapOf(
                    "\$like" to "%Mall%",
                ),
            )),
    )
    ```

## floating value support

=== "TypeScript"

    ```typescript title="floating value support" linenums="1"
    let count = await g.sys.db.count({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "customer_id":{
                "$gt": 2.2
            }
        }
    });
    ```

=== "Python"

    ```python title="floating value support" linenums="1"
    count = await g.sys.db.count(
        'mysql_8', 'inventory', 'customers',
        find={
            'customer_id': {
                '$gt': 2.2,
            },
        },
    )
    ```

=== "PHP"

    ```php title="floating value support" linenums="1"
    $count = $g->sys->db->count(
        'mysql_8', 'inventory', 'customers',
        find: [
            'customer_id' => [
                '$gt' => 2.2,
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="floating value support" linenums="1"
    var count = await g.Sys.Db.Count(new Count("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["customer_id"] = new JsonObject
            {
                ["$gt"] = 2.2,
            },
        },
    });
    ```

=== "Go"

    ```go title="floating value support" linenums="1"
    count, err := g.Sys.Db.Count(am.Count{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"customer_id": am.M{
    			"$gt": 2.2,
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="floating value support" linenums="1"
    let count = g.sys.db.count(
        Count::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$gt": 2.2,
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="floating value support" linenums="1"
    var count = g.sys.db.count(new Count("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$gt", 2.2
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="floating value support" linenums="1"
    val count = g.sys.db.count(
        Count("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$gt" to 2.2,
                ),
            )),
    )
    ```

## Structure

=== "TypeScript"

    ```typescript title="Count method" linenums="1"
    let count = await g.sys.db.count({
        instance: "INSTANCE_NAME", database: 'DB_NAME', collection: "COLLECTION_NAME",
        find: {
            "COLUMN_NAME": "VALUE",
        },
        headers: {
            "x-am-response-case": "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
            "x-am-response-object-type": "make_flat", // no_action | make_flat
            "x-am-internationalization": "USER_I18N_ID",
            "x-am-run-in-sandbox": "2",
            "x-am-content-type-response": "text/xml", // application/json | text/xml | text/yaml | text/plain | text/html | application/octet-stream
            "x-am-cache-control": "reset_cache", // no_action | reset_cache
            "x-am-get-encrypted-data": "get_only_encryption", // no_encryption | get_only_encryption | get_data_and_encryption
            "x-am-sandbox-timeout": "13000",
            "x-no-compression": "true", // true | false
            "x-am-encrypted-payload": "true", // user will send 'true', when payload is encrypted for transfer
            // Multi-tenant : the tenant of the request, each instance finds it in its own tenants table
            "x-am-tenant-username": "TENANT_USERNAME", // ex: acme
            // Authorization headers
            "x-am-authorization": "AUTHORIZATION_TOKEN",
            "x-am-user-authorization": "API_USER_TOKEN",
            "x-aws-authorization": "AWS_TOKEN",
            "x-google-authorization": "GOOGLE_TOKEN",
            "x-azure-authorization": "AZURE_TOKEN",
        },
    });
    ```

=== "Python"

    ```python title="Count method" linenums="1"
    count = await g.sys.db.count(
        'INSTANCE_NAME', 'DB_NAME', 'COLLECTION_NAME',
        find={
            'COLUMN_NAME': 'VALUE',
        },
        headers={
            'x-am-response-case': 'capitalCase',  # noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
            'x-am-response-object-type': 'make_flat',  # no_action | make_flat
            'x-am-internationalization': 'USER_I18N_ID',
            'x-am-run-in-sandbox': '2',
            'x-am-content-type-response': 'text/xml',  # application/json | text/xml | text/yaml | text/plain | text/html | application/octet-stream
            'x-am-cache-control': 'reset_cache',  # no_action | reset_cache
            'x-am-get-encrypted-data': 'get_only_encryption',  # no_encryption | get_only_encryption | get_data_and_encryption
            'x-am-sandbox-timeout': '13000',
            'x-no-compression': 'true',  # true | false
            'x-am-encrypted-payload': 'true',  # user will send 'true', when payload is encrypted for transfer
            # Multi-tenant : the tenant of the request, each instance finds it in its own tenants table
            'x-am-tenant-username': 'TENANT_USERNAME',  # ex: acme
            # Authorization headers
            'x-am-authorization': 'AUTHORIZATION_TOKEN',
            'x-am-user-authorization': 'API_USER_TOKEN',
            'x-aws-authorization': 'AWS_TOKEN',
            'x-google-authorization': 'GOOGLE_TOKEN',
            'x-azure-authorization': 'AZURE_TOKEN',
        },
    )
    ```

=== "PHP"

    ```php title="Count method" linenums="1"
    $count = $g->sys->db->count(
        'INSTANCE_NAME', 'DB_NAME', 'COLLECTION_NAME',
        find: [
            'COLUMN_NAME' => 'VALUE',
        ],
        headers: [
            'x-am-response-case' => 'capitalCase', // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
            'x-am-response-object-type' => 'make_flat', // no_action | make_flat
            'x-am-internationalization' => 'USER_I18N_ID',
            'x-am-run-in-sandbox' => '2',
            'x-am-content-type-response' => 'text/xml', // application/json | text/xml | text/yaml | text/plain | text/html | application/octet-stream
            'x-am-cache-control' => 'reset_cache', // no_action | reset_cache
            'x-am-get-encrypted-data' => 'get_only_encryption', // no_encryption | get_only_encryption | get_data_and_encryption
            'x-am-sandbox-timeout' => '13000',
            'x-no-compression' => 'true', // true | false
            'x-am-encrypted-payload' => 'true', // user will send 'true', when payload is encrypted for transfer
            // Multi-tenant : the tenant of the request, each instance finds it in its own tenants table
            'x-am-tenant-username' => 'TENANT_USERNAME', // ex: acme
            // Authorization headers
            'x-am-authorization' => 'AUTHORIZATION_TOKEN',
            'x-am-user-authorization' => 'API_USER_TOKEN',
            'x-aws-authorization' => 'AWS_TOKEN',
            'x-google-authorization' => 'GOOGLE_TOKEN',
            'x-azure-authorization' => 'AZURE_TOKEN',
        ],
    );
    ```

=== "C#"

    ```csharp title="Count method" linenums="1"
    var count = await g.Sys.Db.Count(new Count("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME")
    {
        Find = new JsonObject
        {
            ["COLUMN_NAME"] = "VALUE",
        },
        Headers = new JsonObject
        {
            ["x-am-response-case"] = "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
            ["x-am-response-object-type"] = "make_flat", // no_action | make_flat
            ["x-am-internationalization"] = "USER_I18N_ID",
            ["x-am-run-in-sandbox"] = "2",
            ["x-am-content-type-response"] = "text/xml", // application/json | text/xml | text/yaml | text/plain | text/html | application/octet-stream
            ["x-am-cache-control"] = "reset_cache", // no_action | reset_cache
            ["x-am-get-encrypted-data"] = "get_only_encryption", // no_encryption | get_only_encryption | get_data_and_encryption
            ["x-am-sandbox-timeout"] = "13000",
            ["x-no-compression"] = "true", // true | false
            ["x-am-encrypted-payload"] = "true", // user will send 'true', when payload is encrypted for transfer
            // Multi-tenant : the tenant of the request, each instance finds it in its own tenants table
            ["x-am-tenant-username"] = "TENANT_USERNAME", // ex: acme
            // Authorization headers
            ["x-am-authorization"] = "AUTHORIZATION_TOKEN",
            ["x-am-user-authorization"] = "API_USER_TOKEN",
            ["x-aws-authorization"] = "AWS_TOKEN",
            ["x-google-authorization"] = "GOOGLE_TOKEN",
            ["x-azure-authorization"] = "AZURE_TOKEN",
        },
    });
    ```

=== "Go"

    ```go title="Count method" linenums="1"
    count, err := g.Sys.Db.Count(am.Count{
    	Instance: "INSTANCE_NAME", Database: "DB_NAME", Collection: "COLLECTION_NAME",
    	Find: am.M{
    		"COLUMN_NAME": "VALUE",
    	},
    	Headers: am.M{
    		"x-am-response-case":         "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
    		"x-am-response-object-type":  "make_flat",   // no_action | make_flat
    		"x-am-internationalization":  "USER_I18N_ID",
    		"x-am-run-in-sandbox":        "2",
    		"x-am-content-type-response": "text/xml",            // application/json | text/xml | text/yaml | text/plain | text/html | application/octet-stream
    		"x-am-cache-control":         "reset_cache",         // no_action | reset_cache
    		"x-am-get-encrypted-data":    "get_only_encryption", // no_encryption | get_only_encryption | get_data_and_encryption
    		"x-am-sandbox-timeout":       "13000",
    		"x-no-compression":           "true", // true | false
    		"x-am-encrypted-payload":     "true", // user will send 'true', when payload is encrypted for transfer
    		// Multi-tenant : the tenant of the request, each instance finds it in its own tenants table
    		"x-am-tenant-username": "TENANT_USERNAME", // ex: acme
    		// Authorization headers
    		"x-am-authorization":      "AUTHORIZATION_TOKEN",
    		"x-am-user-authorization": "API_USER_TOKEN",
    		"x-aws-authorization":     "AWS_TOKEN",
    		"x-google-authorization":  "GOOGLE_TOKEN",
    		"x-azure-authorization":   "AZURE_TOKEN",
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="Count method" linenums="1"
    let count = g.sys.db.count(
        Count::new("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME")
            .find(json!({
                "COLUMN_NAME": "VALUE",
            }))
            .headers(json!({
                "x-am-response-case": "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
                "x-am-response-object-type": "make_flat", // no_action | make_flat
                "x-am-internationalization": "USER_I18N_ID",
                "x-am-run-in-sandbox": "2",
                "x-am-content-type-response": "text/xml", // application/json | text/xml | text/yaml | text/plain | text/html | application/octet-stream
                "x-am-cache-control": "reset_cache", // no_action | reset_cache
                "x-am-get-encrypted-data": "get_only_encryption", // no_encryption | get_only_encryption | get_data_and_encryption
                "x-am-sandbox-timeout": "13000",
                "x-no-compression": "true", // true | false
                "x-am-encrypted-payload": "true", // user will send 'true', when payload is encrypted for transfer
                // Multi-tenant : the tenant of the request, each instance finds it in its own tenants table
                "x-am-tenant-username": "TENANT_USERNAME", // ex: acme
                // Authorization headers
                "x-am-authorization": "AUTHORIZATION_TOKEN",
                "x-am-user-authorization": "API_USER_TOKEN",
                "x-aws-authorization": "AWS_TOKEN",
                "x-google-authorization": "GOOGLE_TOKEN",
                "x-azure-authorization": "AZURE_TOKEN",
            })),
    )?;
    ```

=== "Java"

    ```java title="Count method" linenums="1"
    var count = g.sys.db.count(new Count("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME")
        .find(Map.of(
            "COLUMN_NAME", "VALUE"
        ))
        .headers(JsonObject.of(
            "x-am-response-case", "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
            "x-am-response-object-type", "make_flat", // no_action | make_flat
            "x-am-internationalization", "USER_I18N_ID",
            "x-am-run-in-sandbox", "2",
            "x-am-content-type-response", "text/xml", // application/json | text/xml | text/yaml | text/plain | text/html | application/octet-stream
            "x-am-cache-control", "reset_cache", // no_action | reset_cache
            "x-am-get-encrypted-data", "get_only_encryption", // no_encryption | get_only_encryption | get_data_and_encryption
            "x-am-sandbox-timeout", "13000",
            "x-no-compression", "true", // true | false
            "x-am-encrypted-payload", "true", // user will send 'true', when payload is encrypted for transfer
            // Multi-tenant : the tenant of the request, each instance finds it in its own tenants table
            "x-am-tenant-username", "TENANT_USERNAME", // ex: acme
            // Authorization headers
            "x-am-authorization", "AUTHORIZATION_TOKEN",
            "x-am-user-authorization", "API_USER_TOKEN",
            "x-aws-authorization", "AWS_TOKEN",
            "x-google-authorization", "GOOGLE_TOKEN",
            "x-azure-authorization", "AZURE_TOKEN"
        )));
    ```

=== "Kotlin"

    ```kotlin title="Count method" linenums="1"
    val count = g.sys.db.count(
        Count("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME")
            .find(mapOf(
                "COLUMN_NAME" to "VALUE",
            ))
            .headers(mapOf(
                "x-am-response-case" to "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
                "x-am-response-object-type" to "make_flat", // no_action | make_flat
                "x-am-internationalization" to "USER_I18N_ID",
                "x-am-run-in-sandbox" to "2",
                "x-am-content-type-response" to "text/xml", // application/json | text/xml | text/yaml | text/plain | text/html | application/octet-stream
                "x-am-cache-control" to "reset_cache", // no_action | reset_cache
                "x-am-get-encrypted-data" to "get_only_encryption", // no_encryption | get_only_encryption | get_data_and_encryption
                "x-am-sandbox-timeout" to "13000",
                "x-no-compression" to "true", // true | false
                "x-am-encrypted-payload" to "true", // user will send 'true', when payload is encrypted for transfer
                // Multi-tenant : the tenant of the request, each instance finds it in its own tenants table
                "x-am-tenant-username" to "TENANT_USERNAME", // ex: acme
                // Authorization headers
                "x-am-authorization" to "AUTHORIZATION_TOKEN",
                "x-am-user-authorization" to "API_USER_TOKEN",
                "x-aws-authorization" to "AWS_TOKEN",
                "x-google-authorization" to "GOOGLE_TOKEN",
                "x-azure-authorization" to "AZURE_TOKEN",
            )),
    )
    ```

## Multi-tenant
--8<-- "docs/v4/common/commonText.md:multiTenantExample"

=== "TypeScript"

    ```typescript title="Count the customers of the tenant acme" linenums="1"
    let count = await g.sys.db.count({
        instance: "crm::acme", database: "crm", collection: "customers",
        find: {
            "first_name": "Bob"
        }
    });
    ```

=== "Python"

    ```python title="Count the customers of the tenant acme" linenums="1"
    count = await g.sys.db.count(
        'crm::acme', 'crm', 'customers',
        find={
            'first_name': 'Bob',
        },
    )
    ```

=== "PHP"

    ```php title="Count the customers of the tenant acme" linenums="1"
    $count = $g->sys->db->count(
        'crm::acme', 'crm', 'customers',
        find: [
            'first_name' => 'Bob',
        ],
    );
    ```

=== "C#"

    ```csharp title="Count the customers of the tenant acme" linenums="1"
    var count = await g.Sys.Db.Count(new Count("crm::acme", "crm", "customers")
    {
        Find = new JsonObject
        {
            ["first_name"] = "Bob",
        },
    });
    ```

=== "Go"

    ```go title="Count the customers of the tenant acme" linenums="1"
    count, err := g.Sys.Db.Count(am.Count{
    	Instance: "crm::acme", Database: "crm", Collection: "customers",
    	Find: am.M{
    		"first_name": "Bob",
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="Count the customers of the tenant acme" linenums="1"
    let count = g.sys.db.count(
        Count::new("crm::acme", "crm", "customers")
            .find(json!({
                "first_name": "Bob",
            })),
    )?;
    ```

=== "Java"

    ```java title="Count the customers of the tenant acme" linenums="1"
    var count = g.sys.db.count(new Count("crm::acme", "crm", "customers")
        .find(Map.of(
            "first_name", "Bob"
        )));
    ```

=== "Kotlin"

    ```kotlin title="Count the customers of the tenant acme" linenums="1"
    val count = g.sys.db.count(
        Count("crm::acme", "crm", "customers")
            .find(mapOf(
                "first_name" to "Bob",
            )),
    )
    ```

<!-- --8<-- [end:body] -->

## Without a schema { #without-a-schema }

`g.sys.db.gen.countGen` takes the same arguments and calls the [count generated API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-count-api.html#without-a-schema) : no schema, so the data is read and written as it is in the table, without the conversions, validations and defaults of the schema.

| Language | The call |
|---|---|
| TypeScript | `g.sys.db.gen.countGen(…)` |
| Python | `g.sys.db.gen.count_gen(…)` |
| PHP | `$g->sys->db->gen->countGen(…)` |
| C#, Go | `g.Sys.Db.Gen.CountGen(…)` |
| Rust | `g.sys.db.count_gen(Count::new(…))` |
| Java, Kotlin | `g.sys.db.gen.countGen(…)` |

## Related

- [Count API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-count-api.html) · [Generated API from code](/v4/examples/sys/db/count.html#without-a-schema) · [The global object g](/v4/docs/pre-defined-terms/global-object-g.html)
