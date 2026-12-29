---
title: "g.sys.db.getAll: Get Rows from Code"
description: "g.sys.db.getAll reads the rows of a table from the code of API Maker. What comes back, pages, sorting, a filter, and when query or a stream fits better."
keywords: get, all, g.sys.db.getAll, get all from code, code example, API Maker
---

# Get all rows from code

<!-- --8<-- [start:body] -->

`g.sys.db.getAll` calls the [get all schema API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-get-all-api.html) of any table from your code, with the same headers and query parameters as over HTTP. It returns the data. The whole envelope (`success`, `statusCode`, `data`, `totalCount`, `errors`…) comes back when `true` is passed as the second argument in TypeScript, and through `full` in the other languages : `g.sys.db.full` (`g.Sys.Db.Full` in C# and Go, `$g->sys->db->full` in PHP).


## Get all data

=== "TypeScript"

    ```typescript title="Get all data from table 'customers'" linenums="1"
    let getAll = await g.sys.db.getAll({
        instance: "mysql_8", database: "inventory", collection: "customers",
    });
    ```

=== "Python"

    ```python title="Get all data from table 'customers'" linenums="1"
    get_all = await g.sys.db.get_all(
        'mysql_8', 'inventory', 'customers',
    )
    ```

=== "PHP"

    ```php title="Get all data from table 'customers'" linenums="1"
    $getAll = $g->sys->db->getAll(
        'mysql_8', 'inventory', 'customers',
    );
    ```

=== "C#"

    ```csharp title="Get all data from table 'customers'" linenums="1"
    var getAll = await g.Sys.Db.GetAll(new GetAll("mysql_8", "inventory", "customers"));
    ```

=== "Go"

    ```go title="Get all data from table 'customers'" linenums="1"
    getAll, err := g.Sys.Db.GetAll(am.GetAll{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="Get all data from table 'customers'" linenums="1"
    let get_all = g.sys.db.get_all(GetAll::new("mysql_8", "inventory", "customers"))?;
    ```

=== "Java"

    ```java title="Get all data from table 'customers'" linenums="1"
    var getAll = g.sys.db.getAll(new GetAll("mysql_8", "inventory", "customers"));
    ```

=== "Kotlin"

    ```kotlin title="Get all data from table 'customers'" linenums="1"
    val getAll = g.sys.db.getAll(GetAll("mysql_8", "inventory", "customers"))
    ```

What comes back is the list of the rows, each with the types of the schema :

```js
[
  { id: 1, sku: 'LT-1001', name: 'Desk Lamp', category_id: 1, price: '39.90', stock: 120, active: 1, created_at: 2026-10-02T09:15:00.000Z },
  …
]
```

## Get all, query or stream ? { #which }

| Take | When you want | Why |
|---|---|---|
| `getAll` | A small table, whole : countries, categories, settings | One call, no filter |
| [`query`](/v4/examples/sys/db/query.html) | Some rows : a filter, the newest ten, a page | The filter is its own argument |
| [`getAllByStream`](/v4/examples/sys/db/getAllByStream.html) | Every row of a large table : an export, a nightly job | Rows come one by one, so memory stays small |
| [`count`](/v4/examples/sys/db/count.html) | How many rows there are | The database counts, no row travels |

`getAll` without a `limit` brings the whole table into the memory of your code. For a page of it, name the order too, or two pages may show the same row :

```typescript
const page = await g.sys.db.getAll({
    instance: 'mysql_8', database: 'inventory', collection: 'products',
    queryParams: { select: 'id,name,price', sort: 'id', limit: 20, skip: 40 },      // the third page
});
```

### Common mistakes { #mistakes }

<div class="am-says" markdown>

| What you see | Why | What to do |
|---|---|---|
| All rows, though you wrote a filter | `find` stands beside `collection`. `getAll` reads it only inside `queryParams`, and says nothing | `queryParams: { find: { id: 1 } }`, or use `query`, where `find` is an argument |
| `Schema is not defined for this collection 'salaries'…` | The table has no [schema](/v4/docs/schema/schema.html) | Make one, or call [`g.sys.db.gen.getAllGen`](#without-a-schema) |
| `Unable to find property 'titel' in schema of 'mysql_8' ➞ 'inventory' ➞ 'products'.` | A key of `find` is no column | Look at its name in the schema |
| `Table 'inventory.produkts' doesn't exist` | The name of the table, or the database | The database itself says it, in its own words |

</div>

## With header

=== "TypeScript"

    ```typescript title="Get all with header" linenums="1"
    let getAll = await g.sys.db.getAll({
        instance: "mysql_8", database: "inventory", collection: "customers",
        headers: {
            "x-am-response-case": "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        },
    });
    ```

=== "Python"

    ```python title="Get all with header" linenums="1"
    get_all = await g.sys.db.get_all(
        'mysql_8', 'inventory', 'customers',
        headers={
            'x-am-response-case': 'capitalCase',  # noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        },
    )
    ```

=== "PHP"

    ```php title="Get all with header" linenums="1"
    $getAll = $g->sys->db->getAll(
        'mysql_8', 'inventory', 'customers',
        headers: [
            'x-am-response-case' => 'capitalCase', // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        ],
    );
    ```

=== "C#"

    ```csharp title="Get all with header" linenums="1"
    var getAll = await g.Sys.Db.GetAll(new GetAll("mysql_8", "inventory", "customers")
    {
        Headers = new JsonObject
        {
            ["x-am-response-case"] = "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        },
    });
    ```

=== "Go"

    ```go title="Get all with header" linenums="1"
    getAll, err := g.Sys.Db.GetAll(am.GetAll{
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

    ```rust title="Get all with header" linenums="1"
    let get_all = g.sys.db.get_all(
        GetAll::new("mysql_8", "inventory", "customers")
            .headers(json!({
                "x-am-response-case": "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
            })),
    )?;
    ```

=== "Java"

    ```java title="Get all with header" linenums="1"
    var getAll = g.sys.db.getAll(new GetAll("mysql_8", "inventory", "customers")
        .headers(Map.of(
            "x-am-response-case", "capitalCase" // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        )));
    ```

=== "Kotlin"

    ```kotlin title="Get all with header" linenums="1"
    val getAll = g.sys.db.getAll(
        GetAll("mysql_8", "inventory", "customers")
            .headers(mapOf(
                "x-am-response-case" to "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
            )),
    )
    ```

## With queryParams

=== "TypeScript"

    ```typescript title="Get all with queryParams" linenums="1"
    let getAll = await g.sys.db.getAll({
        instance: "mysql_8", database: "inventory", collection: "customers",
        queryParams: {
            find: {
                first_name: 'James',
            },
        },
    }, true);
    ```

=== "Python"

    ```python title="Get all with queryParams" linenums="1"
    get_all = await g.sys.db.full.get_all(
        'mysql_8', 'inventory', 'customers',
        find={
            'first_name': 'James',
        },
    )
    ```

=== "PHP"

    ```php title="Get all with queryParams" linenums="1"
    $getAll = $g->sys->db->full->getAll(
        'mysql_8', 'inventory', 'customers',
        find: [
            'first_name' => 'James',
        ],
    );
    ```

=== "C#"

    ```csharp title="Get all with queryParams" linenums="1"
    var getAll = await g.Sys.Db.Full.GetAll(new GetAll("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["first_name"] = "James",
        },
    });
    ```

=== "Go"

    ```go title="Get all with queryParams" linenums="1"
    getAll, err := g.Sys.Db.Full.GetAll(am.GetAll{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"first_name": "James",
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="Get all with queryParams" linenums="1"
    let get_all = g.sys.db.full.get_all(
        GetAll::new("mysql_8", "inventory", "customers")
            .find(json!({
                "first_name": "James",
            })),
    )?;
    ```

=== "Java"

    ```java title="Get all with queryParams" linenums="1"
    var getAll = g.sys.db.full.getAll(new GetAll("mysql_8", "inventory", "customers")
        .find(Map.of(
            "first_name", "James"
        )));
    ```

=== "Kotlin"

    ```kotlin title="Get all with queryParams" linenums="1"
    val getAll = g.sys.db.full.getAll(
        GetAll("mysql_8", "inventory", "customers")
            .find(mapOf(
                "first_name" to "James",
            )),
    )
    ```

## Every header and query param

=== "TypeScript"

    ```typescript title="Structure of get all schema API" linenums="1"
    let getAll = await g.sys.db.getAll({
        instance: "INSTANCE_NAME", database: 'DB_NAME', collection: "COLLECTION_NAME",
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
        queryParams: {
            find: {
                "COLUMN_NAME": "COLUMN_VALUE"
            },
            skip: 1,
            limit: 5,
            sort: "COLUMN_NAME",
            select: "COMMA_SEPARATED_COLUMN_NAMES",
            getTotalCount: true,
            deep: [
                {
                    s_key: "SOURCE_COLLECTION_COLUMN_NAME",
                    t_instance: "TARGET_INSTANCE_NAME",
                    t_db: "TARGET_DATABASE_NAME",
                    t_col: "TARGET_COLLECTION_NAME",
                    t_key: "TARGET_COLLECTION_COLUMN_NAME",
                    find: {
                        "COLUMN_NAME": "COLUMN_VALUE"
                    },
                    isMultiple: true,
                    limit: 10,
                    select: "COMMA_SEPARATED_COLUMN_NAMES",
                    skip: 2,
                    sort: "COLUMN_NAME",
                    deep: [
                        {
                            s_key: "SOURCE_COLLECTION_COLUMN_NAME",
                            t_instance: "TARGET_INSTANCE_NAME",
                            t_db: "TARGET_DATABASE_NAME",
                            t_col: "TARGET_COLLECTION_NAME",
                            t_key: "TARGET_COLLECTION_COLUMN_NAME",
                            find: {
                                "COLUMN_NAME": "COLUMN_VALUE"
                            },
                            isMultiple: true,
                            limit: 10,
                            select: "COMMA_SEPARATED_COLUMN_NAMES",
                            skip: 2,
                            sort: "COLUMN_NAME",
                        }
                    ]
                }
            ]
        },
    }, true);
    ```

=== "Python"

    ```python title="Structure of get all schema API" linenums="1"
    get_all = await g.sys.db.full.get_all(
        'INSTANCE_NAME', 'DB_NAME', 'COLLECTION_NAME',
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
        find={
            'COLUMN_NAME': 'COLUMN_VALUE',
        },
        skip=1,
        limit=5,
        sort='COLUMN_NAME',
        select='COMMA_SEPARATED_COLUMN_NAMES',
        get_total_count=True,
        deep=[
            DeepItem(
                'SOURCE_COLLECTION_COLUMN_NAME',
                t_instance='TARGET_INSTANCE_NAME',
                t_db='TARGET_DATABASE_NAME',
                t_col='TARGET_COLLECTION_NAME',
                t_key='TARGET_COLLECTION_COLUMN_NAME',
                find={
                    'COLUMN_NAME': 'COLUMN_VALUE',
                },
                is_multiple=True,
                limit=10,
                select='COMMA_SEPARATED_COLUMN_NAMES',
                skip=2,
                sort='COLUMN_NAME',
                deep=[
                    DeepItem(
                        'SOURCE_COLLECTION_COLUMN_NAME',
                        t_instance='TARGET_INSTANCE_NAME',
                        t_db='TARGET_DATABASE_NAME',
                        t_col='TARGET_COLLECTION_NAME',
                        t_key='TARGET_COLLECTION_COLUMN_NAME',
                        find={
                            'COLUMN_NAME': 'COLUMN_VALUE',
                        },
                        is_multiple=True,
                        limit=10,
                        select='COMMA_SEPARATED_COLUMN_NAMES',
                        skip=2,
                        sort='COLUMN_NAME',
                    ),
                ],
            ),
        ],
    )
    ```

=== "PHP"

    ```php title="Structure of get all schema API" linenums="1"
    $getAll = $g->sys->db->full->getAll(
        'INSTANCE_NAME', 'DB_NAME', 'COLLECTION_NAME',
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
        find: [
            'COLUMN_NAME' => 'COLUMN_VALUE',
        ],
        skip: 1,
        limit: 5,
        sort: 'COLUMN_NAME',
        select: 'COMMA_SEPARATED_COLUMN_NAMES',
        getTotalCount: true,
        deep: [
            new DeepItem(
                'SOURCE_COLLECTION_COLUMN_NAME',
                tInstance: 'TARGET_INSTANCE_NAME',
                tDb: 'TARGET_DATABASE_NAME',
                tCol: 'TARGET_COLLECTION_NAME',
                tKey: 'TARGET_COLLECTION_COLUMN_NAME',
                find: [
                    'COLUMN_NAME' => 'COLUMN_VALUE',
                ],
                isMultiple: true,
                limit: 10,
                select: 'COMMA_SEPARATED_COLUMN_NAMES',
                skip: 2,
                sort: 'COLUMN_NAME',
                deep: [
                    new DeepItem(
                        'SOURCE_COLLECTION_COLUMN_NAME',
                        tInstance: 'TARGET_INSTANCE_NAME',
                        tDb: 'TARGET_DATABASE_NAME',
                        tCol: 'TARGET_COLLECTION_NAME',
                        tKey: 'TARGET_COLLECTION_COLUMN_NAME',
                        find: [
                            'COLUMN_NAME' => 'COLUMN_VALUE',
                        ],
                        isMultiple: true,
                        limit: 10,
                        select: 'COMMA_SEPARATED_COLUMN_NAMES',
                        skip: 2,
                        sort: 'COLUMN_NAME',
                    ),
                ],
            ),
        ],
    );
    ```

=== "C#"

    ```csharp title="Structure of get all schema API" linenums="1"
    var getAll = await g.Sys.Db.Full.GetAll(new GetAll("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME")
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
        Find = new JsonObject
        {
            ["COLUMN_NAME"] = "COLUMN_VALUE",
        },
        Skip = 1,
        Limit = 5,
        Sort = "COLUMN_NAME",
        Select = "COMMA_SEPARATED_COLUMN_NAMES",
        GetTotalCount = true,
        Deep = new[]
        {
            new DeepItem("SOURCE_COLLECTION_COLUMN_NAME")
            {
                TInstance = "TARGET_INSTANCE_NAME",
                TDb = "TARGET_DATABASE_NAME",
                TCol = "TARGET_COLLECTION_NAME",
                TKey = "TARGET_COLLECTION_COLUMN_NAME",
                Find = new JsonObject
                {
                    ["COLUMN_NAME"] = "COLUMN_VALUE",
                },
                IsMultiple = true,
                Limit = 10,
                Select = "COMMA_SEPARATED_COLUMN_NAMES",
                Skip = 2,
                Sort = "COLUMN_NAME",
                Deep = new[]
                {
                    new DeepItem("SOURCE_COLLECTION_COLUMN_NAME")
                    {
                        TInstance = "TARGET_INSTANCE_NAME",
                        TDb = "TARGET_DATABASE_NAME",
                        TCol = "TARGET_COLLECTION_NAME",
                        TKey = "TARGET_COLLECTION_COLUMN_NAME",
                        Find = new JsonObject
                        {
                            ["COLUMN_NAME"] = "COLUMN_VALUE",
                        },
                        IsMultiple = true,
                        Limit = 10,
                        Select = "COMMA_SEPARATED_COLUMN_NAMES",
                        Skip = 2,
                        Sort = "COLUMN_NAME",
                    },
                },
            },
        },
    });
    ```

=== "Go"

    ```go title="Structure of get all schema API" linenums="1"
    getAll, err := g.Sys.Db.Full.GetAll(am.GetAll{
    	Instance: "INSTANCE_NAME", Database: "DB_NAME", Collection: "COLLECTION_NAME",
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
    	Find: am.M{
    		"COLUMN_NAME": "COLUMN_VALUE",
    	},
    	Skip:          1,
    	Limit:         5,
    	Sort:          "COLUMN_NAME",
    	Select:        "COMMA_SEPARATED_COLUMN_NAMES",
    	GetTotalCount: true,
    	Deep: []am.DeepItem{
    		{
    			SKey:      "SOURCE_COLLECTION_COLUMN_NAME",
    			TInstance: "TARGET_INSTANCE_NAME",
    			TDb:       "TARGET_DATABASE_NAME",
    			TCol:      "TARGET_COLLECTION_NAME",
    			TKey:      "TARGET_COLLECTION_COLUMN_NAME",
    			Find: am.M{
    				"COLUMN_NAME": "COLUMN_VALUE",
    			},
    			IsMultiple: true,
    			Limit:      10,
    			Select:     "COMMA_SEPARATED_COLUMN_NAMES",
    			Skip:       2,
    			Sort:       "COLUMN_NAME",
    			Deep: []am.DeepItem{
    				{
    					SKey:      "SOURCE_COLLECTION_COLUMN_NAME",
    					TInstance: "TARGET_INSTANCE_NAME",
    					TDb:       "TARGET_DATABASE_NAME",
    					TCol:      "TARGET_COLLECTION_NAME",
    					TKey:      "TARGET_COLLECTION_COLUMN_NAME",
    					Find: am.M{
    						"COLUMN_NAME": "COLUMN_VALUE",
    					},
    					IsMultiple: true,
    					Limit:      10,
    					Select:     "COMMA_SEPARATED_COLUMN_NAMES",
    					Skip:       2,
    					Sort:       "COLUMN_NAME",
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

    ```rust title="Structure of get all schema API" linenums="1"
    let get_all = g.sys.db.full.get_all(
        GetAll::new("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME")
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
            }))
            .find(json!({
                "COLUMN_NAME": "COLUMN_VALUE",
            }))
            .skip(1)
            .limit(5)
            .sort("COLUMN_NAME")
            .select("COMMA_SEPARATED_COLUMN_NAMES")
            .get_total_count(true)
            .deep(vec![
                DeepItem::new("SOURCE_COLLECTION_COLUMN_NAME")
                    .t_instance("TARGET_INSTANCE_NAME")
                    .t_db("TARGET_DATABASE_NAME")
                    .t_col("TARGET_COLLECTION_NAME")
                    .t_key("TARGET_COLLECTION_COLUMN_NAME")
                    .find(json!({
                        "COLUMN_NAME": "COLUMN_VALUE",
                    }))
                    .is_multiple(true)
                    .limit(10)
                    .select("COMMA_SEPARATED_COLUMN_NAMES")
                    .skip(2)
                    .sort("COLUMN_NAME")
                    .deep(vec![
                        DeepItem::new("SOURCE_COLLECTION_COLUMN_NAME")
                            .t_instance("TARGET_INSTANCE_NAME")
                            .t_db("TARGET_DATABASE_NAME")
                            .t_col("TARGET_COLLECTION_NAME")
                            .t_key("TARGET_COLLECTION_COLUMN_NAME")
                            .find(json!({
                                "COLUMN_NAME": "COLUMN_VALUE",
                            }))
                            .is_multiple(true)
                            .limit(10)
                            .select("COMMA_SEPARATED_COLUMN_NAMES")
                            .skip(2)
                            .sort("COLUMN_NAME"),
                    ]),
            ]),
    )?;
    ```

=== "Java"

    ```java title="Structure of get all schema API" linenums="1"
    var getAll = g.sys.db.full.getAll(new GetAll("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME")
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
        ))
        .find(Map.of(
            "COLUMN_NAME", "COLUMN_VALUE"
        ))
        .skip(1)
        .limit(5)
        .sort("COLUMN_NAME")
        .select("COMMA_SEPARATED_COLUMN_NAMES")
        .getTotalCount(true)
        .deep(List.of(
            new DeepItem("SOURCE_COLLECTION_COLUMN_NAME")
                .tInstance("TARGET_INSTANCE_NAME")
                .tDb("TARGET_DATABASE_NAME")
                .tCol("TARGET_COLLECTION_NAME")
                .tKey("TARGET_COLLECTION_COLUMN_NAME")
                .find(Map.of(
                    "COLUMN_NAME", "COLUMN_VALUE"
                ))
                .isMultiple(true)
                .limit(10)
                .select("COMMA_SEPARATED_COLUMN_NAMES")
                .skip(2)
                .sort("COLUMN_NAME")
                .deep(List.of(
                    new DeepItem("SOURCE_COLLECTION_COLUMN_NAME")
                        .tInstance("TARGET_INSTANCE_NAME")
                        .tDb("TARGET_DATABASE_NAME")
                        .tCol("TARGET_COLLECTION_NAME")
                        .tKey("TARGET_COLLECTION_COLUMN_NAME")
                        .find(Map.of(
                            "COLUMN_NAME", "COLUMN_VALUE"
                        ))
                        .isMultiple(true)
                        .limit(10)
                        .select("COMMA_SEPARATED_COLUMN_NAMES")
                        .skip(2)
                        .sort("COLUMN_NAME")
                ))
        )));
    ```

=== "Kotlin"

    ```kotlin title="Structure of get all schema API" linenums="1"
    val getAll = g.sys.db.full.getAll(
        GetAll("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME")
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
            ))
            .find(mapOf(
                "COLUMN_NAME" to "COLUMN_VALUE",
            ))
            .skip(1)
            .limit(5)
            .sort("COLUMN_NAME")
            .select("COMMA_SEPARATED_COLUMN_NAMES")
            .getTotalCount(true)
            .deep(listOf(
                DeepItem("SOURCE_COLLECTION_COLUMN_NAME")
                    .tInstance("TARGET_INSTANCE_NAME")
                    .tDb("TARGET_DATABASE_NAME")
                    .tCol("TARGET_COLLECTION_NAME")
                    .tKey("TARGET_COLLECTION_COLUMN_NAME")
                    .find(mapOf(
                        "COLUMN_NAME" to "COLUMN_VALUE",
                    ))
                    .isMultiple(true)
                    .limit(10)
                    .select("COMMA_SEPARATED_COLUMN_NAMES")
                    .skip(2)
                    .sort("COLUMN_NAME")
                    .deep(listOf(
                        DeepItem("SOURCE_COLLECTION_COLUMN_NAME")
                            .tInstance("TARGET_INSTANCE_NAME")
                            .tDb("TARGET_DATABASE_NAME")
                            .tCol("TARGET_COLLECTION_NAME")
                            .tKey("TARGET_COLLECTION_COLUMN_NAME")
                            .find(mapOf(
                                "COLUMN_NAME" to "COLUMN_VALUE",
                            ))
                            .isMultiple(true)
                            .limit(10)
                            .select("COMMA_SEPARATED_COLUMN_NAMES")
                            .skip(2)
                            .sort("COLUMN_NAME"),
                    )),
            )),
    )
    ```

## Multi-tenant
--8<-- "docs/v4/common/commonText.md:multiTenantExample"

=== "TypeScript"

    ```typescript title="Get all customers of the tenant acme" linenums="1"
    let getAll = await g.sys.db.getAll({
        instance: "crm::acme", database: "crm", collection: "customers",
        queryParams: {
            sort: "customer_id"
        }
    });
    ```

=== "Python"

    ```python title="Get all customers of the tenant acme" linenums="1"
    get_all = await g.sys.db.get_all(
        'crm::acme', 'crm', 'customers',
        sort='customer_id',
    )
    ```

=== "PHP"

    ```php title="Get all customers of the tenant acme" linenums="1"
    $getAll = $g->sys->db->getAll(
        'crm::acme', 'crm', 'customers',
        sort: 'customer_id',
    );
    ```

=== "C#"

    ```csharp title="Get all customers of the tenant acme" linenums="1"
    var getAll = await g.Sys.Db.GetAll(new GetAll("crm::acme", "crm", "customers")
    {
        Sort = "customer_id",
    });
    ```

=== "Go"

    ```go title="Get all customers of the tenant acme" linenums="1"
    getAll, err := g.Sys.Db.GetAll(am.GetAll{
    	Instance: "crm::acme", Database: "crm", Collection: "customers",
    	Sort: "customer_id",
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="Get all customers of the tenant acme" linenums="1"
    let get_all = g.sys.db.get_all(
        GetAll::new("crm::acme", "crm", "customers")
            .sort("customer_id"),
    )?;
    ```

=== "Java"

    ```java title="Get all customers of the tenant acme" linenums="1"
    var getAll = g.sys.db.getAll(new GetAll("crm::acme", "crm", "customers")
        .sort("customer_id"));
    ```

=== "Kotlin"

    ```kotlin title="Get all customers of the tenant acme" linenums="1"
    val getAll = g.sys.db.getAll(
        GetAll("crm::acme", "crm", "customers")
            .sort("customer_id"),
    )
    ```

===! "TypeScript"

    ```typescript title="Get all customers of the tenant globex, named with the header of the call" linenums="1"
    let getAll = await g.sys.db.getAll({
        instance: "crm", database: "crm", collection: "customers",
        headers: {
            "x-am-tenant-username": "globex"
        }
    });
    ```

=== "Python"

    ```python title="Get all customers of the tenant globex, named with the header of the call" linenums="1"
    get_all = await g.sys.db.get_all(
        'crm', 'crm', 'customers',
        headers={
            'x-am-tenant-username': 'globex',
        },
    )
    ```

=== "PHP"

    ```php title="Get all customers of the tenant globex, named with the header of the call" linenums="1"
    $getAll = $g->sys->db->getAll(
        'crm', 'crm', 'customers',
        headers: [
            'x-am-tenant-username' => 'globex',
        ],
    );
    ```

=== "C#"

    ```csharp title="Get all customers of the tenant globex, named with the header of the call" linenums="1"
    var getAll = await g.Sys.Db.GetAll(new GetAll("crm", "crm", "customers")
    {
        Headers = new JsonObject
        {
            ["x-am-tenant-username"] = "globex",
        },
    });
    ```

=== "Go"

    ```go title="Get all customers of the tenant globex, named with the header of the call" linenums="1"
    getAll, err := g.Sys.Db.GetAll(am.GetAll{
    	Instance: "crm", Database: "crm", Collection: "customers",
    	Headers: am.M{
    		"x-am-tenant-username": "globex",
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="Get all customers of the tenant globex, named with the header of the call" linenums="1"
    let get_all = g.sys.db.get_all(
        GetAll::new("crm", "crm", "customers")
            .headers(json!({
                "x-am-tenant-username": "globex",
            })),
    )?;
    ```

=== "Java"

    ```java title="Get all customers of the tenant globex, named with the header of the call" linenums="1"
    var getAll = g.sys.db.getAll(new GetAll("crm", "crm", "customers")
        .headers(Map.of(
            "x-am-tenant-username", "globex"
        )));
    ```

=== "Kotlin"

    ```kotlin title="Get all customers of the tenant globex, named with the header of the call" linenums="1"
    val getAll = g.sys.db.getAll(
        GetAll("crm", "crm", "customers")
            .headers(mapOf(
                "x-am-tenant-username" to "globex",
            )),
    )
    ```

<!-- --8<-- [end:body] -->

## Without a schema { #without-a-schema }

`g.sys.db.gen.getAllGen` takes the same arguments and calls the [get all generated API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-get-all-api.html#without-a-schema) : no schema, so the data is read and written as it is in the table, without the conversions, validations and defaults of the schema.

| Language | The call |
|---|---|
| TypeScript | `g.sys.db.gen.getAllGen(…)` |
| Python | `g.sys.db.gen.get_all_gen(…)` |
| PHP | `$g->sys->db->gen->getAllGen(…)` |
| C#, Go | `g.Sys.Db.Gen.GetAllGen(…)` |
| Rust | `g.sys.db.get_all_gen(GetAll::new(…))` |
| Java, Kotlin | `g.sys.db.gen.getAllGen(…)` |

## Related

- [Get all API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-get-all-api.html) · [Generated API from code](/v4/examples/sys/db/getAll.html#without-a-schema) · [The global object g](/v4/docs/pre-defined-terms/global-object-g.html)
