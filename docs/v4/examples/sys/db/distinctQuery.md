---
title: "Distinct with a Query from Code"
description: Fetch distinct values for a field based on a query filter using API Maker's g.sys.db.distinctWithQuery method.
keywords: distinct, with, query, g.sys.db.distinctQuery, distinct with query from code, code example, API Maker
---

# Distinct with a query from code

<!-- --8<-- [start:body] -->

`g.sys.db.distinctQuery` calls the [distinct with query schema API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-distinct-with-query-api.html) of any table from your code, with the same headers and query parameters as over HTTP. It returns the data. The whole envelope (`success`, `statusCode`, `data`, `totalCount`, `errors`…) comes back when `true` is passed as the second argument in TypeScript, and through `full` in the other languages : `g.sys.db.full` (`g.Sys.Db.Full` in C# and Go, `$g->sys->db->full` in PHP).


## Simple get distinctWithQuery

=== "TypeScript"

    ```typescript title="Simple distinctWithQuery" linenums="1"
    let distinctQuery = await g.sys.db.distinctQuery({
        instance: "mysql_8", database: "inventory", collection: "customers",
        distinctField: "first_name"
    });
    ```

=== "Python"

    ```python title="Simple distinctWithQuery" linenums="1"
    distinct_query = await g.sys.db.distinct_query(
        'mysql_8', 'inventory', 'customers',
        'first_name',
    )
    ```

=== "PHP"

    ```php title="Simple distinctWithQuery" linenums="1"
    $distinctQuery = $g->sys->db->distinctQuery(
        'mysql_8', 'inventory', 'customers',
        'first_name',
    );
    ```

=== "C#"

    ```csharp title="Simple distinctWithQuery" linenums="1"
    var distinctQuery = await g.Sys.Db.DistinctQuery(new Distinct("mysql_8", "inventory", "customers", "first_name"));
    ```

=== "Go"

    ```go title="Simple distinctWithQuery" linenums="1"
    distinctQuery, err := g.Sys.Db.DistinctQuery(am.Distinct{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	DistinctField: "first_name",
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="Simple distinctWithQuery" linenums="1"
    let distinct_query = g.sys.db.distinct_query(Distinct::new("mysql_8", "inventory", "customers", "first_name"))?;
    ```

=== "Java"

    ```java title="Simple distinctWithQuery" linenums="1"
    var distinctQuery = g.sys.db.distinctQuery(new Distinct("mysql_8", "inventory", "customers", "first_name"));
    ```

=== "Kotlin"

    ```kotlin title="Simple distinctWithQuery" linenums="1"
    val distinctQuery = g.sys.db.distinctQuery(Distinct("mysql_8", "inventory", "customers", "first_name"))
    ```

## distinctWithQuery with multiple distinctField

=== "TypeScript"

    ```typescript title="distinctWithQuery with multiple distinctField" linenums="1"
    let distinctQuery = await g.sys.db.distinctQuery({
        instance: "mysql_8", database: "inventory", collection: "customers",
        distinctField: "first_name,last_name"
    });
    ```

=== "Python"

    ```python title="distinctWithQuery with multiple distinctField" linenums="1"
    distinct_query = await g.sys.db.distinct_query(
        'mysql_8', 'inventory', 'customers',
        'first_name,last_name',
    )
    ```

=== "PHP"

    ```php title="distinctWithQuery with multiple distinctField" linenums="1"
    $distinctQuery = $g->sys->db->distinctQuery(
        'mysql_8', 'inventory', 'customers',
        'first_name,last_name',
    );
    ```

=== "C#"

    ```csharp title="distinctWithQuery with multiple distinctField" linenums="1"
    var distinctQuery = await g.Sys.Db.DistinctQuery(new Distinct("mysql_8", "inventory", "customers", "first_name,last_name"));
    ```

=== "Go"

    ```go title="distinctWithQuery with multiple distinctField" linenums="1"
    distinctQuery, err := g.Sys.Db.DistinctQuery(am.Distinct{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	DistinctField: "first_name,last_name",
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="distinctWithQuery with multiple distinctField" linenums="1"
    let distinct_query = g.sys.db.distinct_query(Distinct::new("mysql_8", "inventory", "customers", "first_name,last_name"))?;
    ```

=== "Java"

    ```java title="distinctWithQuery with multiple distinctField" linenums="1"
    var distinctQuery = g.sys.db.distinctQuery(new Distinct("mysql_8", "inventory", "customers", "first_name,last_name"));
    ```

=== "Kotlin"

    ```kotlin title="distinctWithQuery with multiple distinctField" linenums="1"
    val distinctQuery = g.sys.db.distinctQuery(Distinct("mysql_8", "inventory", "customers", "first_name,last_name"))
    ```

## distinctWithQuery with headers

=== "TypeScript"

    ```typescript title="distinctWithQuery with headers" linenums="1"
    let distinctQuery = await g.sys.db.distinctQuery({
        instance: "mysql_8", database: "inventory", collection: "customers",
        distinctField: "first_name",
        headers: {
            "x-am-response-case": "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        },
    });
    ```

=== "Python"

    ```python title="distinctWithQuery with headers" linenums="1"
    distinct_query = await g.sys.db.distinct_query(
        'mysql_8', 'inventory', 'customers',
        'first_name',
        headers={
            'x-am-response-case': 'capitalCase',  # noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        },
    )
    ```

=== "PHP"

    ```php title="distinctWithQuery with headers" linenums="1"
    $distinctQuery = $g->sys->db->distinctQuery(
        'mysql_8', 'inventory', 'customers',
        'first_name',
        headers: [
            'x-am-response-case' => 'capitalCase', // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        ],
    );
    ```

=== "C#"

    ```csharp title="distinctWithQuery with headers" linenums="1"
    var distinctQuery = await g.Sys.Db.DistinctQuery(new Distinct("mysql_8", "inventory", "customers", "first_name")
    {
        Headers = new JsonObject
        {
            ["x-am-response-case"] = "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        },
    });
    ```

=== "Go"

    ```go title="distinctWithQuery with headers" linenums="1"
    distinctQuery, err := g.Sys.Db.DistinctQuery(am.Distinct{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	DistinctField: "first_name",
    	Headers: am.M{
    		"x-am-response-case": "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="distinctWithQuery with headers" linenums="1"
    let distinct_query = g.sys.db.distinct_query(
        Distinct::new("mysql_8", "inventory", "customers", "first_name")
            .headers(json!({
                "x-am-response-case": "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
            })),
    )?;
    ```

=== "Java"

    ```java title="distinctWithQuery with headers" linenums="1"
    var distinctQuery = g.sys.db.distinctQuery(new Distinct("mysql_8", "inventory", "customers", "first_name")
        .headers(Map.of(
            "x-am-response-case", "capitalCase" // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        )));
    ```

=== "Kotlin"

    ```kotlin title="distinctWithQuery with headers" linenums="1"
    val distinctQuery = g.sys.db.distinctQuery(
        Distinct("mysql_8", "inventory", "customers", "first_name")
            .headers(mapOf(
                "x-am-response-case" to "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
            )),
    )
    ```

## distinctWithQuery with order
### ascending

=== "TypeScript"

    ```typescript title="distinctWithQuery with ascending order" linenums="1"
    let distinctQuery = await g.sys.db.distinctQuery({
        instance: "mysql_8", database: "inventory", collection: "customers",
        distinctField: "first_name",
        order: "asc"
    });
    ```

=== "Python"

    ```python title="distinctWithQuery with ascending order" linenums="1"
    distinct_query = await g.sys.db.distinct_query(
        'mysql_8', 'inventory', 'customers',
        'first_name',
        order='asc',
    )
    ```

=== "PHP"

    ```php title="distinctWithQuery with ascending order" linenums="1"
    $distinctQuery = $g->sys->db->distinctQuery(
        'mysql_8', 'inventory', 'customers',
        'first_name',
        order: 'asc',
    );
    ```

=== "C#"

    ```csharp title="distinctWithQuery with ascending order" linenums="1"
    var distinctQuery = await g.Sys.Db.DistinctQuery(new Distinct("mysql_8", "inventory", "customers", "first_name")
    {
        Order = "asc",
    });
    ```

=== "Go"

    ```go title="distinctWithQuery with ascending order" linenums="1"
    distinctQuery, err := g.Sys.Db.DistinctQuery(am.Distinct{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	DistinctField: "first_name",
    	Order:         "asc",
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="distinctWithQuery with ascending order" linenums="1"
    let distinct_query = g.sys.db.distinct_query(
        Distinct::new("mysql_8", "inventory", "customers", "first_name")
            .order("asc"),
    )?;
    ```

=== "Java"

    ```java title="distinctWithQuery with ascending order" linenums="1"
    var distinctQuery = g.sys.db.distinctQuery(new Distinct("mysql_8", "inventory", "customers", "first_name")
        .order("asc"));
    ```

=== "Kotlin"

    ```kotlin title="distinctWithQuery with ascending order" linenums="1"
    val distinctQuery = g.sys.db.distinctQuery(
        Distinct("mysql_8", "inventory", "customers", "first_name")
            .order("asc"),
    )
    ```

### descending

=== "TypeScript"

    ```typescript title="distinctWithQuery with descending order" linenums="1"
    let distinctQuery = await g.sys.db.distinctQuery({
        instance: "mysql_8", database: "inventory", collection: "customers",
        distinctField: "first_name",
        order: "desc"
    });
    ```

=== "Python"

    ```python title="distinctWithQuery with descending order" linenums="1"
    distinct_query = await g.sys.db.distinct_query(
        'mysql_8', 'inventory', 'customers',
        'first_name',
        order='desc',
    )
    ```

=== "PHP"

    ```php title="distinctWithQuery with descending order" linenums="1"
    $distinctQuery = $g->sys->db->distinctQuery(
        'mysql_8', 'inventory', 'customers',
        'first_name',
        order: 'desc',
    );
    ```

=== "C#"

    ```csharp title="distinctWithQuery with descending order" linenums="1"
    var distinctQuery = await g.Sys.Db.DistinctQuery(new Distinct("mysql_8", "inventory", "customers", "first_name")
    {
        Order = "desc",
    });
    ```

=== "Go"

    ```go title="distinctWithQuery with descending order" linenums="1"
    distinctQuery, err := g.Sys.Db.DistinctQuery(am.Distinct{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	DistinctField: "first_name",
    	Order:         "desc",
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="distinctWithQuery with descending order" linenums="1"
    let distinct_query = g.sys.db.distinct_query(
        Distinct::new("mysql_8", "inventory", "customers", "first_name")
            .order("desc"),
    )?;
    ```

=== "Java"

    ```java title="distinctWithQuery with descending order" linenums="1"
    var distinctQuery = g.sys.db.distinctQuery(new Distinct("mysql_8", "inventory", "customers", "first_name")
        .order("desc"));
    ```

=== "Kotlin"

    ```kotlin title="distinctWithQuery with descending order" linenums="1"
    val distinctQuery = g.sys.db.distinctQuery(
        Distinct("mysql_8", "inventory", "customers", "first_name")
            .order("desc"),
    )
    ```

## distinctWithQuery with find

=== "TypeScript"

    ```typescript title="distinctWithQuery with find" linenums="1"
    let distinctQuery = await g.sys.db.distinctQuery({
        instance: "mysql_8", database: "inventory", collection: "customers",
        distinctField: "first_name",
        find: {
            first_name: "Bob"
        }
    });
    ```

=== "Python"

    ```python title="distinctWithQuery with find" linenums="1"
    distinct_query = await g.sys.db.distinct_query(
        'mysql_8', 'inventory', 'customers',
        'first_name',
        find={
            'first_name': 'Bob',
        },
    )
    ```

=== "PHP"

    ```php title="distinctWithQuery with find" linenums="1"
    $distinctQuery = $g->sys->db->distinctQuery(
        'mysql_8', 'inventory', 'customers',
        'first_name',
        find: [
            'first_name' => 'Bob',
        ],
    );
    ```

=== "C#"

    ```csharp title="distinctWithQuery with find" linenums="1"
    var distinctQuery = await g.Sys.Db.DistinctQuery(new Distinct("mysql_8", "inventory", "customers", "first_name")
    {
        Find = new JsonObject
        {
            ["first_name"] = "Bob",
        },
    });
    ```

=== "Go"

    ```go title="distinctWithQuery with find" linenums="1"
    distinctQuery, err := g.Sys.Db.DistinctQuery(am.Distinct{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	DistinctField: "first_name",
    	Find: am.M{
    		"first_name": "Bob",
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="distinctWithQuery with find" linenums="1"
    let distinct_query = g.sys.db.distinct_query(
        Distinct::new("mysql_8", "inventory", "customers", "first_name")
            .find(json!({
                "first_name": "Bob",
            })),
    )?;
    ```

=== "Java"

    ```java title="distinctWithQuery with find" linenums="1"
    var distinctQuery = g.sys.db.distinctQuery(new Distinct("mysql_8", "inventory", "customers", "first_name")
        .find(Map.of(
            "first_name", "Bob"
        )));
    ```

=== "Kotlin"

    ```kotlin title="distinctWithQuery with find" linenums="1"
    val distinctQuery = g.sys.db.distinctQuery(
        Distinct("mysql_8", "inventory", "customers", "first_name")
            .find(mapOf(
                "first_name" to "Bob",
            )),
    )
    ```

## $lt distinctWithQuery

=== "TypeScript"

    ```typescript title="distinctWithQuery with $lt" linenums="1"
    let distinctQuery = await g.sys.db.distinctQuery({
        instance: "mysql_8", database: "inventory", collection: "customers",
        distinctField: "first_name",
        find: {
            customer_id: {
                "$lt": 2
            }
        }
    });
    ```

=== "Python"

    ```python title="distinctWithQuery with $lt" linenums="1"
    distinct_query = await g.sys.db.distinct_query(
        'mysql_8', 'inventory', 'customers',
        'first_name',
        find={
            'customer_id': {
                '$lt': 2,
            },
        },
    )
    ```

=== "PHP"

    ```php title="distinctWithQuery with $lt" linenums="1"
    $distinctQuery = $g->sys->db->distinctQuery(
        'mysql_8', 'inventory', 'customers',
        'first_name',
        find: [
            'customer_id' => [
                '$lt' => 2,
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="distinctWithQuery with $lt" linenums="1"
    var distinctQuery = await g.Sys.Db.DistinctQuery(new Distinct("mysql_8", "inventory", "customers", "first_name")
    {
        Find = new JsonObject
        {
            ["customer_id"] = new JsonObject
            {
                ["$lt"] = 2,
            },
        },
    });
    ```

=== "Go"

    ```go title="distinctWithQuery with $lt" linenums="1"
    distinctQuery, err := g.Sys.Db.DistinctQuery(am.Distinct{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	DistinctField: "first_name",
    	Find: am.M{
    		"customer_id": am.M{
    			"$lt": 2,
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="distinctWithQuery with $lt" linenums="1"
    let distinct_query = g.sys.db.distinct_query(
        Distinct::new("mysql_8", "inventory", "customers", "first_name")
            .find(json!({
                "customer_id": {
                    "$lt": 2,
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="distinctWithQuery with $lt" linenums="1"
    var distinctQuery = g.sys.db.distinctQuery(new Distinct("mysql_8", "inventory", "customers", "first_name")
        .find(Map.of(
            "customer_id", Map.of(
                "$lt", 2
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="distinctWithQuery with $lt" linenums="1"
    val distinctQuery = g.sys.db.distinctQuery(
        Distinct("mysql_8", "inventory", "customers", "first_name")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$lt" to 2,
                ),
            )),
    )
    ```

## $lte distinctWithQuery

=== "TypeScript"

    ```typescript title="distinctWithQuery with $lte" linenums="1"
    let distinctQuery = await g.sys.db.distinctQuery({
        instance: "mysql_8", database: "inventory", collection: "customers",
        distinctField: "first_name",
        find: {
            customer_id: {
                "$lte": 2
            }
        }
    });
    ```

=== "Python"

    ```python title="distinctWithQuery with $lte" linenums="1"
    distinct_query = await g.sys.db.distinct_query(
        'mysql_8', 'inventory', 'customers',
        'first_name',
        find={
            'customer_id': {
                '$lte': 2,
            },
        },
    )
    ```

=== "PHP"

    ```php title="distinctWithQuery with $lte" linenums="1"
    $distinctQuery = $g->sys->db->distinctQuery(
        'mysql_8', 'inventory', 'customers',
        'first_name',
        find: [
            'customer_id' => [
                '$lte' => 2,
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="distinctWithQuery with $lte" linenums="1"
    var distinctQuery = await g.Sys.Db.DistinctQuery(new Distinct("mysql_8", "inventory", "customers", "first_name")
    {
        Find = new JsonObject
        {
            ["customer_id"] = new JsonObject
            {
                ["$lte"] = 2,
            },
        },
    });
    ```

=== "Go"

    ```go title="distinctWithQuery with $lte" linenums="1"
    distinctQuery, err := g.Sys.Db.DistinctQuery(am.Distinct{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	DistinctField: "first_name",
    	Find: am.M{
    		"customer_id": am.M{
    			"$lte": 2,
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="distinctWithQuery with $lte" linenums="1"
    let distinct_query = g.sys.db.distinct_query(
        Distinct::new("mysql_8", "inventory", "customers", "first_name")
            .find(json!({
                "customer_id": {
                    "$lte": 2,
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="distinctWithQuery with $lte" linenums="1"
    var distinctQuery = g.sys.db.distinctQuery(new Distinct("mysql_8", "inventory", "customers", "first_name")
        .find(Map.of(
            "customer_id", Map.of(
                "$lte", 2
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="distinctWithQuery with $lte" linenums="1"
    val distinctQuery = g.sys.db.distinctQuery(
        Distinct("mysql_8", "inventory", "customers", "first_name")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$lte" to 2,
                ),
            )),
    )
    ```

## $gt distinctWithQuery

=== "TypeScript"

    ```typescript title="distinctWithQuery with $gt" linenums="1"
    let distinctQuery = await g.sys.db.distinctQuery({
        instance: "mysql_8", database: "inventory", collection: "customers",
        distinctField: "first_name",
        find: {
            customer_id: {
                "$gt": 2
            }
        }
    });
    ```

=== "Python"

    ```python title="distinctWithQuery with $gt" linenums="1"
    distinct_query = await g.sys.db.distinct_query(
        'mysql_8', 'inventory', 'customers',
        'first_name',
        find={
            'customer_id': {
                '$gt': 2,
            },
        },
    )
    ```

=== "PHP"

    ```php title="distinctWithQuery with $gt" linenums="1"
    $distinctQuery = $g->sys->db->distinctQuery(
        'mysql_8', 'inventory', 'customers',
        'first_name',
        find: [
            'customer_id' => [
                '$gt' => 2,
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="distinctWithQuery with $gt" linenums="1"
    var distinctQuery = await g.Sys.Db.DistinctQuery(new Distinct("mysql_8", "inventory", "customers", "first_name")
    {
        Find = new JsonObject
        {
            ["customer_id"] = new JsonObject
            {
                ["$gt"] = 2,
            },
        },
    });
    ```

=== "Go"

    ```go title="distinctWithQuery with $gt" linenums="1"
    distinctQuery, err := g.Sys.Db.DistinctQuery(am.Distinct{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	DistinctField: "first_name",
    	Find: am.M{
    		"customer_id": am.M{
    			"$gt": 2,
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="distinctWithQuery with $gt" linenums="1"
    let distinct_query = g.sys.db.distinct_query(
        Distinct::new("mysql_8", "inventory", "customers", "first_name")
            .find(json!({
                "customer_id": {
                    "$gt": 2,
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="distinctWithQuery with $gt" linenums="1"
    var distinctQuery = g.sys.db.distinctQuery(new Distinct("mysql_8", "inventory", "customers", "first_name")
        .find(Map.of(
            "customer_id", Map.of(
                "$gt", 2
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="distinctWithQuery with $gt" linenums="1"
    val distinctQuery = g.sys.db.distinctQuery(
        Distinct("mysql_8", "inventory", "customers", "first_name")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$gt" to 2,
                ),
            )),
    )
    ```

## $gte distinctWithQuery

=== "TypeScript"

    ```typescript title="distinctWithQuery with $gte" linenums="1"
    let distinctQuery = await g.sys.db.distinctQuery({
        instance: "mysql_8", database: "inventory", collection: "customers",
        distinctField: "first_name",
        find: {
            customer_id: {
                "$gte": 2
            }
        }
    });
    ```

=== "Python"

    ```python title="distinctWithQuery with $gte" linenums="1"
    distinct_query = await g.sys.db.distinct_query(
        'mysql_8', 'inventory', 'customers',
        'first_name',
        find={
            'customer_id': {
                '$gte': 2,
            },
        },
    )
    ```

=== "PHP"

    ```php title="distinctWithQuery with $gte" linenums="1"
    $distinctQuery = $g->sys->db->distinctQuery(
        'mysql_8', 'inventory', 'customers',
        'first_name',
        find: [
            'customer_id' => [
                '$gte' => 2,
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="distinctWithQuery with $gte" linenums="1"
    var distinctQuery = await g.Sys.Db.DistinctQuery(new Distinct("mysql_8", "inventory", "customers", "first_name")
    {
        Find = new JsonObject
        {
            ["customer_id"] = new JsonObject
            {
                ["$gte"] = 2,
            },
        },
    });
    ```

=== "Go"

    ```go title="distinctWithQuery with $gte" linenums="1"
    distinctQuery, err := g.Sys.Db.DistinctQuery(am.Distinct{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	DistinctField: "first_name",
    	Find: am.M{
    		"customer_id": am.M{
    			"$gte": 2,
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="distinctWithQuery with $gte" linenums="1"
    let distinct_query = g.sys.db.distinct_query(
        Distinct::new("mysql_8", "inventory", "customers", "first_name")
            .find(json!({
                "customer_id": {
                    "$gte": 2,
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="distinctWithQuery with $gte" linenums="1"
    var distinctQuery = g.sys.db.distinctQuery(new Distinct("mysql_8", "inventory", "customers", "first_name")
        .find(Map.of(
            "customer_id", Map.of(
                "$gte", 2
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="distinctWithQuery with $gte" linenums="1"
    val distinctQuery = g.sys.db.distinctQuery(
        Distinct("mysql_8", "inventory", "customers", "first_name")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$gte" to 2,
                ),
            )),
    )
    ```

## $eq distinctWithQuery

=== "TypeScript"

    ```typescript title="distinctWithQuery with $eq" linenums="1"
    let distinctQuery = await g.sys.db.distinctQuery({
        instance: "mysql_8", database: "inventory", collection: "customers",
        distinctField: "first_name",
        find: {
            customer_id: {
                "$eq": 2
            }
        }
    });
    ```

=== "Python"

    ```python title="distinctWithQuery with $eq" linenums="1"
    distinct_query = await g.sys.db.distinct_query(
        'mysql_8', 'inventory', 'customers',
        'first_name',
        find={
            'customer_id': {
                '$eq': 2,
            },
        },
    )
    ```

=== "PHP"

    ```php title="distinctWithQuery with $eq" linenums="1"
    $distinctQuery = $g->sys->db->distinctQuery(
        'mysql_8', 'inventory', 'customers',
        'first_name',
        find: [
            'customer_id' => [
                '$eq' => 2,
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="distinctWithQuery with $eq" linenums="1"
    var distinctQuery = await g.Sys.Db.DistinctQuery(new Distinct("mysql_8", "inventory", "customers", "first_name")
    {
        Find = new JsonObject
        {
            ["customer_id"] = new JsonObject
            {
                ["$eq"] = 2,
            },
        },
    });
    ```

=== "Go"

    ```go title="distinctWithQuery with $eq" linenums="1"
    distinctQuery, err := g.Sys.Db.DistinctQuery(am.Distinct{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	DistinctField: "first_name",
    	Find: am.M{
    		"customer_id": am.M{
    			"$eq": 2,
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="distinctWithQuery with $eq" linenums="1"
    let distinct_query = g.sys.db.distinct_query(
        Distinct::new("mysql_8", "inventory", "customers", "first_name")
            .find(json!({
                "customer_id": {
                    "$eq": 2,
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="distinctWithQuery with $eq" linenums="1"
    var distinctQuery = g.sys.db.distinctQuery(new Distinct("mysql_8", "inventory", "customers", "first_name")
        .find(Map.of(
            "customer_id", Map.of(
                "$eq", 2
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="distinctWithQuery with $eq" linenums="1"
    val distinctQuery = g.sys.db.distinctQuery(
        Distinct("mysql_8", "inventory", "customers", "first_name")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$eq" to 2,
                ),
            )),
    )
    ```

## $ne distinctWithQuery

=== "TypeScript"

    ```typescript title="distinctWithQuery with $ne" linenums="1"
    let distinctQuery = await g.sys.db.distinctQuery({
        instance: "mysql_8", database: "inventory", collection: "customers",
        distinctField: "first_name",
        find: {
            customer_id: {
                "$ne": 2
            }
        }
    });
    ```

=== "Python"

    ```python title="distinctWithQuery with $ne" linenums="1"
    distinct_query = await g.sys.db.distinct_query(
        'mysql_8', 'inventory', 'customers',
        'first_name',
        find={
            'customer_id': {
                '$ne': 2,
            },
        },
    )
    ```

=== "PHP"

    ```php title="distinctWithQuery with $ne" linenums="1"
    $distinctQuery = $g->sys->db->distinctQuery(
        'mysql_8', 'inventory', 'customers',
        'first_name',
        find: [
            'customer_id' => [
                '$ne' => 2,
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="distinctWithQuery with $ne" linenums="1"
    var distinctQuery = await g.Sys.Db.DistinctQuery(new Distinct("mysql_8", "inventory", "customers", "first_name")
    {
        Find = new JsonObject
        {
            ["customer_id"] = new JsonObject
            {
                ["$ne"] = 2,
            },
        },
    });
    ```

=== "Go"

    ```go title="distinctWithQuery with $ne" linenums="1"
    distinctQuery, err := g.Sys.Db.DistinctQuery(am.Distinct{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	DistinctField: "first_name",
    	Find: am.M{
    		"customer_id": am.M{
    			"$ne": 2,
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="distinctWithQuery with $ne" linenums="1"
    let distinct_query = g.sys.db.distinct_query(
        Distinct::new("mysql_8", "inventory", "customers", "first_name")
            .find(json!({
                "customer_id": {
                    "$ne": 2,
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="distinctWithQuery with $ne" linenums="1"
    var distinctQuery = g.sys.db.distinctQuery(new Distinct("mysql_8", "inventory", "customers", "first_name")
        .find(Map.of(
            "customer_id", Map.of(
                "$ne", 2
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="distinctWithQuery with $ne" linenums="1"
    val distinctQuery = g.sys.db.distinctQuery(
        Distinct("mysql_8", "inventory", "customers", "first_name")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$ne" to 2,
                ),
            )),
    )
    ```

## $not distinctWithQuery

=== "TypeScript"

    ```typescript title="distinctWithQuery with $not" linenums="1"
    let distinctQuery = await g.sys.db.distinctQuery({
        instance: "mysql_8", database: "inventory", collection: "customers",
        distinctField: "first_name",
        find: {
            customer_id: {
                "$not": {
                    "$in": [1,2,3]
                }
            }
        }
    });
    ```

=== "Python"

    ```python title="distinctWithQuery with $not" linenums="1"
    distinct_query = await g.sys.db.distinct_query(
        'mysql_8', 'inventory', 'customers',
        'first_name',
        find={
            'customer_id': {
                '$not': {
                    '$in': [1, 2, 3],
                },
            },
        },
    )
    ```

=== "PHP"

    ```php title="distinctWithQuery with $not" linenums="1"
    $distinctQuery = $g->sys->db->distinctQuery(
        'mysql_8', 'inventory', 'customers',
        'first_name',
        find: [
            'customer_id' => [
                '$not' => [
                    '$in' => [1, 2, 3],
                ],
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="distinctWithQuery with $not" linenums="1"
    var distinctQuery = await g.Sys.Db.DistinctQuery(new Distinct("mysql_8", "inventory", "customers", "first_name")
    {
        Find = new JsonObject
        {
            ["customer_id"] = new JsonObject
            {
                ["$not"] = new JsonObject
                {
                    ["$in"] = new JsonArray { 1, 2, 3 },
                },
            },
        },
    });
    ```

=== "Go"

    ```go title="distinctWithQuery with $not" linenums="1"
    distinctQuery, err := g.Sys.Db.DistinctQuery(am.Distinct{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	DistinctField: "first_name",
    	Find: am.M{
    		"customer_id": am.M{
    			"$not": am.M{
    				"$in": []any{1, 2, 3},
    			},
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="distinctWithQuery with $not" linenums="1"
    let distinct_query = g.sys.db.distinct_query(
        Distinct::new("mysql_8", "inventory", "customers", "first_name")
            .find(json!({
                "customer_id": {
                    "$not": {
                        "$in": [1, 2, 3],
                    },
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="distinctWithQuery with $not" linenums="1"
    var distinctQuery = g.sys.db.distinctQuery(new Distinct("mysql_8", "inventory", "customers", "first_name")
        .find(Map.of(
            "customer_id", Map.of(
                "$not", Map.of(
                    "$in", List.of(1, 2, 3)
                )
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="distinctWithQuery with $not" linenums="1"
    val distinctQuery = g.sys.db.distinctQuery(
        Distinct("mysql_8", "inventory", "customers", "first_name")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$not" to mapOf(
                        "\$in" to listOf(1, 2, 3),
                    ),
                ),
            )),
    )
    ```

## $and distinctWithQuery

=== "TypeScript"

    ```typescript title="distinctWithQuery with $and" linenums="1"
    let distinctQuery = await g.sys.db.distinctQuery({
        instance: "mysql_8", database: "inventory", collection: "customers",
        distinctField: "first_name",
        find: {
            "$and": [
                {
                    "customer_id": 1
                },
                {
                    "zipcode": 382345
                }
            ]
        }
    });
    ```

=== "Python"

    ```python title="distinctWithQuery with $and" linenums="1"
    distinct_query = await g.sys.db.distinct_query(
        'mysql_8', 'inventory', 'customers',
        'first_name',
        find={
            '$and': [
                {
                    'customer_id': 1,
                },
                {
                    'zipcode': 382345,
                },
            ],
        },
    )
    ```

=== "PHP"

    ```php title="distinctWithQuery with $and" linenums="1"
    $distinctQuery = $g->sys->db->distinctQuery(
        'mysql_8', 'inventory', 'customers',
        'first_name',
        find: [
            '$and' => [
                [
                    'customer_id' => 1,
                ],
                [
                    'zipcode' => 382345,
                ],
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="distinctWithQuery with $and" linenums="1"
    var distinctQuery = await g.Sys.Db.DistinctQuery(new Distinct("mysql_8", "inventory", "customers", "first_name")
    {
        Find = new JsonObject
        {
            ["$and"] = new JsonArray
            {
                new JsonObject
                {
                    ["customer_id"] = 1,
                },
                new JsonObject
                {
                    ["zipcode"] = 382345,
                },
            },
        },
    });
    ```

=== "Go"

    ```go title="distinctWithQuery with $and" linenums="1"
    distinctQuery, err := g.Sys.Db.DistinctQuery(am.Distinct{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	DistinctField: "first_name",
    	Find: am.M{
    		"$and": []any{
    			am.M{
    				"customer_id": 1,
    			},
    			am.M{
    				"zipcode": 382345,
    			},
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="distinctWithQuery with $and" linenums="1"
    let distinct_query = g.sys.db.distinct_query(
        Distinct::new("mysql_8", "inventory", "customers", "first_name")
            .find(json!({
                "$and": [
                    {
                        "customer_id": 1,
                    },
                    {
                        "zipcode": 382345,
                    },
                ],
            })),
    )?;
    ```

=== "Java"

    ```java title="distinctWithQuery with $and" linenums="1"
    var distinctQuery = g.sys.db.distinctQuery(new Distinct("mysql_8", "inventory", "customers", "first_name")
        .find(Map.of(
            "$and", List.of(
                Map.of(
                    "customer_id", 1
                ),
                Map.of(
                    "zipcode", 382345
                )
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="distinctWithQuery with $and" linenums="1"
    val distinctQuery = g.sys.db.distinctQuery(
        Distinct("mysql_8", "inventory", "customers", "first_name")
            .find(mapOf(
                "\$and" to listOf(
                    mapOf(
                        "customer_id" to 1,
                    ),
                    mapOf(
                        "zipcode" to 382345,
                    ),
                ),
            )),
    )
    ```

## $or distinctWithQuery

=== "TypeScript"

    ```typescript title="distinctWithQuery with $or" linenums="1"
    let distinctQuery = await g.sys.db.distinctQuery({
        instance: "mysql_8", database: "inventory", collection: "customers",
        distinctField: "first_name",
        find: {
            "$or": [
                {
                    "customer_id": 1
                },
                {
                    "zipcode": 382345
                }
            ]
        }
    });
    ```

=== "Python"

    ```python title="distinctWithQuery with $or" linenums="1"
    distinct_query = await g.sys.db.distinct_query(
        'mysql_8', 'inventory', 'customers',
        'first_name',
        find={
            '$or': [
                {
                    'customer_id': 1,
                },
                {
                    'zipcode': 382345,
                },
            ],
        },
    )
    ```

=== "PHP"

    ```php title="distinctWithQuery with $or" linenums="1"
    $distinctQuery = $g->sys->db->distinctQuery(
        'mysql_8', 'inventory', 'customers',
        'first_name',
        find: [
            '$or' => [
                [
                    'customer_id' => 1,
                ],
                [
                    'zipcode' => 382345,
                ],
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="distinctWithQuery with $or" linenums="1"
    var distinctQuery = await g.Sys.Db.DistinctQuery(new Distinct("mysql_8", "inventory", "customers", "first_name")
    {
        Find = new JsonObject
        {
            ["$or"] = new JsonArray
            {
                new JsonObject
                {
                    ["customer_id"] = 1,
                },
                new JsonObject
                {
                    ["zipcode"] = 382345,
                },
            },
        },
    });
    ```

=== "Go"

    ```go title="distinctWithQuery with $or" linenums="1"
    distinctQuery, err := g.Sys.Db.DistinctQuery(am.Distinct{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	DistinctField: "first_name",
    	Find: am.M{
    		"$or": []any{
    			am.M{
    				"customer_id": 1,
    			},
    			am.M{
    				"zipcode": 382345,
    			},
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="distinctWithQuery with $or" linenums="1"
    let distinct_query = g.sys.db.distinct_query(
        Distinct::new("mysql_8", "inventory", "customers", "first_name")
            .find(json!({
                "$or": [
                    {
                        "customer_id": 1,
                    },
                    {
                        "zipcode": 382345,
                    },
                ],
            })),
    )?;
    ```

=== "Java"

    ```java title="distinctWithQuery with $or" linenums="1"
    var distinctQuery = g.sys.db.distinctQuery(new Distinct("mysql_8", "inventory", "customers", "first_name")
        .find(Map.of(
            "$or", List.of(
                Map.of(
                    "customer_id", 1
                ),
                Map.of(
                    "zipcode", 382345
                )
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="distinctWithQuery with $or" linenums="1"
    val distinctQuery = g.sys.db.distinctQuery(
        Distinct("mysql_8", "inventory", "customers", "first_name")
            .find(mapOf(
                "\$or" to listOf(
                    mapOf(
                        "customer_id" to 1,
                    ),
                    mapOf(
                        "zipcode" to 382345,
                    ),
                ),
            )),
    )
    ```

## $in distinctWithQuery

=== "TypeScript"

    ```typescript title="distinctWithQuery with $in" linenums="1"
    let distinctQuery = await g.sys.db.distinctQuery({
        instance: "mysql_8", database: "inventory", collection: "customers",
        distinctField: "first_name",
        find: {
            customer_id: {
                "$in": [1, 2,3]
            }
        }
    });
    ```

=== "Python"

    ```python title="distinctWithQuery with $in" linenums="1"
    distinct_query = await g.sys.db.distinct_query(
        'mysql_8', 'inventory', 'customers',
        'first_name',
        find={
            'customer_id': {
                '$in': [1, 2, 3],
            },
        },
    )
    ```

=== "PHP"

    ```php title="distinctWithQuery with $in" linenums="1"
    $distinctQuery = $g->sys->db->distinctQuery(
        'mysql_8', 'inventory', 'customers',
        'first_name',
        find: [
            'customer_id' => [
                '$in' => [1, 2, 3],
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="distinctWithQuery with $in" linenums="1"
    var distinctQuery = await g.Sys.Db.DistinctQuery(new Distinct("mysql_8", "inventory", "customers", "first_name")
    {
        Find = new JsonObject
        {
            ["customer_id"] = new JsonObject
            {
                ["$in"] = new JsonArray { 1, 2, 3 },
            },
        },
    });
    ```

=== "Go"

    ```go title="distinctWithQuery with $in" linenums="1"
    distinctQuery, err := g.Sys.Db.DistinctQuery(am.Distinct{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	DistinctField: "first_name",
    	Find: am.M{
    		"customer_id": am.M{
    			"$in": []any{1, 2, 3},
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="distinctWithQuery with $in" linenums="1"
    let distinct_query = g.sys.db.distinct_query(
        Distinct::new("mysql_8", "inventory", "customers", "first_name")
            .find(json!({
                "customer_id": {
                    "$in": [1, 2, 3],
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="distinctWithQuery with $in" linenums="1"
    var distinctQuery = g.sys.db.distinctQuery(new Distinct("mysql_8", "inventory", "customers", "first_name")
        .find(Map.of(
            "customer_id", Map.of(
                "$in", List.of(1, 2, 3)
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="distinctWithQuery with $in" linenums="1"
    val distinctQuery = g.sys.db.distinctQuery(
        Distinct("mysql_8", "inventory", "customers", "first_name")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$in" to listOf(1, 2, 3),
                ),
            )),
    )
    ```

## $nin distinctWithQuery

=== "TypeScript"

    ```typescript title="distinctWithQuery with $nin" linenums="1"
    let distinctQuery = await g.sys.db.distinctQuery({
        instance: "mysql_8", database: "inventory", collection: "customers",
        distinctField: "first_name",
        find: {
            customer_id: {
                "$nin": [1, 2,3]
            }
        }
    });
    ```

=== "Python"

    ```python title="distinctWithQuery with $nin" linenums="1"
    distinct_query = await g.sys.db.distinct_query(
        'mysql_8', 'inventory', 'customers',
        'first_name',
        find={
            'customer_id': {
                '$nin': [1, 2, 3],
            },
        },
    )
    ```

=== "PHP"

    ```php title="distinctWithQuery with $nin" linenums="1"
    $distinctQuery = $g->sys->db->distinctQuery(
        'mysql_8', 'inventory', 'customers',
        'first_name',
        find: [
            'customer_id' => [
                '$nin' => [1, 2, 3],
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="distinctWithQuery with $nin" linenums="1"
    var distinctQuery = await g.Sys.Db.DistinctQuery(new Distinct("mysql_8", "inventory", "customers", "first_name")
    {
        Find = new JsonObject
        {
            ["customer_id"] = new JsonObject
            {
                ["$nin"] = new JsonArray { 1, 2, 3 },
            },
        },
    });
    ```

=== "Go"

    ```go title="distinctWithQuery with $nin" linenums="1"
    distinctQuery, err := g.Sys.Db.DistinctQuery(am.Distinct{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	DistinctField: "first_name",
    	Find: am.M{
    		"customer_id": am.M{
    			"$nin": []any{1, 2, 3},
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="distinctWithQuery with $nin" linenums="1"
    let distinct_query = g.sys.db.distinct_query(
        Distinct::new("mysql_8", "inventory", "customers", "first_name")
            .find(json!({
                "customer_id": {
                    "$nin": [1, 2, 3],
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="distinctWithQuery with $nin" linenums="1"
    var distinctQuery = g.sys.db.distinctQuery(new Distinct("mysql_8", "inventory", "customers", "first_name")
        .find(Map.of(
            "customer_id", Map.of(
                "$nin", List.of(1, 2, 3)
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="distinctWithQuery with $nin" linenums="1"
    val distinctQuery = g.sys.db.distinctQuery(
        Distinct("mysql_8", "inventory", "customers", "first_name")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$nin" to listOf(1, 2, 3),
                ),
            )),
    )
    ```

## $like distinctWithQuery

=== "TypeScript"

    ```typescript title="distinctWithQuery with $like" linenums="1"
    let distinctQuery = await g.sys.db.distinctQuery({
        instance: "mysql_8", database: "inventory", collection: "customers",
        distinctField: "first_name",
        find: {
            first_name: {
                "$like": "Bob%"
            }
        }
    });
    ```

=== "Python"

    ```python title="distinctWithQuery with $like" linenums="1"
    distinct_query = await g.sys.db.distinct_query(
        'mysql_8', 'inventory', 'customers',
        'first_name',
        find={
            'first_name': {
                '$like': 'Bob%',
            },
        },
    )
    ```

=== "PHP"

    ```php title="distinctWithQuery with $like" linenums="1"
    $distinctQuery = $g->sys->db->distinctQuery(
        'mysql_8', 'inventory', 'customers',
        'first_name',
        find: [
            'first_name' => [
                '$like' => 'Bob%',
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="distinctWithQuery with $like" linenums="1"
    var distinctQuery = await g.Sys.Db.DistinctQuery(new Distinct("mysql_8", "inventory", "customers", "first_name")
    {
        Find = new JsonObject
        {
            ["first_name"] = new JsonObject
            {
                ["$like"] = "Bob%",
            },
        },
    });
    ```

=== "Go"

    ```go title="distinctWithQuery with $like" linenums="1"
    distinctQuery, err := g.Sys.Db.DistinctQuery(am.Distinct{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	DistinctField: "first_name",
    	Find: am.M{
    		"first_name": am.M{
    			"$like": "Bob%",
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="distinctWithQuery with $like" linenums="1"
    let distinct_query = g.sys.db.distinct_query(
        Distinct::new("mysql_8", "inventory", "customers", "first_name")
            .find(json!({
                "first_name": {
                    "$like": "Bob%",
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="distinctWithQuery with $like" linenums="1"
    var distinctQuery = g.sys.db.distinctQuery(new Distinct("mysql_8", "inventory", "customers", "first_name")
        .find(Map.of(
            "first_name", Map.of(
                "$like", "Bob%"
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="distinctWithQuery with $like" linenums="1"
    val distinctQuery = g.sys.db.distinctQuery(
        Distinct("mysql_8", "inventory", "customers", "first_name")
            .find(mapOf(
                "first_name" to mapOf(
                    "\$like" to "Bob%",
                ),
            )),
    )
    ```

## Structure

=== "TypeScript"

    ```typescript title="Distinct Query" linenums="1"
    let distinctQuery = await g.sys.db.distinctQuery({
        instance: "INSTANCE_NAME", database: 'DB_NAME', collection: "COLLECTION_NAME",
        distinctField: "COLUMN_NAME",
        order: "asc", // asc | desc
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

    ```python title="Distinct Query" linenums="1"
    distinct_query = await g.sys.db.distinct_query(
        'INSTANCE_NAME', 'DB_NAME', 'COLLECTION_NAME',
        'COLUMN_NAME',
        order='asc',  # asc | desc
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

    ```php title="Distinct Query" linenums="1"
    $distinctQuery = $g->sys->db->distinctQuery(
        'INSTANCE_NAME', 'DB_NAME', 'COLLECTION_NAME',
        'COLUMN_NAME',
        order: 'asc', // asc | desc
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

    ```csharp title="Distinct Query" linenums="1"
    var distinctQuery = await g.Sys.Db.DistinctQuery(new Distinct("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME", "COLUMN_NAME")
    {
        Order = "asc", // asc | desc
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

    ```go title="Distinct Query" linenums="1"
    distinctQuery, err := g.Sys.Db.DistinctQuery(am.Distinct{
    	Instance: "INSTANCE_NAME", Database: "DB_NAME", Collection: "COLLECTION_NAME",
    	DistinctField: "COLUMN_NAME",
    	Order:         "asc", // asc | desc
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

    ```rust title="Distinct Query" linenums="1"
    let distinct_query = g.sys.db.distinct_query(
        Distinct::new("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME", "COLUMN_NAME")
            .order("asc") // asc | desc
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

    ```java title="Distinct Query" linenums="1"
    var distinctQuery = g.sys.db.distinctQuery(new Distinct("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME", "COLUMN_NAME")
        .order("asc") // asc | desc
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

    ```kotlin title="Distinct Query" linenums="1"
    val distinctQuery = g.sys.db.distinctQuery(
        Distinct("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME", "COLUMN_NAME")
            .order("asc") // asc | desc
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

    ```typescript title="Distinct first names of some customers of the tenant acme" linenums="1"
    let distinctQuery = await g.sys.db.distinctQuery({
        instance: "crm::acme", database: "crm", collection: "customers",
        distinctField: "first_name",
        find: {
            "last_name": "Lin"
        }
    });
    ```

=== "Python"

    ```python title="Distinct first names of some customers of the tenant acme" linenums="1"
    distinct_query = await g.sys.db.distinct_query(
        'crm::acme', 'crm', 'customers',
        'first_name',
        find={
            'last_name': 'Lin',
        },
    )
    ```

=== "PHP"

    ```php title="Distinct first names of some customers of the tenant acme" linenums="1"
    $distinctQuery = $g->sys->db->distinctQuery(
        'crm::acme', 'crm', 'customers',
        'first_name',
        find: [
            'last_name' => 'Lin',
        ],
    );
    ```

=== "C#"

    ```csharp title="Distinct first names of some customers of the tenant acme" linenums="1"
    var distinctQuery = await g.Sys.Db.DistinctQuery(new Distinct("crm::acme", "crm", "customers", "first_name")
    {
        Find = new JsonObject
        {
            ["last_name"] = "Lin",
        },
    });
    ```

=== "Go"

    ```go title="Distinct first names of some customers of the tenant acme" linenums="1"
    distinctQuery, err := g.Sys.Db.DistinctQuery(am.Distinct{
    	Instance: "crm::acme", Database: "crm", Collection: "customers",
    	DistinctField: "first_name",
    	Find: am.M{
    		"last_name": "Lin",
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="Distinct first names of some customers of the tenant acme" linenums="1"
    let distinct_query = g.sys.db.distinct_query(
        Distinct::new("crm::acme", "crm", "customers", "first_name")
            .find(json!({
                "last_name": "Lin",
            })),
    )?;
    ```

=== "Java"

    ```java title="Distinct first names of some customers of the tenant acme" linenums="1"
    var distinctQuery = g.sys.db.distinctQuery(new Distinct("crm::acme", "crm", "customers", "first_name")
        .find(Map.of(
            "last_name", "Lin"
        )));
    ```

=== "Kotlin"

    ```kotlin title="Distinct first names of some customers of the tenant acme" linenums="1"
    val distinctQuery = g.sys.db.distinctQuery(
        Distinct("crm::acme", "crm", "customers", "first_name")
            .find(mapOf(
                "last_name" to "Lin",
            )),
    )
    ```

<!-- --8<-- [end:body] -->

## Without a schema { #without-a-schema }

`g.sys.db.gen.distinctQueryGen` takes the same arguments and calls the [distinct with query generated API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-distinct-with-query-api.html#without-a-schema) : no schema, so the data is read and written as it is in the table, without the conversions, validations and defaults of the schema.

| Language | The call |
|---|---|
| TypeScript | `g.sys.db.gen.distinctQueryGen(…)` |
| Python | `g.sys.db.gen.distinct_query_gen(…)` |
| PHP | `$g->sys->db->gen->distinctQueryGen(…)` |
| C#, Go | `g.Sys.Db.Gen.DistinctQueryGen(…)` |
| Rust | `g.sys.db.distinct_query_gen(Distinct::new(…))` |
| Java, Kotlin | `g.sys.db.gen.distinctQueryGen(…)` |

## Related

- [Distinct with query API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-distinct-with-query-api.html) · [Generated API from code](/v4/examples/sys/db/distinctQuery.html#without-a-schema) · [The global object g](/v4/docs/pre-defined-terms/global-object-g.html)
