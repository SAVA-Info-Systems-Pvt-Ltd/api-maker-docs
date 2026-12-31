---
title: "Database Connection Strings for 73 Drivers and Tools"
description: "Connection strings of PostgreSQL, MySQL, MariaDB, SQL Server, Oracle and MongoDB for Node.js, Python, Go, Java, .NET, PHP and more, each one tried on a server."
faq: true
keywords: database connection string, connection string examples, connection string format, database url format, default database ports, jdbc url, sqlalchemy url, prisma database_url, odbc connection string, percent-encode password in connection string, connection string ssl, sslmode require, postgresql port, mysql port, sql server port, oracle port, mongodb port, API Maker
---

# Database connection strings

The connection string of six databases for 73 drivers and tools. Every one was opened on a real server, with a password made to break it : `P@ss:w/rd#1%?`. So you see how each driver wants the password written, and whether it encrypts the connection.

!!! abstract "In short"
    - **In a URL the password is percent-encoded** : `p@ss` is written `p%40ss`. In a list of `key=value;` it stands as it is.
    - **One exception** : the JDBC driver of MariaDB does not decode its URL. An encoded password is refused.
    - **27 of the 73 encrypted the connection without being asked.** `pg` and `mysql2` of Node.js, `go-sql-driver` and PDO for MySQL did not.

## Ports and first words { #ports }

| Database | Port | A URL starts with | The page with every detail |
|---|---|---|---|
| PostgreSQL | `5432` | `postgresql://` or `postgres://` | [PostgreSQL connection string](/v4/docs/Database-connection-string/postgres-connection-strings.html) |
| MySQL | `3306` | `mysql://` | [MySQL connection string](/v4/docs/Database-connection-string/mysql-connection-strings.html) |
| MariaDB | `3306` | `mariadb://`, often `mysql://` | [MariaDB connection string](/v4/docs/Database-connection-string/mariadb-connection-strings.html) |
| SQL Server | `1433` | `sqlserver://` or `mssql://`, mostly no URL | [SQL Server connection string](/v4/docs/Database-connection-string/sqlserver-connection-strings.html) |
| Oracle | `1521` | none : `host:port/service` | [Oracle connection string](/v4/docs/Database-connection-string/oracledb-connection-strings.html) |
| MongoDB | `27017` | `mongodb://` or `mongodb+srv://` | [MongoDB connection string](/v4/docs/Database-connection-string/mongodb-connection-strings.html) |

Each of these pages has a box which writes the string from your host, user and password.

`USER`, `PASSWORD`, `HOST`, `PORT` and `DATABASE` stand for yours below. **Encrypted** says whether the connection was encrypted with this very string, on a server which offers it.

## PostgreSQL { #postgresql }

<div class="am-strings" markdown>

--8<-- "docs/v4/common/data/strings-postgresql.md"

</div>

## MySQL { #mysql }

<div class="am-strings" markdown>

--8<-- "docs/v4/common/data/strings-mysql.md"

</div>

## MariaDB { #mariadb }

<div class="am-strings" markdown>

--8<-- "docs/v4/common/data/strings-mariadb.md"

</div>

## SQL Server { #sql-server }

<div class="am-strings" markdown>

--8<-- "docs/v4/common/data/strings-sqlserver.md"

</div>

## Oracle { #oracle }

<div class="am-strings" markdown>

--8<-- "docs/v4/common/data/strings-oracle.md"

</div>

Encryption on Oracle needs a listener for TCPS and an address with `tcps://`. The server of the test had none.

## MongoDB { #mongodb }

<div class="am-strings" markdown>

--8<-- "docs/v4/common/data/strings-mongodb.md"

</div>

`mongodb://` is not encrypted unless you add `tls=true`. `mongodb+srv://`, the form of Atlas, is.

## Ask for an encrypted connection { #tls }

What to add to the string. **Checks the certificate** : `yes` means the driver refused the certificate of our server, which nobody had signed. `no` means it took it : the connection is encrypted, but you do not know with whom you speak.

--8<-- "docs/v4/common/data/strings-tls.md"

**The same word is not the same thing** : `sslmode=require` checks the certificate in `pg` of Node.js, and does not in `psql`, Python, Go or Java. Over the internet ask for the check : `sslmode=verify-full` with the certificate of the authority.

## A password with special characters { #password }

| Character | In a URL | | Character | In a URL |
|---|---|---|---|---|
| `@` | `%40` | | `?` | `%3F` |
| `:` | `%3A` | | `%` | `%25` |
| `/` | `%2F` | | `&` | `%26` |
| `#` | `%23` | | space | `%20` |

=== "JavaScript"

    ```js
    const url = `postgresql://app:${encodeURIComponent(password)}@10.0.0.5:5432/shop`;
    ```

=== "Python"

    ```python
    from urllib.parse import quote

    url = f"postgresql://app:{quote(password, safe='')}@10.0.0.5:5432/shop"
    ```

=== "Go"

    ```go
    dsn := (&url.URL{Scheme: "postgresql", User: url.UserPassword("app", password), Host: "10.0.0.5:5432", Path: "shop"}).String()
    ```

=== "Shell"

    ```bash
    python3 -c 'import sys, urllib.parse; print(urllib.parse.quote(sys.argv[1], safe=""))' 'P@ss:w/rd#1%?'
    ```

- Not encoded, the `@` ends the user, and the rest is taken for the host : `could not translate host name`.
- In `key=value;` a `;` ends the value. Put such a password in quotes, on ODBC and in the JDBC driver of SQL Server in braces : `{p;ss}`.

## Keep it out of your code { #secret }

A connection string holds a password. Keep it in the environment, `DATABASE_URL`, or in a store of secrets, never in the repository. In API Maker it goes into a [secret](/v4/docs/secrets/secrets.html), and the instance reads it from there.

## Questions

### What is the difference between a connection string and a DATABASE_URL?

None in what it says. `DATABASE_URL` is the name of the variable of the environment in which many tools look for it : Prisma, Drizzle, Rails, Django with a helper, and most hosts.

### Why does localhost not work from a container?

`localhost` inside a container is the container itself. Use the name of the other container, or `host.docker.internal` for the machine.

### My string works in one tool and not in another. Why?

Look at three things in the tables above : how the password is written, whether the driver asks for TLS by itself, and whether the first word is the one of this driver, such as `postgresql+psycopg://` for SQLAlchemy.

## How they were tried { #how }

A program in each language opened every string with the newest version of its driver on 31 December 2026, and asked the server whether the connection is encrypted. The versions are in the data files. [The programs are open](https://github.com/SAVA-Info-Systems-Pvt-Ltd/api-maker-docs/tree/main/build/database-facts).

## As data { #data }

All 73, with the version of the driver, the form with TLS and the field which holds the code of an error : [JSON](/data/database_connection_strings.json), [CSV](/data/database_connection_strings.csv). Free to use, with a link to this page ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). [All our datasets](https://apimaker.dev/datasets).

## Related

- [Database error codes compared](/v4/docs/databases/error-codes.html) · [Database data types compared](/v4/docs/databases/data-types.html) · [Secret management](/v4/docs/secrets/secrets.html) · [A REST API on your database](https://apimaker.dev/rest-api) · [Install a database in Docker, in one click](https://apimaker.dev/database-installer)
