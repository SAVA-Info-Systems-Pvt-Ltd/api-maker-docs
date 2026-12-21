---
title: "g.sys.db.updateMany: Update Many Rows"
description: Update multiple records in a collection based on specified criteria using API Maker's g.sys.db.updateMany method.
keywords: update, many, g.sys.db.updateMany, update many from code, code example, API Maker
---

# Update many rows from code

<!-- --8<-- [start:body] -->

`g.sys.db.updateMany` calls the [update many schema API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-update-many-api.html) of any table from your code, with the same headers and query parameters as over HTTP. It returns the data. The whole envelope (`success`, `statusCode`, `data`, `totalCount`, `errors`…) comes back when `true` is passed as the second argument in TypeScript, and through `full` in the other languages : `g.sys.db.full` (`g.Sys.Db.Full` in C# and Go, `$g->sys->db->full` in PHP).


## Simple update-many

=== "TypeScript"

    ```typescript title="Update many" linenums="1"
    let updateMany = await g.sys.db.updateMany({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "first_name": "Alice"
        },
        updateData: {
            "first_name": "MALLORY"
        }
    });
    ```

=== "Python"

    ```python title="Update many" linenums="1"
    update_many = await g.sys.db.update_many(
        'mysql_8', 'inventory', 'customers',
        find={
            'first_name': 'Alice',
        },
        update_data={
            'first_name': 'MALLORY',
        },
    )
    ```

=== "PHP"

    ```php title="Update many" linenums="1"
    $updateMany = $g->sys->db->updateMany(
        'mysql_8', 'inventory', 'customers',
        find: [
            'first_name' => 'Alice',
        ],
        updateData: [
            'first_name' => 'MALLORY',
        ],
    );
    ```

=== "C#"

    ```csharp title="Update many" linenums="1"
    var updateMany = await g.Sys.Db.UpdateMany(new UpdateMany("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["first_name"] = "Alice",
        },
        UpdateData = new JsonObject
        {
            ["first_name"] = "MALLORY",
        },
    });
    ```

=== "Go"

    ```go title="Update many" linenums="1"
    updateMany, err := g.Sys.Db.UpdateMany(am.UpdateMany{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"first_name": "Alice",
    	},
    	UpdateData: am.M{
    		"first_name": "MALLORY",
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="Update many" linenums="1"
    let update_many = g.sys.db.update_many(
        UpdateMany::new("mysql_8", "inventory", "customers")
            .find(json!({
                "first_name": "Alice",
            }))
            .update_data(json!({
                "first_name": "MALLORY",
            })),
    )?;
    ```

=== "Java"

    ```java title="Update many" linenums="1"
    var updateMany = g.sys.db.updateMany(new UpdateMany("mysql_8", "inventory", "customers")
        .find(Map.of(
            "first_name", "Alice"
        ))
        .updateData(Map.of(
            "first_name", "MALLORY"
        )));
    ```

=== "Kotlin"

    ```kotlin title="Update many" linenums="1"
    val updateMany = g.sys.db.updateMany(
        UpdateMany("mysql_8", "inventory", "customers")
            .find(mapOf(
                "first_name" to "Alice",
            ))
            .updateData(mapOf(
                "first_name" to "MALLORY",
            )),
    )
    ```

## The changed rows : returnData true

`updateMany` returns `{ updatedRowsCount }` : how many rows changed. With `returnData: true` it returns `updatedRows` too : the rows `find` matched, as they are after the update, also when the update changed the columns they were found by. They are read after the update : ask for them only when you use them.

=== "TypeScript"

    ```typescript title="Update many, with the rows" linenums="1"
    let updated = await g.sys.db.updateMany({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "first_name": "Bob"
        },
        updateData: {
            "last_name": "Lin"
        },
        returnData: true
    });
    g.logger.log(`${updated.updatedRowsCount} rows changed : ${updated.updatedRows?.length} read`);
    ```

=== "Python"

    ```python title="Update many, with the rows" linenums="1"
    updated = await g.sys.db.update_many(
        'mysql_8', 'inventory', 'customers',
        find={
            'first_name': 'Bob',
        },
        update_data={
            'last_name': 'Lin',
        },
        return_data=True,
    )
    g.logger.log(f"{updated.updated_rows_count} rows changed : {len(updated.updated_rows)} read")
    ```

=== "PHP"

    ```php title="Update many, with the rows" linenums="1"
    $updated = $g->sys->db->updateMany(
        'mysql_8', 'inventory', 'customers',
        find: [
            'first_name' => 'Bob',
        ],
        updateData: [
            'last_name' => 'Lin',
        ],
        returnData: true,
    );
    $g->logger->log("{$updated->updatedRowsCount} rows changed : " . count($updated->updatedRows) . " read");
    ```

=== "C#"

    ```csharp title="Update many, with the rows" linenums="1"
    var updated = await g.Sys.Db.UpdateMany(new UpdateMany("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["first_name"] = "Bob",
        },
        UpdateData = new JsonObject
        {
            ["last_name"] = "Lin",
        },
        ReturnData = true,
    });
    g.Logger.Log($"{updated.UpdatedRowsCount} rows changed : {updated.UpdatedRows.Count} read");
    ```

=== "Go"

    ```go title="Update many, with the rows" linenums="1"
    updated, err := g.Sys.Db.UpdateMany(am.UpdateMany{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"first_name": "Bob",
    	},
    	UpdateData: am.M{
    		"last_name": "Lin",
    	},
    	ReturnData: true,
    })
    if err != nil {
    	return nil, err
    }
    g.Logger.Log(updated.UpdatedRowsCount, "rows changed :", len(updated.UpdatedRows), "read")
    ```

=== "Rust"

    ```rust title="Update many, with the rows" linenums="1"
    let updated = g.sys.db.update_many(
        UpdateMany::new("mysql_8", "inventory", "customers")
            .find(json!({
                "first_name": "Bob",
            }))
            .update_data(json!({
                "last_name": "Lin",
            }))
            .return_data(true),
    )?;
    g.logger.log(format!("{} rows changed : {} read", updated.updated_rows_count, updated.updated_rows.len()));
    ```

=== "Java"

    ```java title="Update many, with the rows" linenums="1"
    var updated = g.sys.db.updateMany(new UpdateMany("mysql_8", "inventory", "customers")
        .find(Map.of(
            "first_name", "Bob"
        ))
        .updateData(Map.of(
            "last_name", "Lin"
        ))
        .returnData(true));
    g.logger.log(updated.getUpdatedRowsCount() + " rows changed : " + updated.getUpdatedRows().size() + " read");
    ```

=== "Kotlin"

    ```kotlin title="Update many, with the rows" linenums="1"
    val updated = g.sys.db.updateMany(
        UpdateMany("mysql_8", "inventory", "customers")
            .find(mapOf(
                "first_name" to "Bob",
            ))
            .updateData(mapOf(
                "last_name" to "Lin",
            ))
            .returnData(true),
    )
    g.logger.log("${updated.updatedRowsCount} rows changed : ${updated.updatedRows.size} read")
    ```

## update-many with header

=== "TypeScript"

    ```typescript title="Update many with header" linenums="1"
    let updateMany = await g.sys.db.updateMany({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "first_name": "Alice"
        },
        updateData: {
            "first_name": "MALLORY"
        },
        headers: {
            "x-am-response-case": "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        },
    });
    ```

=== "Python"

    ```python title="Update many with header" linenums="1"
    update_many = await g.sys.db.update_many(
        'mysql_8', 'inventory', 'customers',
        find={
            'first_name': 'Alice',
        },
        update_data={
            'first_name': 'MALLORY',
        },
        headers={
            'x-am-response-case': 'capitalCase',  # noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        },
    )
    ```

=== "PHP"

    ```php title="Update many with header" linenums="1"
    $updateMany = $g->sys->db->updateMany(
        'mysql_8', 'inventory', 'customers',
        find: [
            'first_name' => 'Alice',
        ],
        updateData: [
            'first_name' => 'MALLORY',
        ],
        headers: [
            'x-am-response-case' => 'capitalCase', // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        ],
    );
    ```

=== "C#"

    ```csharp title="Update many with header" linenums="1"
    var updateMany = await g.Sys.Db.UpdateMany(new UpdateMany("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["first_name"] = "Alice",
        },
        UpdateData = new JsonObject
        {
            ["first_name"] = "MALLORY",
        },
        Headers = new JsonObject
        {
            ["x-am-response-case"] = "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        },
    });
    ```

=== "Go"

    ```go title="Update many with header" linenums="1"
    updateMany, err := g.Sys.Db.UpdateMany(am.UpdateMany{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"first_name": "Alice",
    	},
    	UpdateData: am.M{
    		"first_name": "MALLORY",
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

    ```rust title="Update many with header" linenums="1"
    let update_many = g.sys.db.update_many(
        UpdateMany::new("mysql_8", "inventory", "customers")
            .find(json!({
                "first_name": "Alice",
            }))
            .update_data(json!({
                "first_name": "MALLORY",
            }))
            .headers(json!({
                "x-am-response-case": "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
            })),
    )?;
    ```

=== "Java"

    ```java title="Update many with header" linenums="1"
    var updateMany = g.sys.db.updateMany(new UpdateMany("mysql_8", "inventory", "customers")
        .find(Map.of(
            "first_name", "Alice"
        ))
        .updateData(Map.of(
            "first_name", "MALLORY"
        ))
        .headers(Map.of(
            "x-am-response-case", "capitalCase" // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        )));
    ```

=== "Kotlin"

    ```kotlin title="Update many with header" linenums="1"
    val updateMany = g.sys.db.updateMany(
        UpdateMany("mysql_8", "inventory", "customers")
            .find(mapOf(
                "first_name" to "Alice",
            ))
            .updateData(mapOf(
                "first_name" to "MALLORY",
            ))
            .headers(mapOf(
                "x-am-response-case" to "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
            )),
    )
    ```

## $in update-many

=== "TypeScript"

    ```typescript title="$in Update many" linenums="1"
    let updateMany = await g.sys.db.updateMany({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "customer_id": {
                "$in": [2, 3]
            }
        },
        updateData: {
            "first_name": "MALLORY"
        }
    });
    ```

=== "Python"

    ```python title="$in Update many" linenums="1"
    update_many = await g.sys.db.update_many(
        'mysql_8', 'inventory', 'customers',
        find={
            'customer_id': {
                '$in': [2, 3],
            },
        },
        update_data={
            'first_name': 'MALLORY',
        },
    )
    ```

=== "PHP"

    ```php title="$in Update many" linenums="1"
    $updateMany = $g->sys->db->updateMany(
        'mysql_8', 'inventory', 'customers',
        find: [
            'customer_id' => [
                '$in' => [2, 3],
            ],
        ],
        updateData: [
            'first_name' => 'MALLORY',
        ],
    );
    ```

=== "C#"

    ```csharp title="$in Update many" linenums="1"
    var updateMany = await g.Sys.Db.UpdateMany(new UpdateMany("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["customer_id"] = new JsonObject
            {
                ["$in"] = new JsonArray { 2, 3 },
            },
        },
        UpdateData = new JsonObject
        {
            ["first_name"] = "MALLORY",
        },
    });
    ```

=== "Go"

    ```go title="$in Update many" linenums="1"
    updateMany, err := g.Sys.Db.UpdateMany(am.UpdateMany{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"customer_id": am.M{
    			"$in": []any{2, 3},
    		},
    	},
    	UpdateData: am.M{
    		"first_name": "MALLORY",
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$in Update many" linenums="1"
    let update_many = g.sys.db.update_many(
        UpdateMany::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$in": [2, 3],
                },
            }))
            .update_data(json!({
                "first_name": "MALLORY",
            })),
    )?;
    ```

=== "Java"

    ```java title="$in Update many" linenums="1"
    var updateMany = g.sys.db.updateMany(new UpdateMany("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$in", List.of(2, 3)
            )
        ))
        .updateData(Map.of(
            "first_name", "MALLORY"
        )));
    ```

=== "Kotlin"

    ```kotlin title="$in Update many" linenums="1"
    val updateMany = g.sys.db.updateMany(
        UpdateMany("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$in" to listOf(2, 3),
                ),
            ))
            .updateData(mapOf(
                "first_name" to "MALLORY",
            )),
    )
    ```

## $nin update-many

=== "TypeScript"

    ```typescript title="$nin Update many" linenums="1"
    let updateMany = await g.sys.db.updateMany({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "customer_id": {
                "$nin": [2, 3]
            }
        },
        updateData: {
            "first_name": "MALLORY"
        }
    });
    ```

=== "Python"

    ```python title="$nin Update many" linenums="1"
    update_many = await g.sys.db.update_many(
        'mysql_8', 'inventory', 'customers',
        find={
            'customer_id': {
                '$nin': [2, 3],
            },
        },
        update_data={
            'first_name': 'MALLORY',
        },
    )
    ```

=== "PHP"

    ```php title="$nin Update many" linenums="1"
    $updateMany = $g->sys->db->updateMany(
        'mysql_8', 'inventory', 'customers',
        find: [
            'customer_id' => [
                '$nin' => [2, 3],
            ],
        ],
        updateData: [
            'first_name' => 'MALLORY',
        ],
    );
    ```

=== "C#"

    ```csharp title="$nin Update many" linenums="1"
    var updateMany = await g.Sys.Db.UpdateMany(new UpdateMany("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["customer_id"] = new JsonObject
            {
                ["$nin"] = new JsonArray { 2, 3 },
            },
        },
        UpdateData = new JsonObject
        {
            ["first_name"] = "MALLORY",
        },
    });
    ```

=== "Go"

    ```go title="$nin Update many" linenums="1"
    updateMany, err := g.Sys.Db.UpdateMany(am.UpdateMany{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"customer_id": am.M{
    			"$nin": []any{2, 3},
    		},
    	},
    	UpdateData: am.M{
    		"first_name": "MALLORY",
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$nin Update many" linenums="1"
    let update_many = g.sys.db.update_many(
        UpdateMany::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$nin": [2, 3],
                },
            }))
            .update_data(json!({
                "first_name": "MALLORY",
            })),
    )?;
    ```

=== "Java"

    ```java title="$nin Update many" linenums="1"
    var updateMany = g.sys.db.updateMany(new UpdateMany("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$nin", List.of(2, 3)
            )
        ))
        .updateData(Map.of(
            "first_name", "MALLORY"
        )));
    ```

=== "Kotlin"

    ```kotlin title="$nin Update many" linenums="1"
    val updateMany = g.sys.db.updateMany(
        UpdateMany("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$nin" to listOf(2, 3),
                ),
            ))
            .updateData(mapOf(
                "first_name" to "MALLORY",
            )),
    )
    ```

## $and update-many

=== "TypeScript"

    ```typescript title="$and Update many" linenums="1"
    let updateMany = await g.sys.db.updateMany({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            $and: [
                {
                    "first_name": "Alice"
                },
                {
                    "isActive": 1
                }
            ]
        },
        updateData: {
            "first_name": "MALLORY"
        }
    });
    ```

=== "Python"

    ```python title="$and Update many" linenums="1"
    update_many = await g.sys.db.update_many(
        'mysql_8', 'inventory', 'customers',
        find={
            '$and': [
                {
                    'first_name': 'Alice',
                },
                {
                    'isActive': 1,
                },
            ],
        },
        update_data={
            'first_name': 'MALLORY',
        },
    )
    ```

=== "PHP"

    ```php title="$and Update many" linenums="1"
    $updateMany = $g->sys->db->updateMany(
        'mysql_8', 'inventory', 'customers',
        find: [
            '$and' => [
                [
                    'first_name' => 'Alice',
                ],
                [
                    'isActive' => 1,
                ],
            ],
        ],
        updateData: [
            'first_name' => 'MALLORY',
        ],
    );
    ```

=== "C#"

    ```csharp title="$and Update many" linenums="1"
    var updateMany = await g.Sys.Db.UpdateMany(new UpdateMany("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["$and"] = new JsonArray
            {
                new JsonObject
                {
                    ["first_name"] = "Alice",
                },
                new JsonObject
                {
                    ["isActive"] = 1,
                },
            },
        },
        UpdateData = new JsonObject
        {
            ["first_name"] = "MALLORY",
        },
    });
    ```

=== "Go"

    ```go title="$and Update many" linenums="1"
    updateMany, err := g.Sys.Db.UpdateMany(am.UpdateMany{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"$and": []any{
    			am.M{
    				"first_name": "Alice",
    			},
    			am.M{
    				"isActive": 1,
    			},
    		},
    	},
    	UpdateData: am.M{
    		"first_name": "MALLORY",
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$and Update many" linenums="1"
    let update_many = g.sys.db.update_many(
        UpdateMany::new("mysql_8", "inventory", "customers")
            .find(json!({
                "$and": [
                    {
                        "first_name": "Alice",
                    },
                    {
                        "isActive": 1,
                    },
                ],
            }))
            .update_data(json!({
                "first_name": "MALLORY",
            })),
    )?;
    ```

=== "Java"

    ```java title="$and Update many" linenums="1"
    var updateMany = g.sys.db.updateMany(new UpdateMany("mysql_8", "inventory", "customers")
        .find(Map.of(
            "$and", List.of(
                Map.of(
                    "first_name", "Alice"
                ),
                Map.of(
                    "isActive", 1
                )
            )
        ))
        .updateData(Map.of(
            "first_name", "MALLORY"
        )));
    ```

=== "Kotlin"

    ```kotlin title="$and Update many" linenums="1"
    val updateMany = g.sys.db.updateMany(
        UpdateMany("mysql_8", "inventory", "customers")
            .find(mapOf(
                "\$and" to listOf(
                    mapOf(
                        "first_name" to "Alice",
                    ),
                    mapOf(
                        "isActive" to 1,
                    ),
                ),
            ))
            .updateData(mapOf(
                "first_name" to "MALLORY",
            )),
    )
    ```

## $or update-many

=== "TypeScript"

    ```typescript title="$or Update many" linenums="1"
    let updateMany = await g.sys.db.updateMany({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            $or: [
                {
                    "first_name": "Alice"
                },
                {
                    "isActive": 1
                }
            ]
        },
        updateData: {
            "first_name": "MALLORY"
        }
    });
    ```

=== "Python"

    ```python title="$or Update many" linenums="1"
    update_many = await g.sys.db.update_many(
        'mysql_8', 'inventory', 'customers',
        find={
            '$or': [
                {
                    'first_name': 'Alice',
                },
                {
                    'isActive': 1,
                },
            ],
        },
        update_data={
            'first_name': 'MALLORY',
        },
    )
    ```

=== "PHP"

    ```php title="$or Update many" linenums="1"
    $updateMany = $g->sys->db->updateMany(
        'mysql_8', 'inventory', 'customers',
        find: [
            '$or' => [
                [
                    'first_name' => 'Alice',
                ],
                [
                    'isActive' => 1,
                ],
            ],
        ],
        updateData: [
            'first_name' => 'MALLORY',
        ],
    );
    ```

=== "C#"

    ```csharp title="$or Update many" linenums="1"
    var updateMany = await g.Sys.Db.UpdateMany(new UpdateMany("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["$or"] = new JsonArray
            {
                new JsonObject
                {
                    ["first_name"] = "Alice",
                },
                new JsonObject
                {
                    ["isActive"] = 1,
                },
            },
        },
        UpdateData = new JsonObject
        {
            ["first_name"] = "MALLORY",
        },
    });
    ```

=== "Go"

    ```go title="$or Update many" linenums="1"
    updateMany, err := g.Sys.Db.UpdateMany(am.UpdateMany{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"$or": []any{
    			am.M{
    				"first_name": "Alice",
    			},
    			am.M{
    				"isActive": 1,
    			},
    		},
    	},
    	UpdateData: am.M{
    		"first_name": "MALLORY",
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$or Update many" linenums="1"
    let update_many = g.sys.db.update_many(
        UpdateMany::new("mysql_8", "inventory", "customers")
            .find(json!({
                "$or": [
                    {
                        "first_name": "Alice",
                    },
                    {
                        "isActive": 1,
                    },
                ],
            }))
            .update_data(json!({
                "first_name": "MALLORY",
            })),
    )?;
    ```

=== "Java"

    ```java title="$or Update many" linenums="1"
    var updateMany = g.sys.db.updateMany(new UpdateMany("mysql_8", "inventory", "customers")
        .find(Map.of(
            "$or", List.of(
                Map.of(
                    "first_name", "Alice"
                ),
                Map.of(
                    "isActive", 1
                )
            )
        ))
        .updateData(Map.of(
            "first_name", "MALLORY"
        )));
    ```

=== "Kotlin"

    ```kotlin title="$or Update many" linenums="1"
    val updateMany = g.sys.db.updateMany(
        UpdateMany("mysql_8", "inventory", "customers")
            .find(mapOf(
                "\$or" to listOf(
                    mapOf(
                        "first_name" to "Alice",
                    ),
                    mapOf(
                        "isActive" to 1,
                    ),
                ),
            ))
            .updateData(mapOf(
                "first_name" to "MALLORY",
            )),
    )
    ```

## $eq update-many

=== "TypeScript"

    ```typescript title="$eq Update many" linenums="1"
    let updateMany = await g.sys.db.updateMany({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "customer_id": {
                "$eq": 2
            }
        },
        updateData: {
            "first_name": "MALLORY"
        }
    });
    ```

=== "Python"

    ```python title="$eq Update many" linenums="1"
    update_many = await g.sys.db.update_many(
        'mysql_8', 'inventory', 'customers',
        find={
            'customer_id': {
                '$eq': 2,
            },
        },
        update_data={
            'first_name': 'MALLORY',
        },
    )
    ```

=== "PHP"

    ```php title="$eq Update many" linenums="1"
    $updateMany = $g->sys->db->updateMany(
        'mysql_8', 'inventory', 'customers',
        find: [
            'customer_id' => [
                '$eq' => 2,
            ],
        ],
        updateData: [
            'first_name' => 'MALLORY',
        ],
    );
    ```

=== "C#"

    ```csharp title="$eq Update many" linenums="1"
    var updateMany = await g.Sys.Db.UpdateMany(new UpdateMany("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["customer_id"] = new JsonObject
            {
                ["$eq"] = 2,
            },
        },
        UpdateData = new JsonObject
        {
            ["first_name"] = "MALLORY",
        },
    });
    ```

=== "Go"

    ```go title="$eq Update many" linenums="1"
    updateMany, err := g.Sys.Db.UpdateMany(am.UpdateMany{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"customer_id": am.M{
    			"$eq": 2,
    		},
    	},
    	UpdateData: am.M{
    		"first_name": "MALLORY",
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$eq Update many" linenums="1"
    let update_many = g.sys.db.update_many(
        UpdateMany::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$eq": 2,
                },
            }))
            .update_data(json!({
                "first_name": "MALLORY",
            })),
    )?;
    ```

=== "Java"

    ```java title="$eq Update many" linenums="1"
    var updateMany = g.sys.db.updateMany(new UpdateMany("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$eq", 2
            )
        ))
        .updateData(Map.of(
            "first_name", "MALLORY"
        )));
    ```

=== "Kotlin"

    ```kotlin title="$eq Update many" linenums="1"
    val updateMany = g.sys.db.updateMany(
        UpdateMany("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$eq" to 2,
                ),
            ))
            .updateData(mapOf(
                "first_name" to "MALLORY",
            )),
    )
    ```

## $gt update-many

=== "TypeScript"

    ```typescript title="$gt Update many" linenums="1"
    let updateMany = await g.sys.db.updateMany({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "customer_id": {
                "$gt": 2
            }
        },
        updateData: {
            "first_name": "MALLORY"
        }
    });
    ```

=== "Python"

    ```python title="$gt Update many" linenums="1"
    update_many = await g.sys.db.update_many(
        'mysql_8', 'inventory', 'customers',
        find={
            'customer_id': {
                '$gt': 2,
            },
        },
        update_data={
            'first_name': 'MALLORY',
        },
    )
    ```

=== "PHP"

    ```php title="$gt Update many" linenums="1"
    $updateMany = $g->sys->db->updateMany(
        'mysql_8', 'inventory', 'customers',
        find: [
            'customer_id' => [
                '$gt' => 2,
            ],
        ],
        updateData: [
            'first_name' => 'MALLORY',
        ],
    );
    ```

=== "C#"

    ```csharp title="$gt Update many" linenums="1"
    var updateMany = await g.Sys.Db.UpdateMany(new UpdateMany("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["customer_id"] = new JsonObject
            {
                ["$gt"] = 2,
            },
        },
        UpdateData = new JsonObject
        {
            ["first_name"] = "MALLORY",
        },
    });
    ```

=== "Go"

    ```go title="$gt Update many" linenums="1"
    updateMany, err := g.Sys.Db.UpdateMany(am.UpdateMany{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"customer_id": am.M{
    			"$gt": 2,
    		},
    	},
    	UpdateData: am.M{
    		"first_name": "MALLORY",
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$gt Update many" linenums="1"
    let update_many = g.sys.db.update_many(
        UpdateMany::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$gt": 2,
                },
            }))
            .update_data(json!({
                "first_name": "MALLORY",
            })),
    )?;
    ```

=== "Java"

    ```java title="$gt Update many" linenums="1"
    var updateMany = g.sys.db.updateMany(new UpdateMany("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$gt", 2
            )
        ))
        .updateData(Map.of(
            "first_name", "MALLORY"
        )));
    ```

=== "Kotlin"

    ```kotlin title="$gt Update many" linenums="1"
    val updateMany = g.sys.db.updateMany(
        UpdateMany("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$gt" to 2,
                ),
            ))
            .updateData(mapOf(
                "first_name" to "MALLORY",
            )),
    )
    ```

## $gte update-many

=== "TypeScript"

    ```typescript title="$gte Update many" linenums="1"
    let updateMany = await g.sys.db.updateMany({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "customer_id": {
                "$gte": 2
            }
        },
        updateData: {
            "first_name": "MALLORY"
        }
    });
    ```

=== "Python"

    ```python title="$gte Update many" linenums="1"
    update_many = await g.sys.db.update_many(
        'mysql_8', 'inventory', 'customers',
        find={
            'customer_id': {
                '$gte': 2,
            },
        },
        update_data={
            'first_name': 'MALLORY',
        },
    )
    ```

=== "PHP"

    ```php title="$gte Update many" linenums="1"
    $updateMany = $g->sys->db->updateMany(
        'mysql_8', 'inventory', 'customers',
        find: [
            'customer_id' => [
                '$gte' => 2,
            ],
        ],
        updateData: [
            'first_name' => 'MALLORY',
        ],
    );
    ```

=== "C#"

    ```csharp title="$gte Update many" linenums="1"
    var updateMany = await g.Sys.Db.UpdateMany(new UpdateMany("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["customer_id"] = new JsonObject
            {
                ["$gte"] = 2,
            },
        },
        UpdateData = new JsonObject
        {
            ["first_name"] = "MALLORY",
        },
    });
    ```

=== "Go"

    ```go title="$gte Update many" linenums="1"
    updateMany, err := g.Sys.Db.UpdateMany(am.UpdateMany{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"customer_id": am.M{
    			"$gte": 2,
    		},
    	},
    	UpdateData: am.M{
    		"first_name": "MALLORY",
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$gte Update many" linenums="1"
    let update_many = g.sys.db.update_many(
        UpdateMany::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$gte": 2,
                },
            }))
            .update_data(json!({
                "first_name": "MALLORY",
            })),
    )?;
    ```

=== "Java"

    ```java title="$gte Update many" linenums="1"
    var updateMany = g.sys.db.updateMany(new UpdateMany("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$gte", 2
            )
        ))
        .updateData(Map.of(
            "first_name", "MALLORY"
        )));
    ```

=== "Kotlin"

    ```kotlin title="$gte Update many" linenums="1"
    val updateMany = g.sys.db.updateMany(
        UpdateMany("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$gte" to 2,
                ),
            ))
            .updateData(mapOf(
                "first_name" to "MALLORY",
            )),
    )
    ```

## $lt update-many

=== "TypeScript"

    ```typescript title="$lt Update many" linenums="1"
    let updateMany = await g.sys.db.updateMany({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "customer_id": {
                "$lt": 2
            }
        },
        updateData: {
            "first_name": "MALLORY"
        }
    });
    ```

=== "Python"

    ```python title="$lt Update many" linenums="1"
    update_many = await g.sys.db.update_many(
        'mysql_8', 'inventory', 'customers',
        find={
            'customer_id': {
                '$lt': 2,
            },
        },
        update_data={
            'first_name': 'MALLORY',
        },
    )
    ```

=== "PHP"

    ```php title="$lt Update many" linenums="1"
    $updateMany = $g->sys->db->updateMany(
        'mysql_8', 'inventory', 'customers',
        find: [
            'customer_id' => [
                '$lt' => 2,
            ],
        ],
        updateData: [
            'first_name' => 'MALLORY',
        ],
    );
    ```

=== "C#"

    ```csharp title="$lt Update many" linenums="1"
    var updateMany = await g.Sys.Db.UpdateMany(new UpdateMany("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["customer_id"] = new JsonObject
            {
                ["$lt"] = 2,
            },
        },
        UpdateData = new JsonObject
        {
            ["first_name"] = "MALLORY",
        },
    });
    ```

=== "Go"

    ```go title="$lt Update many" linenums="1"
    updateMany, err := g.Sys.Db.UpdateMany(am.UpdateMany{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"customer_id": am.M{
    			"$lt": 2,
    		},
    	},
    	UpdateData: am.M{
    		"first_name": "MALLORY",
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$lt Update many" linenums="1"
    let update_many = g.sys.db.update_many(
        UpdateMany::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$lt": 2,
                },
            }))
            .update_data(json!({
                "first_name": "MALLORY",
            })),
    )?;
    ```

=== "Java"

    ```java title="$lt Update many" linenums="1"
    var updateMany = g.sys.db.updateMany(new UpdateMany("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$lt", 2
            )
        ))
        .updateData(Map.of(
            "first_name", "MALLORY"
        )));
    ```

=== "Kotlin"

    ```kotlin title="$lt Update many" linenums="1"
    val updateMany = g.sys.db.updateMany(
        UpdateMany("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$lt" to 2,
                ),
            ))
            .updateData(mapOf(
                "first_name" to "MALLORY",
            )),
    )
    ```

## $lte update-many

=== "TypeScript"

    ```typescript title="$lte Update many" linenums="1"
    let updateMany = await g.sys.db.updateMany({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "customer_id": {
                "$lte": 2
            }
        },
        updateData: {
            "first_name": "MALLORY"
        }
    });
    ```

=== "Python"

    ```python title="$lte Update many" linenums="1"
    update_many = await g.sys.db.update_many(
        'mysql_8', 'inventory', 'customers',
        find={
            'customer_id': {
                '$lte': 2,
            },
        },
        update_data={
            'first_name': 'MALLORY',
        },
    )
    ```

=== "PHP"

    ```php title="$lte Update many" linenums="1"
    $updateMany = $g->sys->db->updateMany(
        'mysql_8', 'inventory', 'customers',
        find: [
            'customer_id' => [
                '$lte' => 2,
            ],
        ],
        updateData: [
            'first_name' => 'MALLORY',
        ],
    );
    ```

=== "C#"

    ```csharp title="$lte Update many" linenums="1"
    var updateMany = await g.Sys.Db.UpdateMany(new UpdateMany("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["customer_id"] = new JsonObject
            {
                ["$lte"] = 2,
            },
        },
        UpdateData = new JsonObject
        {
            ["first_name"] = "MALLORY",
        },
    });
    ```

=== "Go"

    ```go title="$lte Update many" linenums="1"
    updateMany, err := g.Sys.Db.UpdateMany(am.UpdateMany{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"customer_id": am.M{
    			"$lte": 2,
    		},
    	},
    	UpdateData: am.M{
    		"first_name": "MALLORY",
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$lte Update many" linenums="1"
    let update_many = g.sys.db.update_many(
        UpdateMany::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$lte": 2,
                },
            }))
            .update_data(json!({
                "first_name": "MALLORY",
            })),
    )?;
    ```

=== "Java"

    ```java title="$lte Update many" linenums="1"
    var updateMany = g.sys.db.updateMany(new UpdateMany("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$lte", 2
            )
        ))
        .updateData(Map.of(
            "first_name", "MALLORY"
        )));
    ```

=== "Kotlin"

    ```kotlin title="$lte Update many" linenums="1"
    val updateMany = g.sys.db.updateMany(
        UpdateMany("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$lte" to 2,
                ),
            ))
            .updateData(mapOf(
                "first_name" to "MALLORY",
            )),
    )
    ```

## [mongoDB] update-many

=== "TypeScript"

    ```typescript title="$mongoDB Update many" linenums="1"
    let updateMany = await g.sys.db.updateMany({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "customer_id": 2,
            "ages.birth_year": "1889"
        },
        updateData: {
            "ages.$.age": "35"
        }
    });
    ```

=== "Python"

    ```python title="$mongoDB Update many" linenums="1"
    update_many = await g.sys.db.update_many(
        'mysql_8', 'inventory', 'customers',
        find={
            'customer_id': 2,
            'ages.birth_year': '1889',
        },
        update_data={
            'ages.$.age': '35',
        },
    )
    ```

=== "PHP"

    ```php title="$mongoDB Update many" linenums="1"
    $updateMany = $g->sys->db->updateMany(
        'mysql_8', 'inventory', 'customers',
        find: [
            'customer_id' => 2,
            'ages.birth_year' => '1889',
        ],
        updateData: [
            'ages.$.age' => '35',
        ],
    );
    ```

=== "C#"

    ```csharp title="$mongoDB Update many" linenums="1"
    var updateMany = await g.Sys.Db.UpdateMany(new UpdateMany("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["customer_id"] = 2,
            ["ages.birth_year"] = "1889",
        },
        UpdateData = new JsonObject
        {
            ["ages.$.age"] = "35",
        },
    });
    ```

=== "Go"

    ```go title="$mongoDB Update many" linenums="1"
    updateMany, err := g.Sys.Db.UpdateMany(am.UpdateMany{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"customer_id":     2,
    		"ages.birth_year": "1889",
    	},
    	UpdateData: am.M{
    		"ages.$.age": "35",
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$mongoDB Update many" linenums="1"
    let update_many = g.sys.db.update_many(
        UpdateMany::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": 2,
                "ages.birth_year": "1889",
            }))
            .update_data(json!({
                "ages.$.age": "35",
            })),
    )?;
    ```

=== "Java"

    ```java title="$mongoDB Update many" linenums="1"
    var updateMany = g.sys.db.updateMany(new UpdateMany("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", 2,
            "ages.birth_year", "1889"
        ))
        .updateData(Map.of(
            "ages.$.age", "35"
        )));
    ```

=== "Kotlin"

    ```kotlin title="$mongoDB Update many" linenums="1"
    val updateMany = g.sys.db.updateMany(
        UpdateMany("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to 2,
                "ages.birth_year" to "1889",
            ))
            .updateData(mapOf(
                "ages.\$.age" to "35",
            )),
    )
    ```

## [MongoDB] $elemMatch, $gte, $lte update-many

=== "TypeScript"

    ```typescript title="$elemMatch, $gte, $lte Update many" linenums="1"
    let updateMany = await g.sys.db.updateMany({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "customer_id": 2,
            "ages": {
                "$elemMatch": {
                    "age": {
                        "$gte": 30
                    },
                    "birth_year": {
                        "$lte": 1900
                    }
                }
            }
        },
        updateData: {
            "first_name": "MALLORY"
        }
    });
    ```

=== "Python"

    ```python title="$elemMatch, $gte, $lte Update many" linenums="1"
    update_many = await g.sys.db.update_many(
        'mysql_8', 'inventory', 'customers',
        find={
            'customer_id': 2,
            'ages': {
                '$elemMatch': {
                    'age': {
                        '$gte': 30,
                    },
                    'birth_year': {
                        '$lte': 1900,
                    },
                },
            },
        },
        update_data={
            'first_name': 'MALLORY',
        },
    )
    ```

=== "PHP"

    ```php title="$elemMatch, $gte, $lte Update many" linenums="1"
    $updateMany = $g->sys->db->updateMany(
        'mysql_8', 'inventory', 'customers',
        find: [
            'customer_id' => 2,
            'ages' => [
                '$elemMatch' => [
                    'age' => [
                        '$gte' => 30,
                    ],
                    'birth_year' => [
                        '$lte' => 1900,
                    ],
                ],
            ],
        ],
        updateData: [
            'first_name' => 'MALLORY',
        ],
    );
    ```

=== "C#"

    ```csharp title="$elemMatch, $gte, $lte Update many" linenums="1"
    var updateMany = await g.Sys.Db.UpdateMany(new UpdateMany("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["customer_id"] = 2,
            ["ages"] = new JsonObject
            {
                ["$elemMatch"] = new JsonObject
                {
                    ["age"] = new JsonObject
                    {
                        ["$gte"] = 30,
                    },
                    ["birth_year"] = new JsonObject
                    {
                        ["$lte"] = 1900,
                    },
                },
            },
        },
        UpdateData = new JsonObject
        {
            ["first_name"] = "MALLORY",
        },
    });
    ```

=== "Go"

    ```go title="$elemMatch, $gte, $lte Update many" linenums="1"
    updateMany, err := g.Sys.Db.UpdateMany(am.UpdateMany{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"customer_id": 2,
    		"ages": am.M{
    			"$elemMatch": am.M{
    				"age": am.M{
    					"$gte": 30,
    				},
    				"birth_year": am.M{
    					"$lte": 1900,
    				},
    			},
    		},
    	},
    	UpdateData: am.M{
    		"first_name": "MALLORY",
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$elemMatch, $gte, $lte Update many" linenums="1"
    let update_many = g.sys.db.update_many(
        UpdateMany::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": 2,
                "ages": {
                    "$elemMatch": {
                        "age": {
                            "$gte": 30,
                        },
                        "birth_year": {
                            "$lte": 1900,
                        },
                    },
                },
            }))
            .update_data(json!({
                "first_name": "MALLORY",
            })),
    )?;
    ```

=== "Java"

    ```java title="$elemMatch, $gte, $lte Update many" linenums="1"
    var updateMany = g.sys.db.updateMany(new UpdateMany("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", 2,
            "ages", Map.of(
                "$elemMatch", Map.of(
                    "age", Map.of(
                        "$gte", 30
                    ),
                    "birth_year", Map.of(
                        "$lte", 1900
                    )
                )
            )
        ))
        .updateData(Map.of(
            "first_name", "MALLORY"
        )));
    ```

=== "Kotlin"

    ```kotlin title="$elemMatch, $gte, $lte Update many" linenums="1"
    val updateMany = g.sys.db.updateMany(
        UpdateMany("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to 2,
                "ages" to mapOf(
                    "\$elemMatch" to mapOf(
                        "age" to mapOf(
                            "\$gte" to 30,
                        ),
                        "birth_year" to mapOf(
                            "\$lte" to 1900,
                        ),
                    ),
                ),
            ))
            .updateData(mapOf(
                "first_name" to "MALLORY",
            )),
    )
    ```

## Structure

=== "TypeScript"

    ```typescript title="Update many" linenums="1"
    let updateMany = await g.sys.db.updateMany({
        instance: "INSTANCE_NAME", database: 'DB_NAME', collection: "COLLECTION_NAME",
        find: {
            "COLUMN_NAME": "VALUE",
        },
        updateData: {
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

    ```python title="Update many" linenums="1"
    update_many = await g.sys.db.update_many(
        'INSTANCE_NAME', 'DB_NAME', 'COLLECTION_NAME',
        find={
            'COLUMN_NAME': 'VALUE',
        },
        update_data={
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

    ```php title="Update many" linenums="1"
    $updateMany = $g->sys->db->updateMany(
        'INSTANCE_NAME', 'DB_NAME', 'COLLECTION_NAME',
        find: [
            'COLUMN_NAME' => 'VALUE',
        ],
        updateData: [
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

    ```csharp title="Update many" linenums="1"
    var updateMany = await g.Sys.Db.UpdateMany(new UpdateMany("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME")
    {
        Find = new JsonObject
        {
            ["COLUMN_NAME"] = "VALUE",
        },
        UpdateData = new JsonObject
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

    ```go title="Update many" linenums="1"
    updateMany, err := g.Sys.Db.UpdateMany(am.UpdateMany{
    	Instance: "INSTANCE_NAME", Database: "DB_NAME", Collection: "COLLECTION_NAME",
    	Find: am.M{
    		"COLUMN_NAME": "VALUE",
    	},
    	UpdateData: am.M{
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

    ```rust title="Update many" linenums="1"
    let update_many = g.sys.db.update_many(
        UpdateMany::new("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME")
            .find(json!({
                "COLUMN_NAME": "VALUE",
            }))
            .update_data(json!({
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

    ```java title="Update many" linenums="1"
    var updateMany = g.sys.db.updateMany(new UpdateMany("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME")
        .find(Map.of(
            "COLUMN_NAME", "VALUE"
        ))
        .updateData(Map.of(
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

    ```kotlin title="Update many" linenums="1"
    val updateMany = g.sys.db.updateMany(
        UpdateMany("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME")
            .find(mapOf(
                "COLUMN_NAME" to "VALUE",
            ))
            .updateData(mapOf(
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

    ```typescript title="Update many customers of the tenant acme" linenums="1"
    let updateMany = await g.sys.db.updateMany({
        instance: "crm::acme", database: "crm", collection: "customers",
        find: {
            "first_name": "Alice"
        },
        updateData: {
            "first_name": "MALLORY"
        }
    });
    ```

=== "Python"

    ```python title="Update many customers of the tenant acme" linenums="1"
    update_many = await g.sys.db.update_many(
        'crm::acme', 'crm', 'customers',
        find={
            'first_name': 'Alice',
        },
        update_data={
            'first_name': 'MALLORY',
        },
    )
    ```

=== "PHP"

    ```php title="Update many customers of the tenant acme" linenums="1"
    $updateMany = $g->sys->db->updateMany(
        'crm::acme', 'crm', 'customers',
        find: [
            'first_name' => 'Alice',
        ],
        updateData: [
            'first_name' => 'MALLORY',
        ],
    );
    ```

=== "C#"

    ```csharp title="Update many customers of the tenant acme" linenums="1"
    var updateMany = await g.Sys.Db.UpdateMany(new UpdateMany("crm::acme", "crm", "customers")
    {
        Find = new JsonObject
        {
            ["first_name"] = "Alice",
        },
        UpdateData = new JsonObject
        {
            ["first_name"] = "MALLORY",
        },
    });
    ```

=== "Go"

    ```go title="Update many customers of the tenant acme" linenums="1"
    updateMany, err := g.Sys.Db.UpdateMany(am.UpdateMany{
    	Instance: "crm::acme", Database: "crm", Collection: "customers",
    	Find: am.M{
    		"first_name": "Alice",
    	},
    	UpdateData: am.M{
    		"first_name": "MALLORY",
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="Update many customers of the tenant acme" linenums="1"
    let update_many = g.sys.db.update_many(
        UpdateMany::new("crm::acme", "crm", "customers")
            .find(json!({
                "first_name": "Alice",
            }))
            .update_data(json!({
                "first_name": "MALLORY",
            })),
    )?;
    ```

=== "Java"

    ```java title="Update many customers of the tenant acme" linenums="1"
    var updateMany = g.sys.db.updateMany(new UpdateMany("crm::acme", "crm", "customers")
        .find(Map.of(
            "first_name", "Alice"
        ))
        .updateData(Map.of(
            "first_name", "MALLORY"
        )));
    ```

=== "Kotlin"

    ```kotlin title="Update many customers of the tenant acme" linenums="1"
    val updateMany = g.sys.db.updateMany(
        UpdateMany("crm::acme", "crm", "customers")
            .find(mapOf(
                "first_name" to "Alice",
            ))
            .updateData(mapOf(
                "first_name" to "MALLORY",
            )),
    )
    ```

<!-- --8<-- [end:body] -->

## Without a schema { #without-a-schema }

`g.sys.db.gen.updateManyGen` takes the same arguments and calls the [update many generated API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-update-many-api.html#without-a-schema) : no schema, so the data is read and written as it is in the table, without the conversions, validations and defaults of the schema.

| Language | The call |
|---|---|
| TypeScript | `g.sys.db.gen.updateManyGen(…)` |
| Python | `g.sys.db.gen.update_many_gen(…)` |
| PHP | `$g->sys->db->gen->updateManyGen(…)` |
| C#, Go | `g.Sys.Db.Gen.UpdateManyGen(…)` |
| Rust | `g.sys.db.update_many_gen(UpdateMany::new(…))` |
| Java, Kotlin | `g.sys.db.gen.updateManyGen(…)` |

## Related

- [Update many API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-update-many-api.html) · [Generated API from code](/v4/examples/sys/db/updateMany.html#without-a-schema) · [The global object g](/v4/docs/pre-defined-terms/global-object-g.html)
