# Facts about databases, measured

What the pages [Database data types compared](https://docs.apimaker.dev/v4/docs/databases/data-types.html), [Database error codes compared](https://docs.apimaker.dev/v4/docs/databases/error-codes.html)
and [Database connection strings](https://docs.apimaker.dev/v4/docs/Database-connection-string/index.html) say was tried on real servers by these programs.
Their results are in `results/`. `build/database_facts.py` makes the tables of the pages and the datasets of `docs/data/` out of them, at every `mkdocs build`.

| Program | What it does | Result |
|---|---|---|
| `measure_types.py` | Moves the values of every column type to the five other databases, and compares what comes back | `type_conversions.json` |
| `measure_behaviour.py` | Asks five databases the same small questions | `behaviour.json` |
| `measure_errors.py` | Makes every mistake of `errors_list.py` on purpose, and keeps the answer | `database_errors.json` |
| `measure_sqlstates.py` | Raises every error code of PostgreSQL through PostgREST, and keeps the HTTP status | `postgresql_errors.json` |
| `measure_strings.py` | Opens every connection string of `strings_list.py` with its driver | `connection_strings.json` |

The lists are written by hand : `types.json` and `column_types.py`, `errors_list.py`, `postgresql_help.py`, `strings_list.py`. After a change of a list run its program again, then `npm run test-datasets`.

## The servers

They are thrown away afterwards, and listen on this computer only. A MongoDB gets a name of its own (`db-mongo`), so no driver follows it to another MongoDB on port 27017.

```bash
docker network create am_facts
docker build -t am_facts_pg:18 - <<'END'
FROM postgres:18
RUN apt-get update && apt-get install -y --no-install-recommends postgresql-18-pgvector postgresql-18-postgis-3
END
docker run -d --name am_facts_pg --network am_facts --network-alias db-postgres -p 127.0.0.1:54917:5432 -e POSTGRES_PASSWORD=scratch am_facts_pg:18
docker run -d --name am_facts_mysql --network am_facts --network-alias db-mysql -p 127.0.0.1:33917:3306 -e MYSQL_ROOT_PASSWORD=scratch mysql:9.4
docker run -d --name am_facts_mariadb --network am_facts --network-alias db-mariadb -p 127.0.0.1:33918:3306 -e MARIADB_ROOT_PASSWORD=scratch mariadb:12.1
docker run -d --name am_facts_mssql --network am_facts --network-alias db-sqlserver -p 127.0.0.1:14917:1433 -e ACCEPT_EULA=Y -e MSSQL_SA_PASSWORD=Scratch_2026x mcr.microsoft.com/mssql/server:2025-latest
docker run -d --name am_facts_oracle --network am_facts --network-alias db-oracle -p 127.0.0.1:15917:1521 -e ORACLE_PASSWORD=scratch gvenzl/oracle-free:23-slim
docker run -d --name am_facts_mongo --network am_facts --network-alias db-mongo -p 127.0.0.1:27917:27017 mongo:8.0 --replSet rs0 --bind_ip_all
docker exec am_facts_mongo mongosh --quiet --eval "rs.initiate({ _id: 'rs0', members: [{ _id: 0, host: 'db-mongo:27017' }] })"
```

`pip install pymysql 'psycopg[binary]' pymssql oracledb pymongo mysql-connector-python pg8000 python-tds` for the first three programs. With `AM_FACTS_ORACLE_CLIENT=<folder of the Instant Client>` the errors of
Oracle come from its own client.

`measure_sqlstates.py` needs PostgREST beside the PostgreSQL, on port 33019 : its settings stand at the top of the program. Docker has to start it again (`--restart always`), since it ends itself for one of the codes.

`measure_strings.py <folder>` needs a user `app` with the password of the program in each database, a database `inventory`, a certificate in PostgreSQL (`ssl = on`), and in the folder the drivers of each language :
`node/node_modules`, `go/run` (from `strings/run.go`), `rust/target/debug/amstrings` (`strings/main.rs`), `java/jars`, `dotnet/out` (`strings/Program.cs`), and the images `am_facts_ruby:1` and `am_facts_odbc:1`.
