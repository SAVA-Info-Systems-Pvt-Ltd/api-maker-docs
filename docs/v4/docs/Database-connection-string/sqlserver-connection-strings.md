---
title: "SQL Server Connection String: Format and Examples"
description: "SQL Server (MSSQL) connection string format with examples: Encrypt and TrustServerCertificate, named instances, Azure SQL, JDBC, sqlcmd and common errors."
keywords: sql server connection string, mssql connection string, azure sql connection string, jdbc sql server, sqlcmd, connection string example, Server, User Id, TrustServerCertificate, Encrypt, named instance, Azure SQL, API Maker
---

# SQL Server connection string

A SQL Server connection string, also called an MSSQL connection string, is a list of `key=value` pairs, separated by `;` :

```text
Server=host,1433;Database=name;User Id=user;Password=password;TrustServerCertificate=True;
```

Last updated : 27 December 2026.

!!! info "SQL Server in API Maker"
    API Maker connects to SQL Server with [API Maker Enterprise](/v4/docs/enterprise/index.html), which you get on AWS, Google Cloud and Azure Marketplace.

## Examples

```text
# 1. SQL Server on the same server, with its self-signed certificate
Server=127.0.0.1,1433;User Id=sa;Password=yourStrong(!)Password;TrustServerCertificate=True;

# 2. A database to start in
Server=10.0.0.5,1433;Database=inventory;User Id=app;Password=password;TrustServerCertificate=True;

# 3. A named instance
Server=10.0.0.5\SQLEXPRESS;Database=inventory;User Id=app;Password=password;TrustServerCertificate=True;

# 4. Azure SQL, its certificate checked
Server=myserver.database.windows.net,1433;Database=inventory;User Id=app;Password=password;Encrypt=True;

# 5. A readable secondary of an Always On group
Server=listener.example.com,1433;Database=inventory;User Id=app;Password=password;ApplicationIntent=ReadOnly;
```

## The format

```text
Server=host,port;Database=name;User Id=user;Password=password;Encrypt=True;TrustServerCertificate=False;
```

| Key | What it is |
|---|---|
| `Server` (or `Data Source`) | `host,port`, or `host\instance` for a named instance. `1433` when no port is given. |
| `Database` (or `Initial Catalog`) | Optional : the database a connection starts in. An instance reaches every database its login may open : each request goes to the database it names, and SQL Server refuses what the login may not do there. |
| `User Id`, `Password` | A login of SQL Server. API Maker signs in with a user and a password : Windows sign-in is not used. |
| `Encrypt` | `True` (the default) : the whole connection is encrypted. `False` : only the sign-in is. |
| `TrustServerCertificate` | `True` : the certificate of the server is taken without a check, as with the self-signed certificate of a new SQL Server. `False` (the default) : it is checked. |
| `Connection Timeout` | Seconds to connect, `15` by default. |
| `ApplicationIntent=ReadOnly` | The connection only reads : an Always On group sends it to a readable secondary. |
| `useUTC` | The time zone of the columns which have none (`datetime2`, `datetime`, `smalldatetime`, `date`). `True` (the default) : UTC. `False` : the time zone of the server API Maker runs on. See [dates](#dates). |

## The same database in sqlcmd, JDBC and .NET

In API Maker, use the form of this page. .NET apps take the same string. Other tools write the same connection their own way :

```text
# .NET (Microsoft.Data.SqlClient) : the same string
Server=10.0.0.5,1433;Database=inventory;User Id=app;Password=password;TrustServerCertificate=True;

# JDBC, for Java
jdbc:sqlserver://10.0.0.5:1433;databaseName=inventory;user=app;password=password;encrypt=true;trustServerCertificate=true;

# sqlcmd : -C trusts the certificate of the server
sqlcmd -S 10.0.0.5,1433 -d inventory -U app -P password -C
```

## Percent-encode special characters in the password { #special-characters-in-the-password }

A password with `;` in it goes between quotes or braces, so the `;` is not read as the end of the value :

```text
Password="Pa;ss1"
Password={Pa;ss1}
```

## Dates { #dates }

Only `datetimeoffset` keeps a time zone. In every other column a date is a time of UTC : it is saved, read and filtered as one.

What a column holds after a request with `2026-12-27T20:30:00.000Z` :

| Connection string | `datetime2`, `datetime`, `smalldatetime` | `date` | `datetimeoffset` |
|---|---|---|---|
| By default | `2026-12-27 20:30:00` | `2026-12-27` | `2026-12-27 20:30:00 +00:00` |
| With `useUTC=False`, API Maker in India | `2026-12-28 02:00:00` | `2026-12-28` | `2026-12-28 02:00:00 +05:30` |

- The date you save is the date you read, and a filter with it finds the row, with both settings.
- Set `useUTC=False` for tables in which other programs write local times (`GETDATE()`). API Maker has to run in the same time zone then : with Docker, `TZ` [sets it](/v4/docs/getting-started/install-with-docker.html).
- For a default value of a column, `SYSUTCDATETIME()` gives times of UTC.

## Encryption and certificates

- `Encrypt=True` is the default : the whole connection is encrypted.
- A new SQL Server has a self-signed certificate : add `TrustServerCertificate=True`, or give the server a certificate API Maker can check.
- For Azure SQL leave `TrustServerCertificate` out, so its certificate is checked.

## Azure SQL Database

```text
Server=myserver.database.windows.net,1433;Database=inventory;User Id=app;Password=password;Encrypt=True;
```

- The server name ends in `.database.windows.net`, and the port is `1433`.
- Azure SQL takes encrypted connections only : keep `Encrypt=True`.
- Azure lets no address in until a firewall rule allows it. Add the public IP address of the API Maker server in the **Networking** page of the server, in the Azure portal.
- Use a SQL login with a password. A server made with *Microsoft Entra-only authentication* has no SQL logins : turn SQL authentication on first.

--8<-- "docs/v4/common/commonText.md:addConnectionString"

## Common errors

| What you see | What to check |
|---|---|
| `Login failed for user 'app'` | The login and the password, and that the server accepts SQL Server sign-in (mixed mode). |
| `The server principal "app" is not able to access the database "crm"` | The login may not open the database the request names : `USE crm; CREATE USER app FOR LOGIN app;`, and the rights on its tables. |
| A certificate error | A server with a self-signed certificate needs `TrustServerCertificate=True`, or a certificate API Maker can check. |
| A timeout | TCP/IP is enabled in the configuration of SQL Server, the firewall lets API Maker in, the port is right. |
| A named instance can not be found | The SQL Server Browser service runs and UDP port `1434` is open, or give the port in place of the name : `Server=10.0.0.5,1433`. |
| `Client with IP address '…' is not allowed to access the server` (Azure SQL) | Add that address to the firewall rules of the server in the Azure portal. |

## Related

- [REST API for SQL Server](https://apimaker.dev/rest-api/sql-server) · [Secret Management](/v4/docs/secrets/secrets.html) · [Execute plain query](/v4/docs/apis-all/system-apis/system-generated-execute-plain-query-api.html) · [Connection strings of SQL Server](https://learn.microsoft.com/sql/connect/ado-net/connection-string-syntax)
