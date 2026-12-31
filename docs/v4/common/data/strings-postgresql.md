| Used from | Connection string | Password | Encrypted |
|---|---|---|---|
| Command line<br>**psql** | `postgresql://USER:PASSWORD@HOST:PORT/DATABASE`<br>pg_dump and pg_restore take the same : --dbname "…". | percent-encoded | yes |
| Command line<br>**psql, key=value** | `host=HOST port=PORT dbname=DATABASE user=USER password='PASSWORD'`<br>Quotes are needed for a space only. Inside them a quote and a backslash get a backslash before them. | in quotes | yes |
| Node.js<br>**pg** | `postgresql://USER:PASSWORD@HOST:PORT/DATABASE`<br>sslmode=require checks the certificate here, unlike psql. sslmode=no-verify does not. | percent-encoded | no |
| Node.js<br>**postgres** | `postgresql://USER:PASSWORD@HOST:PORT/DATABASE` | percent-encoded | no |
| Node.js<br>**Drizzle** | `postgresql://USER:PASSWORD@HOST:PORT/DATABASE`<br>The string goes to pg. | percent-encoded | no |
| Node.js<br>**Knex** | `postgresql://USER:PASSWORD@HOST:PORT/DATABASE`<br>The string goes to pg. | percent-encoded | no |
| Node.js<br>**Sequelize** | `postgresql://USER:PASSWORD@HOST:PORT/DATABASE` | percent-encoded | no |
| Node.js<br>**TypeORM** | `postgresql://USER:PASSWORD@HOST:PORT/DATABASE` | percent-encoded | no |
| Node.js<br>**Prisma 7** | `postgresql://USER:PASSWORD@HOST:PORT/DATABASE?schema=public` | percent-encoded | yes |
| Python<br>**psycopg 3** | `postgresql://USER:PASSWORD@HOST:PORT/DATABASE` | percent-encoded | yes |
| Python<br>**psycopg2** | `postgresql://USER:PASSWORD@HOST:PORT/DATABASE` | percent-encoded | yes |
| Python<br>**asyncpg** | `postgresql://USER:PASSWORD@HOST:PORT/DATABASE` | percent-encoded | yes |
| Python<br>**SQLAlchemy** | `postgresql+psycopg://USER:PASSWORD@HOST:PORT/DATABASE`<br>The driver stands in the URL. postgresql:// alone means psycopg2. postgres:// is refused. | percent-encoded | yes |
| Go<br>**pgx** | `postgresql://USER:PASSWORD@HOST:PORT/DATABASE` | percent-encoded | yes |
| Go<br>**lib/pq** | `postgresql://USER:PASSWORD@HOST:PORT/DATABASE?sslmode=disable`<br>It asks for TLS unless you say sslmode=disable. | percent-encoded | no |
| Java<br>**JDBC** | `jdbc:postgresql://HOST:PORT/DATABASE?user=USER&password=PASSWORD`<br>The user and the password can also be given apart : they are then written as they are. | percent-encoded | yes |
| C#, .NET<br>**Npgsql** | `Host=HOST;Port=PORT;Database=DATABASE;Username=USER;Password=PASSWORD`<br>It takes no URL. Put a password with a ; or a quote between quotes. | as it is | yes |
| PHP<br>**PDO** | `pgsql:host=HOST;port=PORT;dbname=DATABASE` | apart | yes |
| Ruby<br>**pg** | `postgresql://USER:PASSWORD@HOST:PORT/DATABASE`<br>Rails reads the same URL from DATABASE_URL. | percent-encoded | yes |
| Rust<br>**sqlx** | `postgresql://USER:PASSWORD@HOST:PORT/DATABASE` | percent-encoded | yes |
| Rust<br>**tokio-postgres** | `postgresql://USER:PASSWORD@HOST:PORT/DATABASE`<br>TLS needs a second crate, such as postgres-native-tls. | percent-encoded | no |
