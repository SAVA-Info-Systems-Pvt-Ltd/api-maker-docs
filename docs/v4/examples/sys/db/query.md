---
title: "g.sys.db.query: Filtered Reads from Code"
description: "g.sys.db.query reads rows with a filter from the code of API Maker: every operator with an example, select, sort, pages, related rows, in eight languages."
keywords: query, for, get, data, g.sys.db.query, query for get data from code, code example, API Maker
---

# Query rows from code

`g.sys.db.query` reads the rows of a table which fit a filter. It calls the [query for get data API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-query-for-get-data-api.html), and gives your code the list of rows : an empty list when none fits.

```typescript title="The three cheapest products above 100"
const rows = await g.sys.db.query({
    instance: 'mysql_8', database: 'inventory', collection: 'products',
    find: { price: { $gt: 100 }, active: 1 },
    select: 'id,name,price', sort: 'price', limit: 3,
});
```

## Every operator { #operators }

Two keys beside each other must both be true. The links lead to each operator in all eight languages.

| `find` | Finds the rows where |
|---|---|
| `{ category_id: 1 }`, [`$eq`](#eq-equal-to-query) | the value is this one |
| `{ price: { $gte: 50, $lt: 100 } }`, [`$gt`](#gt-greater-than-query), [`$gte`](#gte-greater-than-equal-query), [`$lt`](#lt-less-than-query), [`$lte`](#lte-less-than-equal-query) | the value is between two others |
| `{ category_id: { $ne: 1 } }`, [`$ne`](#ne-not-equal-to-query) | the value is another one |
| `{ id: { $in: [1, 2, 3] } }`, [`$in`](#in-in-query), [`$nin`](#nin-not-in-query) | the value is in the list, or is not |
| `{ name: { $like: '%Lamp%' } }`, [`$like`](#like-like-query) | the text matches. `%` is any text. SQL databases |
| `{ phone: { $isNull: true } }`, [`$isNull`](#isnull-null-check-with-sql-databases) | there is no value. `false` : there is one |
| `{ price: { $not: { $gt: 100 } } }`, [`$not`](#not-not-query) | the condition does not hold |
| `{ $or: [{ id: 1 }, { name: { $like: '%Lamp%' } }] }`, [`$or`](#or-or-query), [`$and`](#and-and-query) | one of them holds, or all of them |

**Order and pages** : `sort: 'category_id,-price'` sorts by the category, then by the price from high to low. `limit: 20, skip: 40` is the third page. With SQL Server, `skip` needs a `sort`.

**A key which is no column** is refused, so a typing error never reads the wrong rows : `Unable to find property 'titel' in schema of 'mysql_8' ➞ 'inventory' ➞ 'products'.`

## Simple query

=== "TypeScript"

    ```typescript title="Simple query to get data" linenums="1"
    let query = await g.sys.db.query({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find:{
            "first_name": "Bob"
        },
    });
    ```

=== "Python"

    ```python title="Simple query to get data" linenums="1"
    query = await g.sys.db.query(
        'mysql_8', 'inventory', 'customers',
        find={
            'first_name': 'Bob',
        },
    )
    ```

=== "PHP"

    ```php title="Simple query to get data" linenums="1"
    $query = $g->sys->db->query(
        'mysql_8', 'inventory', 'customers',
        find: [
            'first_name' => 'Bob',
        ],
    );
    ```

=== "C#"

    ```csharp title="Simple query to get data" linenums="1"
    var query = await g.Sys.Db.Query(new Query("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["first_name"] = "Bob",
        },
    });
    ```

=== "Go"

    ```go title="Simple query to get data" linenums="1"
    query, err := g.Sys.Db.Query(am.Query{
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

    ```rust title="Simple query to get data" linenums="1"
    let query = g.sys.db.query(
        Query::new("mysql_8", "inventory", "customers")
            .find(json!({
                "first_name": "Bob",
            })),
    )?;
    ```

=== "Java"

    ```java title="Simple query to get data" linenums="1"
    var query = g.sys.db.query(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "first_name", "Bob"
        )));
    ```

=== "Kotlin"

    ```kotlin title="Simple query to get data" linenums="1"
    val query = g.sys.db.query(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "first_name" to "Bob",
            )),
    )
    ```

## query [headers]

=== "TypeScript"

    ```typescript title="query headers" linenums="1"
    let query = await g.sys.db.query({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find:{
            "first_name": "Bob"
        },
        headers: {
            "x-am-response-case": "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        },
    });
    ```

=== "Python"

    ```python title="query headers" linenums="1"
    query = await g.sys.db.query(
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

    ```php title="query headers" linenums="1"
    $query = $g->sys->db->query(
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

    ```csharp title="query headers" linenums="1"
    var query = await g.Sys.Db.Query(new Query("mysql_8", "inventory", "customers")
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

    ```go title="query headers" linenums="1"
    query, err := g.Sys.Db.Query(am.Query{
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

    ```rust title="query headers" linenums="1"
    let query = g.sys.db.query(
        Query::new("mysql_8", "inventory", "customers")
            .find(json!({
                "first_name": "Bob",
            }))
            .headers(json!({
                "x-am-response-case": "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
            })),
    )?;
    ```

=== "Java"

    ```java title="query headers" linenums="1"
    var query = g.sys.db.query(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "first_name", "Bob"
        ))
        .headers(Map.of(
            "x-am-response-case", "capitalCase" // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        )));
    ```

=== "Kotlin"

    ```kotlin title="query headers" linenums="1"
    val query = g.sys.db.query(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "first_name" to "Bob",
            ))
            .headers(mapOf(
                "x-am-response-case" to "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
            )),
    )
    ```

## query [select]

=== "TypeScript"

    ```typescript title="query select" linenums="1"
    let query = await g.sys.db.query({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find:{
            "first_name": "Bob"
        },
        select: "first_name"
    });
    ```

=== "Python"

    ```python title="query select" linenums="1"
    query = await g.sys.db.query(
        'mysql_8', 'inventory', 'customers',
        find={
            'first_name': 'Bob',
        },
        select='first_name',
    )
    ```

=== "PHP"

    ```php title="query select" linenums="1"
    $query = $g->sys->db->query(
        'mysql_8', 'inventory', 'customers',
        find: [
            'first_name' => 'Bob',
        ],
        select: 'first_name',
    );
    ```

=== "C#"

    ```csharp title="query select" linenums="1"
    var query = await g.Sys.Db.Query(new Query("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["first_name"] = "Bob",
        },
        Select = "first_name",
    });
    ```

=== "Go"

    ```go title="query select" linenums="1"
    query, err := g.Sys.Db.Query(am.Query{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"first_name": "Bob",
    	},
    	Select: "first_name",
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="query select" linenums="1"
    let query = g.sys.db.query(
        Query::new("mysql_8", "inventory", "customers")
            .find(json!({
                "first_name": "Bob",
            }))
            .select("first_name"),
    )?;
    ```

=== "Java"

    ```java title="query select" linenums="1"
    var query = g.sys.db.query(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "first_name", "Bob"
        ))
        .select("first_name"));
    ```

=== "Kotlin"

    ```kotlin title="query select" linenums="1"
    val query = g.sys.db.query(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "first_name" to "Bob",
            ))
            .select("first_name"),
    )
    ```

## query [limit]

=== "TypeScript"

    ```typescript title="query limit" linenums="1"
    let query = await g.sys.db.query({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find:{
            "first_name": "Bob"
        },
        limit: 2
    });
    ```

=== "Python"

    ```python title="query limit" linenums="1"
    query = await g.sys.db.query(
        'mysql_8', 'inventory', 'customers',
        find={
            'first_name': 'Bob',
        },
        limit=2,
    )
    ```

=== "PHP"

    ```php title="query limit" linenums="1"
    $query = $g->sys->db->query(
        'mysql_8', 'inventory', 'customers',
        find: [
            'first_name' => 'Bob',
        ],
        limit: 2,
    );
    ```

=== "C#"

    ```csharp title="query limit" linenums="1"
    var query = await g.Sys.Db.Query(new Query("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["first_name"] = "Bob",
        },
        Limit = 2,
    });
    ```

=== "Go"

    ```go title="query limit" linenums="1"
    query, err := g.Sys.Db.Query(am.Query{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"first_name": "Bob",
    	},
    	Limit: 2,
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="query limit" linenums="1"
    let query = g.sys.db.query(
        Query::new("mysql_8", "inventory", "customers")
            .find(json!({
                "first_name": "Bob",
            }))
            .limit(2),
    )?;
    ```

=== "Java"

    ```java title="query limit" linenums="1"
    var query = g.sys.db.query(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "first_name", "Bob"
        ))
        .limit(2));
    ```

=== "Kotlin"

    ```kotlin title="query limit" linenums="1"
    val query = g.sys.db.query(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "first_name" to "Bob",
            ))
            .limit(2),
    )
    ```

## query [skip]

=== "TypeScript"

    ```typescript title="query skip" linenums="1"
    let query = await g.sys.db.query({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find:{
            "first_name": "Bob"
        },
        skip: 1
    });
    ```

=== "Python"

    ```python title="query skip" linenums="1"
    query = await g.sys.db.query(
        'mysql_8', 'inventory', 'customers',
        find={
            'first_name': 'Bob',
        },
        skip=1,
    )
    ```

=== "PHP"

    ```php title="query skip" linenums="1"
    $query = $g->sys->db->query(
        'mysql_8', 'inventory', 'customers',
        find: [
            'first_name' => 'Bob',
        ],
        skip: 1,
    );
    ```

=== "C#"

    ```csharp title="query skip" linenums="1"
    var query = await g.Sys.Db.Query(new Query("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["first_name"] = "Bob",
        },
        Skip = 1,
    });
    ```

=== "Go"

    ```go title="query skip" linenums="1"
    query, err := g.Sys.Db.Query(am.Query{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"first_name": "Bob",
    	},
    	Skip: 1,
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="query skip" linenums="1"
    let query = g.sys.db.query(
        Query::new("mysql_8", "inventory", "customers")
            .find(json!({
                "first_name": "Bob",
            }))
            .skip(1),
    )?;
    ```

=== "Java"

    ```java title="query skip" linenums="1"
    var query = g.sys.db.query(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "first_name", "Bob"
        ))
        .skip(1));
    ```

=== "Kotlin"

    ```kotlin title="query skip" linenums="1"
    val query = g.sys.db.query(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "first_name" to "Bob",
            ))
            .skip(1),
    )
    ```

## query [sort]

=== "TypeScript"

    ```typescript title="query sort" linenums="1"
    let query = await g.sys.db.query({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find:{
            "first_name": "Bob"
        },
        sort: "first_name"
    });
    ```

=== "Python"

    ```python title="query sort" linenums="1"
    query = await g.sys.db.query(
        'mysql_8', 'inventory', 'customers',
        find={
            'first_name': 'Bob',
        },
        sort='first_name',
    )
    ```

=== "PHP"

    ```php title="query sort" linenums="1"
    $query = $g->sys->db->query(
        'mysql_8', 'inventory', 'customers',
        find: [
            'first_name' => 'Bob',
        ],
        sort: 'first_name',
    );
    ```

=== "C#"

    ```csharp title="query sort" linenums="1"
    var query = await g.Sys.Db.Query(new Query("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["first_name"] = "Bob",
        },
        Sort = "first_name",
    });
    ```

=== "Go"

    ```go title="query sort" linenums="1"
    query, err := g.Sys.Db.Query(am.Query{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"first_name": "Bob",
    	},
    	Sort: "first_name",
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="query sort" linenums="1"
    let query = g.sys.db.query(
        Query::new("mysql_8", "inventory", "customers")
            .find(json!({
                "first_name": "Bob",
            }))
            .sort("first_name"),
    )?;
    ```

=== "Java"

    ```java title="query sort" linenums="1"
    var query = g.sys.db.query(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "first_name", "Bob"
        ))
        .sort("first_name"));
    ```

=== "Kotlin"

    ```kotlin title="query sort" linenums="1"
    val query = g.sys.db.query(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "first_name" to "Bob",
            ))
            .sort("first_name"),
    )
    ```

## query [deep]

=== "TypeScript"

    ```typescript title="query deep" linenums="1"
    let query = await g.sys.db.query({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find:{
            "first_name": "Bob"
        },
        deep: [
            {
                s_key: "customer_id",
                t_instance: "mysql",
                t_db: "inventory",
                t_col: "products",
                t_key: "owner_id",
            }
        ],
    });
    ```

=== "Python"

    ```python title="query deep" linenums="1"
    query = await g.sys.db.query(
        'mysql_8', 'inventory', 'customers',
        find={
            'first_name': 'Bob',
        },
        deep=[
            DeepItem(
                'customer_id',
                t_instance='mysql',
                t_db='inventory',
                t_col='products',
                t_key='owner_id',
            ),
        ],
    )
    ```

=== "PHP"

    ```php title="query deep" linenums="1"
    $query = $g->sys->db->query(
        'mysql_8', 'inventory', 'customers',
        find: [
            'first_name' => 'Bob',
        ],
        deep: [
            new DeepItem(
                'customer_id',
                tInstance: 'mysql',
                tDb: 'inventory',
                tCol: 'products',
                tKey: 'owner_id',
            ),
        ],
    );
    ```

=== "C#"

    ```csharp title="query deep" linenums="1"
    var query = await g.Sys.Db.Query(new Query("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["first_name"] = "Bob",
        },
        Deep = new[]
        {
            new DeepItem("customer_id")
            {
                TInstance = "mysql",
                TDb = "inventory",
                TCol = "products",
                TKey = "owner_id",
            },
        },
    });
    ```

=== "Go"

    ```go title="query deep" linenums="1"
    query, err := g.Sys.Db.Query(am.Query{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"first_name": "Bob",
    	},
    	Deep: []am.DeepItem{
    		{
    			SKey:      "customer_id",
    			TInstance: "mysql",
    			TDb:       "inventory",
    			TCol:      "products",
    			TKey:      "owner_id",
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="query deep" linenums="1"
    let query = g.sys.db.query(
        Query::new("mysql_8", "inventory", "customers")
            .find(json!({
                "first_name": "Bob",
            }))
            .deep(vec![
                DeepItem::new("customer_id")
                    .t_instance("mysql")
                    .t_db("inventory")
                    .t_col("products")
                    .t_key("owner_id"),
            ]),
    )?;
    ```

=== "Java"

    ```java title="query deep" linenums="1"
    var query = g.sys.db.query(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "first_name", "Bob"
        ))
        .deep(List.of(
            new DeepItem("customer_id")
                .tInstance("mysql")
                .tDb("inventory")
                .tCol("products")
                .tKey("owner_id")
        )));
    ```

=== "Kotlin"

    ```kotlin title="query deep" linenums="1"
    val query = g.sys.db.query(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "first_name" to "Bob",
            ))
            .deep(listOf(
                DeepItem("customer_id")
                    .tInstance("mysql")
                    .tDb("inventory")
                    .tCol("products")
                    .tKey("owner_id"),
            )),
    )
    ```

## $lt [less than] query

=== "TypeScript"

    ```typescript title="less than query" linenums="1"
    let query = await g.sys.db.query({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            customer_id: {
                "$lt": 2
            }
        }
    });
    ```

=== "Python"

    ```python title="less than query" linenums="1"
    query = await g.sys.db.query(
        'mysql_8', 'inventory', 'customers',
        find={
            'customer_id': {
                '$lt': 2,
            },
        },
    )
    ```

=== "PHP"

    ```php title="less than query" linenums="1"
    $query = $g->sys->db->query(
        'mysql_8', 'inventory', 'customers',
        find: [
            'customer_id' => [
                '$lt' => 2,
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="less than query" linenums="1"
    var query = await g.Sys.Db.Query(new Query("mysql_8", "inventory", "customers")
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

    ```go title="less than query" linenums="1"
    query, err := g.Sys.Db.Query(am.Query{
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

    ```rust title="less than query" linenums="1"
    let query = g.sys.db.query(
        Query::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$lt": 2,
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="less than query" linenums="1"
    var query = g.sys.db.query(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$lt", 2
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="less than query" linenums="1"
    val query = g.sys.db.query(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$lt" to 2,
                ),
            )),
    )
    ```

## $lte [less than equal] query

=== "TypeScript"

    ```typescript title="less than equal query" linenums="1"
    let query = await g.sys.db.query({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            customer_id: {
                "$lte": 2
            }
        }
    });
    ```

=== "Python"

    ```python title="less than equal query" linenums="1"
    query = await g.sys.db.query(
        'mysql_8', 'inventory', 'customers',
        find={
            'customer_id': {
                '$lte': 2,
            },
        },
    )
    ```

=== "PHP"

    ```php title="less than equal query" linenums="1"
    $query = $g->sys->db->query(
        'mysql_8', 'inventory', 'customers',
        find: [
            'customer_id' => [
                '$lte' => 2,
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="less than equal query" linenums="1"
    var query = await g.Sys.Db.Query(new Query("mysql_8", "inventory", "customers")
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

    ```go title="less than equal query" linenums="1"
    query, err := g.Sys.Db.Query(am.Query{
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

    ```rust title="less than equal query" linenums="1"
    let query = g.sys.db.query(
        Query::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$lte": 2,
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="less than equal query" linenums="1"
    var query = g.sys.db.query(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$lte", 2
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="less than equal query" linenums="1"
    val query = g.sys.db.query(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$lte" to 2,
                ),
            )),
    )
    ```

## $gt [greater than] query

=== "TypeScript"

    ```typescript title="greater than query" linenums="1"
    let query = await g.sys.db.query({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            customer_id: {
                "$gt": 2
            }
        }
    });
    ```

=== "Python"

    ```python title="greater than query" linenums="1"
    query = await g.sys.db.query(
        'mysql_8', 'inventory', 'customers',
        find={
            'customer_id': {
                '$gt': 2,
            },
        },
    )
    ```

=== "PHP"

    ```php title="greater than query" linenums="1"
    $query = $g->sys->db->query(
        'mysql_8', 'inventory', 'customers',
        find: [
            'customer_id' => [
                '$gt' => 2,
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="greater than query" linenums="1"
    var query = await g.Sys.Db.Query(new Query("mysql_8", "inventory", "customers")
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

    ```go title="greater than query" linenums="1"
    query, err := g.Sys.Db.Query(am.Query{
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

    ```rust title="greater than query" linenums="1"
    let query = g.sys.db.query(
        Query::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$gt": 2,
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="greater than query" linenums="1"
    var query = g.sys.db.query(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$gt", 2
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="greater than query" linenums="1"
    val query = g.sys.db.query(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$gt" to 2,
                ),
            )),
    )
    ```

## $gte [greater than equal] query

=== "TypeScript"

    ```typescript title="greater than equal query" linenums="1"
    let query = await g.sys.db.query({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            customer_id: {
                "$gte": 2
            }
        }
    });
    ```

=== "Python"

    ```python title="greater than equal query" linenums="1"
    query = await g.sys.db.query(
        'mysql_8', 'inventory', 'customers',
        find={
            'customer_id': {
                '$gte': 2,
            },
        },
    )
    ```

=== "PHP"

    ```php title="greater than equal query" linenums="1"
    $query = $g->sys->db->query(
        'mysql_8', 'inventory', 'customers',
        find: [
            'customer_id' => [
                '$gte' => 2,
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="greater than equal query" linenums="1"
    var query = await g.Sys.Db.Query(new Query("mysql_8", "inventory", "customers")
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

    ```go title="greater than equal query" linenums="1"
    query, err := g.Sys.Db.Query(am.Query{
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

    ```rust title="greater than equal query" linenums="1"
    let query = g.sys.db.query(
        Query::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$gte": 2,
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="greater than equal query" linenums="1"
    var query = g.sys.db.query(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$gte", 2
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="greater than equal query" linenums="1"
    val query = g.sys.db.query(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$gte" to 2,
                ),
            )),
    )
    ```

## $eq [equal to] query

=== "TypeScript"

    ```typescript title="$eq query" linenums="1"
    let query = await g.sys.db.query({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            customer_id: {
                "$eq": 2
            }
        }
    });
    ```

=== "Python"

    ```python title="$eq query" linenums="1"
    query = await g.sys.db.query(
        'mysql_8', 'inventory', 'customers',
        find={
            'customer_id': {
                '$eq': 2,
            },
        },
    )
    ```

=== "PHP"

    ```php title="$eq query" linenums="1"
    $query = $g->sys->db->query(
        'mysql_8', 'inventory', 'customers',
        find: [
            'customer_id' => [
                '$eq' => 2,
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="$eq query" linenums="1"
    var query = await g.Sys.Db.Query(new Query("mysql_8", "inventory", "customers")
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

    ```go title="$eq query" linenums="1"
    query, err := g.Sys.Db.Query(am.Query{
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

    ```rust title="$eq query" linenums="1"
    let query = g.sys.db.query(
        Query::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$eq": 2,
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="$eq query" linenums="1"
    var query = g.sys.db.query(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$eq", 2
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="$eq query" linenums="1"
    val query = g.sys.db.query(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$eq" to 2,
                ),
            )),
    )
    ```

## $ne [not equal to] query

=== "TypeScript"

    ```typescript title="$ne query" linenums="1"
    let query = await g.sys.db.query({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            customer_id: {
                "$ne": 2
            }
        }
    });
    ```

=== "Python"

    ```python title="$ne query" linenums="1"
    query = await g.sys.db.query(
        'mysql_8', 'inventory', 'customers',
        find={
            'customer_id': {
                '$ne': 2,
            },
        },
    )
    ```

=== "PHP"

    ```php title="$ne query" linenums="1"
    $query = $g->sys->db->query(
        'mysql_8', 'inventory', 'customers',
        find: [
            'customer_id' => [
                '$ne' => 2,
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="$ne query" linenums="1"
    var query = await g.Sys.Db.Query(new Query("mysql_8", "inventory", "customers")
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

    ```go title="$ne query" linenums="1"
    query, err := g.Sys.Db.Query(am.Query{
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

    ```rust title="$ne query" linenums="1"
    let query = g.sys.db.query(
        Query::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$ne": 2,
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="$ne query" linenums="1"
    var query = g.sys.db.query(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$ne", 2
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="$ne query" linenums="1"
    val query = g.sys.db.query(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$ne" to 2,
                ),
            )),
    )
    ```

## $not [not] query

=== "TypeScript"

    ```typescript title="$not query" linenums="1"
    let query = await g.sys.db.query({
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

    ```python title="$not query" linenums="1"
    query = await g.sys.db.query(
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

    ```php title="$not query" linenums="1"
    $query = $g->sys->db->query(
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

    ```csharp title="$not query" linenums="1"
    var query = await g.Sys.Db.Query(new Query("mysql_8", "inventory", "customers")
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

    ```go title="$not query" linenums="1"
    query, err := g.Sys.Db.Query(am.Query{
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

    ```rust title="$not query" linenums="1"
    let query = g.sys.db.query(
        Query::new("mysql_8", "inventory", "customers")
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

    ```java title="$not query" linenums="1"
    var query = g.sys.db.query(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$not", Map.of(
                    "$in", List.of(1, 2, 3, 4)
                )
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="$not query" linenums="1"
    val query = g.sys.db.query(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$not" to mapOf(
                        "\$in" to listOf(1, 2, 3, 4),
                    ),
                ),
            )),
    )
    ```

## $and [and] query

=== "TypeScript"

    ```typescript title="$and query" linenums="1"
    let query = await g.sys.db.query({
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

    ```python title="$and query" linenums="1"
    query = await g.sys.db.query(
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

    ```php title="$and query" linenums="1"
    $query = $g->sys->db->query(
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

    ```csharp title="$and query" linenums="1"
    var query = await g.Sys.Db.Query(new Query("mysql_8", "inventory", "customers")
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

    ```go title="$and query" linenums="1"
    query, err := g.Sys.Db.Query(am.Query{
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

    ```rust title="$and query" linenums="1"
    let query = g.sys.db.query(
        Query::new("mysql_8", "inventory", "customers")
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

    ```java title="$and query" linenums="1"
    var query = g.sys.db.query(new Query("mysql_8", "inventory", "customers")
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

    ```kotlin title="$and query" linenums="1"
    val query = g.sys.db.query(
        Query("mysql_8", "inventory", "customers")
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

Find-join example

=== "TypeScript"

    ```typescript title="find join $and query" linenums="1"
    let query = await g.sys.db.query({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "$and": [
                {
                    "first_name.customer_id.shipping_id": 2
                },
                {
                    "first_name.customer_id.order_id": 58
                }
            ]
        }
    });
    ```

=== "Python"

    ```python title="find join $and query" linenums="1"
    query = await g.sys.db.query(
        'mysql_8', 'inventory', 'customers',
        find={
            '$and': [
                {
                    'first_name.customer_id.shipping_id': 2,
                },
                {
                    'first_name.customer_id.order_id': 58,
                },
            ],
        },
    )
    ```

=== "PHP"

    ```php title="find join $and query" linenums="1"
    $query = $g->sys->db->query(
        'mysql_8', 'inventory', 'customers',
        find: [
            '$and' => [
                [
                    'first_name.customer_id.shipping_id' => 2,
                ],
                [
                    'first_name.customer_id.order_id' => 58,
                ],
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="find join $and query" linenums="1"
    var query = await g.Sys.Db.Query(new Query("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["$and"] = new JsonArray
            {
                new JsonObject
                {
                    ["first_name.customer_id.shipping_id"] = 2,
                },
                new JsonObject
                {
                    ["first_name.customer_id.order_id"] = 58,
                },
            },
        },
    });
    ```

=== "Go"

    ```go title="find join $and query" linenums="1"
    query, err := g.Sys.Db.Query(am.Query{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"$and": []any{
    			am.M{
    				"first_name.customer_id.shipping_id": 2,
    			},
    			am.M{
    				"first_name.customer_id.order_id": 58,
    			},
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="find join $and query" linenums="1"
    let query = g.sys.db.query(
        Query::new("mysql_8", "inventory", "customers")
            .find(json!({
                "$and": [
                    {
                        "first_name.customer_id.shipping_id": 2,
                    },
                    {
                        "first_name.customer_id.order_id": 58,
                    },
                ],
            })),
    )?;
    ```

=== "Java"

    ```java title="find join $and query" linenums="1"
    var query = g.sys.db.query(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "$and", List.of(
                Map.of(
                    "first_name.customer_id.shipping_id", 2
                ),
                Map.of(
                    "first_name.customer_id.order_id", 58
                )
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="find join $and query" linenums="1"
    val query = g.sys.db.query(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "\$and" to listOf(
                    mapOf(
                        "first_name.customer_id.shipping_id" to 2,
                    ),
                    mapOf(
                        "first_name.customer_id.order_id" to 58,
                    ),
                ),
            )),
    )
    ```


## $or [or] query

=== "TypeScript"

    ```typescript title="$or query" linenums="1"
    let query = await g.sys.db.query({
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

    ```python title="$or query" linenums="1"
    query = await g.sys.db.query(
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

    ```php title="$or query" linenums="1"
    $query = $g->sys->db->query(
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

    ```csharp title="$or query" linenums="1"
    var query = await g.Sys.Db.Query(new Query("mysql_8", "inventory", "customers")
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

    ```go title="$or query" linenums="1"
    query, err := g.Sys.Db.Query(am.Query{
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

    ```rust title="$or query" linenums="1"
    let query = g.sys.db.query(
        Query::new("mysql_8", "inventory", "customers")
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

    ```java title="$or query" linenums="1"
    var query = g.sys.db.query(new Query("mysql_8", "inventory", "customers")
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

    ```kotlin title="$or query" linenums="1"
    val query = g.sys.db.query(
        Query("mysql_8", "inventory", "customers")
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


Find-join example

=== "TypeScript"

    ```typescript title="find join $or query" linenums="1"
    let query = await g.sys.db.query({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "$or": [
                {
                    "first_name.customer_id.shipping_id": 2
                },
                {
                    "first_name.customer_id.order_id": 58
                }
            ]
        }
    });
    ```

=== "Python"

    ```python title="find join $or query" linenums="1"
    query = await g.sys.db.query(
        'mysql_8', 'inventory', 'customers',
        find={
            '$or': [
                {
                    'first_name.customer_id.shipping_id': 2,
                },
                {
                    'first_name.customer_id.order_id': 58,
                },
            ],
        },
    )
    ```

=== "PHP"

    ```php title="find join $or query" linenums="1"
    $query = $g->sys->db->query(
        'mysql_8', 'inventory', 'customers',
        find: [
            '$or' => [
                [
                    'first_name.customer_id.shipping_id' => 2,
                ],
                [
                    'first_name.customer_id.order_id' => 58,
                ],
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="find join $or query" linenums="1"
    var query = await g.Sys.Db.Query(new Query("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["$or"] = new JsonArray
            {
                new JsonObject
                {
                    ["first_name.customer_id.shipping_id"] = 2,
                },
                new JsonObject
                {
                    ["first_name.customer_id.order_id"] = 58,
                },
            },
        },
    });
    ```

=== "Go"

    ```go title="find join $or query" linenums="1"
    query, err := g.Sys.Db.Query(am.Query{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"$or": []any{
    			am.M{
    				"first_name.customer_id.shipping_id": 2,
    			},
    			am.M{
    				"first_name.customer_id.order_id": 58,
    			},
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="find join $or query" linenums="1"
    let query = g.sys.db.query(
        Query::new("mysql_8", "inventory", "customers")
            .find(json!({
                "$or": [
                    {
                        "first_name.customer_id.shipping_id": 2,
                    },
                    {
                        "first_name.customer_id.order_id": 58,
                    },
                ],
            })),
    )?;
    ```

=== "Java"

    ```java title="find join $or query" linenums="1"
    var query = g.sys.db.query(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "$or", List.of(
                Map.of(
                    "first_name.customer_id.shipping_id", 2
                ),
                Map.of(
                    "first_name.customer_id.order_id", 58
                )
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="find join $or query" linenums="1"
    val query = g.sys.db.query(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "\$or" to listOf(
                    mapOf(
                        "first_name.customer_id.shipping_id" to 2,
                    ),
                    mapOf(
                        "first_name.customer_id.order_id" to 58,
                    ),
                ),
            )),
    )
    ```

## $in [in] query

=== "TypeScript"

    ```typescript title="$in query" linenums="1"
    let query = await g.sys.db.query({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "customer_id": {
                "$in": [1, 2]
            }
        }
    });
    ```

=== "Python"

    ```python title="$in query" linenums="1"
    query = await g.sys.db.query(
        'mysql_8', 'inventory', 'customers',
        find={
            'customer_id': {
                '$in': [1, 2],
            },
        },
    )
    ```

=== "PHP"

    ```php title="$in query" linenums="1"
    $query = $g->sys->db->query(
        'mysql_8', 'inventory', 'customers',
        find: [
            'customer_id' => [
                '$in' => [1, 2],
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="$in query" linenums="1"
    var query = await g.Sys.Db.Query(new Query("mysql_8", "inventory", "customers")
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

    ```go title="$in query" linenums="1"
    query, err := g.Sys.Db.Query(am.Query{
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

    ```rust title="$in query" linenums="1"
    let query = g.sys.db.query(
        Query::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$in": [1, 2],
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="$in query" linenums="1"
    var query = g.sys.db.query(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$in", List.of(1, 2)
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="$in query" linenums="1"
    val query = g.sys.db.query(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$in" to listOf(1, 2),
                ),
            )),
    )
    ```

## $nin [not in] query

=== "TypeScript"

    ```typescript title="$nin query" linenums="1"
    let query = await g.sys.db.query({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "customer_id": {
                "$nin": [1, 2]
            }
        }
    });
    ```

=== "Python"

    ```python title="$nin query" linenums="1"
    query = await g.sys.db.query(
        'mysql_8', 'inventory', 'customers',
        find={
            'customer_id': {
                '$nin': [1, 2],
            },
        },
    )
    ```

=== "PHP"

    ```php title="$nin query" linenums="1"
    $query = $g->sys->db->query(
        'mysql_8', 'inventory', 'customers',
        find: [
            'customer_id' => [
                '$nin' => [1, 2],
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="$nin query" linenums="1"
    var query = await g.Sys.Db.Query(new Query("mysql_8", "inventory", "customers")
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

    ```go title="$nin query" linenums="1"
    query, err := g.Sys.Db.Query(am.Query{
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

    ```rust title="$nin query" linenums="1"
    let query = g.sys.db.query(
        Query::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$nin": [1, 2],
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="$nin query" linenums="1"
    var query = g.sys.db.query(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$nin", List.of(1, 2)
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="$nin query" linenums="1"
    val query = g.sys.db.query(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$nin" to listOf(1, 2),
                ),
            )),
    )
    ```

## $like [like] query

=== "TypeScript"

    ```typescript title="$like query" linenums="1"
    let query = await g.sys.db.query({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "first_name": {
                "$like": "Bob%"
            }
        }
    });
    ```

=== "Python"

    ```python title="$like query" linenums="1"
    query = await g.sys.db.query(
        'mysql_8', 'inventory', 'customers',
        find={
            'first_name': {
                '$like': 'Bob%',
            },
        },
    )
    ```

=== "PHP"

    ```php title="$like query" linenums="1"
    $query = $g->sys->db->query(
        'mysql_8', 'inventory', 'customers',
        find: [
            'first_name' => [
                '$like' => 'Bob%',
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="$like query" linenums="1"
    var query = await g.Sys.Db.Query(new Query("mysql_8", "inventory", "customers")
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

    ```go title="$like query" linenums="1"
    query, err := g.Sys.Db.Query(am.Query{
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

    ```rust title="$like query" linenums="1"
    let query = g.sys.db.query(
        Query::new("mysql_8", "inventory", "customers")
            .find(json!({
                "first_name": {
                    "$like": "Bob%",
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="$like query" linenums="1"
    var query = g.sys.db.query(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "first_name", Map.of(
                "$like", "Bob%"
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="$like query" linenums="1"
    val query = g.sys.db.query(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "first_name" to mapOf(
                    "\$like" to "Bob%",
                ),
            )),
    )
    ```

## $isNull [null check] with sql databases

=== "TypeScript"

    ```typescript title="$isNull use" linenums="1"
    let query = await g.sys.db.query({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "first_name": {
                "$isNull": true
            }
        }
    });
    ```

=== "Python"

    ```python title="$isNull use" linenums="1"
    query = await g.sys.db.query(
        'mysql_8', 'inventory', 'customers',
        find={
            'first_name': {
                '$isNull': True,
            },
        },
    )
    ```

=== "PHP"

    ```php title="$isNull use" linenums="1"
    $query = $g->sys->db->query(
        'mysql_8', 'inventory', 'customers',
        find: [
            'first_name' => [
                '$isNull' => true,
            ],
        ],
    );
    ```

=== "C#"

    ```csharp title="$isNull use" linenums="1"
    var query = await g.Sys.Db.Query(new Query("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["first_name"] = new JsonObject
            {
                ["$isNull"] = true,
            },
        },
    });
    ```

=== "Go"

    ```go title="$isNull use" linenums="1"
    query, err := g.Sys.Db.Query(am.Query{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"first_name": am.M{
    			"$isNull": true,
    		},
    	},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$isNull use" linenums="1"
    let query = g.sys.db.query(
        Query::new("mysql_8", "inventory", "customers")
            .find(json!({
                "first_name": {
                    "$isNull": true,
                },
            })),
    )?;
    ```

=== "Java"

    ```java title="$isNull use" linenums="1"
    var query = g.sys.db.query(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "first_name", Map.of(
                "$isNull", true
            )
        )));
    ```

=== "Kotlin"

    ```kotlin title="$isNull use" linenums="1"
    val query = g.sys.db.query(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "first_name" to mapOf(
                    "\$isNull" to true,
                ),
            )),
    )
    ```

## MongoDB $in operator in nested find

=== "TypeScript"

    ```typescript title="$in operator in nested find" linenums="1"
    let query = await g.sys.db.query({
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
    query = await g.sys.db.query(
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
    $query = $g->sys->db->query(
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
    var query = await g.Sys.Db.Query(new Query("mysql_8", "inventory", "customers")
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
    query, err := g.Sys.Db.Query(am.Query{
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
    let query = g.sys.db.query(
        Query::new("mysql_8", "inventory", "customers")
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
    var query = g.sys.db.query(new Query("mysql_8", "inventory", "customers")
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
    val query = g.sys.db.query(
        Query("mysql_8", "inventory", "customers")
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
    let query = await g.sys.db.query({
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
    query = await g.sys.db.query(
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
    $query = $g->sys->db->query(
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
    var query = await g.Sys.Db.Query(new Query("mysql_8", "inventory", "customers")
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
    query, err := g.Sys.Db.Query(am.Query{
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
    let query = g.sys.db.query(
        Query::new("mysql_8", "inventory", "customers")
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
    var query = g.sys.db.query(new Query("mysql_8", "inventory", "customers")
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
    val query = g.sys.db.query(
        Query("mysql_8", "inventory", "customers")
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
    let query = await g.sys.db.query({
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
    query = await g.sys.db.query(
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
    $query = $g->sys->db->query(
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
    var query = await g.Sys.Db.Query(new Query("mysql_8", "inventory", "customers")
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
    query, err := g.Sys.Db.Query(am.Query{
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
    let query = g.sys.db.query(
        Query::new("mysql_8", "inventory", "customers")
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
    var query = g.sys.db.query(new Query("mysql_8", "inventory", "customers")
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
    val query = g.sys.db.query(
        Query("mysql_8", "inventory", "customers")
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
    let query = await g.sys.db.query({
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
    query = await g.sys.db.query(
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
    $query = $g->sys->db->query(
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
    var query = await g.Sys.Db.Query(new Query("mysql_8", "inventory", "customers")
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
    query, err := g.Sys.Db.Query(am.Query{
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
    let query = g.sys.db.query(
        Query::new("mysql_8", "inventory", "customers")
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
    var query = g.sys.db.query(new Query("mysql_8", "inventory", "customers")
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
    val query = g.sys.db.query(
        Query("mysql_8", "inventory", "customers")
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

    ```typescript title="query with all params " linenums="1"
    let query = await g.sys.db.query({
        instance: "INSTANCE_NAME", database: 'DB_NAME', collection: "COLLECTION_NAME",
        find: {
            "COLUMN_NAME": "VALUE"
        },
        limit: 10,
        select: "COMMA_SEPARATED_COLUMN_NAMES",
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
        ],
        skip: 1,
        sort: "COLUMN_NAME",
        groupBy: "COLUMN_NAME",
        getTotalCount: true,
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
    }, true);
    ```

=== "Python"

    ```python title="query with all params " linenums="1"
    query = await g.sys.db.full.query(
        'INSTANCE_NAME', 'DB_NAME', 'COLLECTION_NAME',
        find={
            'COLUMN_NAME': 'VALUE',
        },
        limit=10,
        select='COMMA_SEPARATED_COLUMN_NAMES',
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
        skip=1,
        sort='COLUMN_NAME',
        group_by='COLUMN_NAME',
        get_total_count=True,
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

    ```php title="query with all params " linenums="1"
    $query = $g->sys->db->full->query(
        'INSTANCE_NAME', 'DB_NAME', 'COLLECTION_NAME',
        find: [
            'COLUMN_NAME' => 'VALUE',
        ],
        limit: 10,
        select: 'COMMA_SEPARATED_COLUMN_NAMES',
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
        skip: 1,
        sort: 'COLUMN_NAME',
        groupBy: 'COLUMN_NAME',
        getTotalCount: true,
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

    ```csharp title="query with all params " linenums="1"
    var query = await g.Sys.Db.Full.Query(new Query("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME")
    {
        Find = new JsonObject
        {
            ["COLUMN_NAME"] = "VALUE",
        },
        Limit = 10,
        Select = "COMMA_SEPARATED_COLUMN_NAMES",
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
        Skip = 1,
        Sort = "COLUMN_NAME",
        GroupBy = "COLUMN_NAME",
        GetTotalCount = true,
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

    ```go title="query with all params " linenums="1"
    query, err := g.Sys.Db.Full.Query(am.Query{
    	Instance: "INSTANCE_NAME", Database: "DB_NAME", Collection: "COLLECTION_NAME",
    	Find: am.M{
    		"COLUMN_NAME": "VALUE",
    	},
    	Limit:  10,
    	Select: "COMMA_SEPARATED_COLUMN_NAMES",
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
    	Skip:          1,
    	Sort:          "COLUMN_NAME",
    	GroupBy:       "COLUMN_NAME",
    	GetTotalCount: true,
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

    ```rust title="query with all params " linenums="1"
    let query = g.sys.db.full.query(
        Query::new("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME")
            .find(json!({
                "COLUMN_NAME": "VALUE",
            }))
            .limit(10)
            .select("COMMA_SEPARATED_COLUMN_NAMES")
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
            ])
            .skip(1)
            .sort("COLUMN_NAME")
            .group_by("COLUMN_NAME")
            .get_total_count(true)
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

    ```java title="query with all params " linenums="1"
    var query = g.sys.db.full.query(new Query("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME")
        .find(Map.of(
            "COLUMN_NAME", "VALUE"
        ))
        .limit(10)
        .select("COMMA_SEPARATED_COLUMN_NAMES")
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
        .skip(1)
        .sort("COLUMN_NAME")
        .groupBy("COLUMN_NAME")
        .getTotalCount(true)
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

    ```kotlin title="query with all params " linenums="1"
    val query = g.sys.db.full.query(
        Query("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME")
            .find(mapOf(
                "COLUMN_NAME" to "VALUE",
            ))
            .limit(10)
            .select("COMMA_SEPARATED_COLUMN_NAMES")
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
            ))
            .skip(1)
            .sort("COLUMN_NAME")
            .groupBy("COLUMN_NAME")
            .getTotalCount(true)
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

<!--
--8<-- [start:queryFindObj]
find:{
    "first_name": "Bob"
},
--8<-- [end:queryFindObj]
-->

## Multi-tenant
--8<-- "docs/v4/common/commonText.md:multiTenantExample"

=== "TypeScript"

    ```typescript title="Query the customers of the tenant acme" linenums="1"
    let query = await g.sys.db.query({
        instance: "crm::acme", database: "crm", collection: "customers",
        find: {
            "first_name": "Bob"
        },
        sort: "customer_id",
        limit: 10
    });
    ```

=== "Python"

    ```python title="Query the customers of the tenant acme" linenums="1"
    query = await g.sys.db.query(
        'crm::acme', 'crm', 'customers',
        find={
            'first_name': 'Bob',
        },
        sort='customer_id',
        limit=10,
    )
    ```

=== "PHP"

    ```php title="Query the customers of the tenant acme" linenums="1"
    $query = $g->sys->db->query(
        'crm::acme', 'crm', 'customers',
        find: [
            'first_name' => 'Bob',
        ],
        sort: 'customer_id',
        limit: 10,
    );
    ```

=== "C#"

    ```csharp title="Query the customers of the tenant acme" linenums="1"
    var query = await g.Sys.Db.Query(new Query("crm::acme", "crm", "customers")
    {
        Find = new JsonObject
        {
            ["first_name"] = "Bob",
        },
        Sort = "customer_id",
        Limit = 10,
    });
    ```

=== "Go"

    ```go title="Query the customers of the tenant acme" linenums="1"
    query, err := g.Sys.Db.Query(am.Query{
    	Instance: "crm::acme", Database: "crm", Collection: "customers",
    	Find: am.M{
    		"first_name": "Bob",
    	},
    	Sort:  "customer_id",
    	Limit: 10,
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="Query the customers of the tenant acme" linenums="1"
    let query = g.sys.db.query(
        Query::new("crm::acme", "crm", "customers")
            .find(json!({
                "first_name": "Bob",
            }))
            .sort("customer_id")
            .limit(10),
    )?;
    ```

=== "Java"

    ```java title="Query the customers of the tenant acme" linenums="1"
    var query = g.sys.db.query(new Query("crm::acme", "crm", "customers")
        .find(Map.of(
            "first_name", "Bob"
        ))
        .sort("customer_id")
        .limit(10));
    ```

=== "Kotlin"

    ```kotlin title="Query the customers of the tenant acme" linenums="1"
    val query = g.sys.db.query(
        Query("crm::acme", "crm", "customers")
            .find(mapOf(
                "first_name" to "Bob",
            ))
            .sort("customer_id")
            .limit(10),
    )
    ```

## Without a schema { #without-a-schema }

`g.sys.db.gen.queryGen` takes the same arguments and calls the [query for get data generated API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-query-for-get-data-api.html#without-a-schema) : no schema, so the data is read and written as it is in the table, without the conversions, validations and defaults of the schema.

| Language | The call |
|---|---|
| TypeScript | `g.sys.db.gen.queryGen(…)` |
| Python | `g.sys.db.gen.query_gen(…)` |
| PHP | `$g->sys->db->gen->queryGen(…)` |
| C#, Go | `g.Sys.Db.Gen.QueryGen(…)` |
| Rust | `g.sys.db.query_gen(Query::new(…))` |
| Java, Kotlin | `g.sys.db.gen.queryGen(…)` |

