---
title: "Database Data Types Compared: MySQL, PostgreSQL, SQL Server"
description: "Data types of MySQL, MariaDB, PostgreSQL, SQL Server, Oracle and MongoDB side by side, 1,165 conversions tried on real servers, and a table converter."
keywords: data types, sql data types, data type mapping, database types comparison, mysql data types, postgresql data types, sql server data types, oracle data types, mongodb bson types, equivalent data types, convert create table, mysql to postgresql, varchar vs nvarchar, datetime vs timestamp, API Maker
---

# Database data types compared

The column types of MySQL, MariaDB, PostgreSQL, SQL Server, Oracle and MongoDB, and what each one becomes on the others. We moved the values of all 233 types to the five other databases and read them back : 1,165 conversions. The pages say which values came back different, and which were refused.

!!! abstract "In short"
    - Whole numbers, exact decimals, texts and bytes have a twin everywhere. Mind the largest size.
    - **Oracle keeps an empty text as `NULL`.** No other database does.
    - **Dates break most often** : `0000-00-00` of MySQL, `infinity` of PostgreSQL, the 7th digit of a second of SQL Server.
    - Paste your table below : you get it for the other database, with a note for each column.

## Convert a table { #convert }

--8<-- "docs/v4/common/data/converter-mysql-postgresql.html"

The pages of the usual moves say more, with checks to run before you start : [MySQL to PostgreSQL](/v4/docs/databases/mysql-to-postgresql-data-types.html), [SQL Server to PostgreSQL](/v4/docs/databases/sql-server-to-postgresql-data-types.html), [Oracle to PostgreSQL](/v4/docs/databases/oracle-to-postgresql-data-types.html), [MongoDB to PostgreSQL](/v4/docs/databases/mongodb-to-postgresql-data-types.html), [PostgreSQL to MySQL](/v4/docs/databases/postgresql-to-mysql-data-types.html).

## The types side by side { #compared }

`n` is a length, `p` a precision, `s` a scale. A line with a link says more below.

--8<-- "docs/v4/common/data/types-compared.md"

## What went wrong when we moved values { #traps }

Each line of this part comes from the test : a value was stored in one database, read there, written to the other, and read again.

### Numbers { #numbers }

- **The most digits** : 65 on MySQL and MariaDB, 38 on SQL Server and Oracle, 34 in a `decimal` of MongoDB. `numeric` of PostgreSQL has no such end : a number of 45 digits moves nowhere else.
- **`NaN` and `Infinity`** are values of PostgreSQL, Oracle (`BINARY_DOUBLE`) and MongoDB. MySQL, MariaDB and SQL Server refuse both.
- `money` of SQL Server has 4 decimals, `money` of PostgreSQL has 2. Take `numeric(19,4)`.
- `FLOAT` of Oracle is a decimal number, not a binary one. In a `double` it keeps about 15 digits.

### Unsigned numbers { #unsigned }

Only MySQL and MariaDB have them. Elsewhere take one size up : `INT UNSIGNED` ends at 4,294,967,295, `integer` of PostgreSQL at 2,147,483,647. `BIGINT UNSIGNED` needs `numeric(20,0)`. `tinyint` of SQL Server is the other way round : it starts at 0 and refuses -1.

### Counters { #counters }

`AUTO_INCREMENT`, `IDENTITY` and `serial` move as plain numbers. Set the counter to the largest value after the rows are in, or the first new row meets a [duplicate key](/v4/docs/databases/error-codes.html#duplicate-key).

### Yes or no { #yes-or-no }

`BOOLEAN` of MySQL is a `TINYINT(1)` : it can hold 2. In a real boolean, 2 became `true`. SQL Server has `bit`, which reads as 1 and 0. Oracle has `BOOLEAN` since 23ai.

### Texts { #texts }

- **An empty text became `NULL` on Oracle**, from every database. A column which is `NOT NULL` then refuses the row.
- **40 emoji did not fit into `nvarchar(40)`** of SQL Server. It counts UTF-16 units, and an emoji takes two. MySQL and PostgreSQL count characters.
- **PostgreSQL refused the character `U+0000`** : `invalid byte sequence for encoding "UTF8": 0x00`. The others keep it. Take it out first.
- `CHAR(n)` reads without the spaces at its end on MySQL and MariaDB, and with them on the others.
- `VARCHAR2(40)` of Oracle counts bytes unless you write `VARCHAR2(40 CHAR)`.

### Dates and times { #dates }

- **`0000-00-00`** of old MySQL tables was refused by PostgreSQL, SQL Server, Oracle and MongoDB.
- **`infinity`** of PostgreSQL was refused by every other database. A year before Christ moved to Oracle only.
- **`2026-12-31 23:59:59.9999999`** of SQL Server became `2027-01-01 00:00:00` on MySQL and PostgreSQL : they keep 6 digits of a second and round.
- MongoDB keeps milliseconds, and cuts the rest.
- PostgreSQL, MySQL and MongoDB keep the moment, not the offset : `23:59:59+05:30` came back as `18:29:59+00:00`.
- `TIME` of MySQL goes up to 838 hours. Elsewhere a time ends with the day.
- `DATE` of Oracle has a time of day. In a `date` of PostgreSQL it would be lost : take `timestamp(0)`.

### JSON { #json }

- **The same key twice**, `{"a": 1, "a": 2}` : PostgreSQL (`jsonb`) and MySQL keep the last one, SQL Server keeps the first one, Oracle refuses the document.
- **A whole number of 23 digits** became a float on MySQL : `12345678901234567890123` was read as `12345678901234568000000`.
- `json` of SQL Server refused a plain text such as `"text"` : it wants an object or a list.
- MariaDB keeps JSON as the text you wrote.

### UUID { #uuid }

`uuid` of PostgreSQL, `UUID` of MariaDB and `uniqueidentifier` of SQL Server hold the same value. MySQL has none : `CHAR(36)`, or `BINARY(16)` for less than half the room. Move a UUID as its text : the raw bytes of SQL Server have the first three groups turned around.

## The same query, another answer { #behaviour }

The types can fit, and a query still finds other rows. This is what each database says after its installation :

--8<-- "docs/v4/common/data/behaviour.md"

- **A login by e-mail** stops working when `Ana@example.com` was found by `ana@example.com` before. On PostgreSQL store it in small letters, or make the unique index on `lower(email)`.
- **A unique column** can refuse rows after a move to MySQL, because `ANA` and `ana` are the same there.
- `5 / 2.0` is 2.5 everywhere.

## Every type of each database { #all }

=== "MySQL"

    --8<-- "docs/v4/common/data/types-mysql.md"

=== "MariaDB"

    --8<-- "docs/v4/common/data/types-mariadb.md"

=== "PostgreSQL"

    --8<-- "docs/v4/common/data/types-postgresql.md"

=== "SQL Server"

    --8<-- "docs/v4/common/data/types-sqlserver.md"

=== "Oracle"

    --8<-- "docs/v4/common/data/types-oracle.md"

=== "MongoDB"

    --8<-- "docs/v4/common/data/types-mongodb.md"

## How it was tried { #how }

- The servers : MySQL 9.4, MariaDB 12.1, PostgreSQL 18, SQL Server 2025, Oracle 23ai Free and MongoDB 8.0, each as it is after its installation.
- For each type : its smallest and its largest value, and the ones which often break, such as an empty text, 40 emoji or `0000-00-00`. The value is stored, moved, read back and compared.
- `SDO_GEOMETRY` of Oracle was not tried : the free server had no Oracle Spatial.
- Do it again yourself : [the programs are open](https://github.com/SAVA-Info-Systems-Pvt-Ltd/api-maker-docs/tree/main/build/database-facts).

Last measured : 31 December 2026.

## As data { #data }

Free to use, with a link to this page ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)) :

- **1,165 conversions**, each with what happened to its values : [JSON](/data/database_type_conversions.json), [CSV](/data/database_type_conversions.csv).
- **233 types** of six databases, with their twins : [JSON](/data/database_column_types.json), [CSV](/data/database_column_types.csv).

[All our datasets](https://apimaker.dev/datasets).

## Related

- [Database error codes compared](/v4/docs/databases/error-codes.html) · [Connection strings of 73 drivers](/v4/docs/Database-connection-string/index.html) · [How these types look as JSON in a REST API](/v4/docs/schema/data-types.html) · [MongoDB operators as SQL](/v4/docs/apis-all/query-params/find.html) · [One API for all of these databases](https://apimaker.dev/rest-api)
