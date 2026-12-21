---
title: "g.sys.db.removeByQuery: Delete by Filter"
description: Delete records from a collection based on specified criteria using API Maker's g.sys.db.removeByQuery method.
keywords: remove, query, g.sys.db.removeByQuery, remove by query from code, code example, API Maker
---

# Remove rows by query from code

<!-- --8<-- [start:body] -->

`g.sys.db.removeByQuery` calls the [remove by query schema API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-remove-by-query-api.html) of any table from your code, with the same headers and query parameters as over HTTP. It returns the data. The whole envelope (`success`, `statusCode`, `data`, `totalCount`, `errors`…) comes back when `true` is passed as the second argument in TypeScript, and through `full` in the other languages : `g.sys.db.full` (`g.Sys.Db.Full` in C# and Go, `$g->sys->db->full` in PHP).


## Simple removeByQuery

=== "TypeScript"

    ```typescript title="Remove by query" linenums="1"
    let updateById = await g.sys.db.removeByQuery({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "first_name": "Bob"
        }
    });
    ```

=== "Python"

    ```python title="Remove by query" linenums="1"
    update_by_id = await g.sys.db.remove_by_query(
        'mysql_8', 'inventory', 'customers',
        find={
            'first_name': 'Bob',
        },
    )
    ```

=== "PHP"

    ```php title="Remove by query" linenums="1"
    $updateById = $g->sys->db->removeByQuery(
        'mysql_8', 'inventory', 'customers',
        find: [
            'first_name' => 'Bob',
        ],
    );
    ```

=== "C#"

    ```csharp title="Remove by query" linenums="1"
    var updateById = await g.Sys.Db.RemoveByQuery(new RemoveByQuery("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["first_name"] = "Bob",
        },
    });
    ```

=== "Go"

    ```go title="Remove by query" linenums="1"
    updateById, err := g.Sys.Db.RemoveByQuery(am.RemoveByQuery{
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

    ```rust title="Remove by query" linenums="1"
    let update_by_id = g.sys.db.remove_by_query(
        RemoveByQuery::new("mysql_8", "inventory", "customers")
            .find(json!({
                "first_name": "Bob",
            })),
    )?;
    ```

=== "Java"

    ```java title="Remove by query" linenums="1"
    var updateById = g.sys.db.removeByQuery(new RemoveByQuery("mysql_8", "inventory", "customers")
        .find(Map.of(
            "first_name", "Bob"
        )));
    ```

=== "Kotlin"

    ```kotlin title="Remove by query" linenums="1"
    val updateById = g.sys.db.removeByQuery(
        RemoveByQuery("mysql_8", "inventory", "customers")
            .find(mapOf(
                "first_name" to "Bob",
            )),
    )
    ```

## The removed rows : returnData true

`removeByQuery` returns `{ deletedRowsCount }` : how many rows went. The rows are not read. With `returnData: true` they are read before they go, and it returns them too, with their keys : `{ deletedRows, deletedRowsCount, ids }`. Ask for them only when you use them : a removal of many rows reads every one of them, in the memory of the process which runs your code.

=== "TypeScript"

    ```typescript title="Remove by query, with the rows" linenums="1"
    let removed = await g.sys.db.removeByQuery({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "first_name": "Bob"
        },
        returnData: true
    });
    g.logger.log(`${removed.deletedRowsCount} rows removed : ${removed.deletedRows?.length} read`);
    ```

=== "Python"

    ```python title="Remove by query, with the rows" linenums="1"
    removed = await g.sys.db.remove_by_query(
        'mysql_8', 'inventory', 'customers',
        find={
            'first_name': 'Bob',
        },
        return_data=True,
    )
    g.logger.log(f"{removed.deleted_rows_count} rows removed : {len(removed.deleted_rows)} read")
    ```

=== "PHP"

    ```php title="Remove by query, with the rows" linenums="1"
    $removed = $g->sys->db->removeByQuery(
        'mysql_8', 'inventory', 'customers',
        find: [
            'first_name' => 'Bob',
        ],
        returnData: true,
    );
    $g->logger->log("{$removed->deletedRowsCount} rows removed : " . count($removed->deletedRows) . " read");
    ```

=== "C#"

    ```csharp title="Remove by query, with the rows" linenums="1"
    var removed = await g.Sys.Db.RemoveByQuery(new RemoveByQuery("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["first_name"] = "Bob",
        },
        ReturnData = true,
    });
    g.Logger.Log($"{removed.DeletedRowsCount} rows removed : {removed.DeletedRows.Count} read");
    ```

=== "Go"

    ```go title="Remove by query, with the rows" linenums="1"
    removed, err := g.Sys.Db.RemoveByQuery(am.RemoveByQuery{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"first_name": "Bob",
    	},
    	ReturnData: true,
    })
    if err != nil {
    	return nil, err
    }
    g.Logger.Log(removed.DeletedRowsCount, "rows removed :", len(removed.DeletedRows), "read")
    ```

=== "Rust"

    ```rust title="Remove by query, with the rows" linenums="1"
    let removed = g.sys.db.remove_by_query(
        RemoveByQuery::new("mysql_8", "inventory", "customers")
            .find(json!({
                "first_name": "Bob",
            }))
            .return_data(true),
    )?;
    g.logger.log(format!("{} rows removed : {} read", removed.deleted_rows_count, removed.deleted_rows.len()));
    ```

=== "Java"

    ```java title="Remove by query, with the rows" linenums="1"
    var removed = g.sys.db.removeByQuery(new RemoveByQuery("mysql_8", "inventory", "customers")
        .find(Map.of(
            "first_name", "Bob"
        ))
        .returnData(true));
    g.logger.log(removed.getDeletedRowsCount() + " rows removed : " + removed.getDeletedRows().size() + " read");
    ```

=== "Kotlin"

    ```kotlin title="Remove by query, with the rows" linenums="1"
    val removed = g.sys.db.removeByQuery(
        RemoveByQuery("mysql_8", "inventory", "customers")
            .find(mapOf(
                "first_name" to "Bob",
            ))
            .returnData(true),
    )
    g.logger.log("${removed.deletedRowsCount} rows removed : ${removed.deletedRows.size} read")
    ```

## removeByQuery with headers

=== "TypeScript"

    ```typescript title="Remove by query with headers" linenums="1"
    let updateById = await g.sys.db.removeByQuery({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "first_name": "Bob"
        },
        headers: {
            "x-am-response-case": "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        },
    });
    ```

=== "Python"

    ```python title="Remove by query with headers" linenums="1"
    update_by_id = await g.sys.db.remove_by_query(
        'mysql_8', 'inventory', 'customers',
        find={
            'first_name': 'Bob',
        },
        headers={
            'x-am-response-case': 'capitalCase',  # noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        },
    )
    ```

=== "PHP"

    ```php title="Remove by query with headers" linenums="1"
    $updateById = $g->sys->db->removeByQuery(
        'mysql_8', 'inventory', 'customers',
        find: [
            'first_name' => 'Bob',
        ],
        headers: [
            'x-am-response-case' => 'capitalCase', // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        ],
    );
    ```

=== "C#"

    ```csharp title="Remove by query with headers" linenums="1"
    var updateById = await g.Sys.Db.RemoveByQuery(new RemoveByQuery("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["first_name"] = "Bob",
        },
        Headers = new JsonObject
        {
            ["x-am-response-case"] = "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        },
    });
    ```

=== "Go"

    ```go title="Remove by query with headers" linenums="1"
    updateById, err := g.Sys.Db.RemoveByQuery(am.RemoveByQuery{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"first_name": "Bob",
    	},
    	Headers: am.M{
    		"x-am-response-case": "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="Remove by query with headers" linenums="1"
    let update_by_id = g.sys.db.remove_by_query(
        RemoveByQuery::new("mysql_8", "inventory", "customers")
            .find(json!({
                "first_name": "Bob",
            }))
            .headers(json!({
                "x-am-response-case": "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
            })),
    )?;
    ```

=== "Java"

    ```java title="Remove by query with headers" linenums="1"
    var updateById = g.sys.db.removeByQuery(new RemoveByQuery("mysql_8", "inventory", "customers")
        .find(Map.of(
            "first_name", "Bob"
        ))
        .headers(Map.of(
            "x-am-response-case", "capitalCase" // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        )));
    ```

=== "Kotlin"

    ```kotlin title="Remove by query with headers" linenums="1"
    val updateById = g.sys.db.removeByQuery(
        RemoveByQuery("mysql_8", "inventory", "customers")
            .find(mapOf(
                "first_name" to "Bob",
            ))
            .headers(mapOf(
                "x-am-response-case" to "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
            )),
    )
    ```

## $lt removeByQuery

=== "TypeScript"

    ```typescript title="$lt Remove by query" linenums="1"
    let updateById = await g.sys.db.removeByQuery({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            customer_id: {
                "$lt": 2
            }
        }
    });
    ```

=== "Python"

    ```python title="$lt Remove by query" linenums="1"
    update_by_id = await g.sys.db.remove_by_query(
        'mysql_8', 'inventory', 'customers',
        find={
            'customer_id': {
                '$lt': 2,
            },
        },
    )
    ```

=== "PHP"

    ```php title="$lt Remove by query" linenums="1"
    $updateById = $g->sys->db->removeByQuery(
        'mysql_8', 'inventory', 'customers',
        find: [
            'customer_id' => [
                '$lt' => 2,
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="$lt Remove by query" linenums="1"
    var updateById = await g.Sys.Db.RemoveByQuery(new RemoveByQuery("mysql_8", "inventory", "customers")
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

    ```go title="$lt Remove by query" linenums="1"
    updateById, err := g.Sys.Db.RemoveByQuery(am.RemoveByQuery{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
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

    ```rust title="$lt Remove by query" linenums="1"
    let update_by_id = g.sys.db.remove_by_query(
        RemoveByQuery::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$lt": 2,
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="$lt Remove by query" linenums="1"
    var updateById = g.sys.db.removeByQuery(new RemoveByQuery("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$lt", 2
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="$lt Remove by query" linenums="1"
    val updateById = g.sys.db.removeByQuery(
        RemoveByQuery("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$lt" to 2,
                ),
            )),
    )
    ```

## $lte removeByQuery

=== "TypeScript"

    ```typescript title="$lte Remove by query" linenums="1"
    let updateById = await g.sys.db.removeByQuery({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            customer_id: {
                "$lte": 2
            }
        }
    });
    ```

=== "Python"

    ```python title="$lte Remove by query" linenums="1"
    update_by_id = await g.sys.db.remove_by_query(
        'mysql_8', 'inventory', 'customers',
        find={
            'customer_id': {
                '$lte': 2,
            },
        },
    )
    ```

=== "PHP"

    ```php title="$lte Remove by query" linenums="1"
    $updateById = $g->sys->db->removeByQuery(
        'mysql_8', 'inventory', 'customers',
        find: [
            'customer_id' => [
                '$lte' => 2,
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="$lte Remove by query" linenums="1"
    var updateById = await g.Sys.Db.RemoveByQuery(new RemoveByQuery("mysql_8", "inventory", "customers")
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

    ```go title="$lte Remove by query" linenums="1"
    updateById, err := g.Sys.Db.RemoveByQuery(am.RemoveByQuery{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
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

    ```rust title="$lte Remove by query" linenums="1"
    let update_by_id = g.sys.db.remove_by_query(
        RemoveByQuery::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$lte": 2,
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="$lte Remove by query" linenums="1"
    var updateById = g.sys.db.removeByQuery(new RemoveByQuery("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$lte", 2
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="$lte Remove by query" linenums="1"
    val updateById = g.sys.db.removeByQuery(
        RemoveByQuery("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$lte" to 2,
                ),
            )),
    )
    ```

## $gt removeByQuery

=== "TypeScript"

    ```typescript title="$gt Remove by query" linenums="1"
    let updateById = await g.sys.db.removeByQuery({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            customer_id: {
                "$gt": 2
            }
        }
    });
    ```

=== "Python"

    ```python title="$gt Remove by query" linenums="1"
    update_by_id = await g.sys.db.remove_by_query(
        'mysql_8', 'inventory', 'customers',
        find={
            'customer_id': {
                '$gt': 2,
            },
        },
    )
    ```

=== "PHP"

    ```php title="$gt Remove by query" linenums="1"
    $updateById = $g->sys->db->removeByQuery(
        'mysql_8', 'inventory', 'customers',
        find: [
            'customer_id' => [
                '$gt' => 2,
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="$gt Remove by query" linenums="1"
    var updateById = await g.Sys.Db.RemoveByQuery(new RemoveByQuery("mysql_8", "inventory", "customers")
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

    ```go title="$gt Remove by query" linenums="1"
    updateById, err := g.Sys.Db.RemoveByQuery(am.RemoveByQuery{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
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

    ```rust title="$gt Remove by query" linenums="1"
    let update_by_id = g.sys.db.remove_by_query(
        RemoveByQuery::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$gt": 2,
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="$gt Remove by query" linenums="1"
    var updateById = g.sys.db.removeByQuery(new RemoveByQuery("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$gt", 2
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="$gt Remove by query" linenums="1"
    val updateById = g.sys.db.removeByQuery(
        RemoveByQuery("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$gt" to 2,
                ),
            )),
    )
    ```

## $gte removeByQuery

=== "TypeScript"

    ```typescript title="$gte Remove by query" linenums="1"
    let updateById = await g.sys.db.removeByQuery({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            customer_id: {
                "$gte": 2
            }
        }
    });
    ```

=== "Python"

    ```python title="$gte Remove by query" linenums="1"
    update_by_id = await g.sys.db.remove_by_query(
        'mysql_8', 'inventory', 'customers',
        find={
            'customer_id': {
                '$gte': 2,
            },
        },
    )
    ```

=== "PHP"

    ```php title="$gte Remove by query" linenums="1"
    $updateById = $g->sys->db->removeByQuery(
        'mysql_8', 'inventory', 'customers',
        find: [
            'customer_id' => [
                '$gte' => 2,
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="$gte Remove by query" linenums="1"
    var updateById = await g.Sys.Db.RemoveByQuery(new RemoveByQuery("mysql_8", "inventory", "customers")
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

    ```go title="$gte Remove by query" linenums="1"
    updateById, err := g.Sys.Db.RemoveByQuery(am.RemoveByQuery{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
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

    ```rust title="$gte Remove by query" linenums="1"
    let update_by_id = g.sys.db.remove_by_query(
        RemoveByQuery::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$gte": 2,
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="$gte Remove by query" linenums="1"
    var updateById = g.sys.db.removeByQuery(new RemoveByQuery("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$gte", 2
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="$gte Remove by query" linenums="1"
    val updateById = g.sys.db.removeByQuery(
        RemoveByQuery("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$gte" to 2,
                ),
            )),
    )
    ```

## $eq removeByQuery

=== "TypeScript"

    ```typescript title="$eq Remove by query" linenums="1"
    let updateById = await g.sys.db.removeByQuery({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            customer_id: {
                "$eq": 2
            }
        }
    });
    ```

=== "Python"

    ```python title="$eq Remove by query" linenums="1"
    update_by_id = await g.sys.db.remove_by_query(
        'mysql_8', 'inventory', 'customers',
        find={
            'customer_id': {
                '$eq': 2,
            },
        },
    )
    ```

=== "PHP"

    ```php title="$eq Remove by query" linenums="1"
    $updateById = $g->sys->db->removeByQuery(
        'mysql_8', 'inventory', 'customers',
        find: [
            'customer_id' => [
                '$eq' => 2,
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="$eq Remove by query" linenums="1"
    var updateById = await g.Sys.Db.RemoveByQuery(new RemoveByQuery("mysql_8", "inventory", "customers")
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

    ```go title="$eq Remove by query" linenums="1"
    updateById, err := g.Sys.Db.RemoveByQuery(am.RemoveByQuery{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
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

    ```rust title="$eq Remove by query" linenums="1"
    let update_by_id = g.sys.db.remove_by_query(
        RemoveByQuery::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$eq": 2,
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="$eq Remove by query" linenums="1"
    var updateById = g.sys.db.removeByQuery(new RemoveByQuery("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$eq", 2
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="$eq Remove by query" linenums="1"
    val updateById = g.sys.db.removeByQuery(
        RemoveByQuery("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$eq" to 2,
                ),
            )),
    )
    ```

## $ne removeByQuery

=== "TypeScript"

    ```typescript title="$ne Remove by query" linenums="1"
    let updateById = await g.sys.db.removeByQuery({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            customer_id: {
                "$ne": 2
            }
        }
    });
    ```

=== "Python"

    ```python title="$ne Remove by query" linenums="1"
    update_by_id = await g.sys.db.remove_by_query(
        'mysql_8', 'inventory', 'customers',
        find={
            'customer_id': {
                '$ne': 2,
            },
        },
    )
    ```

=== "PHP"

    ```php title="$ne Remove by query" linenums="1"
    $updateById = $g->sys->db->removeByQuery(
        'mysql_8', 'inventory', 'customers',
        find: [
            'customer_id' => [
                '$ne' => 2,
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="$ne Remove by query" linenums="1"
    var updateById = await g.Sys.Db.RemoveByQuery(new RemoveByQuery("mysql_8", "inventory", "customers")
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

    ```go title="$ne Remove by query" linenums="1"
    updateById, err := g.Sys.Db.RemoveByQuery(am.RemoveByQuery{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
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

    ```rust title="$ne Remove by query" linenums="1"
    let update_by_id = g.sys.db.remove_by_query(
        RemoveByQuery::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$ne": 2,
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="$ne Remove by query" linenums="1"
    var updateById = g.sys.db.removeByQuery(new RemoveByQuery("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$ne", 2
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="$ne Remove by query" linenums="1"
    val updateById = g.sys.db.removeByQuery(
        RemoveByQuery("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$ne" to 2,
                ),
            )),
    )
    ```

## $not removeByQuery

=== "TypeScript"

    ```typescript title="$not Remove by query" linenums="1"
    let updateById = await g.sys.db.removeByQuery({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            customer_id: {
                "$not": {
                    "$in": [1, 2, 3, 4]
                }
            }
        }
    });
    ```

=== "Python"

    ```python title="$not Remove by query" linenums="1"
    update_by_id = await g.sys.db.remove_by_query(
        'mysql_8', 'inventory', 'customers',
        find={
            'customer_id': {
                '$not': {
                    '$in': [1, 2, 3, 4],
                },
            },
        },
    )
    ```

=== "PHP"

    ```php title="$not Remove by query" linenums="1"
    $updateById = $g->sys->db->removeByQuery(
        'mysql_8', 'inventory', 'customers',
        find: [
            'customer_id' => [
                '$not' => [
                    '$in' => [1, 2, 3, 4],
                ],
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="$not Remove by query" linenums="1"
    var updateById = await g.Sys.Db.RemoveByQuery(new RemoveByQuery("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["customer_id"] = new JsonObject
            {
                ["$not"] = new JsonObject
                {
                    ["$in"] = new JsonArray { 1, 2, 3, 4 },
                },
            },
        },
    });
    ```

=== "Go"

    ```go title="$not Remove by query" linenums="1"
    updateById, err := g.Sys.Db.RemoveByQuery(am.RemoveByQuery{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"customer_id": am.M{
    			"$not": am.M{
    				"$in": []any{1, 2, 3, 4},
    			},
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$not Remove by query" linenums="1"
    let update_by_id = g.sys.db.remove_by_query(
        RemoveByQuery::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$not": {
                        "$in": [1, 2, 3, 4],
                    },
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="$not Remove by query" linenums="1"
    var updateById = g.sys.db.removeByQuery(new RemoveByQuery("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$not", Map.of(
                    "$in", List.of(1, 2, 3, 4)
                )
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="$not Remove by query" linenums="1"
    val updateById = g.sys.db.removeByQuery(
        RemoveByQuery("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$not" to mapOf(
                        "\$in" to listOf(1, 2, 3, 4),
                    ),
                ),
            )),
    )
    ```

## $and removeByQuery

=== "TypeScript"

    ```typescript title="$and Remove by query" linenums="1"
    let updateById = await g.sys.db.removeByQuery({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "$and": [
                {
                    "customer_id": 2
                },
                {
                    "pincode": 7171
                }
            ]
        }
    });
    ```

=== "Python"

    ```python title="$and Remove by query" linenums="1"
    update_by_id = await g.sys.db.remove_by_query(
        'mysql_8', 'inventory', 'customers',
        find={
            '$and': [
                {
                    'customer_id': 2,
                },
                {
                    'pincode': 7171,
                },
            ],
        },
    )
    ```

=== "PHP"

    ```php title="$and Remove by query" linenums="1"
    $updateById = $g->sys->db->removeByQuery(
        'mysql_8', 'inventory', 'customers',
        find: [
            '$and' => [
                [
                    'customer_id' => 2,
                ],
                [
                    'pincode' => 7171,
                ],
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="$and Remove by query" linenums="1"
    var updateById = await g.Sys.Db.RemoveByQuery(new RemoveByQuery("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["$and"] = new JsonArray
            {
                new JsonObject
                {
                    ["customer_id"] = 2,
                },
                new JsonObject
                {
                    ["pincode"] = 7171,
                },
            },
        },
    });
    ```

=== "Go"

    ```go title="$and Remove by query" linenums="1"
    updateById, err := g.Sys.Db.RemoveByQuery(am.RemoveByQuery{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"$and": []any{
    			am.M{
    				"customer_id": 2,
    			},
    			am.M{
    				"pincode": 7171,
    			},
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$and Remove by query" linenums="1"
    let update_by_id = g.sys.db.remove_by_query(
        RemoveByQuery::new("mysql_8", "inventory", "customers")
            .find(json!({
                "$and": [
                    {
                        "customer_id": 2,
                    },
                    {
                        "pincode": 7171,
                    },
                ],
            })),
    )?;
    ```

=== "Java"

    ```java title="$and Remove by query" linenums="1"
    var updateById = g.sys.db.removeByQuery(new RemoveByQuery("mysql_8", "inventory", "customers")
        .find(Map.of(
            "$and", List.of(
                Map.of(
                    "customer_id", 2
                ),
                Map.of(
                    "pincode", 7171
                )
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="$and Remove by query" linenums="1"
    val updateById = g.sys.db.removeByQuery(
        RemoveByQuery("mysql_8", "inventory", "customers")
            .find(mapOf(
                "\$and" to listOf(
                    mapOf(
                        "customer_id" to 2,
                    ),
                    mapOf(
                        "pincode" to 7171,
                    ),
                ),
            )),
    )
    ```

## $or removeByQuery

=== "TypeScript"

    ```typescript title="$or Remove by query" linenums="1"
    let updateById = await g.sys.db.removeByQuery({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "$or": [
                {
                    "customer_id": 2
                },
                {
                    "pincode": 7171
                }
            ]
        }
    });
    ```

=== "Python"

    ```python title="$or Remove by query" linenums="1"
    update_by_id = await g.sys.db.remove_by_query(
        'mysql_8', 'inventory', 'customers',
        find={
            '$or': [
                {
                    'customer_id': 2,
                },
                {
                    'pincode': 7171,
                },
            ],
        },
    )
    ```

=== "PHP"

    ```php title="$or Remove by query" linenums="1"
    $updateById = $g->sys->db->removeByQuery(
        'mysql_8', 'inventory', 'customers',
        find: [
            '$or' => [
                [
                    'customer_id' => 2,
                ],
                [
                    'pincode' => 7171,
                ],
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="$or Remove by query" linenums="1"
    var updateById = await g.Sys.Db.RemoveByQuery(new RemoveByQuery("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["$or"] = new JsonArray
            {
                new JsonObject
                {
                    ["customer_id"] = 2,
                },
                new JsonObject
                {
                    ["pincode"] = 7171,
                },
            },
        },
    });
    ```

=== "Go"

    ```go title="$or Remove by query" linenums="1"
    updateById, err := g.Sys.Db.RemoveByQuery(am.RemoveByQuery{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"$or": []any{
    			am.M{
    				"customer_id": 2,
    			},
    			am.M{
    				"pincode": 7171,
    			},
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$or Remove by query" linenums="1"
    let update_by_id = g.sys.db.remove_by_query(
        RemoveByQuery::new("mysql_8", "inventory", "customers")
            .find(json!({
                "$or": [
                    {
                        "customer_id": 2,
                    },
                    {
                        "pincode": 7171,
                    },
                ],
            })),
    )?;
    ```

=== "Java"

    ```java title="$or Remove by query" linenums="1"
    var updateById = g.sys.db.removeByQuery(new RemoveByQuery("mysql_8", "inventory", "customers")
        .find(Map.of(
            "$or", List.of(
                Map.of(
                    "customer_id", 2
                ),
                Map.of(
                    "pincode", 7171
                )
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="$or Remove by query" linenums="1"
    val updateById = g.sys.db.removeByQuery(
        RemoveByQuery("mysql_8", "inventory", "customers")
            .find(mapOf(
                "\$or" to listOf(
                    mapOf(
                        "customer_id" to 2,
                    ),
                    mapOf(
                        "pincode" to 7171,
                    ),
                ),
            )),
    )
    ```

## $in removeByQuery

=== "TypeScript"

    ```typescript title="$in Remove by query" linenums="1"
    let updateById = await g.sys.db.removeByQuery({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "customer_id": {
                "$in": [1, 2]
            }
        }
    });
    ```

=== "Python"

    ```python title="$in Remove by query" linenums="1"
    update_by_id = await g.sys.db.remove_by_query(
        'mysql_8', 'inventory', 'customers',
        find={
            'customer_id': {
                '$in': [1, 2],
            },
        },
    )
    ```

=== "PHP"

    ```php title="$in Remove by query" linenums="1"
    $updateById = $g->sys->db->removeByQuery(
        'mysql_8', 'inventory', 'customers',
        find: [
            'customer_id' => [
                '$in' => [1, 2],
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="$in Remove by query" linenums="1"
    var updateById = await g.Sys.Db.RemoveByQuery(new RemoveByQuery("mysql_8", "inventory", "customers")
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

    ```go title="$in Remove by query" linenums="1"
    updateById, err := g.Sys.Db.RemoveByQuery(am.RemoveByQuery{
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

    ```rust title="$in Remove by query" linenums="1"
    let update_by_id = g.sys.db.remove_by_query(
        RemoveByQuery::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$in": [1, 2],
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="$in Remove by query" linenums="1"
    var updateById = g.sys.db.removeByQuery(new RemoveByQuery("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$in", List.of(1, 2)
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="$in Remove by query" linenums="1"
    val updateById = g.sys.db.removeByQuery(
        RemoveByQuery("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$in" to listOf(1, 2),
                ),
            )),
    )
    ```

## $nin removeByQuery

=== "TypeScript"

    ```typescript title="$nin Remove by query" linenums="1"
    let updateById = await g.sys.db.removeByQuery({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "customer_id": {
                "$nin": [1, 2]
            }
        }
    });
    ```

=== "Python"

    ```python title="$nin Remove by query" linenums="1"
    update_by_id = await g.sys.db.remove_by_query(
        'mysql_8', 'inventory', 'customers',
        find={
            'customer_id': {
                '$nin': [1, 2],
            },
        },
    )
    ```

=== "PHP"

    ```php title="$nin Remove by query" linenums="1"
    $updateById = $g->sys->db->removeByQuery(
        'mysql_8', 'inventory', 'customers',
        find: [
            'customer_id' => [
                '$nin' => [1, 2],
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="$nin Remove by query" linenums="1"
    var updateById = await g.Sys.Db.RemoveByQuery(new RemoveByQuery("mysql_8", "inventory", "customers")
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

    ```go title="$nin Remove by query" linenums="1"
    updateById, err := g.Sys.Db.RemoveByQuery(am.RemoveByQuery{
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

    ```rust title="$nin Remove by query" linenums="1"
    let update_by_id = g.sys.db.remove_by_query(
        RemoveByQuery::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$nin": [1, 2],
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="$nin Remove by query" linenums="1"
    var updateById = g.sys.db.removeByQuery(new RemoveByQuery("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$nin", List.of(1, 2)
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="$nin Remove by query" linenums="1"
    val updateById = g.sys.db.removeByQuery(
        RemoveByQuery("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$nin" to listOf(1, 2),
                ),
            )),
    )
    ```

## $like removeByQuery

=== "TypeScript"

    ```typescript title="$nin Remove by query" linenums="1"
    let updateById = await g.sys.db.removeByQuery({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "first_name": {
                "$like": "Bob%"
            }
        }
    });
    ```

=== "Python"

    ```python title="$nin Remove by query" linenums="1"
    update_by_id = await g.sys.db.remove_by_query(
        'mysql_8', 'inventory', 'customers',
        find={
            'first_name': {
                '$like': 'Bob%',
            },
        },
    )
    ```

=== "PHP"

    ```php title="$nin Remove by query" linenums="1"
    $updateById = $g->sys->db->removeByQuery(
        'mysql_8', 'inventory', 'customers',
        find: [
            'first_name' => [
                '$like' => 'Bob%',
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="$nin Remove by query" linenums="1"
    var updateById = await g.Sys.Db.RemoveByQuery(new RemoveByQuery("mysql_8", "inventory", "customers")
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

    ```go title="$nin Remove by query" linenums="1"
    updateById, err := g.Sys.Db.RemoveByQuery(am.RemoveByQuery{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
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

    ```rust title="$nin Remove by query" linenums="1"
    let update_by_id = g.sys.db.remove_by_query(
        RemoveByQuery::new("mysql_8", "inventory", "customers")
            .find(json!({
                "first_name": {
                    "$like": "Bob%",
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="$nin Remove by query" linenums="1"
    var updateById = g.sys.db.removeByQuery(new RemoveByQuery("mysql_8", "inventory", "customers")
        .find(Map.of(
            "first_name", Map.of(
                "$like", "Bob%"
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="$nin Remove by query" linenums="1"
    val updateById = g.sys.db.removeByQuery(
        RemoveByQuery("mysql_8", "inventory", "customers")
            .find(mapOf(
                "first_name" to mapOf(
                    "\$like" to "Bob%",
                ),
            )),
    )
    ```

## MongoDB $in operator in nested find

=== "TypeScript"

    ```typescript title="$in operator in nested find" linenums="1"
    let updateById = await g.sys.db.removeByQuery({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "eventListeners.versions.name": {
                "$in": [
                    "Original",
                    "1"
                ]
            }
        }
    });
    ```

=== "Python"

    ```python title="$in operator in nested find" linenums="1"
    update_by_id = await g.sys.db.remove_by_query(
        'mysql_8', 'inventory', 'customers',
        find={
            'eventListeners.versions.name': {
                '$in': [
                    'Original',
                    '1',
                ],
            },
        },
    )
    ```

=== "PHP"

    ```php title="$in operator in nested find" linenums="1"
    $updateById = $g->sys->db->removeByQuery(
        'mysql_8', 'inventory', 'customers',
        find: [
            'eventListeners.versions.name' => [
                '$in' => [
                    'Original',
                    '1',
                ],
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="$in operator in nested find" linenums="1"
    var updateById = await g.Sys.Db.RemoveByQuery(new RemoveByQuery("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["eventListeners.versions.name"] = new JsonObject
            {
                ["$in"] = new JsonArray
                {
                    "Original",
                    "1",
                },
            },
        },
    });
    ```

=== "Go"

    ```go title="$in operator in nested find" linenums="1"
    updateById, err := g.Sys.Db.RemoveByQuery(am.RemoveByQuery{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"eventListeners.versions.name": am.M{
    			"$in": []string{
    				"Original",
    				"1",
    			},
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$in operator in nested find" linenums="1"
    let update_by_id = g.sys.db.remove_by_query(
        RemoveByQuery::new("mysql_8", "inventory", "customers")
            .find(json!({
                "eventListeners.versions.name": {
                    "$in": [
                        "Original",
                        "1",
                    ],
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="$in operator in nested find" linenums="1"
    var updateById = g.sys.db.removeByQuery(new RemoveByQuery("mysql_8", "inventory", "customers")
        .find(Map.of(
            "eventListeners.versions.name", Map.of(
                "$in", List.of(
                    "Original",
                    "1"
                )
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="$in operator in nested find" linenums="1"
    val updateById = g.sys.db.removeByQuery(
        RemoveByQuery("mysql_8", "inventory", "customers")
            .find(mapOf(
                "eventListeners.versions.name" to mapOf(
                    "\$in" to listOf(
                        "Original",
                        "1",
                    ),
                ),
            )),
    )
    ```

## MongoDB $nin operator in nested find

=== "TypeScript"

    ```typescript title="$nin operator in nested find" linenums="1"
    let updateById = await g.sys.db.removeByQuery({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "eventListeners.versions.name": {
                "$nin": [
                    "Original",
                    "1"
                ]
            }
        }
    });
    ```

=== "Python"

    ```python title="$nin operator in nested find" linenums="1"
    update_by_id = await g.sys.db.remove_by_query(
        'mysql_8', 'inventory', 'customers',
        find={
            'eventListeners.versions.name': {
                '$nin': [
                    'Original',
                    '1',
                ],
            },
        },
    )
    ```

=== "PHP"

    ```php title="$nin operator in nested find" linenums="1"
    $updateById = $g->sys->db->removeByQuery(
        'mysql_8', 'inventory', 'customers',
        find: [
            'eventListeners.versions.name' => [
                '$nin' => [
                    'Original',
                    '1',
                ],
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="$nin operator in nested find" linenums="1"
    var updateById = await g.Sys.Db.RemoveByQuery(new RemoveByQuery("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["eventListeners.versions.name"] = new JsonObject
            {
                ["$nin"] = new JsonArray
                {
                    "Original",
                    "1",
                },
            },
        },
    });
    ```

=== "Go"

    ```go title="$nin operator in nested find" linenums="1"
    updateById, err := g.Sys.Db.RemoveByQuery(am.RemoveByQuery{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"eventListeners.versions.name": am.M{
    			"$nin": []string{
    				"Original",
    				"1",
    			},
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$nin operator in nested find" linenums="1"
    let update_by_id = g.sys.db.remove_by_query(
        RemoveByQuery::new("mysql_8", "inventory", "customers")
            .find(json!({
                "eventListeners.versions.name": {
                    "$nin": [
                        "Original",
                        "1",
                    ],
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="$nin operator in nested find" linenums="1"
    var updateById = g.sys.db.removeByQuery(new RemoveByQuery("mysql_8", "inventory", "customers")
        .find(Map.of(
            "eventListeners.versions.name", Map.of(
                "$nin", List.of(
                    "Original",
                    "1"
                )
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="$nin operator in nested find" linenums="1"
    val updateById = g.sys.db.removeByQuery(
        RemoveByQuery("mysql_8", "inventory", "customers")
            .find(mapOf(
                "eventListeners.versions.name" to mapOf(
                    "\$nin" to listOf(
                        "Original",
                        "1",
                    ),
                ),
            )),
    )
    ```

## MongoDB $and operator in nested find

=== "TypeScript"

    ```typescript title="$and operator in nested find" linenums="1"
    let updateById = await g.sys.db.removeByQuery({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "$and": [
                {
                    "eventListeners.versions.name": "Original"
                },
                {
                    "eventListeners.versions.version": "-1"
                }
            ]
        }
    });
    ```

=== "Python"

    ```python title="$and operator in nested find" linenums="1"
    update_by_id = await g.sys.db.remove_by_query(
        'mysql_8', 'inventory', 'customers',
        find={
            '$and': [
                {
                    'eventListeners.versions.name': 'Original',
                },
                {
                    'eventListeners.versions.version': '-1',
                },
            ],
        },
    )
    ```

=== "PHP"

    ```php title="$and operator in nested find" linenums="1"
    $updateById = $g->sys->db->removeByQuery(
        'mysql_8', 'inventory', 'customers',
        find: [
            '$and' => [
                [
                    'eventListeners.versions.name' => 'Original',
                ],
                [
                    'eventListeners.versions.version' => '-1',
                ],
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="$and operator in nested find" linenums="1"
    var updateById = await g.Sys.Db.RemoveByQuery(new RemoveByQuery("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["$and"] = new JsonArray
            {
                new JsonObject
                {
                    ["eventListeners.versions.name"] = "Original",
                },
                new JsonObject
                {
                    ["eventListeners.versions.version"] = "-1",
                },
            },
        },
    });
    ```

=== "Go"

    ```go title="$and operator in nested find" linenums="1"
    updateById, err := g.Sys.Db.RemoveByQuery(am.RemoveByQuery{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"$and": []any{
    			am.M{
    				"eventListeners.versions.name": "Original",
    			},
    			am.M{
    				"eventListeners.versions.version": "-1",
    			},
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$and operator in nested find" linenums="1"
    let update_by_id = g.sys.db.remove_by_query(
        RemoveByQuery::new("mysql_8", "inventory", "customers")
            .find(json!({
                "$and": [
                    {
                        "eventListeners.versions.name": "Original",
                    },
                    {
                        "eventListeners.versions.version": "-1",
                    },
                ],
            })),
    )?;
    ```

=== "Java"

    ```java title="$and operator in nested find" linenums="1"
    var updateById = g.sys.db.removeByQuery(new RemoveByQuery("mysql_8", "inventory", "customers")
        .find(Map.of(
            "$and", List.of(
                Map.of(
                    "eventListeners.versions.name", "Original"
                ),
                Map.of(
                    "eventListeners.versions.version", "-1"
                )
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="$and operator in nested find" linenums="1"
    val updateById = g.sys.db.removeByQuery(
        RemoveByQuery("mysql_8", "inventory", "customers")
            .find(mapOf(
                "\$and" to listOf(
                    mapOf(
                        "eventListeners.versions.name" to "Original",
                    ),
                    mapOf(
                        "eventListeners.versions.version" to "-1",
                    ),
                ),
            )),
    )
    ```

## MongoDB $or operator in nested find

=== "TypeScript"

    ```typescript title="$or operator in nested find" linenums="1"
    let updateById = await g.sys.db.removeByQuery({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "$or": [
                {
                    "eventListeners.versions.name": "Original"
                },
                {
                    "eventListeners.versions.version": "-1"
                }
            ]
        }
    });
    ```

=== "Python"

    ```python title="$or operator in nested find" linenums="1"
    update_by_id = await g.sys.db.remove_by_query(
        'mysql_8', 'inventory', 'customers',
        find={
            '$or': [
                {
                    'eventListeners.versions.name': 'Original',
                },
                {
                    'eventListeners.versions.version': '-1',
                },
            ],
        },
    )
    ```

=== "PHP"

    ```php title="$or operator in nested find" linenums="1"
    $updateById = $g->sys->db->removeByQuery(
        'mysql_8', 'inventory', 'customers',
        find: [
            '$or' => [
                [
                    'eventListeners.versions.name' => 'Original',
                ],
                [
                    'eventListeners.versions.version' => '-1',
                ],
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="$or operator in nested find" linenums="1"
    var updateById = await g.Sys.Db.RemoveByQuery(new RemoveByQuery("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["$or"] = new JsonArray
            {
                new JsonObject
                {
                    ["eventListeners.versions.name"] = "Original",
                },
                new JsonObject
                {
                    ["eventListeners.versions.version"] = "-1",
                },
            },
        },
    });
    ```

=== "Go"

    ```go title="$or operator in nested find" linenums="1"
    updateById, err := g.Sys.Db.RemoveByQuery(am.RemoveByQuery{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"$or": []any{
    			am.M{
    				"eventListeners.versions.name": "Original",
    			},
    			am.M{
    				"eventListeners.versions.version": "-1",
    			},
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$or operator in nested find" linenums="1"
    let update_by_id = g.sys.db.remove_by_query(
        RemoveByQuery::new("mysql_8", "inventory", "customers")
            .find(json!({
                "$or": [
                    {
                        "eventListeners.versions.name": "Original",
                    },
                    {
                        "eventListeners.versions.version": "-1",
                    },
                ],
            })),
    )?;
    ```

=== "Java"

    ```java title="$or operator in nested find" linenums="1"
    var updateById = g.sys.db.removeByQuery(new RemoveByQuery("mysql_8", "inventory", "customers")
        .find(Map.of(
            "$or", List.of(
                Map.of(
                    "eventListeners.versions.name", "Original"
                ),
                Map.of(
                    "eventListeners.versions.version", "-1"
                )
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="$or operator in nested find" linenums="1"
    val updateById = g.sys.db.removeByQuery(
        RemoveByQuery("mysql_8", "inventory", "customers")
            .find(mapOf(
                "\$or" to listOf(
                    mapOf(
                        "eventListeners.versions.name" to "Original",
                    ),
                    mapOf(
                        "eventListeners.versions.version" to "-1",
                    ),
                ),
            )),
    )
    ```

## Structure

=== "TypeScript"

    ```typescript title="Remove by query" linenums="1"
    let updateById = await g.sys.db.removeByQuery({
        instance: "INSTANCE_NAME", database: 'DB_NAME', collection: "COLLECTION_NAME",
        find: {
            "COLUMN_NAME": "VALUE"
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

    ```python title="Remove by query" linenums="1"
    update_by_id = await g.sys.db.remove_by_query(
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

    ```php title="Remove by query" linenums="1"
    $updateById = $g->sys->db->removeByQuery(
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

    ```csharp title="Remove by query" linenums="1"
    var updateById = await g.Sys.Db.RemoveByQuery(new RemoveByQuery("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME")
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

    ```go title="Remove by query" linenums="1"
    updateById, err := g.Sys.Db.RemoveByQuery(am.RemoveByQuery{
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

    ```rust title="Remove by query" linenums="1"
    let update_by_id = g.sys.db.remove_by_query(
        RemoveByQuery::new("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME")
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

    ```java title="Remove by query" linenums="1"
    var updateById = g.sys.db.removeByQuery(new RemoveByQuery("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME")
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

    ```kotlin title="Remove by query" linenums="1"
    val updateById = g.sys.db.removeByQuery(
        RemoveByQuery("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME")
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

    ```typescript title="Remove customers of the tenant acme by query" linenums="1"
    let removeByQuery = await g.sys.db.removeByQuery({
        instance: "crm::acme", database: "crm", collection: "customers",
        find: {
            "first_name": "Bob"
        }
    });
    ```

=== "Python"

    ```python title="Remove customers of the tenant acme by query" linenums="1"
    remove_by_query = await g.sys.db.remove_by_query(
        'crm::acme', 'crm', 'customers',
        find={
            'first_name': 'Bob',
        },
    )
    ```

=== "PHP"

    ```php title="Remove customers of the tenant acme by query" linenums="1"
    $removeByQuery = $g->sys->db->removeByQuery(
        'crm::acme', 'crm', 'customers',
        find: [
            'first_name' => 'Bob',
        ],
    );
    ```

=== "C#"

    ```csharp title="Remove customers of the tenant acme by query" linenums="1"
    var removeByQuery = await g.Sys.Db.RemoveByQuery(new RemoveByQuery("crm::acme", "crm", "customers")
    {
        Find = new JsonObject
        {
            ["first_name"] = "Bob",
        },
    });
    ```

=== "Go"

    ```go title="Remove customers of the tenant acme by query" linenums="1"
    removeByQuery, err := g.Sys.Db.RemoveByQuery(am.RemoveByQuery{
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

    ```rust title="Remove customers of the tenant acme by query" linenums="1"
    let remove_by_query = g.sys.db.remove_by_query(
        RemoveByQuery::new("crm::acme", "crm", "customers")
            .find(json!({
                "first_name": "Bob",
            })),
    )?;
    ```

=== "Java"

    ```java title="Remove customers of the tenant acme by query" linenums="1"
    var removeByQuery = g.sys.db.removeByQuery(new RemoveByQuery("crm::acme", "crm", "customers")
        .find(Map.of(
            "first_name", "Bob"
        )));
    ```

=== "Kotlin"

    ```kotlin title="Remove customers of the tenant acme by query" linenums="1"
    val removeByQuery = g.sys.db.removeByQuery(
        RemoveByQuery("crm::acme", "crm", "customers")
            .find(mapOf(
                "first_name" to "Bob",
            )),
    )
    ```

<!-- --8<-- [end:body] -->

## Without a schema { #without-a-schema }

`g.sys.db.gen.removeByQueryGen` takes the same arguments and calls the [remove by query generated API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-remove-by-query-api.html#without-a-schema) : no schema, so the data is read and written as it is in the table, without the conversions, validations and defaults of the schema.

| Language | The call |
|---|---|
| TypeScript | `g.sys.db.gen.removeByQueryGen(…)` |
| Python | `g.sys.db.gen.remove_by_query_gen(…)` |
| PHP | `$g->sys->db->gen->removeByQueryGen(…)` |
| C#, Go | `g.Sys.Db.Gen.RemoveByQueryGen(…)` |
| Rust | `g.sys.db.remove_by_query_gen(RemoveByQuery::new(…))` |
| Java, Kotlin | `g.sys.db.gen.removeByQueryGen(…)` |

## Related

- [Remove by query API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-remove-by-query-api.html) · [Generated API from code](/v4/examples/sys/db/removeByQuery.html#without-a-schema) · [The global object g](/v4/docs/pre-defined-terms/global-object-g.html)
