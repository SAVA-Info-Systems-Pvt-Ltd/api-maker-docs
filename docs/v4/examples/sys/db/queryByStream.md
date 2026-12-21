---
title: "g.sys.db.queryByStream: Stream a Query"
description: Fetch data from a collection in a streaming manner with complex queries for efficient data retrieval.
keywords: query, for, get, data, stream, g.sys.db.queryByStream, query for get data by stream from code, code example, API Maker
---

## Simple query by stream

=== "TypeScript"

    ```typescript title="Simple query by stream to get data" linenums="1"
    let response = [];
    await g.sys.db.queryByStream({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find:{
            "first_name": "Bob"
        },
    }, (obj) => {
        response.push(obj);
    });
    ```

=== "Python"

    ```python title="Simple query by stream to get data" linenums="1"
    response = []
    await g.sys.db.query_by_stream(
        Query(
            'mysql_8', 'inventory', 'customers',
            find={
                'first_name': 'Bob',
            },
        ),
        response.append,
    )
    ```

=== "PHP"

    ```php title="Simple query by stream to get data" linenums="1"
    $response = [];
    $g->sys->db->queryByStream(
        new Query(
            'mysql_8', 'inventory', 'customers',
            find: [
                'first_name' => 'Bob',
            ],
        ),
        function ($obj) use (&$response) {
            $response[] = $obj;
        },
    );
    ```

=== "C#"

    ```csharp title="Simple query by stream to get data" linenums="1"
    var response = new List<JsonObject>();
    await g.Sys.Db.QueryByStream(new Query("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["first_name"] = "Bob",
        },
    }, obj => response.Add(obj));
    ```

=== "Go"

    ```go title="Simple query by stream to get data" linenums="1"
    response := []am.M{}
    if err := g.Sys.Db.QueryByStream(am.Query{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"first_name": "Bob",
    	},
    }, func(obj am.M) error {
    	response = append(response, obj)
    	return nil
    }); err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="Simple query by stream to get data" linenums="1"
    let mut response = Vec::new();
    g.sys.db.query_by_stream(
        Query::new("mysql_8", "inventory", "customers")
            .find(json!({
                "first_name": "Bob",
            })),
        |obj| {
            response.push(obj.clone());
            Ok(())
        },
    )?;
    ```

=== "Java"

    ```java title="Simple query by stream to get data" linenums="1"
    var response = new ArrayList<JsonObject>();
    g.sys.db.queryByStream(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "first_name", "Bob"
        )), obj -> response.add(obj));
    ```

=== "Kotlin"

    ```kotlin title="Simple query by stream to get data" linenums="1"
    val response = mutableListOf<JsonObject>()
    g.sys.db.queryByStream(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "first_name" to "Bob",
            )),
    ) { obj -> response.add(obj) }
    ```

## query by stream [headers]

=== "TypeScript"

    ```typescript title="query by stream headers" linenums="1"
    let response = [];
    await g.sys.db.queryByStream({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find:{
            "first_name": "Bob"
        },
        headers: {
            "x-am-response-case": "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        },
    }, (obj) => {
        response.push(obj);
    });
    ```

=== "Python"

    ```python title="query by stream headers" linenums="1"
    response = []
    await g.sys.db.query_by_stream(
        Query(
            'mysql_8', 'inventory', 'customers',
            find={
                'first_name': 'Bob',
            },
            headers={
                'x-am-response-case': 'capitalCase',  # noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
            },
        ),
        response.append,
    )
    ```

=== "PHP"

    ```php title="query by stream headers" linenums="1"
    $response = [];
    $g->sys->db->queryByStream(
        new Query(
            'mysql_8', 'inventory', 'customers',
            find: [
                'first_name' => 'Bob',
            ],
            headers: [
                'x-am-response-case' => 'capitalCase', // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
            ],
        ),
        function ($obj) use (&$response) {
            $response[] = $obj;
        },
    );
    ```

=== "C#"

    ```csharp title="query by stream headers" linenums="1"
    var response = new List<JsonObject>();
    await g.Sys.Db.QueryByStream(new Query("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["first_name"] = "Bob",
        },
        Headers = new JsonObject
        {
            ["x-am-response-case"] = "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        },
    }, obj => response.Add(obj));
    ```

=== "Go"

    ```go title="query by stream headers" linenums="1"
    response := []am.M{}
    if err := g.Sys.Db.QueryByStream(am.Query{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"first_name": "Bob",
    	},
    	Headers: am.M{
    		"x-am-response-case": "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
    	},
    }, func(obj am.M) error {
    	response = append(response, obj)
    	return nil
    }); err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="query by stream headers" linenums="1"
    let mut response = Vec::new();
    g.sys.db.query_by_stream(
        Query::new("mysql_8", "inventory", "customers")
            .find(json!({
                "first_name": "Bob",
            }))
            .headers(json!({
                "x-am-response-case": "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
            })),
        |obj| {
            response.push(obj.clone());
            Ok(())
        },
    )?;
    ```

=== "Java"

    ```java title="query by stream headers" linenums="1"
    var response = new ArrayList<JsonObject>();
    g.sys.db.queryByStream(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "first_name", "Bob"
        ))
        .headers(Map.of(
            "x-am-response-case", "capitalCase" // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
        )), obj -> response.add(obj));
    ```

=== "Kotlin"

    ```kotlin title="query by stream headers" linenums="1"
    val response = mutableListOf<JsonObject>()
    g.sys.db.queryByStream(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "first_name" to "Bob",
            ))
            .headers(mapOf(
                "x-am-response-case" to "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
            )),
    ) { obj -> response.add(obj) }
    ```

## query by stream [select]

=== "TypeScript"

    ```typescript title="query by stream select" linenums="1"
    let response = [];
    await g.sys.db.queryByStream({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find:{
            "first_name": "Bob"
        },
        select: "first_name"
    }, (obj) => {
        response.push(obj);
    });
    ```

=== "Python"

    ```python title="query by stream select" linenums="1"
    response = []
    await g.sys.db.query_by_stream(
        Query(
            'mysql_8', 'inventory', 'customers',
            find={
                'first_name': 'Bob',
            },
            select='first_name',
        ),
        response.append,
    )
    ```

=== "PHP"

    ```php title="query by stream select" linenums="1"
    $response = [];
    $g->sys->db->queryByStream(
        new Query(
            'mysql_8', 'inventory', 'customers',
            find: [
                'first_name' => 'Bob',
            ],
            select: 'first_name',
        ),
        function ($obj) use (&$response) {
            $response[] = $obj;
        },
    );
    ```

=== "C#"

    ```csharp title="query by stream select" linenums="1"
    var response = new List<JsonObject>();
    await g.Sys.Db.QueryByStream(new Query("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["first_name"] = "Bob",
        },
        Select = "first_name",
    }, obj => response.Add(obj));
    ```

=== "Go"

    ```go title="query by stream select" linenums="1"
    response := []am.M{}
    if err := g.Sys.Db.QueryByStream(am.Query{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"first_name": "Bob",
    	},
    	Select: "first_name",
    }, func(obj am.M) error {
    	response = append(response, obj)
    	return nil
    }); err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="query by stream select" linenums="1"
    let mut response = Vec::new();
    g.sys.db.query_by_stream(
        Query::new("mysql_8", "inventory", "customers")
            .find(json!({
                "first_name": "Bob",
            }))
            .select("first_name"),
        |obj| {
            response.push(obj.clone());
            Ok(())
        },
    )?;
    ```

=== "Java"

    ```java title="query by stream select" linenums="1"
    var response = new ArrayList<JsonObject>();
    g.sys.db.queryByStream(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "first_name", "Bob"
        ))
        .select("first_name"), obj -> response.add(obj));
    ```

=== "Kotlin"

    ```kotlin title="query by stream select" linenums="1"
    val response = mutableListOf<JsonObject>()
    g.sys.db.queryByStream(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "first_name" to "Bob",
            ))
            .select("first_name"),
    ) { obj -> response.add(obj) }
    ```

## query by stream [limit]

=== "TypeScript"

    ```typescript title="query by stream limit" linenums="1"
    let response = [];
    await g.sys.db.queryByStream({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find:{
            "first_name": "Bob"
        },
        limit: 2
    }, (obj) => {
        response.push(obj);
    });
    ```

=== "Python"

    ```python title="query by stream limit" linenums="1"
    response = []
    await g.sys.db.query_by_stream(
        Query(
            'mysql_8', 'inventory', 'customers',
            find={
                'first_name': 'Bob',
            },
            limit=2,
        ),
        response.append,
    )
    ```

=== "PHP"

    ```php title="query by stream limit" linenums="1"
    $response = [];
    $g->sys->db->queryByStream(
        new Query(
            'mysql_8', 'inventory', 'customers',
            find: [
                'first_name' => 'Bob',
            ],
            limit: 2,
        ),
        function ($obj) use (&$response) {
            $response[] = $obj;
        },
    );
    ```

=== "C#"

    ```csharp title="query by stream limit" linenums="1"
    var response = new List<JsonObject>();
    await g.Sys.Db.QueryByStream(new Query("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["first_name"] = "Bob",
        },
        Limit = 2,
    }, obj => response.Add(obj));
    ```

=== "Go"

    ```go title="query by stream limit" linenums="1"
    response := []am.M{}
    if err := g.Sys.Db.QueryByStream(am.Query{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"first_name": "Bob",
    	},
    	Limit: 2,
    }, func(obj am.M) error {
    	response = append(response, obj)
    	return nil
    }); err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="query by stream limit" linenums="1"
    let mut response = Vec::new();
    g.sys.db.query_by_stream(
        Query::new("mysql_8", "inventory", "customers")
            .find(json!({
                "first_name": "Bob",
            }))
            .limit(2),
        |obj| {
            response.push(obj.clone());
            Ok(())
        },
    )?;
    ```

=== "Java"

    ```java title="query by stream limit" linenums="1"
    var response = new ArrayList<JsonObject>();
    g.sys.db.queryByStream(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "first_name", "Bob"
        ))
        .limit(2), obj -> response.add(obj));
    ```

=== "Kotlin"

    ```kotlin title="query by stream limit" linenums="1"
    val response = mutableListOf<JsonObject>()
    g.sys.db.queryByStream(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "first_name" to "Bob",
            ))
            .limit(2),
    ) { obj -> response.add(obj) }
    ```

## query by stream[skip]

=== "TypeScript"

    ```typescript title="query by stream skip" linenums="1"
    let response = [];
    await g.sys.db.queryByStream({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find:{
            "first_name": "Bob"
        },
        skip: 1
    }, (obj) => {
        response.push(obj);
    });
    ```

=== "Python"

    ```python title="query by stream skip" linenums="1"
    response = []
    await g.sys.db.query_by_stream(
        Query(
            'mysql_8', 'inventory', 'customers',
            find={
                'first_name': 'Bob',
            },
            skip=1,
        ),
        response.append,
    )
    ```

=== "PHP"

    ```php title="query by stream skip" linenums="1"
    $response = [];
    $g->sys->db->queryByStream(
        new Query(
            'mysql_8', 'inventory', 'customers',
            find: [
                'first_name' => 'Bob',
            ],
            skip: 1,
        ),
        function ($obj) use (&$response) {
            $response[] = $obj;
        },
    );
    ```

=== "C#"

    ```csharp title="query by stream skip" linenums="1"
    var response = new List<JsonObject>();
    await g.Sys.Db.QueryByStream(new Query("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["first_name"] = "Bob",
        },
        Skip = 1,
    }, obj => response.Add(obj));
    ```

=== "Go"

    ```go title="query by stream skip" linenums="1"
    response := []am.M{}
    if err := g.Sys.Db.QueryByStream(am.Query{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"first_name": "Bob",
    	},
    	Skip: 1,
    }, func(obj am.M) error {
    	response = append(response, obj)
    	return nil
    }); err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="query by stream skip" linenums="1"
    let mut response = Vec::new();
    g.sys.db.query_by_stream(
        Query::new("mysql_8", "inventory", "customers")
            .find(json!({
                "first_name": "Bob",
            }))
            .skip(1),
        |obj| {
            response.push(obj.clone());
            Ok(())
        },
    )?;
    ```

=== "Java"

    ```java title="query by stream skip" linenums="1"
    var response = new ArrayList<JsonObject>();
    g.sys.db.queryByStream(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "first_name", "Bob"
        ))
        .skip(1), obj -> response.add(obj));
    ```

=== "Kotlin"

    ```kotlin title="query by stream skip" linenums="1"
    val response = mutableListOf<JsonObject>()
    g.sys.db.queryByStream(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "first_name" to "Bob",
            ))
            .skip(1),
    ) { obj -> response.add(obj) }
    ```

## query by stream [sort]

=== "TypeScript"

    ```typescript title="query by stream sort" linenums="1"
    let response = [];
    await g.sys.db.queryByStream({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find:{
            "first_name": "Bob"
        },
        sort: "first_name"
    }, (obj) => {
        response.push(obj);
    });
    ```

=== "Python"

    ```python title="query by stream sort" linenums="1"
    response = []
    await g.sys.db.query_by_stream(
        Query(
            'mysql_8', 'inventory', 'customers',
            find={
                'first_name': 'Bob',
            },
            sort='first_name',
        ),
        response.append,
    )
    ```

=== "PHP"

    ```php title="query by stream sort" linenums="1"
    $response = [];
    $g->sys->db->queryByStream(
        new Query(
            'mysql_8', 'inventory', 'customers',
            find: [
                'first_name' => 'Bob',
            ],
            sort: 'first_name',
        ),
        function ($obj) use (&$response) {
            $response[] = $obj;
        },
    );
    ```

=== "C#"

    ```csharp title="query by stream sort" linenums="1"
    var response = new List<JsonObject>();
    await g.Sys.Db.QueryByStream(new Query("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["first_name"] = "Bob",
        },
        Sort = "first_name",
    }, obj => response.Add(obj));
    ```

=== "Go"

    ```go title="query by stream sort" linenums="1"
    response := []am.M{}
    if err := g.Sys.Db.QueryByStream(am.Query{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"first_name": "Bob",
    	},
    	Sort: "first_name",
    }, func(obj am.M) error {
    	response = append(response, obj)
    	return nil
    }); err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="query by stream sort" linenums="1"
    let mut response = Vec::new();
    g.sys.db.query_by_stream(
        Query::new("mysql_8", "inventory", "customers")
            .find(json!({
                "first_name": "Bob",
            }))
            .sort("first_name"),
        |obj| {
            response.push(obj.clone());
            Ok(())
        },
    )?;
    ```

=== "Java"

    ```java title="query by stream sort" linenums="1"
    var response = new ArrayList<JsonObject>();
    g.sys.db.queryByStream(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "first_name", "Bob"
        ))
        .sort("first_name"), obj -> response.add(obj));
    ```

=== "Kotlin"

    ```kotlin title="query by stream sort" linenums="1"
    val response = mutableListOf<JsonObject>()
    g.sys.db.queryByStream(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "first_name" to "Bob",
            ))
            .sort("first_name"),
    ) { obj -> response.add(obj) }
    ```

## query by stream [deep]

=== "TypeScript"

    ```typescript title="query by stream deep" linenums="1"
    let response = [];
    await g.sys.db.queryByStream({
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
    }, (obj) => {
        response.push(obj);
    });
    ```

=== "Python"

    ```python title="query by stream deep" linenums="1"
    response = []
    await g.sys.db.query_by_stream(
        Query(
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
        ),
        response.append,
    )
    ```

=== "PHP"

    ```php title="query by stream deep" linenums="1"
    $response = [];
    $g->sys->db->queryByStream(
        new Query(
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
        ),
        function ($obj) use (&$response) {
            $response[] = $obj;
        },
    );
    ```

=== "C#"

    ```csharp title="query by stream deep" linenums="1"
    var response = new List<JsonObject>();
    await g.Sys.Db.QueryByStream(new Query("mysql_8", "inventory", "customers")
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
    }, obj => response.Add(obj));
    ```

=== "Go"

    ```go title="query by stream deep" linenums="1"
    response := []am.M{}
    if err := g.Sys.Db.QueryByStream(am.Query{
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
    }, func(obj am.M) error {
    	response = append(response, obj)
    	return nil
    }); err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="query by stream deep" linenums="1"
    let mut response = Vec::new();
    g.sys.db.query_by_stream(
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
        |obj| {
            response.push(obj.clone());
            Ok(())
        },
    )?;
    ```

=== "Java"

    ```java title="query by stream deep" linenums="1"
    var response = new ArrayList<JsonObject>();
    g.sys.db.queryByStream(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "first_name", "Bob"
        ))
        .deep(List.of(
            new DeepItem("customer_id")
                .tInstance("mysql")
                .tDb("inventory")
                .tCol("products")
                .tKey("owner_id")
        )), obj -> response.add(obj));
    ```

=== "Kotlin"

    ```kotlin title="query by stream deep" linenums="1"
    val response = mutableListOf<JsonObject>()
    g.sys.db.queryByStream(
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
    ) { obj -> response.add(obj) }
    ```

## $lt [less than] query

=== "TypeScript"

    ```typescript title="less than query" linenums="1"
    let response = [];
    await g.sys.db.queryByStream({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            customer_id: {
                "$lt": 2
            }
        }
    }, (obj) => {
        response.push(obj);
    });
    ```

=== "Python"

    ```python title="less than query" linenums="1"
    response = []
    await g.sys.db.query_by_stream(
        Query(
            'mysql_8', 'inventory', 'customers',
            find={
                'customer_id': {
                    '$lt': 2,
                },
            },
        ),
        response.append,
    )
    ```

=== "PHP"

    ```php title="less than query" linenums="1"
    $response = [];
    $g->sys->db->queryByStream(
        new Query(
            'mysql_8', 'inventory', 'customers',
            find: [
                'customer_id' => [
                    '$lt' => 2,
                ],
            ],
        ),
        function ($obj) use (&$response) {
            $response[] = $obj;
        },
    );
    ```

=== "C#"

    ```csharp title="less than query" linenums="1"
    var response = new List<JsonObject>();
    await g.Sys.Db.QueryByStream(new Query("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["customer_id"] = new JsonObject
            {
                ["$lt"] = 2,
            },
        },
    }, obj => response.Add(obj));
    ```

=== "Go"

    ```go title="less than query" linenums="1"
    response := []am.M{}
    if err := g.Sys.Db.QueryByStream(am.Query{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"customer_id": am.M{
    			"$lt": 2,
    		},
    	},
    }, func(obj am.M) error {
    	response = append(response, obj)
    	return nil
    }); err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="less than query" linenums="1"
    let mut response = Vec::new();
    g.sys.db.query_by_stream(
        Query::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$lt": 2,
                },
            })),
        |obj| {
            response.push(obj.clone());
            Ok(())
        },
    )?;
    ```

=== "Java"

    ```java title="less than query" linenums="1"
    var response = new ArrayList<JsonObject>();
    g.sys.db.queryByStream(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$lt", 2
            )
        )), obj -> response.add(obj));
    ```

=== "Kotlin"

    ```kotlin title="less than query" linenums="1"
    val response = mutableListOf<JsonObject>()
    g.sys.db.queryByStream(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$lt" to 2,
                ),
            )),
    ) { obj -> response.add(obj) }
    ```

## $lte [less than equal] query

=== "TypeScript"

    ```typescript title="less than equal query" linenums="1"
    let response = [];
    await g.sys.db.queryByStream({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            customer_id: {
                "$lte": 2
            }
        }
    }, (obj) => {
        response.push(obj);
    });
    ```

=== "Python"

    ```python title="less than equal query" linenums="1"
    response = []
    await g.sys.db.query_by_stream(
        Query(
            'mysql_8', 'inventory', 'customers',
            find={
                'customer_id': {
                    '$lte': 2,
                },
            },
        ),
        response.append,
    )
    ```

=== "PHP"

    ```php title="less than equal query" linenums="1"
    $response = [];
    $g->sys->db->queryByStream(
        new Query(
            'mysql_8', 'inventory', 'customers',
            find: [
                'customer_id' => [
                    '$lte' => 2,
                ],
            ],
        ),
        function ($obj) use (&$response) {
            $response[] = $obj;
        },
    );
    ```

=== "C#"

    ```csharp title="less than equal query" linenums="1"
    var response = new List<JsonObject>();
    await g.Sys.Db.QueryByStream(new Query("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["customer_id"] = new JsonObject
            {
                ["$lte"] = 2,
            },
        },
    }, obj => response.Add(obj));
    ```

=== "Go"

    ```go title="less than equal query" linenums="1"
    response := []am.M{}
    if err := g.Sys.Db.QueryByStream(am.Query{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"customer_id": am.M{
    			"$lte": 2,
    		},
    	},
    }, func(obj am.M) error {
    	response = append(response, obj)
    	return nil
    }); err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="less than equal query" linenums="1"
    let mut response = Vec::new();
    g.sys.db.query_by_stream(
        Query::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$lte": 2,
                },
            })),
        |obj| {
            response.push(obj.clone());
            Ok(())
        },
    )?;
    ```

=== "Java"

    ```java title="less than equal query" linenums="1"
    var response = new ArrayList<JsonObject>();
    g.sys.db.queryByStream(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$lte", 2
            )
        )), obj -> response.add(obj));
    ```

=== "Kotlin"

    ```kotlin title="less than equal query" linenums="1"
    val response = mutableListOf<JsonObject>()
    g.sys.db.queryByStream(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$lte" to 2,
                ),
            )),
    ) { obj -> response.add(obj) }
    ```

## $gt [greater than] query

=== "TypeScript"

    ```typescript title="greater than query" linenums="1"
    let response = [];
    await g.sys.db.queryByStream({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            customer_id: {
                "$gt": 2
            }
        }
    }, (obj) => {
        response.push(obj);
    });
    ```

=== "Python"

    ```python title="greater than query" linenums="1"
    response = []
    await g.sys.db.query_by_stream(
        Query(
            'mysql_8', 'inventory', 'customers',
            find={
                'customer_id': {
                    '$gt': 2,
                },
            },
        ),
        response.append,
    )
    ```

=== "PHP"

    ```php title="greater than query" linenums="1"
    $response = [];
    $g->sys->db->queryByStream(
        new Query(
            'mysql_8', 'inventory', 'customers',
            find: [
                'customer_id' => [
                    '$gt' => 2,
                ],
            ],
        ),
        function ($obj) use (&$response) {
            $response[] = $obj;
        },
    );
    ```

=== "C#"

    ```csharp title="greater than query" linenums="1"
    var response = new List<JsonObject>();
    await g.Sys.Db.QueryByStream(new Query("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["customer_id"] = new JsonObject
            {
                ["$gt"] = 2,
            },
        },
    }, obj => response.Add(obj));
    ```

=== "Go"

    ```go title="greater than query" linenums="1"
    response := []am.M{}
    if err := g.Sys.Db.QueryByStream(am.Query{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"customer_id": am.M{
    			"$gt": 2,
    		},
    	},
    }, func(obj am.M) error {
    	response = append(response, obj)
    	return nil
    }); err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="greater than query" linenums="1"
    let mut response = Vec::new();
    g.sys.db.query_by_stream(
        Query::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$gt": 2,
                },
            })),
        |obj| {
            response.push(obj.clone());
            Ok(())
        },
    )?;
    ```

=== "Java"

    ```java title="greater than query" linenums="1"
    var response = new ArrayList<JsonObject>();
    g.sys.db.queryByStream(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$gt", 2
            )
        )), obj -> response.add(obj));
    ```

=== "Kotlin"

    ```kotlin title="greater than query" linenums="1"
    val response = mutableListOf<JsonObject>()
    g.sys.db.queryByStream(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$gt" to 2,
                ),
            )),
    ) { obj -> response.add(obj) }
    ```

## $gte [greater than equal] query

=== "TypeScript"

    ```typescript title="greater than equal query" linenums="1"
    let response = [];
    await g.sys.db.queryByStream({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            customer_id: {
                "$gte": 2
            }
        }
    }, (obj) => {
        response.push(obj);
    });
    ```

=== "Python"

    ```python title="greater than equal query" linenums="1"
    response = []
    await g.sys.db.query_by_stream(
        Query(
            'mysql_8', 'inventory', 'customers',
            find={
                'customer_id': {
                    '$gte': 2,
                },
            },
        ),
        response.append,
    )
    ```

=== "PHP"

    ```php title="greater than equal query" linenums="1"
    $response = [];
    $g->sys->db->queryByStream(
        new Query(
            'mysql_8', 'inventory', 'customers',
            find: [
                'customer_id' => [
                    '$gte' => 2,
                ],
            ],
        ),
        function ($obj) use (&$response) {
            $response[] = $obj;
        },
    );
    ```

=== "C#"

    ```csharp title="greater than equal query" linenums="1"
    var response = new List<JsonObject>();
    await g.Sys.Db.QueryByStream(new Query("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["customer_id"] = new JsonObject
            {
                ["$gte"] = 2,
            },
        },
    }, obj => response.Add(obj));
    ```

=== "Go"

    ```go title="greater than equal query" linenums="1"
    response := []am.M{}
    if err := g.Sys.Db.QueryByStream(am.Query{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"customer_id": am.M{
    			"$gte": 2,
    		},
    	},
    }, func(obj am.M) error {
    	response = append(response, obj)
    	return nil
    }); err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="greater than equal query" linenums="1"
    let mut response = Vec::new();
    g.sys.db.query_by_stream(
        Query::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$gte": 2,
                },
            })),
        |obj| {
            response.push(obj.clone());
            Ok(())
        },
    )?;
    ```

=== "Java"

    ```java title="greater than equal query" linenums="1"
    var response = new ArrayList<JsonObject>();
    g.sys.db.queryByStream(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$gte", 2
            )
        )), obj -> response.add(obj));
    ```

=== "Kotlin"

    ```kotlin title="greater than equal query" linenums="1"
    val response = mutableListOf<JsonObject>()
    g.sys.db.queryByStream(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$gte" to 2,
                ),
            )),
    ) { obj -> response.add(obj) }
    ```

## $eq [equal to] query

=== "TypeScript"

    ```typescript title="$eq query" linenums="1"
    let response = [];
    await g.sys.db.queryByStream({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            customer_id: {
                "$eq": 2
            }
        }
    }, (obj) => {
        response.push(obj);
    });
    ```

=== "Python"

    ```python title="$eq query" linenums="1"
    response = []
    await g.sys.db.query_by_stream(
        Query(
            'mysql_8', 'inventory', 'customers',
            find={
                'customer_id': {
                    '$eq': 2,
                },
            },
        ),
        response.append,
    )
    ```

=== "PHP"

    ```php title="$eq query" linenums="1"
    $response = [];
    $g->sys->db->queryByStream(
        new Query(
            'mysql_8', 'inventory', 'customers',
            find: [
                'customer_id' => [
                    '$eq' => 2,
                ],
            ],
        ),
        function ($obj) use (&$response) {
            $response[] = $obj;
        },
    );
    ```

=== "C#"

    ```csharp title="$eq query" linenums="1"
    var response = new List<JsonObject>();
    await g.Sys.Db.QueryByStream(new Query("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["customer_id"] = new JsonObject
            {
                ["$eq"] = 2,
            },
        },
    }, obj => response.Add(obj));
    ```

=== "Go"

    ```go title="$eq query" linenums="1"
    response := []am.M{}
    if err := g.Sys.Db.QueryByStream(am.Query{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"customer_id": am.M{
    			"$eq": 2,
    		},
    	},
    }, func(obj am.M) error {
    	response = append(response, obj)
    	return nil
    }); err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$eq query" linenums="1"
    let mut response = Vec::new();
    g.sys.db.query_by_stream(
        Query::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$eq": 2,
                },
            })),
        |obj| {
            response.push(obj.clone());
            Ok(())
        },
    )?;
    ```

=== "Java"

    ```java title="$eq query" linenums="1"
    var response = new ArrayList<JsonObject>();
    g.sys.db.queryByStream(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$eq", 2
            )
        )), obj -> response.add(obj));
    ```

=== "Kotlin"

    ```kotlin title="$eq query" linenums="1"
    val response = mutableListOf<JsonObject>()
    g.sys.db.queryByStream(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$eq" to 2,
                ),
            )),
    ) { obj -> response.add(obj) }
    ```

## $ne [not equal to] query

=== "TypeScript"

    ```typescript title="$ne query" linenums="1"
    let response = [];
    await g.sys.db.queryByStream({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            customer_id: {
                "$ne": 2
            }
        }
    }, (obj) => {
        response.push(obj);
    });
    ```

=== "Python"

    ```python title="$ne query" linenums="1"
    response = []
    await g.sys.db.query_by_stream(
        Query(
            'mysql_8', 'inventory', 'customers',
            find={
                'customer_id': {
                    '$ne': 2,
                },
            },
        ),
        response.append,
    )
    ```

=== "PHP"

    ```php title="$ne query" linenums="1"
    $response = [];
    $g->sys->db->queryByStream(
        new Query(
            'mysql_8', 'inventory', 'customers',
            find: [
                'customer_id' => [
                    '$ne' => 2,
                ],
            ],
        ),
        function ($obj) use (&$response) {
            $response[] = $obj;
        },
    );
    ```

=== "C#"

    ```csharp title="$ne query" linenums="1"
    var response = new List<JsonObject>();
    await g.Sys.Db.QueryByStream(new Query("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["customer_id"] = new JsonObject
            {
                ["$ne"] = 2,
            },
        },
    }, obj => response.Add(obj));
    ```

=== "Go"

    ```go title="$ne query" linenums="1"
    response := []am.M{}
    if err := g.Sys.Db.QueryByStream(am.Query{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"customer_id": am.M{
    			"$ne": 2,
    		},
    	},
    }, func(obj am.M) error {
    	response = append(response, obj)
    	return nil
    }); err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$ne query" linenums="1"
    let mut response = Vec::new();
    g.sys.db.query_by_stream(
        Query::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$ne": 2,
                },
            })),
        |obj| {
            response.push(obj.clone());
            Ok(())
        },
    )?;
    ```

=== "Java"

    ```java title="$ne query" linenums="1"
    var response = new ArrayList<JsonObject>();
    g.sys.db.queryByStream(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$ne", 2
            )
        )), obj -> response.add(obj));
    ```

=== "Kotlin"

    ```kotlin title="$ne query" linenums="1"
    val response = mutableListOf<JsonObject>()
    g.sys.db.queryByStream(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$ne" to 2,
                ),
            )),
    ) { obj -> response.add(obj) }
    ```

## $not [not] query

=== "TypeScript"

    ```typescript title="$not query" linenums="1"
    let response = [];
    await g.sys.db.queryByStream({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            customer_id: {
                "$not": {
                    "$in": [1, 2, 3, 4]
                }
            }
        }
    }, (obj) => {
        response.push(obj);
    });
    ```

=== "Python"

    ```python title="$not query" linenums="1"
    response = []
    await g.sys.db.query_by_stream(
        Query(
            'mysql_8', 'inventory', 'customers',
            find={
                'customer_id': {
                    '$not': {
                        '$in': [1, 2, 3, 4],
                    },
                },
            },
        ),
        response.append,
    )
    ```

=== "PHP"

    ```php title="$not query" linenums="1"
    $response = [];
    $g->sys->db->queryByStream(
        new Query(
            'mysql_8', 'inventory', 'customers',
            find: [
                'customer_id' => [
                    '$not' => [
                        '$in' => [1, 2, 3, 4],
                    ],
                ],
            ],
        ),
        function ($obj) use (&$response) {
            $response[] = $obj;
        },
    );
    ```

=== "C#"

    ```csharp title="$not query" linenums="1"
    var response = new List<JsonObject>();
    await g.Sys.Db.QueryByStream(new Query("mysql_8", "inventory", "customers")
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
    }, obj => response.Add(obj));
    ```

=== "Go"

    ```go title="$not query" linenums="1"
    response := []am.M{}
    if err := g.Sys.Db.QueryByStream(am.Query{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"customer_id": am.M{
    			"$not": am.M{
    				"$in": []any{1, 2, 3, 4},
    			},
    		},
    	},
    }, func(obj am.M) error {
    	response = append(response, obj)
    	return nil
    }); err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$not query" linenums="1"
    let mut response = Vec::new();
    g.sys.db.query_by_stream(
        Query::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$not": {
                        "$in": [1, 2, 3, 4],
                    },
                },
            })),
        |obj| {
            response.push(obj.clone());
            Ok(())
        },
    )?;
    ```

=== "Java"

    ```java title="$not query" linenums="1"
    var response = new ArrayList<JsonObject>();
    g.sys.db.queryByStream(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$not", Map.of(
                    "$in", List.of(1, 2, 3, 4)
                )
            )
        )), obj -> response.add(obj));
    ```

=== "Kotlin"

    ```kotlin title="$not query" linenums="1"
    val response = mutableListOf<JsonObject>()
    g.sys.db.queryByStream(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$not" to mapOf(
                        "\$in" to listOf(1, 2, 3, 4),
                    ),
                ),
            )),
    ) { obj -> response.add(obj) }
    ```

## $and [and] query

=== "TypeScript"

    ```typescript title="$and query" linenums="1"
    let response = [];
    await g.sys.db.queryByStream({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "$and": [
                {
                    "customer_id": 2
                },
                {
                    "zipcode": 7171
                }
            ]
        }
    }, (obj) => {
        response.push(obj);
    });
    ```

=== "Python"

    ```python title="$and query" linenums="1"
    response = []
    await g.sys.db.query_by_stream(
        Query(
            'mysql_8', 'inventory', 'customers',
            find={
                '$and': [
                    {
                        'customer_id': 2,
                    },
                    {
                        'zipcode': 7171,
                    },
                ],
            },
        ),
        response.append,
    )
    ```

=== "PHP"

    ```php title="$and query" linenums="1"
    $response = [];
    $g->sys->db->queryByStream(
        new Query(
            'mysql_8', 'inventory', 'customers',
            find: [
                '$and' => [
                    [
                        'customer_id' => 2,
                    ],
                    [
                        'zipcode' => 7171,
                    ],
                ],
            ],
        ),
        function ($obj) use (&$response) {
            $response[] = $obj;
        },
    );
    ```

=== "C#"

    ```csharp title="$and query" linenums="1"
    var response = new List<JsonObject>();
    await g.Sys.Db.QueryByStream(new Query("mysql_8", "inventory", "customers")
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
                    ["zipcode"] = 7171,
                },
            },
        },
    }, obj => response.Add(obj));
    ```

=== "Go"

    ```go title="$and query" linenums="1"
    response := []am.M{}
    if err := g.Sys.Db.QueryByStream(am.Query{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"$and": []any{
    			am.M{
    				"customer_id": 2,
    			},
    			am.M{
    				"zipcode": 7171,
    			},
    		},
    	},
    }, func(obj am.M) error {
    	response = append(response, obj)
    	return nil
    }); err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$and query" linenums="1"
    let mut response = Vec::new();
    g.sys.db.query_by_stream(
        Query::new("mysql_8", "inventory", "customers")
            .find(json!({
                "$and": [
                    {
                        "customer_id": 2,
                    },
                    {
                        "zipcode": 7171,
                    },
                ],
            })),
        |obj| {
            response.push(obj.clone());
            Ok(())
        },
    )?;
    ```

=== "Java"

    ```java title="$and query" linenums="1"
    var response = new ArrayList<JsonObject>();
    g.sys.db.queryByStream(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "$and", List.of(
                Map.of(
                    "customer_id", 2
                ),
                Map.of(
                    "zipcode", 7171
                )
            )
        )), obj -> response.add(obj));
    ```

=== "Kotlin"

    ```kotlin title="$and query" linenums="1"
    val response = mutableListOf<JsonObject>()
    g.sys.db.queryByStream(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "\$and" to listOf(
                    mapOf(
                        "customer_id" to 2,
                    ),
                    mapOf(
                        "zipcode" to 7171,
                    ),
                ),
            )),
    ) { obj -> response.add(obj) }
    ```

## $or [or] query

=== "TypeScript"

    ```typescript title="$or query" linenums="1"
    let response = [];
    await g.sys.db.queryByStream({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "$or": [
                {
                    "customer_id": 2
                },
                {
                    "zipcode": 7171
                }
            ]
        }
    }, (obj) => {
        response.push(obj);
    });
    ```

=== "Python"

    ```python title="$or query" linenums="1"
    response = []
    await g.sys.db.query_by_stream(
        Query(
            'mysql_8', 'inventory', 'customers',
            find={
                '$or': [
                    {
                        'customer_id': 2,
                    },
                    {
                        'zipcode': 7171,
                    },
                ],
            },
        ),
        response.append,
    )
    ```

=== "PHP"

    ```php title="$or query" linenums="1"
    $response = [];
    $g->sys->db->queryByStream(
        new Query(
            'mysql_8', 'inventory', 'customers',
            find: [
                '$or' => [
                    [
                        'customer_id' => 2,
                    ],
                    [
                        'zipcode' => 7171,
                    ],
                ],
            ],
        ),
        function ($obj) use (&$response) {
            $response[] = $obj;
        },
    );
    ```

=== "C#"

    ```csharp title="$or query" linenums="1"
    var response = new List<JsonObject>();
    await g.Sys.Db.QueryByStream(new Query("mysql_8", "inventory", "customers")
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
                    ["zipcode"] = 7171,
                },
            },
        },
    }, obj => response.Add(obj));
    ```

=== "Go"

    ```go title="$or query" linenums="1"
    response := []am.M{}
    if err := g.Sys.Db.QueryByStream(am.Query{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"$or": []any{
    			am.M{
    				"customer_id": 2,
    			},
    			am.M{
    				"zipcode": 7171,
    			},
    		},
    	},
    }, func(obj am.M) error {
    	response = append(response, obj)
    	return nil
    }); err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$or query" linenums="1"
    let mut response = Vec::new();
    g.sys.db.query_by_stream(
        Query::new("mysql_8", "inventory", "customers")
            .find(json!({
                "$or": [
                    {
                        "customer_id": 2,
                    },
                    {
                        "zipcode": 7171,
                    },
                ],
            })),
        |obj| {
            response.push(obj.clone());
            Ok(())
        },
    )?;
    ```

=== "Java"

    ```java title="$or query" linenums="1"
    var response = new ArrayList<JsonObject>();
    g.sys.db.queryByStream(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "$or", List.of(
                Map.of(
                    "customer_id", 2
                ),
                Map.of(
                    "zipcode", 7171
                )
            )
        )), obj -> response.add(obj));
    ```

=== "Kotlin"

    ```kotlin title="$or query" linenums="1"
    val response = mutableListOf<JsonObject>()
    g.sys.db.queryByStream(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "\$or" to listOf(
                    mapOf(
                        "customer_id" to 2,
                    ),
                    mapOf(
                        "zipcode" to 7171,
                    ),
                ),
            )),
    ) { obj -> response.add(obj) }
    ```

## $in [in] query

=== "TypeScript"

    ```typescript title="$in query" linenums="1"
    let response = [];
    await g.sys.db.queryByStream({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "customer_id": {
                "$in": [1, 2]
            }
        }
    }, (obj) => {
        response.push(obj);
    });
    ```

=== "Python"

    ```python title="$in query" linenums="1"
    response = []
    await g.sys.db.query_by_stream(
        Query(
            'mysql_8', 'inventory', 'customers',
            find={
                'customer_id': {
                    '$in': [1, 2],
                },
            },
        ),
        response.append,
    )
    ```

=== "PHP"

    ```php title="$in query" linenums="1"
    $response = [];
    $g->sys->db->queryByStream(
        new Query(
            'mysql_8', 'inventory', 'customers',
            find: [
                'customer_id' => [
                    '$in' => [1, 2],
                ],
            ],
        ),
        function ($obj) use (&$response) {
            $response[] = $obj;
        },
    );
    ```

=== "C#"

    ```csharp title="$in query" linenums="1"
    var response = new List<JsonObject>();
    await g.Sys.Db.QueryByStream(new Query("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["customer_id"] = new JsonObject
            {
                ["$in"] = new JsonArray { 1, 2 },
            },
        },
    }, obj => response.Add(obj));
    ```

=== "Go"

    ```go title="$in query" linenums="1"
    response := []am.M{}
    if err := g.Sys.Db.QueryByStream(am.Query{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"customer_id": am.M{
    			"$in": []any{1, 2},
    		},
    	},
    }, func(obj am.M) error {
    	response = append(response, obj)
    	return nil
    }); err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$in query" linenums="1"
    let mut response = Vec::new();
    g.sys.db.query_by_stream(
        Query::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$in": [1, 2],
                },
            })),
        |obj| {
            response.push(obj.clone());
            Ok(())
        },
    )?;
    ```

=== "Java"

    ```java title="$in query" linenums="1"
    var response = new ArrayList<JsonObject>();
    g.sys.db.queryByStream(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$in", List.of(1, 2)
            )
        )), obj -> response.add(obj));
    ```

=== "Kotlin"

    ```kotlin title="$in query" linenums="1"
    val response = mutableListOf<JsonObject>()
    g.sys.db.queryByStream(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$in" to listOf(1, 2),
                ),
            )),
    ) { obj -> response.add(obj) }
    ```

## $nin [not in] query

=== "TypeScript"

    ```typescript title="$nin query" linenums="1"
    let response = [];
    await g.sys.db.queryByStream({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "customer_id": {
                "$nin": [1, 2]
            }
        }
    }, (obj) => {
        response.push(obj);
    });
    ```

=== "Python"

    ```python title="$nin query" linenums="1"
    response = []
    await g.sys.db.query_by_stream(
        Query(
            'mysql_8', 'inventory', 'customers',
            find={
                'customer_id': {
                    '$nin': [1, 2],
                },
            },
        ),
        response.append,
    )
    ```

=== "PHP"

    ```php title="$nin query" linenums="1"
    $response = [];
    $g->sys->db->queryByStream(
        new Query(
            'mysql_8', 'inventory', 'customers',
            find: [
                'customer_id' => [
                    '$nin' => [1, 2],
                ],
            ],
        ),
        function ($obj) use (&$response) {
            $response[] = $obj;
        },
    );
    ```

=== "C#"

    ```csharp title="$nin query" linenums="1"
    var response = new List<JsonObject>();
    await g.Sys.Db.QueryByStream(new Query("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["customer_id"] = new JsonObject
            {
                ["$nin"] = new JsonArray { 1, 2 },
            },
        },
    }, obj => response.Add(obj));
    ```

=== "Go"

    ```go title="$nin query" linenums="1"
    response := []am.M{}
    if err := g.Sys.Db.QueryByStream(am.Query{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"customer_id": am.M{
    			"$nin": []any{1, 2},
    		},
    	},
    }, func(obj am.M) error {
    	response = append(response, obj)
    	return nil
    }); err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$nin query" linenums="1"
    let mut response = Vec::new();
    g.sys.db.query_by_stream(
        Query::new("mysql_8", "inventory", "customers")
            .find(json!({
                "customer_id": {
                    "$nin": [1, 2],
                },
            })),
        |obj| {
            response.push(obj.clone());
            Ok(())
        },
    )?;
    ```

=== "Java"

    ```java title="$nin query" linenums="1"
    var response = new ArrayList<JsonObject>();
    g.sys.db.queryByStream(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "customer_id", Map.of(
                "$nin", List.of(1, 2)
            )
        )), obj -> response.add(obj));
    ```

=== "Kotlin"

    ```kotlin title="$nin query" linenums="1"
    val response = mutableListOf<JsonObject>()
    g.sys.db.queryByStream(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "customer_id" to mapOf(
                    "\$nin" to listOf(1, 2),
                ),
            )),
    ) { obj -> response.add(obj) }
    ```

## $like [like] query

=== "TypeScript"

    ```typescript title="$like query" linenums="1"
    let response = [];
    await g.sys.db.queryByStream({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "first_name": {
                "$like": "Bob%"
            }
        }
    }, (obj) => {
        response.push(obj);
    });
    ```

=== "Python"

    ```python title="$like query" linenums="1"
    response = []
    await g.sys.db.query_by_stream(
        Query(
            'mysql_8', 'inventory', 'customers',
            find={
                'first_name': {
                    '$like': 'Bob%',
                },
            },
        ),
        response.append,
    )
    ```

=== "PHP"

    ```php title="$like query" linenums="1"
    $response = [];
    $g->sys->db->queryByStream(
        new Query(
            'mysql_8', 'inventory', 'customers',
            find: [
                'first_name' => [
                    '$like' => 'Bob%',
                ],
            ],
        ),
        function ($obj) use (&$response) {
            $response[] = $obj;
        },
    );
    ```

=== "C#"

    ```csharp title="$like query" linenums="1"
    var response = new List<JsonObject>();
    await g.Sys.Db.QueryByStream(new Query("mysql_8", "inventory", "customers")
    {
        Find = new JsonObject
        {
            ["first_name"] = new JsonObject
            {
                ["$like"] = "Bob%",
            },
        },
    }, obj => response.Add(obj));
    ```

=== "Go"

    ```go title="$like query" linenums="1"
    response := []am.M{}
    if err := g.Sys.Db.QueryByStream(am.Query{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"first_name": am.M{
    			"$like": "Bob%",
    		},
    	},
    }, func(obj am.M) error {
    	response = append(response, obj)
    	return nil
    }); err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$like query" linenums="1"
    let mut response = Vec::new();
    g.sys.db.query_by_stream(
        Query::new("mysql_8", "inventory", "customers")
            .find(json!({
                "first_name": {
                    "$like": "Bob%",
                },
            })),
        |obj| {
            response.push(obj.clone());
            Ok(())
        },
    )?;
    ```

=== "Java"

    ```java title="$like query" linenums="1"
    var response = new ArrayList<JsonObject>();
    g.sys.db.queryByStream(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "first_name", Map.of(
                "$like", "Bob%"
            )
        )), obj -> response.add(obj));
    ```

=== "Kotlin"

    ```kotlin title="$like query" linenums="1"
    val response = mutableListOf<JsonObject>()
    g.sys.db.queryByStream(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "first_name" to mapOf(
                    "\$like" to "Bob%",
                ),
            )),
    ) { obj -> response.add(obj) }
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
    let response = [];
    await g.sys.db.queryByStream({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "eventListeners.versions.name": {
                "$in": [
                    "Original",
                    "1"
                ]
            }
        }
    }, (obj) => {
        response.push(obj);
    });
    ```

=== "Python"

    ```python title="$in operator in nested find" linenums="1"
    response = []
    await g.sys.db.query_by_stream(
        Query(
            'mysql_8', 'inventory', 'customers',
            find={
                'eventListeners.versions.name': {
                    '$in': [
                        'Original',
                        '1',
                    ],
                },
            },
        ),
        response.append,
    )
    ```

=== "PHP"

    ```php title="$in operator in nested find" linenums="1"
    $response = [];
    $g->sys->db->queryByStream(
        new Query(
            'mysql_8', 'inventory', 'customers',
            find: [
                'eventListeners.versions.name' => [
                    '$in' => [
                        'Original',
                        '1',
                    ],
                ],
            ],
        ),
        function ($obj) use (&$response) {
            $response[] = $obj;
        },
    );
    ```

=== "C#"

    ```csharp title="$in operator in nested find" linenums="1"
    var response = new List<JsonObject>();
    await g.Sys.Db.QueryByStream(new Query("mysql_8", "inventory", "customers")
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
    }, obj => response.Add(obj));
    ```

=== "Go"

    ```go title="$in operator in nested find" linenums="1"
    response := []am.M{}
    if err := g.Sys.Db.QueryByStream(am.Query{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"eventListeners.versions.name": am.M{
    			"$in": []string{
    				"Original",
    				"1",
    			},
    		},
    	},
    }, func(obj am.M) error {
    	response = append(response, obj)
    	return nil
    }); err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$in operator in nested find" linenums="1"
    let mut response = Vec::new();
    g.sys.db.query_by_stream(
        Query::new("mysql_8", "inventory", "customers")
            .find(json!({
                "eventListeners.versions.name": {
                    "$in": [
                        "Original",
                        "1",
                    ],
                },
            })),
        |obj| {
            response.push(obj.clone());
            Ok(())
        },
    )?;
    ```

=== "Java"

    ```java title="$in operator in nested find" linenums="1"
    var response = new ArrayList<JsonObject>();
    g.sys.db.queryByStream(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "eventListeners.versions.name", Map.of(
                "$in", List.of(
                    "Original",
                    "1"
                )
            )
        )), obj -> response.add(obj));
    ```

=== "Kotlin"

    ```kotlin title="$in operator in nested find" linenums="1"
    val response = mutableListOf<JsonObject>()
    g.sys.db.queryByStream(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "eventListeners.versions.name" to mapOf(
                    "\$in" to listOf(
                        "Original",
                        "1",
                    ),
                ),
            )),
    ) { obj -> response.add(obj) }
    ```

## MongoDB $nin operator in nested find

=== "TypeScript"

    ```typescript title="$nin operator in nested find" linenums="1"
    let response = [];
    await g.sys.db.queryByStream({
        instance: "mysql_8", database: "inventory", collection: "customers",
        find: {
            "eventListeners.versions.name": {
                "$nin": [
                    "Original",
                    "1"
                ]
            }
        }
    }, (obj) => {
        response.push(obj);
    });
    ```

=== "Python"

    ```python title="$nin operator in nested find" linenums="1"
    response = []
    await g.sys.db.query_by_stream(
        Query(
            'mysql_8', 'inventory', 'customers',
            find={
                'eventListeners.versions.name': {
                    '$nin': [
                        'Original',
                        '1',
                    ],
                },
            },
        ),
        response.append,
    )
    ```

=== "PHP"

    ```php title="$nin operator in nested find" linenums="1"
    $response = [];
    $g->sys->db->queryByStream(
        new Query(
            'mysql_8', 'inventory', 'customers',
            find: [
                'eventListeners.versions.name' => [
                    '$nin' => [
                        'Original',
                        '1',
                    ],
                ],
            ],
        ),
        function ($obj) use (&$response) {
            $response[] = $obj;
        },
    );
    ```

=== "C#"

    ```csharp title="$nin operator in nested find" linenums="1"
    var response = new List<JsonObject>();
    await g.Sys.Db.QueryByStream(new Query("mysql_8", "inventory", "customers")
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
    }, obj => response.Add(obj));
    ```

=== "Go"

    ```go title="$nin operator in nested find" linenums="1"
    response := []am.M{}
    if err := g.Sys.Db.QueryByStream(am.Query{
    	Instance: "mysql_8", Database: "inventory", Collection: "customers",
    	Find: am.M{
    		"eventListeners.versions.name": am.M{
    			"$nin": []string{
    				"Original",
    				"1",
    			},
    		},
    	},
    }, func(obj am.M) error {
    	response = append(response, obj)
    	return nil
    }); err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$nin operator in nested find" linenums="1"
    let mut response = Vec::new();
    g.sys.db.query_by_stream(
        Query::new("mysql_8", "inventory", "customers")
            .find(json!({
                "eventListeners.versions.name": {
                    "$nin": [
                        "Original",
                        "1",
                    ],
                },
            })),
        |obj| {
            response.push(obj.clone());
            Ok(())
        },
    )?;
    ```

=== "Java"

    ```java title="$nin operator in nested find" linenums="1"
    var response = new ArrayList<JsonObject>();
    g.sys.db.queryByStream(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "eventListeners.versions.name", Map.of(
                "$nin", List.of(
                    "Original",
                    "1"
                )
            )
        )), obj -> response.add(obj));
    ```

=== "Kotlin"

    ```kotlin title="$nin operator in nested find" linenums="1"
    val response = mutableListOf<JsonObject>()
    g.sys.db.queryByStream(
        Query("mysql_8", "inventory", "customers")
            .find(mapOf(
                "eventListeners.versions.name" to mapOf(
                    "\$nin" to listOf(
                        "Original",
                        "1",
                    ),
                ),
            )),
    ) { obj -> response.add(obj) }
    ```

## MongoDB $and operator in nested find

=== "TypeScript"

    ```typescript title="$and operator in nested find" linenums="1"
    let response = [];
    await g.sys.db.queryByStream({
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
    }, (obj) => {
        response.push(obj);
    });
    ```

=== "Python"

    ```python title="$and operator in nested find" linenums="1"
    response = []
    await g.sys.db.query_by_stream(
        Query(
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
        ),
        response.append,
    )
    ```

=== "PHP"

    ```php title="$and operator in nested find" linenums="1"
    $response = [];
    $g->sys->db->queryByStream(
        new Query(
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
        ),
        function ($obj) use (&$response) {
            $response[] = $obj;
        },
    );
    ```

=== "C#"

    ```csharp title="$and operator in nested find" linenums="1"
    var response = new List<JsonObject>();
    await g.Sys.Db.QueryByStream(new Query("mysql_8", "inventory", "customers")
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
    }, obj => response.Add(obj));
    ```

=== "Go"

    ```go title="$and operator in nested find" linenums="1"
    response := []am.M{}
    if err := g.Sys.Db.QueryByStream(am.Query{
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
    }, func(obj am.M) error {
    	response = append(response, obj)
    	return nil
    }); err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$and operator in nested find" linenums="1"
    let mut response = Vec::new();
    g.sys.db.query_by_stream(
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
        |obj| {
            response.push(obj.clone());
            Ok(())
        },
    )?;
    ```

=== "Java"

    ```java title="$and operator in nested find" linenums="1"
    var response = new ArrayList<JsonObject>();
    g.sys.db.queryByStream(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "$and", List.of(
                Map.of(
                    "eventListeners.versions.name", "Original"
                ),
                Map.of(
                    "eventListeners.versions.version", "-1"
                )
            )
        )), obj -> response.add(obj));
    ```

=== "Kotlin"

    ```kotlin title="$and operator in nested find" linenums="1"
    val response = mutableListOf<JsonObject>()
    g.sys.db.queryByStream(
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
    ) { obj -> response.add(obj) }
    ```

## MongoDB $or operator in nested find

=== "TypeScript"

    ```typescript title="$or operator in nested find" linenums="1"
    let response = [];
    await g.sys.db.queryByStream({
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
    }, (obj) => {
        response.push(obj);
    });
    ```

=== "Python"

    ```python title="$or operator in nested find" linenums="1"
    response = []
    await g.sys.db.query_by_stream(
        Query(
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
        ),
        response.append,
    )
    ```

=== "PHP"

    ```php title="$or operator in nested find" linenums="1"
    $response = [];
    $g->sys->db->queryByStream(
        new Query(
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
        ),
        function ($obj) use (&$response) {
            $response[] = $obj;
        },
    );
    ```

=== "C#"

    ```csharp title="$or operator in nested find" linenums="1"
    var response = new List<JsonObject>();
    await g.Sys.Db.QueryByStream(new Query("mysql_8", "inventory", "customers")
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
    }, obj => response.Add(obj));
    ```

=== "Go"

    ```go title="$or operator in nested find" linenums="1"
    response := []am.M{}
    if err := g.Sys.Db.QueryByStream(am.Query{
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
    }, func(obj am.M) error {
    	response = append(response, obj)
    	return nil
    }); err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="$or operator in nested find" linenums="1"
    let mut response = Vec::new();
    g.sys.db.query_by_stream(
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
        |obj| {
            response.push(obj.clone());
            Ok(())
        },
    )?;
    ```

=== "Java"

    ```java title="$or operator in nested find" linenums="1"
    var response = new ArrayList<JsonObject>();
    g.sys.db.queryByStream(new Query("mysql_8", "inventory", "customers")
        .find(Map.of(
            "$or", List.of(
                Map.of(
                    "eventListeners.versions.name", "Original"
                ),
                Map.of(
                    "eventListeners.versions.version", "-1"
                )
            )
        )), obj -> response.add(obj));
    ```

=== "Kotlin"

    ```kotlin title="$or operator in nested find" linenums="1"
    val response = mutableListOf<JsonObject>()
    g.sys.db.queryByStream(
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
    ) { obj -> response.add(obj) }
    ```

## Structure

=== "TypeScript"

    ```typescript title="query by stream with all params " linenums="1"
    let response = [];
    await g.sys.db.queryByStream({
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
    }, (obj) => {
        response.push(obj);
    });
    ```

=== "Python"

    ```python title="query by stream with all params " linenums="1"
    response = []
    await g.sys.db.query_by_stream(
        Query(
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
        ),
        response.append,
    )
    ```

=== "PHP"

    ```php title="query by stream with all params " linenums="1"
    $response = [];
    $g->sys->db->queryByStream(
        new Query(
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
        ),
        function ($obj) use (&$response) {
            $response[] = $obj;
        },
    );
    ```

=== "C#"

    ```csharp title="query by stream with all params " linenums="1"
    var response = new List<JsonObject>();
    await g.Sys.Db.QueryByStream(new Query("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME")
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
    }, obj => response.Add(obj));
    ```

=== "Go"

    ```go title="query by stream with all params " linenums="1"
    response := []am.M{}
    if err := g.Sys.Db.QueryByStream(am.Query{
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
    	Skip:    1,
    	Sort:    "COLUMN_NAME",
    	GroupBy: "COLUMN_NAME",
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
    }, func(obj am.M) error {
    	response = append(response, obj)
    	return nil
    }); err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="query by stream with all params " linenums="1"
    let mut response = Vec::new();
    g.sys.db.query_by_stream(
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
        |obj| {
            response.push(obj.clone());
            Ok(())
        },
    )?;
    ```

=== "Java"

    ```java title="query by stream with all params " linenums="1"
    var response = new ArrayList<JsonObject>();
    g.sys.db.queryByStream(new Query("INSTANCE_NAME", "DB_NAME", "COLLECTION_NAME")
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
        )), obj -> response.add(obj));
    ```

=== "Kotlin"

    ```kotlin title="query by stream with all params " linenums="1"
    val response = mutableListOf<JsonObject>()
    g.sys.db.queryByStream(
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
    ) { obj -> response.add(obj) }
    ```

## Multi-tenant
--8<-- "docs/v4/common/commonText.md:multiTenantExample"

=== "TypeScript"

    ```typescript title="Query the customers of the tenant acme by stream" linenums="1"
    let response = [];
    await g.sys.db.queryByStream({
        instance: "crm::acme", database: "crm", collection: "customers",
        find: {
            "first_name": "Bob"
        }
    }, (obj) => {
        response.push(obj);
    });
    ```

=== "Python"

    ```python title="Query the customers of the tenant acme by stream" linenums="1"
    response = []
    await g.sys.db.query_by_stream(
        Query(
            'crm::acme', 'crm', 'customers',
            find={
                'first_name': 'Bob',
            },
        ),
        response.append,
    )
    ```

=== "PHP"

    ```php title="Query the customers of the tenant acme by stream" linenums="1"
    $response = [];
    $g->sys->db->queryByStream(
        new Query(
            'crm::acme', 'crm', 'customers',
            find: [
                'first_name' => 'Bob',
            ],
        ),
        function ($obj) use (&$response) {
            $response[] = $obj;
        },
    );
    ```

=== "C#"

    ```csharp title="Query the customers of the tenant acme by stream" linenums="1"
    var response = new List<JsonObject>();
    await g.Sys.Db.QueryByStream(new Query("crm::acme", "crm", "customers")
    {
        Find = new JsonObject
        {
            ["first_name"] = "Bob",
        },
    }, obj => response.Add(obj));
    ```

=== "Go"

    ```go title="Query the customers of the tenant acme by stream" linenums="1"
    response := []am.M{}
    if err := g.Sys.Db.QueryByStream(am.Query{
    	Instance: "crm::acme", Database: "crm", Collection: "customers",
    	Find: am.M{
    		"first_name": "Bob",
    	},
    }, func(obj am.M) error {
    	response = append(response, obj)
    	return nil
    }); err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="Query the customers of the tenant acme by stream" linenums="1"
    let mut response = Vec::new();
    g.sys.db.query_by_stream(
        Query::new("crm::acme", "crm", "customers")
            .find(json!({
                "first_name": "Bob",
            })),
        |obj| {
            response.push(obj.clone());
            Ok(())
        },
    )?;
    ```

=== "Java"

    ```java title="Query the customers of the tenant acme by stream" linenums="1"
    var response = new ArrayList<JsonObject>();
    g.sys.db.queryByStream(new Query("crm::acme", "crm", "customers")
        .find(Map.of(
            "first_name", "Bob"
        )), obj -> response.add(obj));
    ```

=== "Kotlin"

    ```kotlin title="Query the customers of the tenant acme by stream" linenums="1"
    val response = mutableListOf<JsonObject>()
    g.sys.db.queryByStream(
        Query("crm::acme", "crm", "customers")
            .find(mapOf(
                "first_name" to "Bob",
            )),
    ) { obj -> response.add(obj) }
    ```

## Without a schema { #without-a-schema }

`g.sys.db.gen.queryByStreamGen` takes the same arguments and calls the [query for get data by stream generated API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-query-for-get-data-by-stream-api.html#without-a-schema) : no schema, so the data is read and written as it is in the table, without the conversions, validations and defaults of the schema.

| Language | The call |
|---|---|
| TypeScript | `g.sys.db.gen.queryByStreamGen(…)` |
| Python | `g.sys.db.gen.query_by_stream_gen(…)` |
| PHP | `$g->sys->db->gen->queryByStreamGen(…)` |
| C#, Go | `g.Sys.Db.Gen.QueryByStreamGen(…)` |
| Rust | `g.sys.db.query_by_stream_gen(Query::new(…))` |
| Java, Kotlin | `g.sys.db.gen.queryByStreamGen(…)` |

