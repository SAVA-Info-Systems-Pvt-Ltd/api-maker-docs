---
title: Query for Get Data by Stream API
description: Stream the rows of a JSON query with the query by stream API of API Maker - the body of the query API, for exports and big result sets.
keywords: query stream, query-stream, streamed rows, large export, find, API Maker, schema API, generated API
---

# Query for get data by stream

The body of [query for get data](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-query-for-get-data-api.html), with the answer of [get all by stream](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-get-all-by-stream-api.html) : the rows go out as the database sends them.

!!! abstract "In short"
    - `POST /api/schema/<user-path>/<instance>/<database>/<table>/query-stream`
    - The body of the query API : `find` is required.
    - The answer of get all by stream : read `success` at the end.
    - Never cached. Pre hooks run, post hooks do not.

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--post">POST</span> |
| URL | `/api/schema/admin/mysql8/inventory/customers/query-stream` |
| Body | `{ find, select, sort, skip, limit, deep, getTotalCount }` |
| Query params | none |
| Answer | `data` : a list of rows, sent as they come |
| Databases | PostgreSQL, MySQL, MariaDB, MongoDB, TiDB, Percona ; with [Enterprise](/v4/docs/enterprise/index.html) also SQL Server and Oracle |
| Cached | no : a stream always reads the database |
| From code | [`g.sys.db.queryByStream`](/v4/examples/sys/db/queryByStream.html) |
| API id | `SCHEMA_POST_QUERY_STREAM` |
| Without a schema | `/api/gen/admin/mysql8/inventory/customers/query-stream` : [below](#without-a-schema) |

</div>

## The call

```text
POST /api/schema/admin/mysql8/inventory/customers/query-stream
```

```json title="Body"
{ "find": { "isActive": 1 }, "sort": "customer_id", "select": "first_name" }
```

```json title="Answer, written in bunches"
{ "data": [ { "customer_id": 1, "first_name": "Bob" }, { "customer_id": 2, "first_name": "Alice" } ], "success": true, "statusCode": 200 }
```

- The keys and operators of the query API work here, find and join and `deep` too.
- An error after the first rows still closes the answer as JSON, with `"success": false` and the errors.
- Everything else (hooks, columns, compression) is as on [get all by stream](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-get-all-by-stream-api.html#good-to-know).

## From your code

=== "TypeScript"

    ```typescript linenums="1"
    const rows: any[] = [];
    await g.sys.db.queryByStream({
        instance: 'mysql8', database: 'inventory', collection: 'customers',
        find: { isActive: 1 }, select: 'customer_id,first_name',
    }, (row) => rows.push(row));
    ```

=== "Python"

    ```python linenums="1"
    rows = []
    await g.sys.db.query_by_stream(
        Query(
            'mysql8', 'inventory', 'customers',
            find={'isActive': 1}, select='customer_id,first_name',
        ),
        rows.append,
    )
    ```

=== "PHP"

    ```php linenums="1"
    $rows = [];
    $g->sys->db->queryByStream(
        new Query(
            'mysql8', 'inventory', 'customers',
            find: ['isActive' => 1], select: 'customer_id,first_name',
        ),
        function ($row) use (&$rows) {
            $rows[] = $row;
        },
    );
    ```

=== "C#"

    ```csharp linenums="1"
    var rows = new List<JsonObject>();
    await g.Sys.Db.QueryByStream(new Query("mysql8", "inventory", "customers")
    {
        Find = new JsonObject { ["isActive"] = 1 }, Select = "customer_id,first_name",
    }, row => rows.Add(row));
    ```

=== "Go"

    ```go linenums="1"
    rows := []am.M{}
    if err := g.Sys.Db.QueryByStream(am.Query{
    	Instance: "mysql8", Database: "inventory", Collection: "customers",
    	Find: am.M{"isActive": 1}, Select: "customer_id,first_name",
    }, func(row am.M) error {
    	rows = append(rows, row)
    	return nil
    }); err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust linenums="1"
    let mut rows = Vec::new();
    g.sys.db.query_by_stream(
        Query::new("mysql8", "inventory", "customers")
            .find(json!({ "isActive": 1 })).select("customer_id,first_name"),
        |row| {
            rows.push(row.clone());
            Ok(())
        },
    )?;
    ```

=== "Java"

    ```java linenums="1"
    var rows = new ArrayList<JsonObject>();
    g.sys.db.queryByStream(new Query("mysql8", "inventory", "customers")
        .find(Map.of("isActive", 1)).select("customer_id,first_name"), row -> rows.add(row));
    ```

=== "Kotlin"

    ```kotlin linenums="1"
    val rows = mutableListOf<JsonObject>()
    g.sys.db.queryByStream(
        Query("mysql8", "inventory", "customers")
            .find(mapOf("isActive" to 1)).select("customer_id,first_name"),
    ) { row -> rows.add(row) }
    ```

## Without a schema : /api/gen { #without-a-schema }

Every table also answers this operation under `/api/gen`, with or without a schema :

| | |
|---|---|
| URL | `/api/gen/admin/mysql8/inventory/customers/query-stream` |
| API id | `GEN_POST_QUERY_STREAM` |
| From code | [`g.sys.db.gen.queryByStreamGen`](/v4/examples/sys/db/queryByStream.html#without-a-schema) |

`find` matches the type you send. On MongoDB, a text that looks like an ObjectId is turned into one.

--8<-- "docs/v4/common/commonText.md:opFooter"
