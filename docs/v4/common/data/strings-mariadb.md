| Used from | Connection string | Password | Encrypted |
|---|---|---|---|
| Command line<br>**mariadb** | `mariadb -h HOST -P PORT -u USER -p DATABASE`<br>It takes no URL. A capital P for the port. -p asks for the password. | apart | yes |
| Node.js<br>**mariadb** | `mariadb://USER:PASSWORD@HOST:PORT/DATABASE` | percent-encoded | no |
| Node.js<br>**mysql2** | `mysql://USER:PASSWORD@HOST:PORT/DATABASE`<br>mysql:// is right here : the driver knows no mariadb://. | percent-encoded | no |
| Node.js<br>**Sequelize** | `mariadb://USER:PASSWORD@HOST:PORT/DATABASE`<br>Needs the package mariadb. | percent-encoded | no |
| Node.js<br>**TypeORM** | `mariadb://USER:PASSWORD@HOST:PORT/DATABASE`<br>Needs the package mysql2. | percent-encoded | no |
| Node.js<br>**Prisma 7** | `mysql://USER:PASSWORD@HOST:PORT/DATABASE`<br>mysql:// for MariaDB too : Prisma refuses mariadb://. | percent-encoded | no |
| Python<br>**SQLAlchemy** | `mariadb+pymysql://USER:PASSWORD@HOST:PORT/DATABASE`<br>mariadb+ makes sure the server is a MariaDB. | percent-encoded | yes |
| Go<br>**go-sql-driver** | `USER:PASSWORD@tcp(HOST:PORT)/DATABASE?parseTime=true`<br>A form of its own, no URL : the password is not encoded. | as it is | no |
| Java<br>**JDBC, Connector/J** | `jdbc:mariadb://HOST:PORT/DATABASE?user=USER&password=PASSWORD`<br>It does not decode the URL : a percent-encoded password is refused, unlike in the driver of MySQL. A password with an & goes apart. | as it is | yes |
| C#, .NET<br>**MySqlConnector** | `Server=HOST;Port=PORT;Database=DATABASE;User ID=USER;Password=PASSWORD` | as it is | yes |
| PHP<br>**PDO** | `mysql:host=HOST;port=PORT;dbname=DATABASE;charset=utf8mb4`<br>mysql: for MariaDB too. host=localhost means the local socket. | apart | no |
| Rust<br>**sqlx** | `mariadb://USER:PASSWORD@HOST:PORT/DATABASE` | percent-encoded | yes |
