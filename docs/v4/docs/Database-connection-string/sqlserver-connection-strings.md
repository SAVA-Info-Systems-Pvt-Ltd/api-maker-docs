---
title: "SQL Server Connection String: Format and Examples"
description: "SQL Server connection string: a builder for .NET, JDBC, ODBC and Node, with SQL login or Windows Authentication, TrustServerCertificate, Azure SQL, errors."
keywords: sql server connection string, sql server connection string windows authentication, integrated security, trusted_connection, localdb connection string, pyodbc connection string, connection string builder, mssql connection string, azure sql connection string, jdbc sql server, sqlcmd, connection string example, Server, User Id, TrustServerCertificate, Encrypt, named instance, Azure SQL, API Maker
---

# SQL Server connection string

A SQL Server connection string, also called an MSSQL connection string, is a list of `key=value` pairs, separated by `;` :

```text
Server=host,1433;Database=name;User Id=user;Password=password;TrustServerCertificate=True;
```

Last updated : 29 December 2026.

!!! info "SQL Server in API Maker"
    API Maker connects to SQL Server with [API Maker Enterprise](/v4/docs/enterprise/index.html), which you get on AWS, Google Cloud and Azure Marketplace.

## Make yours

Fill in what you know, and pick where you use the string.

--8<-- "docs/v4/common/connection-builder/sqlserver.html"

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

## Windows Authentication { #windows-authentication }

A program on Windows can sign in with the account it runs as. The string then has no user and no password :

```text
# .NET
Server=myserver;Database=inventory;Integrated Security=True;Encrypt=True;TrustServerCertificate=True;

# ODBC and pyodbc
Driver={ODBC Driver 18 for SQL Server};Server=myserver;Database=inventory;Trusted_Connection=yes;TrustServerCertificate=yes;

# JDBC
jdbc:sqlserver://myserver:1433;databaseName=inventory;integratedSecurity=true;trustServerCertificate=true;

# sqlcmd
sqlcmd -S myserver -d inventory -E -C
```

- `Integrated Security=True`, `Integrated Security=SSPI` and `Trusted_Connection=yes` say the same thing.
- With `Integrated Security=True`, a `User Id` and a `Password` in the string are ignored.
- The account is the one of the program : a website in IIS signs in as its application pool, not as the visitor.

**API Maker signs in with a login of SQL Server.** The server must allow both ways : *SQL Server and Windows Authentication mode*, on the page **Security** of the server properties in SQL Server Management Studio, then a restart. This query says which one it has :

```sql
SELECT CASE SERVERPROPERTY('IsIntegratedSecurityOnly') WHEN 1 THEN 'Windows accounts only' ELSE 'SQL Server logins too' END;
```

### SQL Server Express and LocalDB { #express }

```text
# Express, on the same computer : a named instance
Server=.\SQLEXPRESS;Database=inventory;Integrated Security=True;TrustServerCertificate=True;

# LocalDB, for a developer on Windows
Server=(localdb)\MSSQLLocalDB;Database=inventory;Integrated Security=True;
```

LocalDB answers the user of that computer only. An API on another machine needs Express or a real server, with TCP/IP turned on.

## TrustServerCertificate { #trustservercertificate }

A new SQL Server signs its own certificate, and nobody can check such a one. Tools which encrypt by default then stop :

```text
SSL Provider: certificate verify failed: self-signed certificate
The certificate chain was issued by an authority that is not trusted
```

| | What happens | Use it |
|---|---|---|
| `Encrypt=True;TrustServerCertificate=False` | Encrypted, and the server proves who it is | In production, with a certificate of a known authority. Azure SQL has one |
| `Encrypt=True;TrustServerCertificate=True` | Encrypted, but nobody checks who answers | On your computer, or on a private network you trust |
| `Encrypt=False` | Only the sign-in is encrypted | An old server which can not do more |

The name in `Server` has to be the name in the certificate. An IP address in the string fails with a certificate made for a name.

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

## sqlcmd, JDBC, ODBC, Prisma and .NET { #the-same-database-in-sqlcmd-jdbc-and-net }

In API Maker, use the form of this page. .NET apps take the same string. Other tools write the same connection their own way :

```text
# .NET (Microsoft.Data.SqlClient) : the same string
Server=10.0.0.5,1433;Database=inventory;User Id=app;Password=password;TrustServerCertificate=True;

# JDBC, for Java
jdbc:sqlserver://10.0.0.5:1433;databaseName=inventory;user=app;password=password;encrypt=true;trustServerCertificate=true;

# sqlcmd : -C trusts the certificate of the server
sqlcmd -S 10.0.0.5,1433 -d inventory -U app -P password -C

# ODBC, and pyodbc in Python
Driver={ODBC Driver 18 for SQL Server};Server=tcp:10.0.0.5,1433;Database=inventory;Uid=app;Pwd={password};Encrypt=yes;TrustServerCertificate=yes;

# Prisma
sqlserver://10.0.0.5:1433;database=inventory;user=app;password={password};encrypt=true;trustServerCertificate=true
```

The port stands after a comma in `Server`, and after a colon in JDBC.

## Check it before you use it { #check }

```bash
sqlcmd -S 10.0.0.5,1433 -d inventory -U app -P 'A-long-passw0rd' -C -Q "SELECT SUSER_NAME() AS login, DB_NAME() AS db"
```

## A login for your app { #user }

Do not give an app the login `sa`. Make one which reads and writes the rows of one database :

```sql
CREATE LOGIN app WITH PASSWORD = 'A-long-passw0rd';
USE inventory;
CREATE USER app FOR LOGIN app;
ALTER ROLE db_datareader ADD MEMBER app;
ALTER ROLE db_datawriter ADD MEMBER app;
```

A login opens the server, a user opens a database : an app needs both. SQL Server refuses a password which holds the name of the login.

## From Docker, another server or the cloud { #where }

The host is the address **as the program which connects sees it**. The same database has another one from each place.

| The program runs | The host |
|---|---|
| On the same machine as the database | `127.0.0.1`, or `.` for the .NET driver on Windows |
| In a container, the database on the machine itself | `host.docker.internal`. On Linux start the container with `--add-host=host.docker.internal:host-gateway` |
| In a container, the database in another one of the same Docker network | The name of the container, or of the Compose service : `mssql`. The port is the one inside, `1433` |
| On another server | The private address of the database, such as `10.0.0.5` |
| Anywhere, the database at a managed service | The name the service shows you |

`127.0.0.1` inside a container is the container itself. This is the usual cause of *connection refused*, with a string which works everywhere else.

## Percent-encode special characters in the password { #special-characters-in-the-password }

A password with `;` in it goes between quotes or braces, so the `;` is not read as the end of the value :

```text
Password="Pa;ss1"
Password={Pa;ss1}
```

Quotes are for .NET, braces for ODBC and JDBC. API Maker reads both.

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

--8<-- "docs/v4/common/screens/conn-sqlserver-secret.html"

--8<-- "docs/v4/common/screens/conn-sqlserver-instance.html"

## Common errors

<div class="am-says" markdown>

| What you see | What to check |
|---|---|
| `Login failed for user 'app'` | The login and the password, and that the server accepts SQL Server sign-in (mixed mode). |
| `The server principal "app" is not able to access the database "crm"` | The login may not open the database the request names : `USE crm; CREATE USER app FOR LOGIN app;`, and the rights on its tables. |
| `certificate verify failed: self-signed certificate`, or another certificate error | A server with a self-signed certificate needs `TrustServerCertificate=True`, or a certificate API Maker can check. |
| A timeout | TCP/IP is enabled in the configuration of SQL Server, the firewall lets API Maker in, the port is right. |
| A named instance can not be found | The SQL Server Browser service runs and UDP port `1434` is open, or give the port in place of the name : `Server=10.0.0.5,1433`. |
| `Invalid usage of the option FIRST in the FETCH statement` | A request with `skip` and without `sort` : SQL Server pages only a sorted list. Name a `sort` too. |
| `Client with IP address '…' is not allowed to access the server` (Azure SQL) | Add that address to the firewall rules of the server in the Azure portal. |

</div>

## Related

- [The string for every driver, tried](/v4/docs/Database-connection-string/index.html#sql-server) · [Database error codes compared](/v4/docs/databases/error-codes.html#rights) · [SQL Server to PostgreSQL data types](/v4/docs/databases/sql-server-to-postgresql-data-types.html)
- [REST API for SQL Server](https://apimaker.dev/rest-api/sql-server) · [Secret Management](/v4/docs/secrets/secrets.html) · [Execute plain query](/v4/docs/apis-all/system-apis/system-generated-execute-plain-query-api.html) · [Connection strings of SQL Server](https://learn.microsoft.com/sql/connect/ado-net/connection-string-syntax)
