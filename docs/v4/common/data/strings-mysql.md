| Used from | Connection string | Password | Encrypted |
|---|---|---|---|
| Command line<br>**mysql** | `mysql -h HOST -P PORT -u USER -p DATABASE`<br>It takes no URL. A capital P for the port. -p asks for the password. | apart | yes |
| Node.js<br>**mysql2** | `mysql://USER:PASSWORD@HOST:PORT/DATABASE`<br>The options of TLS are JSON in the URL. {} alone checks the certificate. | percent-encoded | no |
| Node.js<br>**Drizzle** | `mysql://USER:PASSWORD@HOST:PORT/DATABASE`<br>The string goes to mysql2. | percent-encoded | no |
| Node.js<br>**Knex** | `mysql://USER:PASSWORD@HOST:PORT/DATABASE` | percent-encoded | no |
| Node.js<br>**Sequelize** | `mysql://USER:PASSWORD@HOST:PORT/DATABASE` | percent-encoded | no |
| Node.js<br>**TypeORM** | `mysql://USER:PASSWORD@HOST:PORT/DATABASE` | percent-encoded | no |
| Node.js<br>**Prisma 7** | `mysql://USER:PASSWORD@HOST:PORT/DATABASE` | percent-encoded | no |
| Python<br>**SQLAlchemy** | `mysql+pymysql://USER:PASSWORD@HOST:PORT/DATABASE`<br>The driver stands in the URL. mysql:// alone wants mysqlclient. | percent-encoded | yes |
| Python<br>**MySQL Connector** | `host=HOST port=PORT user=USER password=PASSWORD database=DATABASE`<br>It takes no URL. | as it is | yes |
| Go<br>**go-sql-driver** | `USER:PASSWORD@tcp(HOST:PORT)/DATABASE?parseTime=true`<br>A form of its own, no URL : the password is not encoded, even with an @ in it. | as it is | no |
| Java<br>**JDBC, Connector/J** | `jdbc:mysql://HOST:PORT/DATABASE?user=USER&password=PASSWORD` | percent-encoded | yes |
| C#, .NET<br>**MySqlConnector** | `Server=HOST;Port=PORT;Database=DATABASE;User ID=USER;Password=PASSWORD`<br>Put a password with a ; or a quote between quotes. | as it is | yes |
| PHP<br>**PDO** | `mysql:host=HOST;port=PORT;dbname=DATABASE;charset=utf8mb4`<br>host=localhost means the local socket, and the port is not read : write 127.0.0.1. TLS is an option of the constructor. | apart | no |
| Ruby<br>**trilogy, Active Record** | `trilogy://USER:PASSWORD@HOST:PORT/DATABASE`<br>The name of the adapter stands in the URL : trilogy or mysql2. | percent-encoded | no |
| Rust<br>**sqlx** | `mysql://USER:PASSWORD@HOST:PORT/DATABASE` | percent-encoded | yes |
