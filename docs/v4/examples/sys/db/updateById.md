---
title: "g.sys.db.updateById: Update a Row"
description: Update a single record in a collection based on its unique identifier using API Maker's g.sys.db.updateById method.
keywords: update, g.sys.db.updateById, update by id from code, code example, API Maker
---

# Update a row by id from code

<!-- --8<-- [start:body] -->

`g.sys.db.updateById` calls the [update by id schema API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-update-by-id-api.html) of any table from your code, with the same headers and query parameters as over HTTP. It returns the data. The whole envelope (`success`, `statusCode`, `data`, `totalCount`, `errors`…) comes back when `true` is passed as the second argument in TypeScript, and through `full` in the other languages : `g.sys.db.full` (`g.Sys.Db.Full` in C# and Go, `$g->sys->db->full` in PHP).


## Update by id

=== "TypeScript"

    ```typescript title="Update By Id" linenums="1"
    let updateById = await g.sys.db.updateById({
        instance: "mysql_8", database: "inventory", collection: "customers",
        id: 1,
        updateData: {
            "first_name": "MALLORY"
        }
    });
    ```

=== "Python"

    ```python title="Update By Id" linenums="1"
    update_by_id = await g.sys.db.update_by_id(
        'mysql_8', 'inventory', 'customers',
        1,
        update_data={
            'first_name': 'MALLORY',
        },
    )
    ```

=== "PHP"

    ```php title="Update By Id" linenums="1"
    $updateById = $g->sys->db->updateById(
        'mysql_8', 'inventory', 'customers',
        1,
        updateData: [
            'first_name' => 'MALLORY',
        ],
    );
    ```

=== "C#"

    ```csharp title="Update By Id" linenums="1"
    var updateById = await g.Sys.Db.UpdateById(new UpdateById("mysql_8", "inventory", "customers", 1)
    {
        UpdateData = new JsonObject
        {
            ["first_name"] = "MALLORY",
        },
    });
    ```

=== "Go"

    ```go title="Update By Id" linenums="1"
    updateById, err := g.Sys.Db.UpdateById(am.UpdateById{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Id: 1,
    	UpdateData: am.M{
    		"first_name": "MALLORY",
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="Update By Id" linenums="1"
    let update_by_id = g.sys.db.update_by_id(
        UpdateById::new("mysql_8", "inventory", "customers", json!(1))
            .update_data(json!({
                "first_name": "MALLORY",
            })),
    )?;
    ```

=== "Java"

    ```java title="Update By Id" linenums="1"
    var updateById = g.sys.db.updateById(new UpdateById("mysql_8", "inventory", "customers", 1)
        .updateData(Map.of(
            "first_name", "MALLORY"
        )));
    ```

=== "Kotlin"

    ```kotlin title="Update By Id" linenums="1"
    val updateById = g.sys.db.updateById(
        UpdateById("mysql_8", "inventory", "customers", 1)
            .updateData(mapOf(
                "first_name" to "MALLORY",
            )),
    )
    ```

## Update by id primaryKey override 

=== "TypeScript"

    ```typescript title="Update By Id primarykey override" linenums="1"
    let updateById = await g.sys.db.updateById({
        instance: "mysql_8", database: "inventory", collection: "customers",
        id: "Alice",
        primaryKey: "first_name",
        updateData: {
            "first_name": "MALLORY"
        }
    });
    ```

=== "Python"

    ```python title="Update By Id primarykey override" linenums="1"
    update_by_id = await g.sys.db.update_by_id(
        'mysql_8', 'inventory', 'customers',
        'Alice',
        primary_key='first_name',
        update_data={
            'first_name': 'MALLORY',
        },
    )
    ```

=== "PHP"

    ```php title="Update By Id primarykey override" linenums="1"
    $updateById = $g->sys->db->updateById(
        'mysql_8', 'inventory', 'customers',
        'Alice',
        primaryKey: 'first_name',
        updateData: [
            'first_name' => 'MALLORY',
        ],
    );
    ```

=== "C#"

    ```csharp title="Update By Id primarykey override" linenums="1"
    var updateById = await g.Sys.Db.UpdateById(new UpdateById("mysql_8", "inventory", "customers", "Alice")
    {
        PrimaryKey = "first_name",
        UpdateData = new JsonObject
        {
            ["first_name"] = "MALLORY",
        },
    });
    ```

=== "Go"

    ```go title="Update By Id primarykey override" linenums="1"
    updateById, err := g.Sys.Db.UpdateById(am.UpdateById{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Id:         "Alice",
    	PrimaryKey: "first_name",
    	UpdateData: am.M{
    		"first_name": "MALLORY",
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="Update By Id primarykey override" linenums="1"
    let update_by_id = g.sys.db.update_by_id(
        UpdateById::new("mysql_8", "inventory", "customers", "Alice")
            .primary_key("first_name")
            .update_data(json!({
                "first_name": "MALLORY",
            })),
    )?;
    ```

=== "Java"

    ```java title="Update By Id primarykey override" linenums="1"
    var updateById = g.sys.db.updateById(new UpdateById("mysql_8", "inventory", "customers", "Alice")
        .primaryKey("first_name")
        .updateData(Map.of(
            "first_name", "MALLORY"
        )));
    ```

=== "Kotlin"

    ```kotlin title="Update By Id primarykey override" linenums="1"
    val updateById = g.sys.db.updateById(
        UpdateById("mysql_8", "inventory", "customers", "Alice")
            .primaryKey("first_name")
            .updateData(mapOf(
                "first_name" to "MALLORY",
            )),
    )
    ```

## Update by id [upsert]

=== "TypeScript"

    ```typescript title="Update By Id with upsert" linenums="1"
    let updateById = await g.sys.db.updateById({
        instance: "mysql_8", database: "inventory", collection: "customers",
        id: "202",
        updateData: {
            "first_name": "MALLORY",
            "last_name": "ANI"
        },
        upsert: true
    });
    ```

=== "Python"

    ```python title="Update By Id with upsert" linenums="1"
    update_by_id = await g.sys.db.update_by_id(
        'mysql_8', 'inventory', 'customers',
        '202',
        update_data={
            'first_name': 'MALLORY',
            'last_name': 'ANI',
        },
        upsert=True,
    )
    ```

=== "PHP"

    ```php title="Update By Id with upsert" linenums="1"
    $updateById = $g->sys->db->updateById(
        'mysql_8', 'inventory', 'customers',
        '202',
        updateData: [
            'first_name' => 'MALLORY',
            'last_name' => 'ANI',
        ],
        upsert: true,
    );
    ```

=== "C#"

    ```csharp title="Update By Id with upsert" linenums="1"
    var updateById = await g.Sys.Db.UpdateById(new UpdateById("mysql_8", "inventory", "customers", "202")
    {
        UpdateData = new JsonObject
        {
            ["first_name"] = "MALLORY",
            ["last_name"] = "ANI",
        },
        Upsert = true,
    });
    ```

=== "Go"

    ```go title="Update By Id with upsert" linenums="1"
    updateById, err := g.Sys.Db.UpdateById(am.UpdateById{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Id: "202",
    	UpdateData: am.M{
    		"first_name": "MALLORY",
    		"last_name":  "ANI",
    	},
    	Upsert: true,
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="Update By Id with upsert" linenums="1"
    let update_by_id = g.sys.db.update_by_id(
        UpdateById::new("mysql_8", "inventory", "customers", "202")
            .update_data(json!({
                "first_name": "MALLORY",
                "last_name": "ANI",
            }))
            .upsert(true),
    )?;
    ```

=== "Java"

    ```java title="Update By Id with upsert" linenums="1"
    var updateById = g.sys.db.updateById(new UpdateById("mysql_8", "inventory", "customers", "202")
        .updateData(Map.of(
            "first_name", "MALLORY",
            "last_name", "ANI"
        ))
        .upsert(true));
    ```

=== "Kotlin"

    ```kotlin title="Update By Id with upsert" linenums="1"
    val updateById = g.sys.db.updateById(
        UpdateById("mysql_8", "inventory", "customers", "202")
            .updateData(mapOf(
                "first_name" to "MALLORY",
                "last_name" to "ANI",
            ))
            .upsert(true),
    )
    ```

## Update by id [returnDocument]  

=== "TypeScript"

    ```typescript title="Update By Id with returnDocument" linenums="1"
    let updateById = await g.sys.db.updateById({
        instance: "mysql_8", database: "inventory", collection: "customers",
        id: "202",
        updateData: {
            "first_name": "MALLORY"
        },
        returnDocument: 'before', // return old doc if value 'before'. Supported values are 'before' | 'after'.
    });
    ```

=== "Python"

    ```python title="Update By Id with returnDocument" linenums="1"
    update_by_id = await g.sys.db.update_by_id(
        'mysql_8', 'inventory', 'customers',
        '202',
        update_data={
            'first_name': 'MALLORY',
        },
        return_document='before',  # return old doc if value 'before'. Supported values are 'before' | 'after'.
    )
    ```

=== "PHP"

    ```php title="Update By Id with returnDocument" linenums="1"
    $updateById = $g->sys->db->updateById(
        'mysql_8', 'inventory', 'customers',
        '202',
        updateData: [
            'first_name' => 'MALLORY',
        ],
        returnDocument: 'before', // return old doc if value 'before'. Supported values are 'before' | 'after'.
    );
    ```

=== "C#"

    ```csharp title="Update By Id with returnDocument" linenums="1"
    var updateById = await g.Sys.Db.UpdateById(new UpdateById("mysql_8", "inventory", "customers", "202")
    {
        UpdateData = new JsonObject
        {
            ["first_name"] = "MALLORY",
        },
        ReturnDocument = "before", // return old doc if value 'before'. Supported values are 'before' | 'after'.
    });
    ```

=== "Go"

    ```go title="Update By Id with returnDocument" linenums="1"
    updateById, err := g.Sys.Db.UpdateById(am.UpdateById{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Id: "202",
    	UpdateData: am.M{
    		"first_name": "MALLORY",
    	},
    	ReturnDocument: "before", // return old doc if value 'before'. Supported values are 'before' | 'after'.
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="Update By Id with returnDocument" linenums="1"
    let update_by_id = g.sys.db.update_by_id(
        UpdateById::new("mysql_8", "inventory", "customers", "202")
            .update_data(json!({
                "first_name": "MALLORY",
            }))
            .return_document("before"), // return old doc if value 'before'. Supported values are 'before' | 'after'.
    )?;
    ```

=== "Java"

    ```java title="Update By Id with returnDocument" linenums="1"
    var updateById = g.sys.db.updateById(new UpdateById("mysql_8", "inventory", "customers", "202")
        .updateData(Map.of(
            "first_name", "MALLORY"
        ))
        .returnDocument("before")); // return old doc if value 'before'. Supported values are 'before' | 'after'.
    ```

=== "Kotlin"

    ```kotlin title="Update By Id with returnDocument" linenums="1"
    val updateById = g.sys.db.updateById(
        UpdateById("mysql_8", "inventory", "customers", "202")
            .updateData(mapOf(
                "first_name" to "MALLORY",
            ))
            .returnDocument("before"), // return old doc if value 'before'. Supported values are 'before' | 'after'.
    )
    ```

## Structure

=== "TypeScript"

    ```typescript title="Update by id with all params" linenums="1"
    let updateById = await g.sys.db.updateById({
        instance: "INSTANCE_NAME", database: 'DB_NAME', collection: "COLLECTION_NAME",
        id: 1008,
        primaryKey: "id",
        updateData: {
            "first_name": "Tanmay",
        },
        returnDocument: 'before', // return old doc if value 'before'. Supported values are 'before' | 'after'.
        select: "COLUMN_NAMES",
        upsert: false,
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

    ```python title="Update by id with all params" linenums="1"
    update_by_id = await g.sys.db.update_by_id(
        'INSTANCE_NAME', 'DB_NAME', 'COLLECTION_NAME',
        1008,
        primary_key='id',
        update_data={
            'first_name': 'Tanmay',
        },
        return_document='before',  # return old doc if value 'before'. Supported values are 'before' | 'after'.
        select='COLUMN_NAMES',
        upsert=False,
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

    ```php title="Update by id with all params" linenums="1"
    $updateById = $g->sys->db->updateById(
        'INSTANCE_NAME', 'DB_NAME', 'COLLECTION_NAME',
        1008,
        primaryKey: 'id',
        updateData: [
            'first_name' => 'Tanmay',
        ],
        returnDocument: 'before', // return old doc if value 'before'. Supported values are 'before' | 'after'.
        select: 'COLUMN_NAMES',
        upsert: false,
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

    ```csharp title="Update by id with all params" linenums="1"
    var updateById = await g.Sys.Db.UpdateById(new UpdateById("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME", 1008)
    {
        PrimaryKey = "id",
        UpdateData = new JsonObject
        {
            ["first_name"] = "Tanmay",
        },
        ReturnDocument = "before", // return old doc if value 'before'. Supported values are 'before' | 'after'.
        Select = "COLUMN_NAMES",
        Upsert = false,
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

    ```go title="Update by id with all params" linenums="1"
    updateById, err := g.Sys.Db.UpdateById(am.UpdateById{
    	Instance: "INSTANCE_NAME", Database: "DB_NAME", Collection: "COLLECTION_NAME",
    	Id:         1008,
    	PrimaryKey: "id",
    	UpdateData: am.M{
    		"first_name": "Tanmay",
    	},
    	ReturnDocument: "before", // return old doc if value 'before'. Supported values are 'before' | 'after'.
    	Select:         "COLUMN_NAMES",
    	Upsert:         false,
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

    ```rust title="Update by id with all params" linenums="1"
    let update_by_id = g.sys.db.update_by_id(
        UpdateById::new("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME", json!(1008))
            .primary_key("id")
            .update_data(json!({
                "first_name": "Tanmay",
            }))
            .return_document("before") // return old doc if value 'before'. Supported values are 'before' | 'after'.
            .select("COLUMN_NAMES")
            .upsert(false)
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

    ```java title="Update by id with all params" linenums="1"
    var updateById = g.sys.db.updateById(new UpdateById("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME", 1008)
        .primaryKey("id")
        .updateData(Map.of(
            "first_name", "Tanmay"
        ))
        .returnDocument("before") // return old doc if value 'before'. Supported values are 'before' | 'after'.
        .select("COLUMN_NAMES")
        .upsert(false)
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

    ```kotlin title="Update by id with all params" linenums="1"
    val updateById = g.sys.db.updateById(
        UpdateById("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME", 1008)
            .primaryKey("id")
            .updateData(mapOf(
                "first_name" to "Tanmay",
            ))
            .returnDocument("before") // return old doc if value 'before'. Supported values are 'before' | 'after'.
            .select("COLUMN_NAMES")
            .upsert(false)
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

    ```typescript title="Update the customer 1 of the tenant acme" linenums="1"
    let updateById = await g.sys.db.updateById({
        instance: "crm::acme", database: "crm", collection: "customers",
        id: 1,
        updateData: {
            "first_name": "MALLORY"
        }
    });
    ```

=== "Python"

    ```python title="Update the customer 1 of the tenant acme" linenums="1"
    update_by_id = await g.sys.db.update_by_id(
        'crm::acme', 'crm', 'customers',
        1,
        update_data={
            'first_name': 'MALLORY',
        },
    )
    ```

=== "PHP"

    ```php title="Update the customer 1 of the tenant acme" linenums="1"
    $updateById = $g->sys->db->updateById(
        'crm::acme', 'crm', 'customers',
        1,
        updateData: [
            'first_name' => 'MALLORY',
        ],
    );
    ```

=== "C#"

    ```csharp title="Update the customer 1 of the tenant acme" linenums="1"
    var updateById = await g.Sys.Db.UpdateById(new UpdateById("crm::acme", "crm", "customers", 1)
    {
        UpdateData = new JsonObject
        {
            ["first_name"] = "MALLORY",
        },
    });
    ```

=== "Go"

    ```go title="Update the customer 1 of the tenant acme" linenums="1"
    updateById, err := g.Sys.Db.UpdateById(am.UpdateById{
    	Instance: "crm::acme", Database: "crm", Collection: "customers",
    	Id: 1,
    	UpdateData: am.M{
    		"first_name": "MALLORY",
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="Update the customer 1 of the tenant acme" linenums="1"
    let update_by_id = g.sys.db.update_by_id(
        UpdateById::new("crm::acme", "crm", "customers", json!(1))
            .update_data(json!({
                "first_name": "MALLORY",
            })),
    )?;
    ```

=== "Java"

    ```java title="Update the customer 1 of the tenant acme" linenums="1"
    var updateById = g.sys.db.updateById(new UpdateById("crm::acme", "crm", "customers", 1)
        .updateData(Map.of(
            "first_name", "MALLORY"
        )));
    ```

=== "Kotlin"

    ```kotlin title="Update the customer 1 of the tenant acme" linenums="1"
    val updateById = g.sys.db.updateById(
        UpdateById("crm::acme", "crm", "customers", 1)
            .updateData(mapOf(
                "first_name" to "MALLORY",
            )),
    )
    ```

<!-- --8<-- [end:body] -->

## Without a schema { #without-a-schema }

`g.sys.db.gen.updateByIdGen` takes the same arguments and calls the [update by id generated API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-update-by-id-api.html#without-a-schema) : no schema, so the data is read and written as it is in the table, without the conversions, validations and defaults of the schema.

| Language | The call |
|---|---|
| TypeScript | `g.sys.db.gen.updateByIdGen(…)` |
| Python | `g.sys.db.gen.update_by_id_gen(…)` |
| PHP | `$g->sys->db->gen->updateByIdGen(…)` |
| C#, Go | `g.Sys.Db.Gen.UpdateByIdGen(…)` |
| Rust | `g.sys.db.update_by_id_gen(UpdateById::new(…))` |
| Java, Kotlin | `g.sys.db.gen.updateByIdGen(…)` |

## Related

- [Update by id API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-update-by-id-api.html) · [Generated API from code](/v4/examples/sys/db/updateById.html#without-a-schema) · [The global object g](/v4/docs/pre-defined-terms/global-object-g.html)
