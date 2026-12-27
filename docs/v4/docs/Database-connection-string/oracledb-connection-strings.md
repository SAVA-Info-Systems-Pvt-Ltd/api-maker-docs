---
title: "Oracle Connection String: Format and Examples"
description: "Oracle connection string format with copy-ready examples: Easy Connect, a connect descriptor, RAC, username, password, privilege and common errors."
keywords: oracle connection string, easy connect, connection string example, service name, connect descriptor, SYSDBA, Oracle Instant Client, API Maker
---

# Oracle connection string

An Oracle connection string, in the short Easy Connect form, names the host, the port and the service :

```text
host:1521/service_name
```

An Oracle instance takes three keys of the secret : the connect string, the username and the password. The connect string goes to the client libraries of Oracle as it is, so it can be an Easy Connect string, the name of an entry of `tnsnames.ora`, or a whole connect descriptor.

Last updated : 27 December 2026.

!!! info "Oracle in API Maker"
    API Maker connects to Oracle with [API Maker Enterprise](/v4/docs/enterprise/index.html), which you get on AWS, Google Cloud and Azure Marketplace.

## Examples

```text
# 1. Oracle Free on the same server
127.0.0.1:1521/FREEPDB1

# 2. A pluggable database
10.0.0.5:1521/ORCLPDB1

# 3. A listener on another port
10.0.0.5:1522/ORCLPDB1

# 4. A whole connect descriptor
(DESCRIPTION=(ADDRESS=(PROTOCOL=TCP)(HOST=10.0.0.5)(PORT=1521))(CONNECT_DATA=(SERVICE_NAME=ORCLPDB1)))

# 5. An Oracle RAC through its SCAN address
scan.example.com:1521/sales.example.com
```

## The format

```typescript title="In the default secret"
connectionString: {
    oracle: 'host:port/service_name',
    oracle_username: 'app',
    oracle_password: 'password',
},
```

| Part | What it is |
|---|---|
| `host:port` | The server, `1521` when no port is given. |
| `/service_name` | The service of the database : a pluggable database such as `ORCLPDB1`, or `FREEPDB1` of Oracle Free. |
| The username and the password | Two other keys of the secret. Any names work : you pick them on the instance form. |

The **Privilege** of the instance (`SYSDBA`, `SYSOPER`…) is a setting of the instance, not of the secret.

The database a request names is a user of Oracle, the owner of the tables. An instance reaches the tables of every user its own user has rights on, and Oracle refuses the others.

## The same database in SQL*Plus and JDBC

In API Maker, the connect string, the username and the password are three keys. Other tools write the same connection their own way :

```text
# SQL*Plus and SQLcl : user/password@//host:port/service
sqlplus app/password@//10.0.0.5:1521/ORCLPDB1
sql app/password@//10.0.0.5:1521/ORCLPDB1

# JDBC thin driver, for Java : the user and the password are given apart
jdbc:oracle:thin:@//10.0.0.5:1521/ORCLPDB1
```

## Percent-encode special characters in the password { #special-characters-in-the-password }

The username and the password are keys of the secret of their own, not parts of the connect string : write the password as it is.

--8<-- "docs/v4/common/commonText.md:addConnectionString"

For Oracle, the form asks for three keys of the secret, the connect string, the username and the password, and for the privilege.

## Common errors

| What you see | What to check |
|---|---|
| `ORA-01017: invalid username/password` | The username and the password keys, and the privilege of the instance. |
| `ORA-00942: table or view does not exist` | The user of the instance has no rights on the table, or it is not there : `GRANT SELECT ON crm."orders" TO app;` |
| `ORA-12514` : the listener does not know the service | The service name : `lsnrctl status` on the server lists them. A pluggable database has its own. |
| `ORA-12541` : no listener, or a timeout | The listener runs, the firewall lets API Maker in, the port is right. |
| `DPI-1047` : the client libraries can not be loaded | The Oracle Instant Client is missing on the server of API Maker. On a server, API Maker Launchpad installs it in `/opt/oracle/instantclient`. On your computer, it installs it in `oracle_instantclient/` of the project when the project has an Oracle database. |

## Related

- [REST API for Oracle](https://apimaker.dev/rest-api/oracle) · [Secret Management](/v4/docs/secrets/secrets.html) · [Execute plain query](/v4/docs/apis-all/system-apis/system-generated-execute-plain-query-api.html) · [Easy Connect in the Oracle manual](https://docs.oracle.com/en/database/oracle/oracle-database/23/netag/configuring-naming-methods.html)
