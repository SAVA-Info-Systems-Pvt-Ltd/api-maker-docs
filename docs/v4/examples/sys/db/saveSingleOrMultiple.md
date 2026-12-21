---
title: "g.sys.db.save: Insert Rows from Code"
description: Insert one or more records into a collection using API Maker's g.sys.db.save method.
keywords: save, single, multiple, g.sys.db.saveSingleOrMultiple, save single or multiple from code, code example, API Maker
---

# Save one or many rows from code

<!-- --8<-- [start:body] -->

`g.sys.db.saveSingleOrMultiple` calls the [save single or multiple schema API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-save-single-or-multiple-api.html) of any table from your code, with the same headers and query parameters as over HTTP. It returns the data. The whole envelope (`success`, `statusCode`, `data`, `totalCount`, `errors`…) comes back when `true` is passed as the second argument in TypeScript, and through `full` in the other languages : `g.sys.db.full` (`g.Sys.Db.Full` in C# and Go, `$g->sys->db->full` in PHP).


## Save single or multiple

=== "TypeScript"

    ```typescript title="Save single/multiple" linenums="1"
    let saveSingleOrMultiple = await g.sys.db.saveSingleOrMultiple({
        instance: "mysql_8", database: "inventory", collection: "customers",
        saveData: {
            "first_name": "Bob",
            "last_name": "Lin"
        }
    });
    ```

=== "Python"

    ```python title="Save single/multiple" linenums="1"
    save_single_or_multiple = await g.sys.db.save_single_or_multiple(
        'mysql_8', 'inventory', 'customers',
        {
            'first_name': 'Bob',
            'last_name': 'Lin',
        },
    )
    ```

=== "PHP"

    ```php title="Save single/multiple" linenums="1"
    $saveSingleOrMultiple = $g->sys->db->saveSingleOrMultiple(
        'mysql_8', 'inventory', 'customers',
        [
            'first_name' => 'Bob',
            'last_name' => 'Lin',
        ],
    );
    ```

=== "C#"

    ```csharp title="Save single/multiple" linenums="1"
    var saveSingleOrMultiple = await g.Sys.Db.SaveSingleOrMultiple(new Save("mysql_8", "inventory", "customers", new JsonObject
    {
        ["first_name"] = "Bob",
        ["last_name"] = "Lin",
    }));
    ```

=== "Go"

    ```go title="Save single/multiple" linenums="1"
    saveSingleOrMultiple, err := g.Sys.Db.SaveSingleOrMultiple(am.Save{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	SaveData: am.M{
    		"first_name": "Bob",
    		"last_name":  "Lin",
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="Save single/multiple" linenums="1"
    let save_single_or_multiple = g.sys.db.save_single_or_multiple(
        Save::new("mysql_8", "inventory", "customers", json!({
            "first_name": "Bob",
            "last_name": "Lin",
        })),
    )?;
    ```

=== "Java"

    ```java title="Save single/multiple" linenums="1"
    var saveSingleOrMultiple = g.sys.db.saveSingleOrMultiple(new Save("mysql_8", "inventory", "customers", Map.of(
        "first_name", "Bob",
        "last_name", "Lin"
    )));
    ```

=== "Kotlin"

    ```kotlin title="Save single/multiple" linenums="1"
    val saveSingleOrMultiple = g.sys.db.saveSingleOrMultiple(
        Save("mysql_8", "inventory", "customers", mapOf(
            "first_name" to "Bob",
            "last_name" to "Lin",
        )),
    )
    ```

## Only how many rows were saved : returnData false

A save returns the rows it saved. With `returnData: false` it returns `{ savedRowsCount }` only, and the rows are not read back from the database : a query and the memory of the rows are saved. Use it for imports, and for every save whose answer you do not read.

=== "TypeScript"

    ```typescript title="Save, the count only" linenums="1"
    let saved = await g.sys.db.saveSingleOrMultiple({
        instance: "mysql_8", database: "inventory", collection: "customers",
        saveData: [
            { "first_name": "Bob", "last_name": "Lin" },
            { "first_name": "Alice", "last_name": "Ray" }
        ],
        returnData: false
    });
    g.logger.log(`${saved.savedRowsCount} rows saved`);
    ```

=== "Python"

    ```python title="Save, the count only" linenums="1"
    saved = await g.sys.db.save_single_or_multiple(
        'mysql_8', 'inventory', 'customers',
        [
            {'first_name': 'Bob', 'last_name': 'Lin'},
            {'first_name': 'Alice', 'last_name': 'Ray'},
        ],
        return_data=False,
    )
    g.logger.log(f"{saved.saved_rows_count} rows saved")
    ```

=== "PHP"

    ```php title="Save, the count only" linenums="1"
    $saved = $g->sys->db->saveSingleOrMultiple(
        'mysql_8', 'inventory', 'customers',
        [
            ['first_name' => 'Bob', 'last_name' => 'Lin'],
            ['first_name' => 'Alice', 'last_name' => 'Ray'],
        ],
        returnData: false,
    );
    $g->logger->log("{$saved->savedRowsCount()} rows saved");
    ```

=== "C#"

    ```csharp title="Save, the count only" linenums="1"
    var saved = await g.Sys.Db.SaveSingleOrMultiple(new Save("mysql_8", "inventory", "customers", new JsonArray
    {
        new JsonObject { ["first_name"] = "Bob", ["last_name"] = "Lin" },
        new JsonObject { ["first_name"] = "Alice", ["last_name"] = "Ray" },
    }) { ReturnData = false });
    g.Logger.Log($"{saved.SavedRowsCount} rows saved");
    ```

=== "Go"

    ```go title="Save, the count only" linenums="1"
    no := false
    saved, err := g.Sys.Db.SaveSingleOrMultiple(am.Save{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	SaveData: []am.M{
    		{"first_name": "Bob", "last_name": "Lin"},
    		{"first_name": "Alice", "last_name": "Ray"},
    	},
    	ReturnData: &no,
    })
    if err != nil {
    	return nil, err
    }
    g.Logger.Log(saved.SavedRowsCount, "rows saved")
    ```

=== "Rust"

    ```rust title="Save, the count only" linenums="1"
    let saved = g.sys.db.save_single_or_multiple(
        Save::new("mysql_8", "inventory", "customers", json!([
            { "first_name": "Bob", "last_name": "Lin" },
            { "first_name": "Alice", "last_name": "Ray" },
        ]))
        .return_data(false),
    )?;
    g.logger.log(format!("{} rows saved", saved.saved_rows_count()));
    ```

=== "Java"

    ```java title="Save, the count only" linenums="1"
    var saved = g.sys.db.saveSingleOrMultiple(new Save("mysql_8", "inventory", "customers", List.of(
        Map.of("first_name", "Bob", "last_name", "Lin"),
        Map.of("first_name", "Alice", "last_name", "Ray")
    )).returnData(false));
    g.logger.log(saved.savedRowsCount() + " rows saved");
    ```

=== "Kotlin"

    ```kotlin title="Save, the count only" linenums="1"
    val saved = g.sys.db.saveSingleOrMultiple(
        Save("mysql_8", "inventory", "customers", listOf(
            mapOf("first_name" to "Bob", "last_name" to "Lin"),
            mapOf("first_name" to "Alice", "last_name" to "Ray"),
        )).returnData(false),
    )
    g.logger.log("${saved.savedRowsCount()} rows saved")
    ```

## Save single or multiple with multiple data

=== "TypeScript"

    ```typescript title="Save single/multiple" linenums="1"
    let saveSingleOrMultiple = await g.sys.db.saveSingleOrMultiple({
        instance: "mysql_8", database: "inventory", collection: "customers",
        saveData: [{
            "first_name": "Bob",
            "last_name": "Lin"
        },
        {
            "first_name": "Alice",
            "last_name": "Page"
        }]
    });
    ```

=== "Python"

    ```python title="Save single/multiple" linenums="1"
    save_single_or_multiple = await g.sys.db.save_single_or_multiple(
        'mysql_8', 'inventory', 'customers',
        [
            {
                'first_name': 'Bob',
                'last_name': 'Lin',
            },
            {
                'first_name': 'Alice',
                'last_name': 'Page',
            },
        ],
    )
    ```

=== "PHP"

    ```php title="Save single/multiple" linenums="1"
    $saveSingleOrMultiple = $g->sys->db->saveSingleOrMultiple(
        'mysql_8', 'inventory', 'customers',
        [
            [
                'first_name' => 'Bob',
                'last_name' => 'Lin',
            ],
            [
                'first_name' => 'Alice',
                'last_name' => 'Page',
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="Save single/multiple" linenums="1"
    var saveSingleOrMultiple = await g.Sys.Db.SaveSingleOrMultiple(new Save("mysql_8", "inventory", "customers", new JsonArray
    {
        new JsonObject
        {
            ["first_name"] = "Bob",
            ["last_name"] = "Lin",
        },
        new JsonObject
        {
            ["first_name"] = "Alice",
            ["last_name"] = "Page",
        },
    }));
    ```

=== "Go"

    ```go title="Save single/multiple" linenums="1"
    saveSingleOrMultiple, err := g.Sys.Db.SaveSingleOrMultiple(am.Save{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	SaveData: []any{
    		am.M{
    			"first_name": "Bob",
    			"last_name":  "Lin",
    		},
    		am.M{
    			"first_name": "Alice",
    			"last_name":  "Page",
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="Save single/multiple" linenums="1"
    let save_single_or_multiple = g.sys.db.save_single_or_multiple(
        Save::new("mysql_8", "inventory", "customers", json!([
            {
                "first_name": "Bob",
                "last_name": "Lin",
            },
            {
                "first_name": "Alice",
                "last_name": "Page",
            },
        ])),
    )?;
    ```

=== "Java"

    ```java title="Save single/multiple" linenums="1"
    var saveSingleOrMultiple = g.sys.db.saveSingleOrMultiple(new Save("mysql_8", "inventory", "customers", List.of(
        Map.of(
            "first_name", "Bob",
            "last_name", "Lin"
        ),
        Map.of(
            "first_name", "Alice",
            "last_name", "Page"
        )
    )));
    ```

=== "Kotlin"

    ```kotlin title="Save single/multiple" linenums="1"
    val saveSingleOrMultiple = g.sys.db.saveSingleOrMultiple(
        Save("mysql_8", "inventory", "customers", listOf(
            mapOf(
                "first_name" to "Bob",
                "last_name" to "Lin",
            ),
            mapOf(
                "first_name" to "Alice",
                "last_name" to "Page",
            ),
        )),
    )
    ```

## with header

=== "TypeScript"

    ```typescript title="Save single/multiple with header" linenums="1"
    let saveSingleOrMultiple = await g.sys.db.saveSingleOrMultiple({
        instance: "mysql_8", database: "inventory", collection: "customers",
        saveData: {
            "first_name": "Bob",
            "last_name": "Lin"
        },
        headers: {
            "x-am-response-case": "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        },
    });
    ```

=== "Python"

    ```python title="Save single/multiple with header" linenums="1"
    save_single_or_multiple = await g.sys.db.save_single_or_multiple(
        'mysql_8', 'inventory', 'customers',
        {
            'first_name': 'Bob',
            'last_name': 'Lin',
        },
        headers={
            'x-am-response-case': 'capitalCase',  # noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        },
    )
    ```

=== "PHP"

    ```php title="Save single/multiple with header" linenums="1"
    $saveSingleOrMultiple = $g->sys->db->saveSingleOrMultiple(
        'mysql_8', 'inventory', 'customers',
        [
            'first_name' => 'Bob',
            'last_name' => 'Lin',
        ],
        headers: [
            'x-am-response-case' => 'capitalCase', // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        ],
    );
    ```

=== "C#"

    ```csharp title="Save single/multiple with header" linenums="1"
    var saveSingleOrMultiple = await g.Sys.Db.SaveSingleOrMultiple(new Save("mysql_8", "inventory", "customers", new JsonObject
    {
        ["first_name"] = "Bob",
        ["last_name"] = "Lin",
    })
    {
        Headers = new JsonObject
        {
            ["x-am-response-case"] = "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        },
    });
    ```

=== "Go"

    ```go title="Save single/multiple with header" linenums="1"
    saveSingleOrMultiple, err := g.Sys.Db.SaveSingleOrMultiple(am.Save{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	SaveData: am.M{
    		"first_name": "Bob",
    		"last_name":  "Lin",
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

    ```rust title="Save single/multiple with header" linenums="1"
    let save_single_or_multiple = g.sys.db.save_single_or_multiple(
        Save::new("mysql_8", "inventory", "customers", json!({
            "first_name": "Bob",
            "last_name": "Lin",
        }))
            .headers(json!({
                "x-am-response-case": "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
            })),
    )?;
    ```

=== "Java"

    ```java title="Save single/multiple with header" linenums="1"
    var saveSingleOrMultiple = g.sys.db.saveSingleOrMultiple(new Save("mysql_8", "inventory", "customers", Map.of(
        "first_name", "Bob",
        "last_name", "Lin"
    ))
        .headers(Map.of(
            "x-am-response-case", "capitalCase" // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        )));
    ```

=== "Kotlin"

    ```kotlin title="Save single/multiple with header" linenums="1"
    val saveSingleOrMultiple = g.sys.db.saveSingleOrMultiple(
        Save("mysql_8", "inventory", "customers", mapOf(
            "first_name" to "Bob",
            "last_name" to "Lin",
        ))
            .headers(mapOf(
                "x-am-response-case" to "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
            )),
    )
    ```

## Structure

=== "TypeScript"

    ```typescript title="Save single/multiple structure" linenums="1"
    let saveSingleOrMultiple = await g.sys.db.saveSingleOrMultiple({
        instance: "INSTANCE_NAME", database: 'DB_NAME', collection: "COLLECTION_NAME",
        saveData: {
            "COLUMN_NAME": "VALUE",
            "COLUMN_NAME2": "VALUE",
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

    ```python title="Save single/multiple structure" linenums="1"
    save_single_or_multiple = await g.sys.db.save_single_or_multiple(
        'INSTANCE_NAME', 'DB_NAME', 'COLLECTION_NAME',
        {
            'COLUMN_NAME': 'VALUE',
            'COLUMN_NAME2': 'VALUE',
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

    ```php title="Save single/multiple structure" linenums="1"
    $saveSingleOrMultiple = $g->sys->db->saveSingleOrMultiple(
        'INSTANCE_NAME', 'DB_NAME', 'COLLECTION_NAME',
        [
            'COLUMN_NAME' => 'VALUE',
            'COLUMN_NAME2' => 'VALUE',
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

    ```csharp title="Save single/multiple structure" linenums="1"
    var saveSingleOrMultiple = await g.Sys.Db.SaveSingleOrMultiple(new Save("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME", new JsonObject
    {
        ["COLUMN_NAME"] = "VALUE",
        ["COLUMN_NAME2"] = "VALUE",
    })
    {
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

    ```go title="Save single/multiple structure" linenums="1"
    saveSingleOrMultiple, err := g.Sys.Db.SaveSingleOrMultiple(am.Save{
    	Instance: "INSTANCE_NAME", Database: "DB_NAME", Collection: "COLLECTION_NAME",
    	SaveData: am.M{
    		"COLUMN_NAME":  "VALUE",
    		"COLUMN_NAME2": "VALUE",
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

    ```rust title="Save single/multiple structure" linenums="1"
    let save_single_or_multiple = g.sys.db.save_single_or_multiple(
        Save::new("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME", json!({
            "COLUMN_NAME": "VALUE",
            "COLUMN_NAME2": "VALUE",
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

    ```java title="Save single/multiple structure" linenums="1"
    var saveSingleOrMultiple = g.sys.db.saveSingleOrMultiple(new Save("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME", Map.of(
        "COLUMN_NAME", "VALUE",
        "COLUMN_NAME2", "VALUE"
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

    ```kotlin title="Save single/multiple structure" linenums="1"
    val saveSingleOrMultiple = g.sys.db.saveSingleOrMultiple(
        Save("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME", mapOf(
            "COLUMN_NAME" to "VALUE",
            "COLUMN_NAME2" to "VALUE",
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

    ```typescript title="Save a customer of the tenant acme" linenums="1"
    let saveSingleOrMultiple = await g.sys.db.saveSingleOrMultiple({
        instance: "crm::acme", database: "crm", collection: "customers",
        saveData: {
            "first_name": "Bob",
            "last_name": "Lin"
        }
    });
    ```

=== "Python"

    ```python title="Save a customer of the tenant acme" linenums="1"
    save_single_or_multiple = await g.sys.db.save_single_or_multiple(
        'crm::acme', 'crm', 'customers',
        {
            'first_name': 'Bob',
            'last_name': 'Lin',
        },
    )
    ```

=== "PHP"

    ```php title="Save a customer of the tenant acme" linenums="1"
    $saveSingleOrMultiple = $g->sys->db->saveSingleOrMultiple(
        'crm::acme', 'crm', 'customers',
        [
            'first_name' => 'Bob',
            'last_name' => 'Lin',
        ],
    );
    ```

=== "C#"

    ```csharp title="Save a customer of the tenant acme" linenums="1"
    var saveSingleOrMultiple = await g.Sys.Db.SaveSingleOrMultiple(new Save("crm::acme", "crm", "customers", new JsonObject
    {
        ["first_name"] = "Bob",
        ["last_name"] = "Lin",
    }));
    ```

=== "Go"

    ```go title="Save a customer of the tenant acme" linenums="1"
    saveSingleOrMultiple, err := g.Sys.Db.SaveSingleOrMultiple(am.Save{
    	Instance: "crm::acme", Database: "crm", Collection: "customers",
    	SaveData: am.M{
    		"first_name": "Bob",
    		"last_name":  "Lin",
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="Save a customer of the tenant acme" linenums="1"
    let save_single_or_multiple = g.sys.db.save_single_or_multiple(
        Save::new("crm::acme", "crm", "customers", json!({
            "first_name": "Bob",
            "last_name": "Lin",
        })),
    )?;
    ```

=== "Java"

    ```java title="Save a customer of the tenant acme" linenums="1"
    var saveSingleOrMultiple = g.sys.db.saveSingleOrMultiple(new Save("crm::acme", "crm", "customers", Map.of(
        "first_name", "Bob",
        "last_name", "Lin"
    )));
    ```

=== "Kotlin"

    ```kotlin title="Save a customer of the tenant acme" linenums="1"
    val saveSingleOrMultiple = g.sys.db.saveSingleOrMultiple(
        Save("crm::acme", "crm", "customers", mapOf(
            "first_name" to "Bob",
            "last_name" to "Lin",
        )),
    )
    ```

## Save vectors, JSON and bytes

A vector is a list of numbers, a JSON column takes any object or list, and bytes go as a `Buffer` object : a plain map in every language. They are read back in the same forms. [Data types](/v4/docs/schema/data-types.html) lists every type of every database.

=== "TypeScript"

    ```typescript title="Save a vector, JSON and bytes" linenums="1"
    let saved = await g.sys.db.saveSingleOrMultiple({
        instance: "mysql_8", database: "inventory", collection: "products",
        saveData: {
            "name": "Mug",
            "embedding": [0.12, 0.5, 0.33],
            "details": { "color": "blue", "sizes": [250, 350] },
            "photo": { "type": "Buffer", "data": [137, 80, 78, 71] }
        }
    });
    ```

=== "Python"

    ```python title="Save a vector, JSON and bytes" linenums="1"
    saved = await g.sys.db.save_single_or_multiple(
        'mysql_8', 'inventory', 'products',
        {
            'name': 'Mug',
            'embedding': [0.12, 0.5, 0.33],
            'details': {'color': 'blue', 'sizes': [250, 350]},
            'photo': {'type': 'Buffer', 'data': [137, 80, 78, 71]},
        },
    )
    ```

=== "PHP"

    ```php title="Save a vector, JSON and bytes" linenums="1"
    $saved = $g->sys->db->saveSingleOrMultiple(
        'mysql_8', 'inventory', 'products',
        [
            'name' => 'Mug',
            'embedding' => [0.12, 0.5, 0.33],
            'details' => ['color' => 'blue', 'sizes' => [250, 350]],
            'photo' => ['type' => 'Buffer', 'data' => [137, 80, 78, 71]],
        ],
    );
    ```

=== "C#"

    ```csharp title="Save a vector, JSON and bytes" linenums="1"
    var saved = await g.Sys.Db.SaveSingleOrMultiple(new Save("mysql_8", "inventory", "products", new JsonObject
    {
        ["name"] = "Mug",
        ["embedding"] = new JsonArray(0.12, 0.5, 0.33),
        ["details"] = new JsonObject { ["color"] = "blue", ["sizes"] = new JsonArray(250, 350) },
        ["photo"] = new JsonObject { ["type"] = "Buffer", ["data"] = new JsonArray(137, 80, 78, 71) },
    }));
    ```

=== "Go"

    ```go title="Save a vector, JSON and bytes" linenums="1"
    saved, err := g.Sys.Db.SaveSingleOrMultiple(am.Save{
    	Instance: "mysql_8", Database: "inventory", Collection: "products",
    	SaveData: am.M{
    		"name":      "Mug",
    		"embedding": []any{0.12, 0.5, 0.33},
    		"details":   am.M{"color": "blue", "sizes": []any{250, 350}},
    		"photo":     am.M{"type": "Buffer", "data": []any{137, 80, 78, 71}},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="Save a vector, JSON and bytes" linenums="1"
    let saved = g.sys.db.save_single_or_multiple(
        Save::new("mysql_8", "inventory", "products", json!({
            "name": "Mug",
            "embedding": [0.12, 0.5, 0.33],
            "details": { "color": "blue", "sizes": [250, 350] },
            "photo": { "type": "Buffer", "data": [137, 80, 78, 71] },
        })),
    )?;
    ```

=== "Java"

    ```java title="Save a vector, JSON and bytes" linenums="1"
    var saved = g.sys.db.saveSingleOrMultiple(new Save("mysql_8", "inventory", "products", Map.of(
        "name", "Mug",
        "embedding", List.of(0.12, 0.5, 0.33),
        "details", Map.of("color", "blue", "sizes", List.of(250, 350)),
        "photo", Map.of("type", "Buffer", "data", List.of(137, 80, 78, 71))
    )));
    ```

=== "Kotlin"

    ```kotlin title="Save a vector, JSON and bytes" linenums="1"
    val saved = g.sys.db.saveSingleOrMultiple(
        Save("mysql_8", "inventory", "products", mapOf(
            "name" to "Mug",
            "embedding" to listOf(0.12, 0.5, 0.33),
            "details" to mapOf("color" to "blue", "sizes" to listOf(250, 350)),
            "photo" to mapOf("type" to "Buffer", "data" to listOf(137, 80, 78, 71)),
        )),
    )
    ```

<!-- --8<-- [end:body] -->

## Without a schema { #without-a-schema }

`g.sys.db.gen.saveSingleOrMultipleGen` takes the same arguments and calls the [save single or multiple generated API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-save-single-or-multiple-api.html#without-a-schema) : no schema, so the data is read and written as it is in the table, without the conversions, validations and defaults of the schema. It answers what the database gives : one row saved is the row on MongoDB, and a list of one row on PostgreSQL (`const [row] = [saved].flat()` reads both). MySQL, MariaDB and SQL Server do not answer the rows : [the API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-save-single-or-multiple-api.html#without-a-schema) says what they answer.

| Language | The call |
|---|---|
| TypeScript | `g.sys.db.gen.saveSingleOrMultipleGen(…)` |
| Python | `g.sys.db.gen.save_single_or_multiple_gen(…)` |
| PHP | `$g->sys->db->gen->saveSingleOrMultipleGen(…)` |
| C#, Go | `g.Sys.Db.Gen.SaveSingleOrMultipleGen(…)` |
| Rust | `g.sys.db.save_single_or_multiple_gen(Save::new(…))` |
| Java, Kotlin | `g.sys.db.gen.saveSingleOrMultipleGen(…)` |

## Related

- [Save single or multiple API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-save-single-or-multiple-api.html) · [Generated API from code](/v4/examples/sys/db/saveSingleOrMultiple.html#without-a-schema) · [The global object g](/v4/docs/pre-defined-terms/global-object-g.html)
