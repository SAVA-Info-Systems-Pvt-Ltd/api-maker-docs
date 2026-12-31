| Used from | Connection string | Password | Encrypted |
|---|---|---|---|
| Command line<br>**SQL*Plus** | `USER/"PASSWORD"@//HOST:PORT/DATABASE`<br>The last part is a service, not a SID. Double quotes around a password with an @ or a /. | in quotes | no |
| Node.js<br>**oracledb** | `HOST:PORT/DATABASE` | apart | no |
| Python<br>**python-oracledb** | `HOST:PORT/DATABASE` | apart | no |
| Python<br>**SQLAlchemy** | `oracle+oracledb://USER:PASSWORD@HOST:PORT/?service_name=DATABASE`<br>What stands after / alone is a SID : name the service as an option. | percent-encoded | no |
| Go<br>**go-ora** | `oracle://USER:PASSWORD@HOST:PORT/DATABASE` | percent-encoded | no |
| Java<br>**JDBC thin** | `jdbc:oracle:thin:@//HOST:PORT/DATABASE`<br>@// is for a service, @HOST:PORT:SID for a SID. | apart | no |
| C#, .NET<br>**ODP.NET Core** | `User Id=USER;Password="PASSWORD";Data Source=//HOST:PORT/DATABASE` | in quotes | no |
