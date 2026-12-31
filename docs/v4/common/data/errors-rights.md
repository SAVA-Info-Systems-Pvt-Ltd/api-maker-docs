### Login failed : 1045, 28P01, 18456, ORA-01017, 18 { #wrong-password data-toc-label="Login failed" }

The user or the password is wrong. Percent-encode the password in a URL. The message never says which of the two is wrong.

Trying again does not help. An API answers `500 Internal Server Error`.

| Database | Code | What it says |
|---|---|---|
| MySQL and MariaDB | `1045`<br>`ER_ACCESS_DENIED_ERROR`, SQLSTATE `28000` | `Access denied for user '…'@'…' (using password: YES)` |
| PostgreSQL | `28P01`<br>`invalid_password` | `password authentication failed for user "…"` |
| SQL Server | `18456` | `Login failed for user '…'.` |
| Oracle | `ORA-01017` | `invalid credential or not authorized; logon denied` |
| MongoDB | `18`<br>`AuthenticationFailed` | `Authentication failed.` |

Seen with : `a connection with another password`

### Permission denied for a table : 1142, 42501, 229, ORA-00942 { #no-right-on-table data-toc-label="Permission denied for a table" }

The user may not read the table. GRANT SELECT ON the table. On PostgreSQL the schema needs USAGE too. Oracle and SQL Server may say the table is not there.

Trying again does not help. An API answers `403 Forbidden`.

| Database | Code | What it says |
|---|---|---|
| MySQL | `1142`<br>`ER_TABLEACCESS_DENIED_ERROR`, SQLSTATE `42000` | `SELECT command denied to user '…'@'…' for table '…'` |
| MariaDB | `1142`<br>`ER_TABLEACCESS_DENIED_ERROR`, SQLSTATE `42000` | `` SELECT command denied to user '…'@'…' for table `…` `` |
| PostgreSQL | `42501`<br>`insufficient_privilege` | `permission denied for table …` |
| SQL Server | `229` | `The SELECT permission was denied on the object '…', database '…', schema '…'.` |
| Oracle | `ORA-00942` | `table or view "…" does not exist` |

Seen with : `SELECT * FROM customers, by a user without the right`

### Access denied to a database : 1044, 42501, 4060 { #no-right-on-database data-toc-label="Access denied to a database" }

The user may not open the database. Give the user the right to connect, or name another database in the connection string.

Trying again does not help. An API answers `500 Internal Server Error`.

| Database | Code | What it says |
|---|---|---|
| MySQL and MariaDB | `1044`<br>`ER_DBACCESS_DENIED_ERROR`, SQLSTATE `42000` | `Access denied for user '…'@'…' to database '…'` |
| PostgreSQL | `42501`<br>`insufficient_privilege` | `permission denied for database "…"` |
| SQL Server | `4060` | `Cannot open database "…" requested by the login. The login failed.` |

SQL Server says 18456, login failed, right after it : some drivers show only that one.  

Seen with : `a connection to a database of others`

### Unknown database : 1049, 3D000, 4060, ORA-12514 { #unknown-database data-toc-label="Unknown database" }

A database which is not there. Look at the name in the connection string. MySQL on Linux tells large letters from small ones.

Trying again does not help. An API answers `500 Internal Server Error`.

| Database | Code | What it says |
|---|---|---|
| MySQL and MariaDB | `1049`<br>`ER_BAD_DB_ERROR`, SQLSTATE `42000` | `Unknown database '…'` |
| PostgreSQL | `3D000`<br>`invalid_catalog_name` | `database "…" does not exist` |
| SQL Server | `4060` | `Cannot open database "…" requested by the login. The login failed.` |
| Oracle | `ORA-12514` | `Cannot connect to database. Service … is not registered with the listener at host … port …. (CONNECTION_ID=…)` |

SQL Server says 18456, login failed, right after it : some drivers show only that one.  

Seen with : `a connection to a database which is not there`

### Too many connections : 1040, 53300, ORA-02391 { #too-many-connections data-toc-label="Too many connections" }

All connections are taken. Fewer connections for each program : a pool, and one pool for all of its requests. More than the server takes only moves the wait.

Trying again helps later, not at once. An API answers `503 Service Unavailable`.

| Database | Code | What it says |
|---|---|---|
| MySQL and MariaDB | `1040`<br>`ER_CON_COUNT_ERROR`, SQLSTATE `08004` | `Too many connections` |
| PostgreSQL | `53300`<br>`too_many_connections` | `too many connections for role "…"` |
| Oracle | `ORA-02391` | `exceeded simultaneous SESSIONS_PER_USER limit` |

When only one user has reached its limit, MySQL says 1226. PostgreSQL has the same code for a full server, with the words « sorry, too many clients already ».  

Seen with : `one connection more than the limit`

### Connection lost : 2013, 57P01, DPY-4011 { #connection-ended data-toc-label="Connection lost" }

The server ended the connection. Open a new one : a pool does it. In a transaction all of its work is undone.

Trying again helps. An API answers `503 Service Unavailable`.

| Database | Code | What it says |
|---|---|---|
| MySQL and MariaDB | `2013`<br>`CR_SERVER_LOST` | `Lost connection to MySQL server during query` |
| PostgreSQL | `57P01`<br>`admin_shutdown` | `terminating connection due to administrator command` |
| Oracle | `DPY-4011` | `the database or network closed the connection` |

No number of the server reaches the program : the driver says that the connection is broken.  

Seen with : `a statement after the server closed the session`
