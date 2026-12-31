| Used from | Connection string | Password | Encrypted |
|---|---|---|---|
| Command line<br>**mongosh** | `mongodb://USER:PASSWORD@HOST:PORT/DATABASE?authSource=admin`<br>mongodump and mongorestore take the same : --uri "…". | percent-encoded | no |
| Node.js<br>**mongodb** | `mongodb://USER:PASSWORD@HOST:PORT/DATABASE?authSource=admin`<br>The database of the URI is the one client.db() gives. | percent-encoded | no |
| Node.js<br>**Mongoose** | `mongodb://USER:PASSWORD@HOST:PORT/DATABASE?authSource=admin` | percent-encoded | no |
| Node.js<br>**Prisma 7** | `mongodb://USER:PASSWORD@HOST:PORT/DATABASE?authSource=admin`<br>The database has to stand in the URI, and the server has to be a replica set. | percent-encoded | no |
| Python<br>**PyMongo** | `mongodb://USER:PASSWORD@HOST:PORT/DATABASE?authSource=admin` | percent-encoded | no |
| Go<br>**mongo-driver** | `mongodb://USER:PASSWORD@HOST:PORT/DATABASE?authSource=admin` | percent-encoded | no |
| Java<br>**mongodb-driver-sync** | `mongodb://USER:PASSWORD@HOST:PORT/DATABASE?authSource=admin`<br>Spring reads it from spring.data.mongodb.uri. | percent-encoded | no |
| C#, .NET<br>**MongoDB.Driver** | `mongodb://USER:PASSWORD@HOST:PORT/DATABASE?authSource=admin` | percent-encoded | no |
| Rust<br>**mongodb** | `mongodb://USER:PASSWORD@HOST:PORT/DATABASE?authSource=admin` | percent-encoded | no |
