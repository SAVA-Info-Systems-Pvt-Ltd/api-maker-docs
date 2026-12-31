---
title: "PostgreSQL Connection String: Format and Examples"
description: "PostgreSQL connection string: a builder for psql, JDBC, Npgsql, Python and Node, the format, percent-encoded passwords, sslmode, Supabase and errors."
keywords: postgresql connection string, connection string builder, percent-encode password, sqlalchemy postgresql, prisma postgresql, DATABASE_URL, postgres connection string, psql connection string, npgsql connection string, jdbc postgresql, connection string example, supabase connection string, supabase session pooler, supabase transaction pooler, postgres://, sslmode, sslrootcert, url encode password, instance, secret, API Maker
---

# PostgreSQL connection string

A PostgreSQL connection string is a URL which names the user, the password, the host, the port and the database :

```text
postgresql://user:password@host:5432/database
```

Last updated : 29 December 2026.

## Make yours

Fill in what you know, and pick where you use the string.

--8<-- "docs/v4/common/connection-builder/postgres.html"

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

## psql, JDBC, Npgsql and other tools { #the-same-database-in-psql-jdbc-and-net }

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

# Node.js (pg), Go (pgx), Prisma, Drizzle, Rails : the URL, often from the environment
DATABASE_URL="postgresql://app:password@10.0.0.5:5432/inventory"

# Python : psycopg takes the URL, SQLAlchemy wants the name of the driver in it
postgresql+psycopg://app:password@10.0.0.5:5432/inventory
```

The TLS options have other names, and sometimes another meaning, in each tool : check its manual before you copy them.

## Check it before you use it { #check }

`psql` says in a second whether a string works :

```bash
psql "postgresql://app:password@10.0.0.5:5432/inventory" -c "select current_user, current_database()"
```

```text
 current_user | current_database
--------------+------------------
 app          | inventory
```

No `psql` here ? `docker run --rm -it postgres:17 psql "…"` brings it. `127.0.0.1` is then the container : see [the host](#where).

## A user for your app { #user }

Do not give an app the user `postgres` : it may do everything. Make one which reads and writes rows :

```sql
CREATE ROLE app LOGIN PASSWORD 'a-long-password';
GRANT CONNECT ON DATABASE inventory TO app;
GRANT USAGE ON SCHEMA public TO app;
GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA public TO app;
GRANT USAGE ON ALL SEQUENCES IN SCHEMA public TO app;
-- the tables you make later
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO app;
```

Run them in the database itself (`\c inventory` in `psql`), as the user who makes the tables : `ALTER DEFAULT PRIVILEGES` holds for the tables of that user only.

## From Docker, another server or the cloud { #where }

The host is the address **as the program which connects sees it**. The same database has another one from each place.

| The program runs | The host |
|---|---|
| On the same machine as the database | `127.0.0.1` |
| In a container, the database on the machine itself | `host.docker.internal`. On Linux start the container with `--add-host=host.docker.internal:host-gateway` |
| In a container, the database in another one of the same Docker network | The name of the container, or of the Compose service : `db`. The port is the one inside, `5432` |
| On another server | The private address of the database, such as `10.0.0.5` |
| Anywhere, the database at a managed service | The name the service shows you |

`127.0.0.1` inside a container is the container itself. This is the usual cause of *connection refused*, with a string which works everywhere else.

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

The last one is the same on every computer : user `postgres`, password `postgres`, port `54322`, database `postgres`. It answers while `supabase start` runs, or [API Maker in its place](/v4/docs/supabase/index.html). `supabase status` shows it as `DB_URL`.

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

Without it, the `@` of the password ends the user, and the rest is taken for the host. `psql` says so in a way which looks like a problem of the network :

```text
could not translate host name "ss@127.0.0.1" to address: Name or service not known
```

In JavaScript `encodeURIComponent(password)` does it, in Python `urllib.parse.quote(password, safe='')`.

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

## How many connections ? { #pool }

PostgreSQL takes 100 connections at once by default. A program which opens one for each visitor soon meets that wall. We sent 1,000 callers at once straight to it : 96 got in, 904 were refused.

An API in front keeps a few connections and lends them. API Maker answered 10,000 calls from the same 1,000 callers with 50 connections. Set **Max Pool Connections** of the instance below the limit of the server, and leave some for your backups and for you.

--8<-- "docs/v4/common/commonText.md:addConnectionString"

--8<-- "docs/v4/common/screens/conn-postgres-secret.html"

--8<-- "docs/v4/common/screens/conn-postgres-instance.html"

## Common errors

<div class="am-says" markdown>

| What you see | What to check |
|---|---|
| `password authentication failed for user "app"` | The user and the password. |
| `no pg_hba.conf entry for host "10.0.0.2"` | Add the address of API Maker to `pg_hba.conf`, then reload PostgreSQL. |
| `permission denied for database "crm"` | The user may not open the database the request names : `GRANT CONNECT ON DATABASE crm TO app;`, and the rights on its tables. |
| `could not translate host name "ss@127.0.0.1"` | A `@` in the password, not [percent-encoded](#special-characters-in-the-password). |
| `sorry, too many clients already` | The server is full : [fewer connections](#pool) for each program. |
| `database "crm" does not exist` | The name of the database in the request, or in the connection string. |
| A timeout, or the connection refused | [The host](#where) as this program sees it, `listen_addresses` in `postgresql.conf`, the firewall, the port. |
| `self-signed certificate` or `unable to verify the first certificate` | Give the authority with `sslrootcert`. `sslmode=no-verify` skips the check, for tests only. |

</div>

## Related

- [The string for every driver, tried](/v4/docs/Database-connection-string/index.html#postgresql) · [Database error codes compared](/v4/docs/databases/error-codes.html#rights) · [MySQL to PostgreSQL data types](/v4/docs/databases/mysql-to-postgresql-data-types.html)
- [Run a Supabase app on API Maker](/v4/docs/supabase/index.html) · [REST API for PostgreSQL](https://apimaker.dev/rest-api/postgresql) · [Secret Management](/v4/docs/secrets/secrets.html) · [Execute plain query](/v4/docs/apis-all/system-apis/system-generated-execute-plain-query-api.html) · [Connection strings in the PostgreSQL manual](https://www.postgresql.org/docs/current/libpq-connect.html#LIBPQ-CONNSTRING) · [Install PostgreSQL in Docker, in one click](https://apimaker.dev/database-installer)
