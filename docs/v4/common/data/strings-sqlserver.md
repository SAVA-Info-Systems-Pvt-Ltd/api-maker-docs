| Used from | Connection string | Password | Encrypted |
|---|---|---|---|
| Command line<br>**sqlcmd** | `sqlcmd -S HOST,PORT -d DATABASE -U USER -P 'PASSWORD' -C`<br>A comma before the port. -C trusts the certificate of the server : without it sqlcmd 18 refuses the one a new server has. | in quotes | yes |
| Node.js<br>**mssql** | `Server=HOST,PORT;Database=DATABASE;User Id=USER;Password=PASSWORD;Encrypt=True;TrustServerCertificate=True;` | as it is | yes |
| Node.js<br>**Sequelize** | `mssql://USER:PASSWORD@HOST:PORT/DATABASE`<br>The URL has no place for the certificate : it goes into the options. | percent-encoded | yes |
| Node.js<br>**Prisma 7** | `sqlserver://HOST:PORT;database=DATABASE;user=USER;password=PASSWORD;encrypt=true;trustServerCertificate=true`<br>Semicolons, as in JDBC, not ? and &. | in braces | yes |
| Python<br>**pyodbc** | `Driver={ODBC Driver 18 for SQL Server};Server=tcp:HOST,PORT;Database=DATABASE;Uid=USER;Pwd=PASSWORD;Encrypt=yes;TrustServerCertificate=yes;`<br>Write } twice inside the braces. | in braces | yes |
| Python<br>**SQLAlchemy** | `mssql+pyodbc://USER:PASSWORD@HOST:PORT/DATABASE?driver=ODBC+Driver+18+for+SQL+Server&TrustServerCertificate=yes`<br>The driver is named in full, with + for its spaces. | percent-encoded | yes |
| Go<br>**go-mssqldb** | `sqlserver://USER:PASSWORD@HOST:PORT?database=DATABASE`<br>The database is an option : what stands after / is the name of an instance. | percent-encoded | no |
| Java<br>**JDBC** | `jdbc:sqlserver://HOST:PORT;databaseName=DATABASE;user=USER;password=PASSWORD;encrypt=true;trustServerCertificate=true;`<br>Since version 10 it encrypts, and checks the certificate, unless you say otherwise. | in braces | yes |
| C#, .NET<br>**Microsoft.Data.SqlClient** | `Server=HOST,PORT;Database=DATABASE;User Id=USER;Password=PASSWORD;Encrypt=True;TrustServerCertificate=True;`<br>A comma before the port. Since version 4 it encrypts, and checks the certificate, unless you say otherwise. | as it is | yes |
