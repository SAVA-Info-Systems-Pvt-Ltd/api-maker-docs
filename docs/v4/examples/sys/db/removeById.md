---
title: "g.sys.db.removeById: Delete a Row"
description: Delete a single record from a collection based on its unique identifier using API Maker's g.sys.db.removeById method.
keywords: remove, g.sys.db.removeById, remove by id from code, code example, API Maker
---

# Remove a row by id from code

<!-- --8<-- [start:body] -->

`g.sys.db.removeById` calls the [remove by id schema API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-remove-by-id-api.html) of any table from your code, with the same headers and query parameters as over HTTP. It returns the data. The whole envelope (`success`, `statusCode`, `data`, `totalCount`, `errors`…) comes back when `true` is passed as the second argument in TypeScript, and through `full` in the other languages : `g.sys.db.full` (`g.Sys.Db.Full` in C# and Go, `$g->sys->db->full` in PHP).


## Remove By Id

=== "TypeScript"

    ```typescript title="Remove By Id" linenums="1"
    let removeById = await g.sys.db.removeById({
        instance: "mysql_8", database: "inventory", collection: "customers",
        id: 101
    });
    ```

=== "Python"

    ```python title="Remove By Id" linenums="1"
    remove_by_id = await g.sys.db.remove_by_id(
        'mysql_8', 'inventory', 'customers',
        101,
    )
    ```

=== "PHP"

    ```php title="Remove By Id" linenums="1"
    $removeById = $g->sys->db->removeById(
        'mysql_8', 'inventory', 'customers',
        101,
    );
    ```

=== "C#"

    ```csharp title="Remove By Id" linenums="1"
    var removeById = await g.Sys.Db.RemoveById(new RemoveById("mysql_8", "inventory", "customers", 101));
    ```

=== "Go"

    ```go title="Remove By Id" linenums="1"
    removeById, err := g.Sys.Db.RemoveById(am.RemoveById{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Id: 101,
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="Remove By Id" linenums="1"
    let remove_by_id = g.sys.db.remove_by_id(RemoveById::new("mysql_8", "inventory", "customers", json!(101)))?;
    ```

=== "Java"

    ```java title="Remove By Id" linenums="1"
    var removeById = g.sys.db.removeById(new RemoveById("mysql_8", "inventory", "customers", 101));
    ```

=== "Kotlin"

    ```kotlin title="Remove By Id" linenums="1"
    val removeById = g.sys.db.removeById(RemoveById("mysql_8", "inventory", "customers", 101))
    ```

## Remove By Id [primaryKey] override

=== "TypeScript"

    ```typescript title="Remove By Id primary key override" linenums="1"
    let removeById = await g.sys.db.removeById({
        instance: "mysql_8", database: "inventory", collection: "customers",
        id: "Bob",
        primaryKey: "first_name"
    });
    ```

=== "Python"

    ```python title="Remove By Id primary key override" linenums="1"
    remove_by_id = await g.sys.db.remove_by_id(
        'mysql_8', 'inventory', 'customers',
        'Bob',
        primary_key='first_name',
    )
    ```

=== "PHP"

    ```php title="Remove By Id primary key override" linenums="1"
    $removeById = $g->sys->db->removeById(
        'mysql_8', 'inventory', 'customers',
        'Bob',
        primaryKey: 'first_name',
    );
    ```

=== "C#"

    ```csharp title="Remove By Id primary key override" linenums="1"
    var removeById = await g.Sys.Db.RemoveById(new RemoveById("mysql_8", "inventory", "customers", "Bob")
    {
        PrimaryKey = "first_name",
    });
    ```

=== "Go"

    ```go title="Remove By Id primary key override" linenums="1"
    removeById, err := g.Sys.Db.RemoveById(am.RemoveById{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Id:         "Bob",
    	PrimaryKey: "first_name",
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="Remove By Id primary key override" linenums="1"
    let remove_by_id = g.sys.db.remove_by_id(
        RemoveById::new("mysql_8", "inventory", "customers", "Bob")
            .primary_key("first_name"),
    )?;
    ```

=== "Java"

    ```java title="Remove By Id primary key override" linenums="1"
    var removeById = g.sys.db.removeById(new RemoveById("mysql_8", "inventory", "customers", "Bob")
        .primaryKey("first_name"));
    ```

=== "Kotlin"

    ```kotlin title="Remove By Id primary key override" linenums="1"
    val removeById = g.sys.db.removeById(
        RemoveById("mysql_8", "inventory", "customers", "Bob")
            .primaryKey("first_name"),
    )
    ```

## removeById [header]

=== "TypeScript"

    ```typescript title="Remove By Id header" linenums="1"
    let removeById = await g.sys.db.removeById({
        instance: "mysql_8", database: "inventory", collection: "customers",
        id: "Bob",
        primaryKey: "first_name",
        headers: {
            "x-am-response-case": "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        },
    });
    ```

=== "Python"

    ```python title="Remove By Id header" linenums="1"
    remove_by_id = await g.sys.db.remove_by_id(
        'mysql_8', 'inventory', 'customers',
        'Bob',
        primary_key='first_name',
        headers={
            'x-am-response-case': 'capitalCase',  # noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        },
    )
    ```

=== "PHP"

    ```php title="Remove By Id header" linenums="1"
    $removeById = $g->sys->db->removeById(
        'mysql_8', 'inventory', 'customers',
        'Bob',
        primaryKey: 'first_name',
        headers: [
            'x-am-response-case' => 'capitalCase', // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        ],
    );
    ```

=== "C#"

    ```csharp title="Remove By Id header" linenums="1"
    var removeById = await g.Sys.Db.RemoveById(new RemoveById("mysql_8", "inventory", "customers", "Bob")
    {
        PrimaryKey = "first_name",
        Headers = new JsonObject
        {
            ["x-am-response-case"] = "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        },
    });
    ```

=== "Go"

    ```go title="Remove By Id header" linenums="1"
    removeById, err := g.Sys.Db.RemoveById(am.RemoveById{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Id:         "Bob",
    	PrimaryKey: "first_name",
    	Headers: am.M{
    		"x-am-response-case": "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="Remove By Id header" linenums="1"
    let remove_by_id = g.sys.db.remove_by_id(
        RemoveById::new("mysql_8", "inventory", "customers", "Bob")
            .primary_key("first_name")
            .headers(json!({
                "x-am-response-case": "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
            })),
    )?;
    ```

=== "Java"

    ```java title="Remove By Id header" linenums="1"
    var removeById = g.sys.db.removeById(new RemoveById("mysql_8", "inventory", "customers", "Bob")
        .primaryKey("first_name")
        .headers(Map.of(
            "x-am-response-case", "capitalCase" // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        )));
    ```

=== "Kotlin"

    ```kotlin title="Remove By Id header" linenums="1"
    val removeById = g.sys.db.removeById(
        RemoveById("mysql_8", "inventory", "customers", "Bob")
            .primaryKey("first_name")
            .headers(mapOf(
                "x-am-response-case" to "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
            )),
    )
    ```

## Structure

=== "TypeScript"

    ```typescript title="Remove by id with all params" linenums="1"
    let removeById = await g.sys.db.removeById({
        instance: "INSTANCE_NAME", database: 'DB_NAME', collection: "COLLECTION_NAME",
        id: 7878,
        primaryKey: "COLUMN_NAME",
        select: "COMMA_SEPARATED_COLUMN_NAMES",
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

    ```python title="Remove by id with all params" linenums="1"
    remove_by_id = await g.sys.db.remove_by_id(
        'INSTANCE_NAME', 'DB_NAME', 'COLLECTION_NAME',
        7878,
        primary_key='COLUMN_NAME',
        select='COMMA_SEPARATED_COLUMN_NAMES',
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

    ```php title="Remove by id with all params" linenums="1"
    $removeById = $g->sys->db->removeById(
        'INSTANCE_NAME', 'DB_NAME', 'COLLECTION_NAME',
        7878,
        primaryKey: 'COLUMN_NAME',
        select: 'COMMA_SEPARATED_COLUMN_NAMES',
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

    ```csharp title="Remove by id with all params" linenums="1"
    var removeById = await g.Sys.Db.RemoveById(new RemoveById("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME", 7878)
    {
        PrimaryKey = "COLUMN_NAME",
        Select = "COMMA_SEPARATED_COLUMN_NAMES",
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

    ```go title="Remove by id with all params" linenums="1"
    removeById, err := g.Sys.Db.RemoveById(am.RemoveById{
    	Instance: "INSTANCE_NAME", Database: "DB_NAME", Collection: "COLLECTION_NAME",
    	Id:         7878,
    	PrimaryKey: "COLUMN_NAME",
    	Select:     "COMMA_SEPARATED_COLUMN_NAMES",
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

    ```rust title="Remove by id with all params" linenums="1"
    let remove_by_id = g.sys.db.remove_by_id(
        RemoveById::new("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME", json!(7878))
            .primary_key("COLUMN_NAME")
            .select("COMMA_SEPARATED_COLUMN_NAMES")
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

    ```java title="Remove by id with all params" linenums="1"
    var removeById = g.sys.db.removeById(new RemoveById("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME", 7878)
        .primaryKey("COLUMN_NAME")
        .select("COMMA_SEPARATED_COLUMN_NAMES")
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

    ```kotlin title="Remove by id with all params" linenums="1"
    val removeById = g.sys.db.removeById(
        RemoveById("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME", 7878)
            .primaryKey("COLUMN_NAME")
            .select("COMMA_SEPARATED_COLUMN_NAMES")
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

    ```typescript title="Remove the customer 101 of the tenant acme" linenums="1"
    let removeById = await g.sys.db.removeById({
        instance: "crm::acme", database: "crm", collection: "customers",
        id: 101
    });
    ```

=== "Python"

    ```python title="Remove the customer 101 of the tenant acme" linenums="1"
    remove_by_id = await g.sys.db.remove_by_id(
        'crm::acme', 'crm', 'customers',
        101,
    )
    ```

=== "PHP"

    ```php title="Remove the customer 101 of the tenant acme" linenums="1"
    $removeById = $g->sys->db->removeById(
        'crm::acme', 'crm', 'customers',
        101,
    );
    ```

=== "C#"

    ```csharp title="Remove the customer 101 of the tenant acme" linenums="1"
    var removeById = await g.Sys.Db.RemoveById(new RemoveById("crm::acme", "crm", "customers", 101));
    ```

=== "Go"

    ```go title="Remove the customer 101 of the tenant acme" linenums="1"
    removeById, err := g.Sys.Db.RemoveById(am.RemoveById{
    	Instance: "crm::acme", Database: "crm", Collection: "customers",
    	Id: 101,
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="Remove the customer 101 of the tenant acme" linenums="1"
    let remove_by_id = g.sys.db.remove_by_id(RemoveById::new("crm::acme", "crm", "customers", json!(101)))?;
    ```

=== "Java"

    ```java title="Remove the customer 101 of the tenant acme" linenums="1"
    var removeById = g.sys.db.removeById(new RemoveById("crm::acme", "crm", "customers", 101));
    ```

=== "Kotlin"

    ```kotlin title="Remove the customer 101 of the tenant acme" linenums="1"
    val removeById = g.sys.db.removeById(RemoveById("crm::acme", "crm", "customers", 101))
    ```

<!-- --8<-- [end:body] -->

## Without a schema { #without-a-schema }

`g.sys.db.gen.removeByIdGen` takes the same arguments and calls the [remove by id generated API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-remove-by-id-api.html#without-a-schema) : no schema, so the data is read and written as it is in the table, without the conversions, validations and defaults of the schema.

| Language | The call |
|---|---|
| TypeScript | `g.sys.db.gen.removeByIdGen(…)` |
| Python | `g.sys.db.gen.remove_by_id_gen(…)` |
| PHP | `$g->sys->db->gen->removeByIdGen(…)` |
| C#, Go | `g.Sys.Db.Gen.RemoveByIdGen(…)` |
| Rust | `g.sys.db.remove_by_id_gen(RemoveById::new(…))` |
| Java, Kotlin | `g.sys.db.gen.removeByIdGen(…)` |

## Related

- [Remove by id API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-remove-by-id-api.html) · [Generated API from code](/v4/examples/sys/db/removeById.html#without-a-schema) · [The global object g](/v4/docs/pre-defined-terms/global-object-g.html)
