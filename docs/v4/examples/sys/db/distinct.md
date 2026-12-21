---
title: "g.sys.db.distinct: Distinct Values"
description: Retrieve distinct values for a specified field in a collection using API Maker's g.sys.db.distinct method.
keywords: distinct, g.sys.db.distinct, distinct from code, code example, API Maker
---

# Distinct values from code

<!-- --8<-- [start:body] -->

`g.sys.db.distinct` calls the [distinct schema API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-distinct-api.html) of any table from your code, with the same headers and query parameters as over HTTP. It returns the data. The whole envelope (`success`, `statusCode`, `data`, `totalCount`, `errors`…) comes back when `true` is passed as the second argument in TypeScript, and through `full` in the other languages : `g.sys.db.full` (`g.Sys.Db.Full` in C# and Go, `$g->sys->db->full` in PHP).


## Simple distinct

=== "TypeScript"

    ```typescript title="Simple distinct" linenums="1"
    let distinct = await g.sys.db.distinct({
        instance: "mysql_8", database: "inventory", collection: "customers",
        distinctField: "first_name"
    });
    ```

=== "Python"

    ```python title="Simple distinct" linenums="1"
    distinct = await g.sys.db.distinct(
        'mysql_8', 'inventory', 'customers',
        'first_name',
    )
    ```

=== "PHP"

    ```php title="Simple distinct" linenums="1"
    $distinct = $g->sys->db->distinct(
        'mysql_8', 'inventory', 'customers',
        'first_name',
    );
    ```

=== "C#"

    ```csharp title="Simple distinct" linenums="1"
    var distinct = await g.Sys.Db.Distinct(new Distinct("mysql_8", "inventory", "customers", "first_name"));
    ```

=== "Go"

    ```go title="Simple distinct" linenums="1"
    distinct, err := g.Sys.Db.Distinct(am.Distinct{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	DistinctField: "first_name",
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="Simple distinct" linenums="1"
    let distinct = g.sys.db.distinct(Distinct::new("mysql_8", "inventory", "customers", "first_name"))?;
    ```

=== "Java"

    ```java title="Simple distinct" linenums="1"
    var distinct = g.sys.db.distinct(new Distinct("mysql_8", "inventory", "customers", "first_name"));
    ```

=== "Kotlin"

    ```kotlin title="Simple distinct" linenums="1"
    val distinct = g.sys.db.distinct(Distinct("mysql_8", "inventory", "customers", "first_name"))
    ```

## distinct with header

=== "TypeScript"

    ```typescript title="distinct with header" linenums="1"
    let distinct = await g.sys.db.distinct({
        instance: "mysql_8", database: "inventory", collection: "customers",
        distinctField: "first_name",
        headers: {
            "x-am-response-case": "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        },
    });
    ```

=== "Python"

    ```python title="distinct with header" linenums="1"
    distinct = await g.sys.db.distinct(
        'mysql_8', 'inventory', 'customers',
        'first_name',
        headers={
            'x-am-response-case': 'capitalCase',  # noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        },
    )
    ```

=== "PHP"

    ```php title="distinct with header" linenums="1"
    $distinct = $g->sys->db->distinct(
        'mysql_8', 'inventory', 'customers',
        'first_name',
        headers: [
            'x-am-response-case' => 'capitalCase', // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        ],
    );
    ```

=== "C#"

    ```csharp title="distinct with header" linenums="1"
    var distinct = await g.Sys.Db.Distinct(new Distinct("mysql_8", "inventory", "customers", "first_name")
    {
        Headers = new JsonObject
        {
            ["x-am-response-case"] = "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        },
    });
    ```

=== "Go"

    ```go title="distinct with header" linenums="1"
    distinct, err := g.Sys.Db.Distinct(am.Distinct{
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

    ```rust title="distinct with header" linenums="1"
    let distinct = g.sys.db.distinct(
        Distinct::new("mysql_8", "inventory", "customers", "first_name")
            .headers(json!({
                "x-am-response-case": "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
            })),
    )?;
    ```

=== "Java"

    ```java title="distinct with header" linenums="1"
    var distinct = g.sys.db.distinct(new Distinct("mysql_8", "inventory", "customers", "first_name")
        .headers(Map.of(
            "x-am-response-case", "capitalCase" // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        )));
    ```

=== "Kotlin"

    ```kotlin title="distinct with header" linenums="1"
    val distinct = g.sys.db.distinct(
        Distinct("mysql_8", "inventory", "customers", "first_name")
            .headers(mapOf(
                "x-am-response-case" to "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
            )),
    )
    ```

## distinct with order
### ascending

=== "TypeScript"

    ```typescript title="distinct with order" linenums="1"
    let distinct = await g.sys.db.distinct({
        instance: "mysql_8", database: "inventory", collection: "customers",
        distinctField: "first_name",
        order: "asc"
    });
    ```

=== "Python"

    ```python title="distinct with order" linenums="1"
    distinct = await g.sys.db.distinct(
        'mysql_8', 'inventory', 'customers',
        'first_name',
        order='asc',
    )
    ```

=== "PHP"

    ```php title="distinct with order" linenums="1"
    $distinct = $g->sys->db->distinct(
        'mysql_8', 'inventory', 'customers',
        'first_name',
        order: 'asc',
    );
    ```

=== "C#"

    ```csharp title="distinct with order" linenums="1"
    var distinct = await g.Sys.Db.Distinct(new Distinct("mysql_8", "inventory", "customers", "first_name")
    {
        Order = "asc",
    });
    ```

=== "Go"

    ```go title="distinct with order" linenums="1"
    distinct, err := g.Sys.Db.Distinct(am.Distinct{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	DistinctField: "first_name",
    	Order:         "asc",
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="distinct with order" linenums="1"
    let distinct = g.sys.db.distinct(
        Distinct::new("mysql_8", "inventory", "customers", "first_name")
            .order("asc"),
    )?;
    ```

=== "Java"

    ```java title="distinct with order" linenums="1"
    var distinct = g.sys.db.distinct(new Distinct("mysql_8", "inventory", "customers", "first_name")
        .order("asc"));
    ```

=== "Kotlin"

    ```kotlin title="distinct with order" linenums="1"
    val distinct = g.sys.db.distinct(
        Distinct("mysql_8", "inventory", "customers", "first_name")
            .order("asc"),
    )
    ```

### descending

=== "TypeScript"

    ```typescript title="distinct with header" linenums="1"
    let distinct = await g.sys.db.distinct({
        instance: "mysql_8", database: "inventory", collection: "customers",
        distinctField: "first_name",
        order: "desc"
    });
    ```

=== "Python"

    ```python title="distinct with header" linenums="1"
    distinct = await g.sys.db.distinct(
        'mysql_8', 'inventory', 'customers',
        'first_name',
        order='desc',
    )
    ```

=== "PHP"

    ```php title="distinct with header" linenums="1"
    $distinct = $g->sys->db->distinct(
        'mysql_8', 'inventory', 'customers',
        'first_name',
        order: 'desc',
    );
    ```

=== "C#"

    ```csharp title="distinct with header" linenums="1"
    var distinct = await g.Sys.Db.Distinct(new Distinct("mysql_8", "inventory", "customers", "first_name")
    {
        Order = "desc",
    });
    ```

=== "Go"

    ```go title="distinct with header" linenums="1"
    distinct, err := g.Sys.Db.Distinct(am.Distinct{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	DistinctField: "first_name",
    	Order:         "desc",
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="distinct with header" linenums="1"
    let distinct = g.sys.db.distinct(
        Distinct::new("mysql_8", "inventory", "customers", "first_name")
            .order("desc"),
    )?;
    ```

=== "Java"

    ```java title="distinct with header" linenums="1"
    var distinct = g.sys.db.distinct(new Distinct("mysql_8", "inventory", "customers", "first_name")
        .order("desc"));
    ```

=== "Kotlin"

    ```kotlin title="distinct with header" linenums="1"
    val distinct = g.sys.db.distinct(
        Distinct("mysql_8", "inventory", "customers", "first_name")
            .order("desc"),
    )
    ```

## Structure

=== "TypeScript"

    ```typescript title="Distinct method" linenums="1"
    let distinct = await g.sys.db.distinct({
        instance: "INSTANCE_NAME", database: 'DB_NAME', collection: "COLLECTION_NAME",
        distinctField: "COLUMN_NAME",
        order: "asc", // asc | desc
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

    ```python title="Distinct method" linenums="1"
    distinct = await g.sys.db.distinct(
        'INSTANCE_NAME', 'DB_NAME', 'COLLECTION_NAME',
        'COLUMN_NAME',
        order='asc',  # asc | desc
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

    ```php title="Distinct method" linenums="1"
    $distinct = $g->sys->db->distinct(
        'INSTANCE_NAME', 'DB_NAME', 'COLLECTION_NAME',
        'COLUMN_NAME',
        order: 'asc', // asc | desc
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

    ```csharp title="Distinct method" linenums="1"
    var distinct = await g.Sys.Db.Distinct(new Distinct("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME", "COLUMN_NAME")
    {
        Order = "asc", // asc | desc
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

    ```go title="Distinct method" linenums="1"
    distinct, err := g.Sys.Db.Distinct(am.Distinct{
    	Instance: "INSTANCE_NAME", Database: "DB_NAME", Collection: "COLLECTION_NAME",
    	DistinctField: "COLUMN_NAME",
    	Order:         "asc", // asc | desc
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

    ```rust title="Distinct method" linenums="1"
    let distinct = g.sys.db.distinct(
        Distinct::new("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME", "COLUMN_NAME")
            .order("asc") // asc | desc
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

    ```java title="Distinct method" linenums="1"
    var distinct = g.sys.db.distinct(new Distinct("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME", "COLUMN_NAME")
        .order("asc") // asc | desc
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

    ```kotlin title="Distinct method" linenums="1"
    val distinct = g.sys.db.distinct(
        Distinct("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME", "COLUMN_NAME")
            .order("asc") // asc | desc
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

    ```typescript title="Distinct first names of the customers of the tenant acme" linenums="1"
    let distinct = await g.sys.db.distinct({
        instance: "crm::acme", database: "crm", collection: "customers",
        distinctField: "first_name"
    });
    ```

=== "Python"

    ```python title="Distinct first names of the customers of the tenant acme" linenums="1"
    distinct = await g.sys.db.distinct(
        'crm::acme', 'crm', 'customers',
        'first_name',
    )
    ```

=== "PHP"

    ```php title="Distinct first names of the customers of the tenant acme" linenums="1"
    $distinct = $g->sys->db->distinct(
        'crm::acme', 'crm', 'customers',
        'first_name',
    );
    ```

=== "C#"

    ```csharp title="Distinct first names of the customers of the tenant acme" linenums="1"
    var distinct = await g.Sys.Db.Distinct(new Distinct("crm::acme", "crm", "customers", "first_name"));
    ```

=== "Go"

    ```go title="Distinct first names of the customers of the tenant acme" linenums="1"
    distinct, err := g.Sys.Db.Distinct(am.Distinct{
    	Instance: "crm::acme", Database: "crm", Collection: "customers",
    	DistinctField: "first_name",
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="Distinct first names of the customers of the tenant acme" linenums="1"
    let distinct = g.sys.db.distinct(Distinct::new("crm::acme", "crm", "customers", "first_name"))?;
    ```

=== "Java"

    ```java title="Distinct first names of the customers of the tenant acme" linenums="1"
    var distinct = g.sys.db.distinct(new Distinct("crm::acme", "crm", "customers", "first_name"));
    ```

=== "Kotlin"

    ```kotlin title="Distinct first names of the customers of the tenant acme" linenums="1"
    val distinct = g.sys.db.distinct(Distinct("crm::acme", "crm", "customers", "first_name"))
    ```

<!-- --8<-- [end:body] -->

## Without a schema { #without-a-schema }

`g.sys.db.gen.distinctGen` takes the same arguments and calls the [distinct generated API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-distinct-api.html#without-a-schema) : no schema, so the data is read and written as it is in the table, without the conversions, validations and defaults of the schema.

| Language | The call |
|---|---|
| TypeScript | `g.sys.db.gen.distinctGen(…)` |
| Python | `g.sys.db.gen.distinct_gen(…)` |
| PHP | `$g->sys->db->gen->distinctGen(…)` |
| C#, Go | `g.Sys.Db.Gen.DistinctGen(…)` |
| Rust | `g.sys.db.distinct_gen(Distinct::new(…))` |
| Java, Kotlin | `g.sys.db.gen.distinctGen(…)` |

## Related

- [Distinct API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-distinct-api.html) · [Generated API from code](/v4/examples/sys/db/distinct.html#without-a-schema) · [The global object g](/v4/docs/pre-defined-terms/global-object-g.html)
