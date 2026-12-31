---
title: "MariaDB Connection String: Format and Examples"
description: "MariaDB connection string: a builder for JDBC, .NET, PHP, Python and Node, the URL format with examples, Galera, special characters and common errors."
keywords: mariadb connection string, mariadb url format, connection string builder, sqlalchemy mariadb, prisma mariadb, DATABASE_URL, mariadb connection, connection string example, mariadb://, jdbc mariadb, Galera, url encode password, instance, secret, API Maker
---

# MariaDB connection string

A MariaDB connection string is a URL which names the user, the password, the host, the port and the database :

```text
mariadb://user:password@host:3306/database
```

MariaDB takes the same strings as [MySQL](/v4/docs/Database-connection-string/mysql-connection-strings.html) : `mariadb://` and `mysql://` both work.

Last updated : 29 December 2026.

## Make yours

Fill in what you know, and pick where you use the string.

--8<-- "docs/v4/common/connection-builder/mariadb.html"

## Examples

```text
# 1. MariaDB on the same server
mariadb://root:password@127.0.0.1:3306

# 2. A database to start in
mariadb://app:password@10.0.0.5:3306/inventory

# 3. Another port
mariadb://app:password@10.0.0.5:3308/inventory

# 4. One node of a Galera cluster
mariadb://app:password@10.0.0.11:3306/inventory

# 5. A password with special characters, written as it is
mariadb://app:p@ss:w0rd!@10.0.0.5:3306/inventory
```

A connection string names one server. For a Galera cluster, give API Maker the address of one node, or of a load balancer in front of the nodes.

## The format

```text
mariadb://user:password@host:port/database
```

| Part | What it is |
|---|---|
| `mariadb://` | `mysql://` works too. |
| `user:password@` | The user and its password : see [special characters in the password](#special-characters-in-the-password). |
| `host:port` | `3306` when no port is given. |
| `/database` | Optional : the database a connection starts in. An instance reaches every database its user may read : each request goes to the database it names, and MariaDB refuses what the user may not do there. |

--8<-- "docs/v4/common/commonText.md:mysqlFamily"

## JDBC, .NET, PHP, Python and other tools { #the-same-database-in-the-mariadb-client-jdbc-and-net }

In API Maker, use the URL form of this page. Other tools write the same connection their own way :

```text
# The mariadb client : -p asks for the password
mariadb -h 10.0.0.5 -P 3306 -u app -p inventory

# JDBC, for Java (MariaDB Connector/J)
jdbc:mariadb://10.0.0.5:3306/inventory?user=app&password=password

# .NET (MySqlConnector)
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

Most of these know MariaDB by the name of MySQL : write `mysql://` there. MariaDB Connector/J is the other way round and takes `jdbc:mariadb:` only. It does not decode its URL either : write the password in it as it is.

## Check it before you use it { #check }

```bash
mariadb -h 10.0.0.5 -P 3306 -u app -p inventory -e "select current_user(), database(), version()"
```

```text
current_user()   database()   version()
app@%            inventory    11.4.14-MariaDB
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
- **In other tools which read a connection URL**, percent-encode the characters which have a meaning in a URL. One does not want it : the JDBC driver of MariaDB refuses an encoded password.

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

MariaDB takes 151 connections at once by default. A program which opens one for each visitor soon meets that wall. We sent 1,000 callers at once straight to it : 150 got in, 850 were refused.

An API in front keeps a few connections and lends them. API Maker answered 10,000 calls from the same 1,000 callers with 50 connections. Set **Max Pool Connections** of the instance below the limit of the server, and leave some for your backups and for you.

--8<-- "docs/v4/common/commonText.md:addConnectionString"

--8<-- "docs/v4/common/screens/conn-mariadb-secret.html"

--8<-- "docs/v4/common/screens/conn-mariadb-instance.html"

## Common errors

--8<-- "docs/v4/common/commonText.md:mysqlErrors"

## Related

- [The string for every driver, tried](/v4/docs/Database-connection-string/index.html#mariadb) · [Database error codes compared](/v4/docs/databases/error-codes.html#rights) · [MySQL and MariaDB to PostgreSQL data types](/v4/docs/databases/mysql-to-postgresql-data-types.html)
- [REST API for MariaDB](https://apimaker.dev/rest-api/mariadb) · [Secret Management](/v4/docs/secrets/secrets.html) · [MySQL connection strings](/v4/docs/Database-connection-string/mysql-connection-strings.html) · [Execute plain query](/v4/docs/apis-all/system-apis/system-generated-execute-plain-query-api.html) · [Install MariaDB in Docker, in one click](https://apimaker.dev/database-installer)
