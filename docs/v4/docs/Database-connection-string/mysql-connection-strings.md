---
title: "MySQL Connection String: Format and Examples"
description: "MySQL connection string format with copy-ready examples for MySQL, Percona Server and TiDB, special characters in passwords and common errors."
keywords: mysql connection string, connection string example, mysql://, jdbc mysql, mysql client, Percona Server, TiDB, url encode password, instance, secret, API Maker
---

# MySQL connection string

A MySQL connection string is a URL which names the user, the password, the host, the port and the database :

```text
mysql://user:password@host:3306/database
```

This page also serves Percona Server and TiDB, which speak the protocol of MySQL. MariaDB has [its own page](/v4/docs/Database-connection-string/mariadb-connection-strings.html).

Last updated : 27 December 2026.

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

## The same database in the mysql client, JDBC and .NET

In API Maker, use the URL form of this page. Other tools write the same connection their own way :

```text
# The mysql client : -p asks for the password
mysql -h 10.0.0.5 -P 3306 -u app -p inventory

# JDBC, for Java
jdbc:mysql://10.0.0.5:3306/inventory?user=app&password=password

# .NET (MySqlConnector, MySql.Data)
Server=10.0.0.5;Port=3306;Database=inventory;User ID=app;Password=password;
```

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

--8<-- "docs/v4/common/commonText.md:addConnectionString"

## Common errors

--8<-- "docs/v4/common/commonText.md:mysqlErrors"

## Related

- [REST API for MySQL](https://apimaker.dev/rest-api/mysql) · [REST API for TiDB](https://apimaker.dev/rest-api/tidb) · [Secret Management](/v4/docs/secrets/secrets.html) · [MariaDB connection strings](/v4/docs/Database-connection-string/mariadb-connection-strings.html) · [Execute plain query](/v4/docs/apis-all/system-apis/system-generated-execute-plain-query-api.html) · [Install MySQL in Docker, in one click](https://apimaker.dev/database-installer)
