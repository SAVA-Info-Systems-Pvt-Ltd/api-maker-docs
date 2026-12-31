---
title: "Database Error Codes: MySQL, PostgreSQL, SQL Server, Oracle"
description: "One mistake, six databases: 1062, 23505, 2627, ORA-00001 and E11000 are all a duplicate key. Paste an error to see what it means, how to fix it, when to retry."
faq: true
keywords: database error codes, sql error codes, mysql error 1062, postgresql error 23505, sql server error 2627, ora-00001, e11000 duplicate key, mysql 1452, mysql 1213 deadlock, sql server 1205 deadlock, ora-00060, 40P01, sqlstate list, 18456 login failed, mysql 1045 access denied, retry deadlock, error code to http status, API Maker
---

# Database error codes compared

The same mistake has another code on every database : a duplicate key is `1062` on MySQL, `23505` on PostgreSQL, `2627` on SQL Server, `ORA-00001` on Oracle and `11000` on MongoDB. This page puts 42 errors side by side. We made each mistake on purpose on a real server, and wrote down what it said.

!!! abstract "In short"
    - **Try again** after a deadlock, a lock which took too long, or a transaction which could not serialize. Run the whole transaction again, its reads too.
    - **Never try again** after a duplicate key, a missing table or a wrong value : the answer stays the same.
    - Read the code, not the text : texts change with the version and the language of the server.

--8<-- "docs/v4/common/error-finder-databases.html"

## All codes in one table { #codes }

--8<-- "docs/v4/common/data/errors-overview.md"

`—` : that database has no such error, or it says so in another way. The line of the error tells.

## Errors about rows { #rows }

<div class="am-codes" markdown>

--8<-- "docs/v4/common/data/errors-rows.md"

</div>

## Errors about values { #values }

<div class="am-codes" markdown>

--8<-- "docs/v4/common/data/errors-values.md"

</div>

## Errors about statements { #statements }

An app should not send these to its users : they say how your tables are called. Write them into the log, and answer « something went wrong ».

<div class="am-codes" markdown>

--8<-- "docs/v4/common/data/errors-statements.md"

</div>

## Errors about transactions { #transactions }

<div class="am-codes" markdown>

--8<-- "docs/v4/common/data/errors-transactions.md"

</div>

## Errors about rights and connections { #rights }

<div class="am-codes" markdown>

--8<-- "docs/v4/common/data/errors-rights.md"

</div>

## Try again, the right way { #retry }

Three rules : only for the codes which say so, the whole transaction and not its last statement, and with a pause which grows.

```ts
// The codes after which the same transaction can succeed : PostgreSQL, MySQL and MariaDB, SQL Server, Oracle, MongoDB
const AGAIN = new Set(['40001', '40P01', '55P03', 1213, 1205, 1020, 1222, 3960, 'ORA-00060', 'ORA-08177', 112]);

export async function withRetry<T>(run: () => Promise<T>, tries = 4): Promise<T> {
    for (let i = 1; ; i++) {
        try {
            return await run();                     // BEGIN, the statements and COMMIT all stand in here
        } catch (e: any) {
            const code = [e.errno, e.number, e.code].find(c => AGAIN.has(c));
            if (code === undefined || i === tries) throw e;
            await new Promise(done => setTimeout(done, 50 * 2 ** i * Math.random()));
        }
    }
}
```

`1205` is a deadlock on SQL Server and a lock which took too long on MySQL. Trying again is right for both.

## Where your driver puts the code { #drivers }

The code of the same mistake, a duplicate key, as each driver gives it. We ran all of them.

--8<-- "docs/v4/common/data/driver-errors.md"

- **ORMs wrap the error.** Sequelize keeps the one of the driver in `original`, Drizzle in `cause`, SQLAlchemy in `orig`.
- **pyodbc** gives the SQLSTATE only. The number of SQL Server stands in the text, in brackets : `(2627)`.
- **PDO** for PostgreSQL : take `errorInfo[0]`. Its `7` is the same for every error.

## Questions

### Which errors should become which HTTP status?

`409` when the caller asks for something which clashes with a row that is there. `400` when the value itself is wrong. `503` when it can work in a moment, with a `Retry-After` header. `500` for everything which is the fault of your own statement. The dataset has the status for each error.

### Why does Oracle say that a table does not exist when it does?

Because the user has no right on it : `ORA-00942` is the answer to both. SQL Server does the same with a database : `4060` means that it is not there, or that the user may not open it.

### Is the SQLSTATE the same everywhere?

The first two characters mostly are : `23` is a constraint, `40` a transaction which was undone, `42` a wrong statement. The rest differs. MySQL answers `23000` for a duplicate key and for a missing parent, PostgreSQL has `23505` and `23503`. SQL Server and Oracle send none : some drivers add one.

## How it was made { #how }

MySQL 9.4, MariaDB 12.1, PostgreSQL 18, SQL Server 2025, Oracle 23ai Free and MongoDB 8.0. Each error was brought about with the statement which stands below it, and the answer was kept. `…` stands for what differs from case to case. [The programs are open](https://github.com/SAVA-Info-Systems-Pvt-Ltd/api-maker-docs/tree/main/build/database-facts).

Last measured : 31 December 2026.

## As data { #data }

All 207 answers, with the statement, the message, the HTTP status and whether to try again : [JSON](/data/database_error_codes.json), [CSV](/data/database_error_codes.csv). Free to use, with a link to this page ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). [All our datasets](https://apimaker.dev/datasets).

## Related

- [Every PostgreSQL error code, with its HTTP status](/v4/docs/databases/postgresql-error-codes.html) · [Supabase error codes](/v4/docs/supabase/error-codes.html) · [Database data types compared](/v4/docs/databases/data-types.html) · [Connection strings of 73 drivers](/v4/docs/Database-connection-string/index.html) · [Error messages of API Maker](/v4/docs/apis-all/error-codes.html)
