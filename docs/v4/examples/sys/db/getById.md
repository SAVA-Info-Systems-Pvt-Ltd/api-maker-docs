---
title: "g.sys.db.getById: Get a Row from Code"
description: Retrieve a single record from a collection based on its unique identifier using API Maker's g.sys.db.getById method.
keywords: get, g.sys.db.getById, get by id from code, code example, API Maker
---

# Get a row by id from code

<!-- --8<-- [start:body] -->

`g.sys.db.getById` calls the [get by id schema API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-get-by-id-api.html) of any table from your code, with the same headers and query parameters as over HTTP. It returns the data. The whole envelope (`success`, `statusCode`, `data`, `totalCount`, `errors`…) comes back when `true` is passed as the second argument in TypeScript, and through `full` in the other languages : `g.sys.db.full` (`g.Sys.Db.Full` in C# and Go, `$g->sys->db->full` in PHP).


## Get by id

=== "TypeScript"

    ```typescript title="Get by id from table" linenums="1"
    let getById = await g.sys.db.getById({
        instance: "mysql_8", database: "inventory", collection: "customers",
        id: 2
    });
    ```

=== "Python"

    ```python title="Get by id from table" linenums="1"
    get_by_id = await g.sys.db.get_by_id(
        'mysql_8', 'inventory', 'customers',
        2,
    )
    ```

=== "PHP"

    ```php title="Get by id from table" linenums="1"
    $getById = $g->sys->db->getById(
        'mysql_8', 'inventory', 'customers',
        2,
    );
    ```

=== "C#"

    ```csharp title="Get by id from table" linenums="1"
    var getById = await g.Sys.Db.GetById(new GetById("mysql_8", "inventory", "customers", 2));
    ```

=== "Go"

    ```go title="Get by id from table" linenums="1"
    getById, err := g.Sys.Db.GetById(am.GetById{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Id: 2,
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="Get by id from table" linenums="1"
    let get_by_id = g.sys.db.get_by_id(GetById::new("mysql_8", "inventory", "customers", json!(2)))?;
    ```

=== "Java"

    ```java title="Get by id from table" linenums="1"
    var getById = g.sys.db.getById(new GetById("mysql_8", "inventory", "customers", 2));
    ```

=== "Kotlin"

    ```kotlin title="Get by id from table" linenums="1"
    val getById = g.sys.db.getById(GetById("mysql_8", "inventory", "customers", 2))
    ```

## With [primaryKey] override

=== "TypeScript"

    ```typescript title="Get by id with primary key override" linenums="1"
    let getById= await g.sys.db.getById({
        instance: "mysql_8", database: "inventory", collection: "customers",
        id: "NICK",
        primaryKey:"first_name",
    });
    ```

=== "Python"

    ```python title="Get by id with primary key override" linenums="1"
    get_by_id = await g.sys.db.get_by_id(
        'mysql_8', 'inventory', 'customers',
        'NICK',
        primary_key='first_name',
    )
    ```

=== "PHP"

    ```php title="Get by id with primary key override" linenums="1"
    $getById = $g->sys->db->getById(
        'mysql_8', 'inventory', 'customers',
        'NICK',
        primaryKey: 'first_name',
    );
    ```

=== "C#"

    ```csharp title="Get by id with primary key override" linenums="1"
    var getById = await g.Sys.Db.GetById(new GetById("mysql_8", "inventory", "customers", "NICK")
    {
        PrimaryKey = "first_name",
    });
    ```

=== "Go"

    ```go title="Get by id with primary key override" linenums="1"
    getById, err := g.Sys.Db.GetById(am.GetById{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Id:         "NICK",
    	PrimaryKey: "first_name",
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="Get by id with primary key override" linenums="1"
    let get_by_id = g.sys.db.get_by_id(
        GetById::new("mysql_8", "inventory", "customers", "NICK")
            .primary_key("first_name"),
    )?;
    ```

=== "Java"

    ```java title="Get by id with primary key override" linenums="1"
    var getById = g.sys.db.getById(new GetById("mysql_8", "inventory", "customers", "NICK")
        .primaryKey("first_name"));
    ```

=== "Kotlin"

    ```kotlin title="Get by id with primary key override" linenums="1"
    val getById = g.sys.db.getById(
        GetById("mysql_8", "inventory", "customers", "NICK")
            .primaryKey("first_name"),
    )
    ```

## With header

=== "TypeScript"

    ```typescript title="Get by id with header" linenums="1"
    let getById = await g.sys.db.getById({
        instance: "mysql_8", database: "inventory", collection: "customers",
        id: 2,
        headers: {
            "x-am-response-case": "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        },
    });
    ```

=== "Python"

    ```python title="Get by id with header" linenums="1"
    get_by_id = await g.sys.db.get_by_id(
        'mysql_8', 'inventory', 'customers',
        2,
        headers={
            'x-am-response-case': 'capitalCase',  # noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        },
    )
    ```

=== "PHP"

    ```php title="Get by id with header" linenums="1"
    $getById = $g->sys->db->getById(
        'mysql_8', 'inventory', 'customers',
        2,
        headers: [
            'x-am-response-case' => 'capitalCase', // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        ],
    );
    ```

=== "C#"

    ```csharp title="Get by id with header" linenums="1"
    var getById = await g.Sys.Db.GetById(new GetById("mysql_8", "inventory", "customers", 2)
    {
        Headers = new JsonObject
        {
            ["x-am-response-case"] = "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        },
    });
    ```

=== "Go"

    ```go title="Get by id with header" linenums="1"
    getById, err := g.Sys.Db.GetById(am.GetById{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Id: 2,
    	Headers: am.M{
    		"x-am-response-case": "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="Get by id with header" linenums="1"
    let get_by_id = g.sys.db.get_by_id(
        GetById::new("mysql_8", "inventory", "customers", json!(2))
            .headers(json!({
                "x-am-response-case": "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
            })),
    )?;
    ```

=== "Java"

    ```java title="Get by id with header" linenums="1"
    var getById = g.sys.db.getById(new GetById("mysql_8", "inventory", "customers", 2)
        .headers(Map.of(
            "x-am-response-case", "capitalCase" // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        )));
    ```

=== "Kotlin"

    ```kotlin title="Get by id with header" linenums="1"
    val getById = g.sys.db.getById(
        GetById("mysql_8", "inventory", "customers", 2)
            .headers(mapOf(
                "x-am-response-case" to "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
            )),
    )
    ```

## Structure

=== "TypeScript"

    ```typescript title="Get by id with all params" linenums="1"
    let getById = await g.sys.db.getById({
        instance: "INSTANCE_NAME", database: 'DB_NAME', collection: "COLLECTION_NAME",
        id: 100050,
        primaryKey: 'COLUMN_NAME',
        select: "COMMA_SEPARATED_COLUMN_NAMES",
        deep: [{ // string, string[], array of objects are supported
            s_key: "customer_id",
            t_key: "owner_id",
            t_col: "products",
            select: "proName,proDescription,proPrice"
        }],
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

    ```python title="Get by id with all params" linenums="1"
    get_by_id = await g.sys.db.get_by_id(
        'INSTANCE_NAME', 'DB_NAME', 'COLLECTION_NAME',
        100050,
        primary_key='COLUMN_NAME',
        select='COMMA_SEPARATED_COLUMN_NAMES',
        deep=[
            DeepItem(
                # string, string[], array of objects are supported
                'customer_id',
                t_key='owner_id',
                t_col='products',
                select='proName,proDescription,proPrice',
            ),
        ],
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

    ```php title="Get by id with all params" linenums="1"
    $getById = $g->sys->db->getById(
        'INSTANCE_NAME', 'DB_NAME', 'COLLECTION_NAME',
        100050,
        primaryKey: 'COLUMN_NAME',
        select: 'COMMA_SEPARATED_COLUMN_NAMES',
        deep: [
            new DeepItem(
                // string, string[], array of objects are supported
                'customer_id',
                tKey: 'owner_id',
                tCol: 'products',
                select: 'proName,proDescription,proPrice',
            ),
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

    ```csharp title="Get by id with all params" linenums="1"
    var getById = await g.Sys.Db.GetById(new GetById("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME", 100050)
    {
        PrimaryKey = "COLUMN_NAME",
        Select = "COMMA_SEPARATED_COLUMN_NAMES",
        Deep = new[]
        {
            new DeepItem("customer_id")
            {
                TKey = "owner_id",
                TCol = "products",
                Select = "proName,proDescription,proPrice",
            },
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

    ```go title="Get by id with all params" linenums="1"
    getById, err := g.Sys.Db.GetById(am.GetById{
    	Instance: "INSTANCE_NAME", Database: "DB_NAME", Collection: "COLLECTION_NAME",
    	Id:         100050,
    	PrimaryKey: "COLUMN_NAME",
    	Select:     "COMMA_SEPARATED_COLUMN_NAMES",
    	Deep: []am.DeepItem{
    		{
    			// string, string[], array of objects are supported
    			SKey:   "customer_id",
    			TKey:   "owner_id",
    			TCol:   "products",
    			Select: "proName,proDescription,proPrice",
    		},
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

    ```rust title="Get by id with all params" linenums="1"
    let get_by_id = g.sys.db.get_by_id(
        GetById::new("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME", json!(100050))
            .primary_key("COLUMN_NAME")
            .select("COMMA_SEPARATED_COLUMN_NAMES")
            .deep(vec![
                DeepItem::new("customer_id")
                    .t_key("owner_id")
                    .t_col("products")
                    .select("proName,proDescription,proPrice"),
            ])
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

    ```java title="Get by id with all params" linenums="1"
    var getById = g.sys.db.getById(new GetById("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME", 100050)
        .primaryKey("COLUMN_NAME")
        .select("COMMA_SEPARATED_COLUMN_NAMES")
        .deep(List.of(
            new DeepItem("customer_id")
                .tKey("owner_id")
                .tCol("products")
                .select("proName,proDescription,proPrice")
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

    ```kotlin title="Get by id with all params" linenums="1"
    val getById = g.sys.db.getById(
        GetById("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME", 100050)
            .primaryKey("COLUMN_NAME")
            .select("COMMA_SEPARATED_COLUMN_NAMES")
            .deep(listOf(
                DeepItem("customer_id")
                    .tKey("owner_id")
                    .tCol("products")
                    .select("proName,proDescription,proPrice"),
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

    ```typescript title="Get the customer 1 of the tenant acme" linenums="1"
    let getById = await g.sys.db.getById({
        instance: "crm::acme", database: "crm", collection: "customers",
        id: 1
    });
    ```

=== "Python"

    ```python title="Get the customer 1 of the tenant acme" linenums="1"
    get_by_id = await g.sys.db.get_by_id(
        'crm::acme', 'crm', 'customers',
        1,
    )
    ```

=== "PHP"

    ```php title="Get the customer 1 of the tenant acme" linenums="1"
    $getById = $g->sys->db->getById(
        'crm::acme', 'crm', 'customers',
        1,
    );
    ```

=== "C#"

    ```csharp title="Get the customer 1 of the tenant acme" linenums="1"
    var getById = await g.Sys.Db.GetById(new GetById("crm::acme", "crm", "customers", 1));
    ```

=== "Go"

    ```go title="Get the customer 1 of the tenant acme" linenums="1"
    getById, err := g.Sys.Db.GetById(am.GetById{
    	Instance: "crm::acme", Database: "crm", Collection: "customers",
    	Id: 1,
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="Get the customer 1 of the tenant acme" linenums="1"
    let get_by_id = g.sys.db.get_by_id(GetById::new("crm::acme", "crm", "customers", json!(1)))?;
    ```

=== "Java"

    ```java title="Get the customer 1 of the tenant acme" linenums="1"
    var getById = g.sys.db.getById(new GetById("crm::acme", "crm", "customers", 1));
    ```

=== "Kotlin"

    ```kotlin title="Get the customer 1 of the tenant acme" linenums="1"
    val getById = g.sys.db.getById(GetById("crm::acme", "crm", "customers", 1))
    ```

<!-- --8<-- [end:body] -->

## Without a schema { #without-a-schema }

`g.sys.db.gen.getByIdGen` takes the same arguments and calls the [get by id generated API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-get-by-id-api.html#without-a-schema) : no schema, so the data is read and written as it is in the table, without the conversions, validations and defaults of the schema.

| Language | The call |
|---|---|
| TypeScript | `g.sys.db.gen.getByIdGen(…)` |
| Python | `g.sys.db.gen.get_by_id_gen(…)` |
| PHP | `$g->sys->db->gen->getByIdGen(…)` |
| C#, Go | `g.Sys.Db.Gen.GetByIdGen(…)` |
| Rust | `g.sys.db.get_by_id_gen(GetById::new(…))` |
| Java, Kotlin | `g.sys.db.gen.getByIdGen(…)` |

## Related

- [Get by id API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-get-by-id-api.html) · [Generated API from code](/v4/examples/sys/db/getById.html#without-a-schema) · [The global object g](/v4/docs/pre-defined-terms/global-object-g.html)
