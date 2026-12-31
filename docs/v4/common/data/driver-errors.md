| Database | Language | Driver | A duplicate key |
|---|---|---|---|
| PostgreSQL | Node.js | pg | `code = 23505` |
| PostgreSQL | Node.js | postgres | `code = 23505` |
| PostgreSQL | Python | psycopg 3 | `sqlstate = 23505` |
| PostgreSQL | Python | psycopg2 | `pgcode = 23505` |
| PostgreSQL | Python | asyncpg | `sqlstate = 23505` |
| PostgreSQL | Go | pgx | `PgError.Code = 23505` |
| PostgreSQL | Go | lib/pq | `pq.Error.Code = 23505` |
| PostgreSQL | Java | JDBC | `getSQLState() = 23505`, `getErrorCode() = 0` |
| PostgreSQL | C#, .NET | Npgsql | `SqlState = 23505` |
| PostgreSQL | PHP | PDO | `errorInfo[0] = 23505`, `errorInfo[1] = 7` |
| PostgreSQL | Ruby | pg | `result.error_field(PG::Result::PG_DIAG_SQLSTATE) = 23505` |
| PostgreSQL | Rust | sqlx | `as_database_error().code() = 23505` |
| PostgreSQL | Rust | tokio-postgres | `code() = 23505` |
| MySQL | Node.js | mysql2 | `errno = 1062`, `code = ER_DUP_ENTRY`, `sqlState = 23000` |
| MySQL | Python | MySQL Connector | `errno = 1062`, `sqlstate = 23000` |
| MySQL | Go | go-sql-driver | `MySQLError.Number = 1062` |
| MySQL | Java | JDBC, Connector/J | `getSQLState() = 23000`, `getErrorCode() = 1062` |
| MySQL | C#, .NET | MySqlConnector | `Number = 1062`, `SqlState = 23000` |
| MySQL | PHP | PDO | `errorInfo[0] = 23000`, `errorInfo[1] = 1062` |
| MySQL | Ruby | trilogy, Active Record | `cause.error_code = 1062` |
| MySQL | Rust | sqlx | `MySqlDatabaseError.number() = 1062` |
| MariaDB | Node.js | mariadb | `errno = 1062`, `code = ER_DUP_ENTRY`, `sqlState = 23000` |
| MariaDB | Node.js | mysql2 | `errno = 1062`, `code = ER_DUP_ENTRY`, `sqlState = 23000` |
| MariaDB | Go | go-sql-driver | `MySQLError.Number = 1062` |
| MariaDB | Java | JDBC, Connector/J | `getSQLState() = 23000`, `getErrorCode() = 1062` |
| MariaDB | C#, .NET | MySqlConnector | `Number = 1062`, `SqlState = 23000` |
| MariaDB | PHP | PDO | `errorInfo[0] = 23000`, `errorInfo[1] = 1062` |
| MariaDB | Rust | sqlx | `MySqlDatabaseError.number() = 1062` |
| SQL Server | Node.js | mssql | `number = 2627` |
| SQL Server | Python | pyodbc | `args[0] = 23000` |
| SQL Server | Go | go-mssqldb | `mssql.Error.Number = 2627` |
| SQL Server | Java | JDBC | `getSQLState() = 23000`, `getErrorCode() = 2627` |
| SQL Server | C#, .NET | Microsoft.Data.SqlClient | `Number = 2627` |
| Oracle | Node.js | oracledb | `errorNum = 1`, `code = ORA-00001` |
| Oracle | Python | python-oracledb | `args[0].code = 1`, `args[0].full_code = ORA-00001` |
| Oracle | Go | go-ora | `OracleError.ErrCode = 1` |
| Oracle | Java | JDBC thin | `getSQLState() = 23000`, `getErrorCode() = 1` |
| Oracle | C#, .NET | ODP.NET Core | `Number = 1` |
| MongoDB | Node.js | mongodb | `code = 11000` |
| MongoDB | Python | PyMongo | `code = 11000` |
| MongoDB | Go | mongo-driver | `WriteErrors[0].Code = 11000` |
| MongoDB | Java | mongodb-driver-sync | `getCode() = 11000` |
| MongoDB | C#, .NET | MongoDB.Driver | `WriteError.Code = 11000` |
| MongoDB | Rust | mongodb | `WriteError.code = 11000` |
