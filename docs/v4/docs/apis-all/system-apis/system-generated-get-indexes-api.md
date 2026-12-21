---
title: "Get Indexes API: List Table Indexes"
description: List the indexes of a table on any database in one common format with the get indexes system API of API Maker - name, key fields and order, unique or not.
keywords: get indexes, list indexes, index API, Index Maker, API Maker system API
---

# Get indexes

Lists the indexes of a table in the same format for every database : the name, the fields with their direction, whether it is unique, and the access method when the database says it.

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--post">POST</span> |
| URL | `/api/system-api/admin/get-indexes` : `admin` is the user path of your account |
| Body | `{ instance, database, collection | table }` or an array of them |
| Answer | `data` : an array of indexes, or an array of arrays |
| From code | [`g.sys.system.getIndexes`](#from-code) |

</div>

## The call

```json title="Body"
{ "instance": "mysql8", "database": "inventory", "table": "orders" }
```

```json title="Answer"
{
    "success": true,
    "statusCode": 200,
    "data": [
        { "name": "PRIMARY", "key": { "id": 1 }, "unique": true },
        { "name": "am_ix_orders_customer_id_status_3f9a1c", "key": { "customer_id": 1, "status": -1 }, "unique": false, "method": "BTREE" }
    ]
}
```

| Property | Meaning |
|---|---|
| `name` | Index name. |
| `key` | The fields in order, with their direction : `1` ascending, `-1` descending, `hashed` or `text` on MongoDB. |
| `unique` | A unique index (the primary key included). |
| `method` | The access method when the database tells it (`BTREE`, `HASH`, `gin`…). |

- An array of tables answers an array of lists, in the same order.

## From code

`g.sys.system.getIndexes` makes the same call from your code, whatever the settings of this API say about HTTP callers.

### The indexes of a table

The indexes of a table, in the same format for every database.

=== "TypeScript"

    ```typescript linenums="1"
    const indexes = await g.sys.system.getIndexes({
        instance: 'mysql8',
        database: 'inventory',
        table: 'orders',
    });
    // [
    //     { name: 'PRIMARY', key: { id: 1 }, unique: true },
    //     { name: 'am_ix_orders_customer_id_status_3f9a1c', key: { customer_id: 1, status: -1 }, unique: false, method: 'BTREE' },
    // ]
    ```

=== "Python"

    ```python linenums="1"
    indexes = await g.sys.system.get_indexes(
        'mysql8',
        'inventory',
        table='orders',
    )
    # [
    # { name: 'PRIMARY', key: { id: 1 }, unique: true },
    # { name: 'am_ix_orders_customer_id_status_3f9a1c', key: { customer_id: 1, status: -1 }, unique: false, method: 'BTREE' },
    # ]
    ```

=== "PHP"

    ```php linenums="1"
    $indexes = $g->sys->system->getIndexes(
        'mysql8',
        'inventory',
        table: 'orders',
    );
    // [
    // { name: 'PRIMARY', key: { id: 1 }, unique: true },
    // { name: 'am_ix_orders_customer_id_status_3f9a1c', key: { customer_id: 1, status: -1 }, unique: false, method: 'BTREE' },
    // ]
    ```

=== "C#"

    ```csharp linenums="1"
    var indexes = await g.Sys.System.GetIndexes(new GetIndexes
    {
        Instance = "mysql8",
        Database = "inventory",
        Table = "orders",
    });
    // [
    // { name: 'PRIMARY', key: { id: 1 }, unique: true },
    // { name: 'am_ix_orders_customer_id_status_3f9a1c', key: { customer_id: 1, status: -1 }, unique: false, method: 'BTREE' },
    // ]
    ```

=== "Go"

    ```go linenums="1"
    indexes, err := g.Sys.System.GetIndexes(am.GetIndexes{
    	Instance: "mysql8",
    	Database: "inventory",
    	Table:    "orders",
    })
    if err != nil {
    	return nil, err
    }
    // [
    // { name: 'PRIMARY', key: { id: 1 }, unique: true },
    // { name: 'am_ix_orders_customer_id_status_3f9a1c', key: { customer_id: 1, status: -1 }, unique: false, method: 'BTREE' },
    // ]
    ```

=== "Rust"

    ```rust linenums="1"
    let indexes = g.sys.system.get_indexes(
        GetIndexes::default()
            .instance("mysql8")
            .database("inventory")
            .table("orders"),
    )?;
    // [
    // { name: 'PRIMARY', key: { id: 1 }, unique: true },
    // { name: 'am_ix_orders_customer_id_status_3f9a1c', key: { customer_id: 1, status: -1 }, unique: false, method: 'BTREE' },
    // ]
    ```

=== "Java"

    ```java linenums="1"
    var indexes = g.sys.system.getIndexes(new GetIndexes()
        .instance("mysql8")
        .database("inventory")
        .table("orders"));
    // [
    // { name: 'PRIMARY', key: { id: 1 }, unique: true },
    // { name: 'am_ix_orders_customer_id_status_3f9a1c', key: { customer_id: 1, status: -1 }, unique: false, method: 'BTREE' },
    // ]
    ```

=== "Kotlin"

    ```kotlin linenums="1"
    val indexes = g.sys.system.getIndexes(
        GetIndexes()
            .instance("mysql8")
            .database("inventory")
            .table("orders"),
    )
    // [
    // { name: 'PRIMARY', key: { id: 1 }, unique: true },
    // { name: 'am_ix_orders_customer_id_status_3f9a1c', key: { customer_id: 1, status: -1 }, unique: false, method: 'BTREE' },
    // ]
    ```

--8<-- "docs/v4/common/commonText.md:sysFooter"
