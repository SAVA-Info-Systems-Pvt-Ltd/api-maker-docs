---
title: "MariaDB Connection String: Format and Examples"
description: "MariaDB connection string format with copy-ready examples: one server or a Galera cluster, the JDBC and client forms, special characters and common errors."
keywords: mariadb connection string, mariadb connection, connection string example, mariadb://, jdbc mariadb, Galera, url encode password, instance, secret, API Maker
---

# MariaDB connection string

A MariaDB connection string is a URL which names the user, the password, the host, the port and the database :

```text
mariadb://user:password@host:3306/database
```

MariaDB takes the same strings as [MySQL](/v4/docs/Database-connection-string/mysql-connection-strings.html) : `mariadb://` and `mysql://` both work.

Last updated : 27 December 2026.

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

## The same database in the mariadb client, JDBC and .NET

In API Maker, use the URL form of this page. Other tools write the same connection their own way :

```text
# The mariadb client : -p asks for the password
mariadb -h 10.0.0.5 -P 3306 -u app -p inventory

# JDBC, for Java (MariaDB Connector/J)
jdbc:mariadb://10.0.0.5:3306/inventory?user=app&password=password

# .NET (MySqlConnector)
Server=10.0.0.5;Port=3306;Database=inventory;User ID=app;Password=password;
```

## Percent-encode special characters in the password { #special-characters-in-the-password }

- **In API Maker** write the password as it is, even with `@` or `:` in it : API Maker encodes it before it connects. Do not encode it yourself.
- **In other tools which read a connection URL**, percent-encode the characters which have a meaning in a URL.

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

- [REST API for MariaDB](https://apimaker.dev/rest-api/mariadb) · [Secret Management](/v4/docs/secrets/secrets.html) · [MySQL connection strings](/v4/docs/Database-connection-string/mysql-connection-strings.html) · [Execute plain query](/v4/docs/apis-all/system-apis/system-generated-execute-plain-query-api.html) · [Install MariaDB in Docker, in one click](https://apimaker.dev/database-installer)
