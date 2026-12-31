---
title: "MySQL Connection String: Format and Examples"
description: "MySQL connection string: a builder for JDBC, .NET, PHP, Python, Node and Go, the URL format with examples, special characters in passwords and errors."
keywords: mysql connection string, mysql url format, mysql connect string, connection string builder, sqlalchemy mysql, prisma mysql, DATABASE_URL, connection string example, mysql://, jdbc mysql, mysql client, Percona Server, TiDB, url encode password, instance, secret, API Maker
---

# MySQL connection string

A MySQL connection string is a URL which names the user, the password, the host, the port and the database :

```text
mysql://user:password@host:3306/database
```

This page also serves Percona Server and TiDB, which speak the protocol of MySQL. MariaDB has [its own page](/v4/docs/Database-connection-string/mariadb-connection-strings.html).

Last updated : 29 December 2026.

## Make yours

Fill in what you know, and pick where you use the string.

--8<-- "docs/v4/common/connection-builder/mysql.html"

## Examples

```text
# 1. MySQL on the same server
mysql://root:password@127.0.0.1:3306

# 2. A database to start in
mysql://app:password@10.0.0.5:3306/inventory

# 3. A password with special characters, written as it is
mysql://app:p@ss:w0rd!@10.0.0.5:3306/inventory

# 4. Percona Server
mysql://app:password@10.0.0.6:3306

# 5. TiDB
mysql://root:password@10.0.0.7:4000
```

## The format

```text
mysql://user:password@host:port/database
```

| Part | What it is |
|---|---|
| `mysql://` | `mariadb://` works too. |
| `user:password@` | The user and its password : see [special characters in the password](#special-characters-in-the-password). |
| `host:port` | `3306` when no port is given. TiDB listens on `4000`. |
| `/database` | Optional : the database a connection starts in. An instance reaches every database its user may read : each request goes to the database it names, and MySQL refuses what the user may not do there. |

--8<-- "docs/v4/common/commonText.md:mysqlFamily"

## JDBC, .NET, PHP, Python and other tools { #the-same-database-in-the-mysql-client-jdbc-and-net }

In API Maker, use the URL form of this page. Other tools write the same connection their own way :

```text
# The mysql client : -p asks for the password
mysql -h 10.0.0.5 -P 3306 -u app -p inventory

# JDBC, for Java
jdbc:mysql://10.0.0.5:3306/inventory?user=app&password=password

# .NET (MySqlConnector, MySql.Data)
Server=10.0.0.5;Port=3306;Database=inventory;User ID=app;Password=password;

# PHP (PDO) : the user and the password stand apart
mysql:host=10.0.0.5;port=3306;dbname=inventory;charset=utf8mb4

# Python (SQLAlchemy, with PyMySQL)
mysql+pymysql://app:password@10.0.0.5:3306/inventory

# Go (go-sql-driver) : its own form, the password as it is
app:password@tcp(10.0.0.5:3306)/inventory?parseTime=true

# Node.js (mysql2), Prisma, Drizzle : the URL, often from the environment
DATABASE_URL="mysql://app:password@10.0.0.5:3306/inventory"
```

## Check it before you use it { #check }

```bash
mysql -h 10.0.0.5 -P 3306 -u app -p inventory -e "select current_user(), database(), version()"
```

```text
current_user()   database()   version()
app@%            inventory    8.4.13
```

- A capital `-P` is the port, a small `-p` the password. With `-p` alone the client asks for it.
- `localhost` and `127.0.0.1` are not the same here : with `localhost` the client takes the local socket and leaves the port aside. `127.0.0.1` goes over the network, as your app does.

## A user for your app { #user }

Do not give an app the user `root`. Make one which reads and writes the rows of one database :

```sql
CREATE USER 'app'@'%' IDENTIFIED BY 'a-long-password';
GRANT SELECT, INSERT, UPDATE, DELETE ON inventory.* TO 'app'@'%';
```

`%` lets it in from every address. Write the address of your server in its place when it has a fixed one : `'app'@'10.0.0.2'`.

## From Docker, another server or the cloud { #where }

The host is the address **as the program which connects sees it**. The same database has another one from each place.

| The program runs | The host |
|---|---|
| On the same machine as the database | `127.0.0.1` |
| In a container, the database on the machine itself | `host.docker.internal`. On Linux start the container with `--add-host=host.docker.internal:host-gateway` |
| In a container, the database in another one of the same Docker network | The name of the container, or of the Compose service : `db`. The port is the one inside, `3306` |
| On another server | The private address of the database, such as `10.0.0.5` |
| Anywhere, the database at a managed service | The name the service shows you |

`127.0.0.1` inside a container is the container itself. This is the usual cause of *connection refused*, with a string which works everywhere else.

## Percent-encode special characters in the password { #special-characters-in-the-password }

- **In API Maker** write the password as it is, even with `@` or `:` in it : API Maker encodes it before it connects. Do not encode it yourself.
- **In MySQL Shell and other tools which read a URL-like string**, percent-encode the characters which have a meaning in a URL.

| Character | In the URL |
|---|---|
| `@` | `%40` |
| `:` | `%3A` |
| `/` | `%2F` |
| `?` | `%3F` |
| `#` | `%23` |
| `[` `]` | `%5B` `%5D` |
| `%` | `%25` |

There the password `p@ss:w0rd` is written `p%40ss%3Aw0rd`.

In JavaScript `encodeURIComponent(password)` does it, in Python `urllib.parse.quote(password, safe='')`.

## How many connections ? { #pool }

MySQL takes 151 connections at once by default, and the next caller gets *Too many connections*. A program which opens one for each visitor soon meets that wall.

An API in front keeps a few connections and lends them. Set **Max Pool Connections** of the instance in API Maker below the limit of the server, for example 50, and leave some for your backups and for you.

--8<-- "docs/v4/common/commonText.md:addConnectionString"

--8<-- "docs/v4/common/screens/conn-mysql-secret.html"

--8<-- "docs/v4/common/screens/conn-mysql-instance.html"

## Common errors

--8<-- "docs/v4/common/commonText.md:mysqlErrors"

## Related

- [The string for every driver, tried](/v4/docs/Database-connection-string/index.html#mysql) · [Database error codes compared](/v4/docs/databases/error-codes.html#rights) · [MySQL to PostgreSQL data types](/v4/docs/databases/mysql-to-postgresql-data-types.html)
- [REST API for MySQL](https://apimaker.dev/rest-api/mysql) · [REST API for TiDB](https://apimaker.dev/rest-api/tidb) · [Secret Management](/v4/docs/secrets/secrets.html) · [MariaDB connection strings](/v4/docs/Database-connection-string/mariadb-connection-strings.html) · [Execute plain query](/v4/docs/apis-all/system-apis/system-generated-execute-plain-query-api.html) · [Install MySQL in Docker, in one click](https://apimaker.dev/database-installer)
