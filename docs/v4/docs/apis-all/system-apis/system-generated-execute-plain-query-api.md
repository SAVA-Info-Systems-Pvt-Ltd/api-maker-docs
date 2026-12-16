---
title: Execute Plain Query API
description: Run a SQL statement or a MongoDB command on any instance with the execute plain query system API of API Maker - DDL, DML, joins, stored procedures and more.
keywords: execute query, raw SQL, native query, MongoDB command, stored procedure, DDL, API Maker system API
---

# Execute plain query

Runs what the generated APIs can not : a SQL statement as text on a SQL instance, or a database command on MongoDB, and answers what the driver returns. It is the tool of [migration scripts](/v4/docs/features/database-migration.html) and of the few custom APIs which need a join, a stored procedure or a DDL statement.

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--post">POST</span> |
| URL | `/api/system-api/admin/execute-plain-query` : `admin` is the user path of your account |
| Body | `{ instance, database?, collection?, query }` |
| Answer | `data` : the result of the driver (rows, or the result of the command) |
| From code | [`g.sys.system.executeQuery`](/v4/examples/sys/system/executeQuery.html) |

</div>

## The call

```json title="Body : SQL"
{ "instance": "mysql8", "query": "SELECT status, COUNT(*) AS orders FROM inventory.orders GROUP BY status" }
```

```json title="Answer"
{ "success": true, "statusCode": 200, "data": [ { "status": "PAID", "orders": 128 }, { "status": "NEW", "orders": 7 } ] }
```

```json title="Body : PostgreSQL, the values apart from the SQL"
{
  "instance": "postgres", "database": "shop",
  "query": { "text": "SELECT status, COUNT(*) AS orders FROM orders WHERE team = $1 GROUP BY status", "values": [7] }
}
```

```json title="Body : a MongoDB command"
{ "instance": "mongodb", "database": "shop", "query": { "dbStats": 1 } }
```

| Key | Meaning |
|---|---|
| `instance` | Required. `crm::acme` runs on the tenant `acme` of a multi-tenant instance ; in a call made for a tenant, the plain name is enough. |
| `database` | Required for PostgreSQL (one connection per database) and MongoDB. Other SQL instances name the database in the statement. |
| `collection` | MongoDB, for commands which need it. |
| `query` | The SQL text, or the command object of MongoDB (anything `db.command()` accepts). PostgreSQL also takes `{ text, values }` : the values apart from the SQL. |

## Per database

| Database | Example |
|---|---|
| MySQL, MariaDB, TiDB, Percona | `SELECT * FROM inventory.employees;` |
| SQL Server | `SELECT * FROM inventory.dbo.employees;` · `USE inventory; exec dbo.procedureName;` |
| PostgreSQL | `database: "e_commerce"` and `SELECT * FROM "public"."customers";` |
| Oracle | `SELECT * FROM "INVENTORY"."employees"` : no semicolon at the end, backticks around the statement in code |
| MongoDB | `{ "listIndexes": "orders" }`, `{ "createIndexes": "orders", "indexes": [ … ] }`, `{ "dbStats": 1 }` |

- Several statements in one call work on the SQL databases whose connection string allows it (`multipleStatements=true` on MySQL).
- The [code example](/v4/examples/sys/system/executeQuery.html) shows DDL, DML, joins, stored procedures and MongoDB indexes.

## Good to know

- The statement runs with the user of the connection string : it can create, alter and drop. An instance with row level security ([a project moved from Supabase](/v4/docs/supabase/rest.html#sql)) runs it as the caller. The [APIs Security Report](/v4/docs/apis-security/api-security-report.html) lists this API with the sensitive system APIs ; grant it to the groups which really need it.
- Never put a value of a request into the SQL text as it comes. On PostgreSQL, send it in `values` : it is never read as SQL. On the other databases, escape it, or use the generated APIs. For indexes, prefer [create indexes](/v4/docs/apis-all/system-apis/system-generated-create-indexes-api.html), which works the same on every database.

An unknown instance answers `404` : `Unable to get instance with name 'x'.`

--8<-- "docs/v4/common/commonText.md:sysFooter"
