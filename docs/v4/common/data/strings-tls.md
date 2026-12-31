| Database | Driver | With TLS | Checks the certificate |
|---|---|---|---|
| PostgreSQL | psql (Command line), psql, key=value (Command line) | `sslmode=require` | no |
| PostgreSQL | pg (Node.js) | `sslmode=require` | yes |
| PostgreSQL | postgres (Node.js) | `sslmode=require` | no |
| PostgreSQL | Drizzle (Node.js), Knex (Node.js), Sequelize (Node.js), TypeORM (Node.js) | `sslmode=require` | yes |
| PostgreSQL | Prisma 7 (Node.js), psycopg 3 (Python), psycopg2 (Python), asyncpg (Python), SQLAlchemy (Python), pgx (Go), lib/pq (Go), JDBC (Java) | `sslmode=require` | no |
| PostgreSQL | Npgsql (C#, .NET) | `SSL Mode=Require` | no |
| PostgreSQL | PDO (PHP), pg (Ruby), sqlx (Rust) | `sslmode=require` | no |
| MySQL | mysql (Command line) | `--ssl-mode=REQUIRED` | no |
| MySQL | mysql2 (Node.js), Drizzle (Node.js) | `ssl={"rejectUnauthorized":false}` | no |
| MySQL | Prisma 7 (Node.js) | `sslaccept=accept_invalid_certs` | no |
| MySQL | go-sql-driver (Go) | `tls=skip-verify` | no |
| MySQL | JDBC, Connector/J (Java) | `sslMode=REQUIRED` | no |
| MySQL | MySqlConnector (C#, .NET) | `SslMode=Required` | no |
| MySQL | sqlx (Rust) | `ssl-mode=REQUIRED` | no |
| MariaDB | mariadb (Command line) | `--ssl` | no |
| MariaDB | mariadb (Node.js) | `ssl=true` | no |
| MariaDB | mysql2 (Node.js) | `ssl={"rejectUnauthorized":false}` | no |
| MariaDB | Prisma 7 (Node.js) | `sslaccept=accept_invalid_certs` | no |
| MariaDB | go-sql-driver (Go) | `tls=skip-verify` | no |
| MariaDB | JDBC, Connector/J (Java) | `sslMode=trust` | no |
| MariaDB | MySqlConnector (C#, .NET) | `SslMode=Required` | no |
| MariaDB | sqlx (Rust) | `ssl-mode=REQUIRED` | no |
| SQL Server | go-mssqldb (Go) | `encrypt=true&TrustServerCertificate=true` | no |
