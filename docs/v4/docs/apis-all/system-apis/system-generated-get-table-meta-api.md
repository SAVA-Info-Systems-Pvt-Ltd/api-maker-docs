---
title: Get Table Meta API
description: Read the columns of a table or the fields of a collection in one format with the get table meta system API of API Maker - names and types, on every database.
keywords: get table meta, table columns, collection fields, schema discovery, getTableMeta, API Maker system API
---

# Get table meta

Describes a table : the name and the type of every column (or of every field found in a MongoDB collection), in the same format for every database. Migration scripts use it to check whether a column exists before adding it.

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--post">POST</span> |
| URL | `/api/system-api/admin/get-table-meta` : `admin` is the user path of your account |
| Body | `{ instance, database, collection }` or an array of them |
| Answer | `data` : an array of fields, or an array of arrays |
| From code | [`g.sys.system.getTableMeta`](#from-code) |

</div>

## The call

```json title="Body"
{ "instance": "mysql8", "database": "inventory", "collection": "customers" }
```

```json title="Answer : a table of SQL"
{
    "success": true,
    "statusCode": 200,
    "data": [
        { "type": "Number", "name": "customer_id", "isDBTypeSupportedByAM": true, "originalDBType": "int", "isPrimaryKey": true, "isAutoIncrementByDB": true },
        { "type": "String", "name": "first_name", "isDBTypeSupportedByAM": true, "originalDBType": "varchar", "validations": { "required": true, "maxLength": 45 }, "probability": 1, "dbMaxLength": 45 },
        { "type": "Number", "name": "store_id", "isDBTypeSupportedByAM": true, "originalDBType": "int", "column": "store_id", "validations": { "required": true }, "probability": 1 }
    ]
}
```

```json title="Answer : a collection of MongoDB"
{
    "success": true,
    "statusCode": 200,
    "data": [
        { "name": "customer_id", "path": "customer_id", "count": 24, "total_count": 24, "type": "Number", "has_duplicates": false, "probability": 1 },
        { "name": "first_name", "path": "first_name", "count": 24, "total_count": 24, "type": [ "String", "Null" ], "has_duplicates": true, "probability": 1 }
    ]
}
```

| Key | Meaning |
|---|---|
| `name` | The column, in the order of the table. |
| `type` | The kind of value : `Number`, `String`, `Date`, `Boolean`, `Array` ; for MongoDB, the type or the list of types seen. |
| `originalDBType` | The type as the database names it : `varchar`, `timestamp with time zone`, `NUMBER`. |
| `isDBTypeSupportedByAM` | `false` for a type API Maker does not read and write (a `rowversion` of SQL Server, a `BFILE` of Oracle). |
| `isPrimaryKey`, `isAutoIncrementByDB` | The column is (a part of) the primary key ; the database gives it its values. A column of a table which links two others can be a part of the primary key and refer to another table. |
| `column` | The column of the other table a foreign key refers to. |
| `validations` | `required` : a row needs a value ; `maxLength` : the longest text, in characters. |
| `dbMaxLength` | The length the database gives the column, whatever it holds (bytes, `-1` for `MAX`). |
| `path`, `count`, `total_count`, `probability`, `has_duplicates` | For MongoDB, read from a sample of the documents : the path of a nested field, in how many documents it appears, whether a value appears twice. |

- `table` works in place of `collection`. An array of tables answers an array of arrays, in the same order. A table which is not there has no columns : `[]`.
- `database` is named as the code of your project names it : on an environment with [masked database names](/v4/docs/features/team-work.html#mask-database-names), the columns are read in the database that name is masked onto, as [get indexes](/v4/docs/apis-all/system-apis/system-generated-get-indexes-api.html) reads its indexes.
- A table of a tenant : `"instance": "crm::acme"`, or the header `x-am-tenant-username`.
- [Recorded changes](/v4/docs/features/database-migration.html#safe-to-run-again) read the same catalog to decide what a run makes.

## From code

=== "TypeScript"

    ```typescript title="A migration which adds a column once"
    const meta = await g.sys.system.getTableMeta({ instance: 'mysql8', database: 'inventory', table: 'order_transactions' });
    if (!meta.find(c => c.name === 'description')) {
        await g.sys.system.executeQuery({ instance: 'mysql8', query: 'ALTER TABLE `inventory`.`order_transactions` ADD COLUMN `description` varchar(255) NULL' });
    }
    ```

=== "Python"

    ```python title="A migration which adds a column once"
    meta = await g.sys.system.get_table_meta(instance='mysql8', database='inventory', table='order_transactions')
    if not any(column.name == 'description' for column in meta):
        await g.sys.system.execute_query('mysql8', 'ALTER TABLE `inventory`.`order_transactions` ADD COLUMN `description` varchar(255) NULL')
    ```

=== "PHP"

    ```php title="A migration which adds a column once"
    $meta = $g->sys->system->getTableMeta(instance: 'mysql8', database: 'inventory', table: 'order_transactions');
    if (!array_filter($meta, fn ($column) => $column->name === 'description')) {
        $g->sys->system->executeQuery('mysql8', 'ALTER TABLE `inventory`.`order_transactions` ADD COLUMN `description` varchar(255) NULL');
    }
    ```

=== "C#"

    ```csharp title="A migration which adds a column once"
    var meta = await g.Sys.System.GetTableMeta(new GetTableMeta { Instance = "mysql8", Database = "inventory", Table = "order_transactions" });
    if (!meta.Any(column => column.Name == "description"))
    {
        await g.Sys.System.ExecuteQuery(new ExecuteQuery("mysql8", "ALTER TABLE `inventory`.`order_transactions` ADD COLUMN `description` varchar(255) NULL"));
    }
    ```

=== "Go"

    ```go title="A migration which adds a column once"
    meta, err := g.Sys.System.GetTableMeta(am.GetTableMeta{Instance: "mysql8", Database: "inventory", Table: "order_transactions"})
    if err != nil {
    	return nil, err
    }
    found := false
    for _, column := range meta {
    	found = found || column.Name == "description"
    }
    if !found {
    	if _, err := g.Sys.System.ExecuteQuery(am.ExecuteQuery{Instance: "mysql8", Query: "ALTER TABLE `inventory`.`order_transactions` ADD COLUMN `description` varchar(255) NULL"}); err != nil {
    		return nil, err
    	}
    }
    ```

=== "Rust"

    ```rust title="A migration which adds a column once"
    let meta = g.sys.system.get_table_meta(GetTableMeta::default().instance("mysql8").database("inventory").table("order_transactions"))?;
    if !meta.iter().any(|column| column.name == "description") {
        g.sys.system.execute_query(ExecuteQuery::new("mysql8", "ALTER TABLE `inventory`.`order_transactions` ADD COLUMN `description` varchar(255) NULL"))?;
    }
    ```

=== "Java"

    ```java title="A migration which adds a column once"
    List<TableMetaField> meta = g.sys.system.getTableMeta(new GetTableMeta().instance("mysql8").database("inventory").table("order_transactions"));
    if (meta.stream().noneMatch(column -> "description".equals(column.getName()))) {
        g.sys.system.executeQuery(new ExecuteQuery("mysql8", "ALTER TABLE `inventory`.`order_transactions` ADD COLUMN `description` varchar(255) NULL"));
    }
    ```

=== "Kotlin"

    ```kotlin title="A migration which adds a column once"
    val meta = g.sys.system.getTableMeta(GetTableMeta().instance("mysql8").database("inventory").table("order_transactions"))
    if (meta.none { it.name == "description" }) {
        g.sys.system.executeQuery(ExecuteQuery("mysql8", "ALTER TABLE `inventory`.`order_transactions` ADD COLUMN `description` varchar(255) NULL"))
    }
    ```

### A table of a tenant
- `instance: "crm::acme"` reads the table in the database of the tenant `acme` of the [multi-tenant](/v4/docs/features/multi-tenant.html) instance `crm`. In a custom API called for a tenant, `instance: "crm"` reads it in the database of that tenant.

=== "TypeScript"

    ```typescript linenums="1"
    await g.sys.system.getTableMeta({
        instance: 'crm::acme',
        database: 'crm',
        collection: 'customers'
    });
    ```

=== "Python"

    ```python linenums="1"
    await g.sys.system.get_table_meta(
        'crm::acme',
        'crm',
        'customers',
    )
    ```

=== "PHP"

    ```php linenums="1"
    $g->sys->system->getTableMeta(
        'crm::acme',
        'crm',
        'customers',
    );
    ```

=== "C#"

    ```csharp linenums="1"
    await g.Sys.System.GetTableMeta(new GetTableMeta("crm::acme", "crm", "customers"));
    ```

=== "Go"

    ```go linenums="1"
    if _, err := g.Sys.System.GetTableMeta(am.GetTableMeta{
    	Instance:   "crm::acme",
    	Database:   "crm",
    	Collection: "customers",
    }); err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust linenums="1"
    g.sys.system.get_table_meta(GetTableMeta::new("crm::acme", "crm", "customers"))?;
    ```

=== "Java"

    ```java linenums="1"
    g.sys.system.getTableMeta(new GetTableMeta("crm::acme", "crm", "customers"));
    ```

=== "Kotlin"

    ```kotlin linenums="1"
    g.sys.system.getTableMeta(GetTableMeta("crm::acme", "crm", "customers"))
    ```

--8<-- "docs/v4/common/commonText.md:sysFooter"
