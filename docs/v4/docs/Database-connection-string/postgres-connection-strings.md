---
title: "PostgreSQL Connection String: Format and Examples"
description: "PostgreSQL connection string format and examples: the URL, psql, JDBC and Npgsql forms, the Supabase connection string, sslmode and common errors."
keywords: postgresql connection string, postgres connection string, psql connection string, npgsql connection string, jdbc postgresql, connection string example, supabase connection string, supabase session pooler, supabase transaction pooler, postgres://, sslmode, sslrootcert, url encode password, instance, secret, API Maker
---

# PostgreSQL connection string

A PostgreSQL connection string is a URL which names the user, the password, the host, the port and the database :

```text
postgresql://user:password@host:5432/database
```

Last updated : 27 December 2026.

## Examples

```text
# 1. PostgreSQL on the same server
postgresql://postgres:password@127.0.0.1:5432/postgres

# 2. A database of an application
postgresql://app:password@10.0.0.5:5432/inventory

# 3. A managed service, its certificate checked
postgresql://app:password@db.example.com:5432/inventory?sslmode=require

# 4. Your own certificate authority
postgresql://app:password@db.internal:5432/inventory?sslmode=verify-full&sslrootcert=/root/certs/ca.pem

# 5. A password with special characters, written as it is
postgresql://app:p@ss:w0rd!@10.0.0.5:5432/inventory
```

## The format

```text
postgresql://user:password@host:port/database?sslmode=require
```

| Part | What it is |
|---|---|
| `postgresql://` | `postgres://` works too. |
| `user:password@` | The user and its password : see [special characters in the password](#special-characters-in-the-password). |
| `host:port` | `5432` when no port is given. |
| `/database` | Optional : the database a connection starts in, from which the list of databases is read. Without it, that is the one named as the user : it has to be there. |
| `?options` | The TLS options below. API Maker reads no other option. |

An instance reaches every database its user may connect to. Each request goes to the database it names, also when the connection string names another one, and PostgreSQL refuses what the user may not do there.

## The same database in psql, JDBC and .NET

In API Maker, use the URL form of this page. Other tools write the same connection their own way :

```text
# psql, the shell of PostgreSQL, takes the URL as it is
psql "postgresql://app:password@10.0.0.5:5432/inventory"

# The key=value form of libpq : psql, pg_dump and psycopg read it too
host=10.0.0.5 port=5432 dbname=inventory user=app password=password

# JDBC, for Java
jdbc:postgresql://10.0.0.5:5432/inventory?user=app&password=password

# Npgsql, for .NET
Host=10.0.0.5;Port=5432;Database=inventory;Username=app;Password=password
```

The TLS options have other names, and sometimes another meaning, in each tool : check its manual before you copy them.

## Supabase connection string { #supabase }

A Supabase project gives several strings. Copy yours from its dashboard : **Connect**, at the top of the project. Only that page knows the host of your pooler.

```text
# Direct connection : for a server with IPv6, for migrations and pg_dump
postgresql://postgres:[PASSWORD]@db.[PROJECT-REF].supabase.co:5432/postgres

# Session pooler : for a server with IPv4 only
postgresql://postgres.[PROJECT-REF]:[PASSWORD]@aws-[INDEX]-[REGION].pooler.supabase.com:5432/postgres

# Transaction pooler : for serverless functions, which open many short connections
postgresql://postgres.[PROJECT-REF]:[PASSWORD]@aws-[INDEX]-[REGION].pooler.supabase.com:6543/postgres

# A project of the Supabase CLI, on your computer
postgresql://postgres:postgres@127.0.0.1:54322/postgres
```

| | Direct | Session pooler | Transaction pooler |
|---|---|---|---|
| Port | `5432` | `5432` | `6543` |
| User | `postgres` | `postgres.[PROJECT-REF]` | `postgres.[PROJECT-REF]` |
| Network | IPv6 ; IPv4 with the add-on | IPv4 | IPv4 |
| Prepared statements, `SET`, `LISTEN` | Yes | Yes | No |

- **`Tenant or user not found`** : the pooler wants `postgres.[PROJECT-REF]` as the user, and the host of the **Connect** page.
- **The network is unreachable, or a timeout, on `db.….supabase.co`** : your server has no IPv6. Use the session pooler.
- **`prepared statement "…" already exists`** : you are on the transaction pooler. Turn prepared statements off in your driver, or use the session pooler.
- **A certificate error** : the certificate of Supabase is signed by its own authority. Download it in the settings of the database, and name it : `?sslmode=verify-full&sslrootcert=/path/supabase-ca.crt`.
- **The password is lost** : the dashboard does not show it again. It can only set a new one.

In API Maker, use the direct string or the session pooler.

The facts about Supabase come from [its docs](https://supabase.com/docs/guides/database/connecting-to-postgres), read on 16 December 2026.

!!! tip "Supabase's APIs on a PostgreSQL of your own"
    API Maker is a free, open source drop-in replacement for the backend of a Supabase app : the same supabase-js code, on your own server. [Run a Supabase app on API Maker](/v4/docs/supabase/index.html).

## Percent-encode special characters in the password { #special-characters-in-the-password }

- **In API Maker** write the password as it is, even with `@` or `:` in it : API Maker encodes it before it connects. Do not encode it yourself.
- **In `psql` and other tools which read a connection URL**, percent-encode the characters which have a meaning in a URL.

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

## TLS and sslmode

A connection string which says nothing of TLS connects without it.

| Option | Effect |
|---|---|
| `sslmode=require`, `verify-ca` or `verify-full`, or `ssl=true` | TLS, and the certificate of the server is checked : its authority and its name. |
| `sslrootcert=/path/ca.pem` | Trust this authority in place of the public ones : the file a managed service gives you, or your own. |
| `sslcert=/path/client.pem&sslkey=/path/client.key` | A certificate of the client, when the server asks for one. |
| `sslmode=no-verify` | TLS without the check. For tests only. |
| `sslmode=disable` | No TLS. |

`require` checks the certificate, as the `pg` package of Node.js does. Add `uselibpqcompat=true` for the meaning of libpq, where `require` encrypts without checking.

--8<-- "docs/v4/common/commonText.md:addConnectionString"

## Common errors

| What you see | What to check |
|---|---|
| `password authentication failed for user "app"` | The user and the password. |
| `no pg_hba.conf entry for host "10.0.0.2"` | Add the address of API Maker to `pg_hba.conf`, then reload PostgreSQL. |
| `permission denied for database "crm"` | The user may not open the database the request names : `GRANT CONNECT ON DATABASE crm TO app;`, and the rights on its tables. |
| `database "crm" does not exist` | The name of the database in the request, or in the connection string. |
| A timeout, or the connection refused | `listen_addresses` in `postgresql.conf`, the firewall, the port. |
| `self-signed certificate` or `unable to verify the first certificate` | Give the authority with `sslrootcert`. `sslmode=no-verify` skips the check, for tests only. |

## Related

- [Run a Supabase app on API Maker](/v4/docs/supabase/index.html) · [REST API for PostgreSQL](https://apimaker.dev/rest-api/postgresql) · [Secret Management](/v4/docs/secrets/secrets.html) · [Execute plain query](/v4/docs/apis-all/system-apis/system-generated-execute-plain-query-api.html) · [Connection strings in the PostgreSQL manual](https://www.postgresql.org/docs/current/libpq-connect.html#LIBPQ-CONNSTRING) · [Install PostgreSQL in Docker, in one click](https://apimaker.dev/database-installer)
