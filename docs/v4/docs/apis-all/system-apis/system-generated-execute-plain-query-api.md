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

- Several statements in one call work on SQL Server, and on PostgreSQL without `values`. MySQL, MariaDB, TiDB, Percona and Oracle take one statement per call.
- The [code example](/v4/examples/sys/system/executeQuery.html) shows DDL, DML, joins, stored procedures and MongoDB indexes.

## Where a statement runs { #where-a-statement-runs }

A statement runs in the database of the connection string (PostgreSQL : in `database`), with the user of the connection string. These statements change that :

| Database | Statement | What changes |
|---|---|---|
| MySQL, MariaDB, TiDB, Percona, SQL Server | `USE inventory` | The database |
| Oracle | `ALTER SESSION SET CURRENT_SCHEMA = "INVENTORY"` | The schema |
| PostgreSQL | `SET search_path`, `SET ROLE`, `SET app.tenant = '7'`, `set_config(…)` | The schema, the role, the settings your policies read |

- **In code**, it holds for the rest of the request, and for no other request : your next `executeQuery` on this instance runs there. The hooks of the request do too, and the code of the APIs and events it calls.
- **On PostgreSQL**, it also holds for the generated APIs your code calls with `g.sys.db` : with `SET app.tenant = '7'`, your row level security policies give them the rows of this tenant. On the other databases these APIs always read the database you name in the call.
- **Over HTTP**, do not count on it : your next call can run on another connection, which is where it began. Write the whole name (`inventory.orders`), or put both in one call where several statements work : `USE inventory; exec dbo.procedureName;`.
- **A function or a procedure of your database** which does this counts the same : after `SELECT set_tenant(7)` the setting it makes is there for the rest of the request.
- An answer which is read after such a statement is not kept by [automatic caching](/v4/docs/features/automatic-caching.html).

```typescript title="In code"
await g.sys.system.executeQuery({ instance: 'mysql8', query: 'USE inventory' });
const orders = await g.sys.system.executeQuery({ instance: 'mysql8', query: 'SELECT * FROM orders' });
```

## Transactions, and what a session keeps { #transactions }

Code can leave more on its connection than a place : an open transaction, a temporary table, a lock, a context. The next statements of the same request find it. No other request does. When the request is over, it is gone.

| Database | What stays for the rest of the request |
|---|---|
| PostgreSQL | An open transaction, temporary tables, `PREPARE`, cursors `WITH HOLD`, `LISTEN`, advisory locks |
| SQL Server | `sp_set_session_context`, `CONTEXT_INFO`, locks of `sp_getapplock` with the owner `Session`, global cursors |
| Oracle | The context a procedure sets, `ALTER SESSION SET …`, the identifier of the client, rows of temporary tables, variables of packages |
| MySQL, MariaDB, TiDB, Percona | Only the database `USE` went to. Each call begins in a clean session. |

### Several statements, all or nothing

| Database | How |
|---|---|
| PostgreSQL | In one call : `BEGIN; …; COMMIT`. In code also over several calls, as below. |
| SQL Server | In one call : `SET XACT_ABORT ON; BEGIN TRANSACTION; …; COMMIT` |
| Oracle | In one call : a block, `BEGIN … END;` |
| MySQL, MariaDB, TiDB, Percona | A stored procedure which has the transaction |

```typescript title="In code, on PostgreSQL : both rows, or none"
const run = (query) => g.sys.system.executeQuery({ instance: 'postgres', database: 'shop', query });

await run('BEGIN');
try {
    await run({ text: 'UPDATE accounts SET total = total - $1 WHERE id = $2', values: [50, 1] });
    await run({ text: 'UPDATE accounts SET total = total + $1 WHERE id = $2', values: [50, 2] });
    await run('COMMIT');
} catch (error) {
    await run('ROLLBACK');
    throw error;
}
```

- The generated APIs your code calls with `g.sys.db` on this instance and `database` are in the transaction too. Name the `database` the same way in all these calls.
- Send `BEGIN` and `COMMIT` from the same code. A transaction which is still open when the request ends is rolled back.
- Keep it short : while it is open, its connection serves nobody else.
- On SQL Server, `SET XACT_ABORT ON` takes everything back when a statement fails. Without it, the other statements are committed.
- **Over HTTP**, send the whole transaction in one call. A call which writes and does not end its transaction gets an error, and nothing of it is kept.
- On an instance with row level security, each call of a signed-in caller is a transaction of its own.

### A context your policies read

A hook before an API can set who is calling : `EXEC sp_set_session_context 'tenant', 7` on SQL Server, a procedure of yours with `DBMS_SESSION.SET_CONTEXT` on Oracle, `SET app.tenant = '7'` on PostgreSQL. The API reads and writes its table with it, and so do the generated APIs your code calls.

On Oracle, set all the values of a context in one call, in every request which needs them.

!!! note "Up to 4.8.0"
    What a statement left stayed on its connection. A later request could run in that database, with that role or that context, and what it wrote could be part of a transaction another one had left open. The next `executeQuery` of the same code could run elsewhere. Write whole names there, and send all of it in one call : on PostgreSQL `BEGIN; SET LOCAL ROLE reader; SELECT …; COMMIT`.

## Good to know

- The statement runs with the user of the connection string : it can create, alter and drop. An instance with row level security ([a project moved from Supabase](/v4/docs/supabase/rest.html#sql)) runs it as the caller. The [APIs Security Report](/v4/docs/apis-security/api-security-report.html) lists this API with the sensitive system APIs ; grant it to the groups which really need it.
- Never put a value of a request into the SQL text as it comes. On PostgreSQL, send it in `values` : it is never read as SQL. On the other databases, escape it, or use the generated APIs. For indexes, prefer [create indexes](/v4/docs/apis-all/system-apis/system-generated-create-indexes-api.html), which works the same on every database.

An unknown instance answers `404` : `Unable to get instance with name 'x'.`

--8<-- "docs/v4/common/commonText.md:sysFooter"
