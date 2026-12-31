"""The connection string of each database for each driver, opened for real by the programs of strings/.

In a string USER, PASSWORD, HOST, PORT and DATABASE stand for yours. `password` says how the password is written : 'percent-encoded'
(p%40ss), 'as it is', 'in braces', 'in quotes', or 'apart' when it is given beside the string. `tls` is what asks for an encrypted connection,
as the whole string again.
"""
PORTS = {'postgresql': 5432, 'mysql': 3306, 'mariadb': 3306, 'sqlserver': 1433, 'oracle': 1521, 'mongodb': 27017}
P, A, B, Q, X = 'percent-encoded', 'as it is', 'in braces', 'in quotes', 'apart'
PG, MY, MA, MO = 'postgresql://USER:PASSWORD@HOST:PORT/DATABASE', 'mysql://USER:PASSWORD@HOST:PORT/DATABASE', 'mariadb://USER:PASSWORD@HOST:PORT/DATABASE', 'mongodb://USER:PASSWORD@HOST:PORT/DATABASE?authSource=admin'
MS = 'Server=HOST,PORT;Database=DATABASE;User Id=USER;Password=PASSWORD;Encrypt=True;TrustServerCertificate=True;'

# (database, language, driver, runner, the string, how the password is written, with TLS, how it is used, what to know)
STRINGS = [
    ('postgresql', 'Command line', 'psql', 'psql', PG, P, PG + '?sslmode=require', 'psql "…"', 'pg_dump and pg_restore take the same : --dbname "…".'),
    ('postgresql', 'Command line', 'psql, key=value', 'psql', "host=HOST port=PORT dbname=DATABASE user=USER password='PASSWORD'", Q, "host=HOST port=PORT dbname=DATABASE user=USER password='PASSWORD' sslmode=require", 'psql "…"', 'Quotes are needed for a space only. Inside them a quote and a backslash get a backslash before them.'),
    ('postgresql', 'Node.js', 'pg', 'node', PG, P, PG + '?sslmode=require', 'new pg.Pool({ connectionString })', 'sslmode=require checks the certificate here, unlike psql. sslmode=no-verify does not.'),
    ('postgresql', 'Node.js', 'postgres', 'node', PG, P, PG + '?sslmode=require', 'postgres(url)', ''),
    ('postgresql', 'Node.js', 'Drizzle', 'node', PG, P, PG + '?sslmode=require', 'drizzle(url)', 'The string goes to pg.'),
    ('postgresql', 'Node.js', 'Knex', 'node', PG, P, PG + '?sslmode=require', "knex({ client: 'pg', connection: url })", 'The string goes to pg.'),
    ('postgresql', 'Node.js', 'Sequelize', 'node', PG, P, PG + '?sslmode=require', 'new Sequelize(url)', ''),
    ('postgresql', 'Node.js', 'TypeORM', 'node', PG, P, PG + '?sslmode=require', "new DataSource({ type: 'postgres', url })", ''),
    ('postgresql', 'Node.js', 'Prisma 7', 'prisma', PG + '?schema=public', P, PG + '?schema=public&sslmode=require', 'DATABASE_URL', ''),
    ('postgresql', 'Python', 'psycopg 3', 'python', PG, P, PG + '?sslmode=require', 'psycopg.connect(url)', ''),
    ('postgresql', 'Python', 'psycopg2', 'python', PG, P, PG + '?sslmode=require', 'psycopg2.connect(url)', ''),
    ('postgresql', 'Python', 'asyncpg', 'python', PG, P, PG + '?sslmode=require', 'await asyncpg.connect(url)', ''),
    ('postgresql', 'Python', 'SQLAlchemy', 'python', PG.replace('postgresql:', 'postgresql+psycopg:'), P, PG.replace('postgresql:', 'postgresql+psycopg:') + '?sslmode=require', 'create_engine(url)', 'The driver stands in the URL. postgresql:// alone means psycopg2. postgres:// is refused.'),
    ('postgresql', 'Go', 'pgx', 'go', PG, P, PG + '?sslmode=require', 'pgx.Connect(ctx, url)', ''),
    ('postgresql', 'Go', 'lib/pq', 'go', PG + '?sslmode=disable', P, PG + '?sslmode=require', 'sql.Open("postgres", url)', 'It asks for TLS unless you say sslmode=disable.'),
    ('postgresql', 'Java', 'JDBC', 'java', 'jdbc:postgresql://HOST:PORT/DATABASE?user=USER&password=PASSWORD', P, 'jdbc:postgresql://HOST:PORT/DATABASE?user=USER&password=PASSWORD&sslmode=require', 'DriverManager.getConnection(url)', 'The user and the password can also be given apart : they are then written as they are.'),
    ('postgresql', 'C#, .NET', 'Npgsql', 'dotnet', 'Host=HOST;Port=PORT;Database=DATABASE;Username=USER;Password=PASSWORD', A, 'Host=HOST;Port=PORT;Database=DATABASE;Username=USER;Password=PASSWORD;SSL Mode=Require', 'new NpgsqlConnection(text)', 'It takes no URL. Put a password with a ; or a quote between quotes.'),
    ('postgresql', 'PHP', 'PDO', 'php', 'pgsql:host=HOST;port=PORT;dbname=DATABASE', X, 'pgsql:host=HOST;port=PORT;dbname=DATABASE;sslmode=require', 'new PDO(dsn, user, password)', ''),
    ('postgresql', 'Ruby', 'pg', 'ruby', PG, P, PG + '?sslmode=require', 'PG.connect(url)', 'Rails reads the same URL from DATABASE_URL.'),
    ('postgresql', 'Rust', 'sqlx', 'rust', PG, P, PG + '?sslmode=require', 'PgPool::connect(url)', ''),
    ('postgresql', 'Rust', 'tokio-postgres', 'rust', PG, P, '', 'tokio_postgres::connect(url, NoTls)', 'TLS needs a second crate, such as postgres-native-tls.'),

    ('mysql', 'Command line', 'mysql', 'mysql', 'mysql -h HOST -P PORT -u USER -p DATABASE', X, 'mysql -h HOST -P PORT -u USER -p --ssl-mode=REQUIRED DATABASE', '', 'It takes no URL. A capital P for the port. -p asks for the password.'),
    ('mysql', 'Node.js', 'mysql2', 'node', MY, P, MY + '?ssl={"rejectUnauthorized":false}', 'mysql.createPool(url)', 'The options of TLS are JSON in the URL. {} alone checks the certificate.'),
    ('mysql', 'Node.js', 'Drizzle', 'node', MY, P, MY + '?ssl={"rejectUnauthorized":false}', 'drizzle(url)', 'The string goes to mysql2.'),
    ('mysql', 'Node.js', 'Knex', 'node', MY, P, '', "knex({ client: 'mysql2', connection: url })", ''),
    ('mysql', 'Node.js', 'Sequelize', 'node', MY, P, '', 'new Sequelize(url)', ''),
    ('mysql', 'Node.js', 'TypeORM', 'node', MY, P, '', "new DataSource({ type: 'mysql', url })", ''),
    ('mysql', 'Node.js', 'Prisma 7', 'prisma', MY, P, MY + '?sslaccept=accept_invalid_certs', 'DATABASE_URL', ''),
    ('mysql', 'Python', 'SQLAlchemy', 'python', MY.replace('mysql:', 'mysql+pymysql:'), P, '', 'create_engine(url)', 'The driver stands in the URL. mysql:// alone wants mysqlclient.'),
    ('mysql', 'Python', 'MySQL Connector', 'python', 'host=HOST port=PORT user=USER password=PASSWORD database=DATABASE', A, '', 'mysql.connector.connect(host=…, port=…, user=…, password=…, database=…)', 'It takes no URL.'),
    ('mysql', 'Go', 'go-sql-driver', 'go', 'USER:PASSWORD@tcp(HOST:PORT)/DATABASE?parseTime=true', A, 'USER:PASSWORD@tcp(HOST:PORT)/DATABASE?parseTime=true&tls=skip-verify', 'sql.Open("mysql", dsn)', 'A form of its own, no URL : the password is not encoded, even with an @ in it.'),
    ('mysql', 'Java', 'JDBC, Connector/J', 'java', 'jdbc:mysql://HOST:PORT/DATABASE?user=USER&password=PASSWORD', P, 'jdbc:mysql://HOST:PORT/DATABASE?user=USER&password=PASSWORD&sslMode=REQUIRED', 'DriverManager.getConnection(url)', ''),
    ('mysql', 'C#, .NET', 'MySqlConnector', 'dotnet', 'Server=HOST;Port=PORT;Database=DATABASE;User ID=USER;Password=PASSWORD', A, 'Server=HOST;Port=PORT;Database=DATABASE;User ID=USER;Password=PASSWORD;SslMode=Required', 'new MySqlConnection(text)', 'Put a password with a ; or a quote between quotes.'),
    ('mysql', 'PHP', 'PDO', 'php', 'mysql:host=HOST;port=PORT;dbname=DATABASE;charset=utf8mb4', X, '', 'new PDO(dsn, user, password)', 'host=localhost means the local socket, and the port is not read : write 127.0.0.1. TLS is an option of the constructor.'),
    ('mysql', 'Ruby', 'trilogy, Active Record', 'ruby', MY.replace('mysql:', 'trilogy:'), P, '', 'ActiveRecord::Base.establish_connection(url)', 'The name of the adapter stands in the URL : trilogy or mysql2.'),
    ('mysql', 'Rust', 'sqlx', 'rust', MY, P, MY + '?ssl-mode=REQUIRED', 'MySqlPool::connect(url)', ''),

    ('mariadb', 'Command line', 'mariadb', 'mariadb', 'mariadb -h HOST -P PORT -u USER -p DATABASE', X, 'mariadb -h HOST -P PORT -u USER -p --ssl DATABASE', '', 'It takes no URL. A capital P for the port. -p asks for the password.'),
    ('mariadb', 'Node.js', 'mariadb', 'node', MA, P, MA + '?ssl=true', 'mariadb.createPool(url)', ''),
    ('mariadb', 'Node.js', 'mysql2', 'node', MY, P, MY + '?ssl={"rejectUnauthorized":false}', 'mysql.createPool(url)', 'mysql:// is right here : the driver knows no mariadb://.'),
    ('mariadb', 'Node.js', 'Sequelize', 'node', MA, P, '', 'new Sequelize(url)', 'Needs the package mariadb.'),
    ('mariadb', 'Node.js', 'TypeORM', 'node', MA, P, '', "new DataSource({ type: 'mariadb', url })", 'Needs the package mysql2.'),
    ('mariadb', 'Node.js', 'Prisma 7', 'prisma', MY, P, MY + '?sslaccept=accept_invalid_certs', 'DATABASE_URL', 'mysql:// for MariaDB too : Prisma refuses mariadb://.'),
    ('mariadb', 'Python', 'SQLAlchemy', 'python', MA.replace('mariadb:', 'mariadb+pymysql:'), P, '', 'create_engine(url)', 'mariadb+ makes sure the server is a MariaDB.'),
    ('mariadb', 'Go', 'go-sql-driver', 'go', 'USER:PASSWORD@tcp(HOST:PORT)/DATABASE?parseTime=true', A, 'USER:PASSWORD@tcp(HOST:PORT)/DATABASE?parseTime=true&tls=skip-verify', 'sql.Open("mysql", dsn)', 'A form of its own, no URL : the password is not encoded.'),
    ('mariadb', 'Java', 'JDBC, Connector/J', 'java', 'jdbc:mariadb://HOST:PORT/DATABASE?user=USER&password=PASSWORD', A, 'jdbc:mariadb://HOST:PORT/DATABASE?user=USER&password=PASSWORD&sslMode=trust', 'DriverManager.getConnection(url)', 'It does not decode the URL : a percent-encoded password is refused, unlike in the driver of MySQL. A password with an & goes apart.'),
    ('mariadb', 'C#, .NET', 'MySqlConnector', 'dotnet', 'Server=HOST;Port=PORT;Database=DATABASE;User ID=USER;Password=PASSWORD', A, 'Server=HOST;Port=PORT;Database=DATABASE;User ID=USER;Password=PASSWORD;SslMode=Required', 'new MySqlConnection(text)', ''),
    ('mariadb', 'PHP', 'PDO', 'php', 'mysql:host=HOST;port=PORT;dbname=DATABASE;charset=utf8mb4', X, '', 'new PDO(dsn, user, password)', 'mysql: for MariaDB too. host=localhost means the local socket.'),
    ('mariadb', 'Rust', 'sqlx', 'rust', MA, P, MA + '?ssl-mode=REQUIRED', 'MySqlPool::connect(url)', ''),

    ('sqlserver', 'Command line', 'sqlcmd', 'sqlcmd', "sqlcmd -S HOST,PORT -d DATABASE -U USER -P 'PASSWORD' -C", Q, '', '', 'A comma before the port. -C trusts the certificate of the server : without it sqlcmd 18 refuses the one a new server has.'),
    ('sqlserver', 'Node.js', 'mssql', 'node', MS, A, '', 'await sql.connect(text)', ''),
    ('sqlserver', 'Node.js', 'Sequelize', 'node', 'mssql://USER:PASSWORD@HOST:PORT/DATABASE', P, '', "new Sequelize(url, { dialectOptions: { options: { trustServerCertificate: true } } })", 'The URL has no place for the certificate : it goes into the options.'),
    ('sqlserver', 'Node.js', 'Prisma 7', 'prisma', 'sqlserver://HOST:PORT;database=DATABASE;user=USER;password=PASSWORD;encrypt=true;trustServerCertificate=true', B, '', 'DATABASE_URL', 'Semicolons, as in JDBC, not ? and &.'),
    ('sqlserver', 'Python', 'pyodbc', 'odbc', 'Driver={ODBC Driver 18 for SQL Server};Server=tcp:HOST,PORT;Database=DATABASE;Uid=USER;Pwd=PASSWORD;Encrypt=yes;TrustServerCertificate=yes;', B, '', 'pyodbc.connect(text)', 'Write } twice inside the braces.'),
    ('sqlserver', 'Python', 'SQLAlchemy', 'odbc', 'mssql+pyodbc://USER:PASSWORD@HOST:PORT/DATABASE?driver=ODBC+Driver+18+for+SQL+Server&TrustServerCertificate=yes', P, '', 'create_engine(url)', 'The driver is named in full, with + for its spaces.'),
    ('sqlserver', 'Go', 'go-mssqldb', 'go', 'sqlserver://USER:PASSWORD@HOST:PORT?database=DATABASE', P, 'sqlserver://USER:PASSWORD@HOST:PORT?database=DATABASE&encrypt=true&TrustServerCertificate=true', 'sql.Open("sqlserver", url)', 'The database is an option : what stands after / is the name of an instance.'),
    ('sqlserver', 'Java', 'JDBC', 'java', 'jdbc:sqlserver://HOST:PORT;databaseName=DATABASE;user=USER;password=PASSWORD;encrypt=true;trustServerCertificate=true;', B, '', 'DriverManager.getConnection(url)', 'Since version 10 it encrypts, and checks the certificate, unless you say otherwise.'),
    ('sqlserver', 'C#, .NET', 'Microsoft.Data.SqlClient', 'dotnet', MS, A, '', 'new SqlConnection(text)', 'A comma before the port. Since version 4 it encrypts, and checks the certificate, unless you say otherwise.'),

    ('oracle', 'Command line', 'SQL*Plus', 'sqlplus', 'USER/"PASSWORD"@//HOST:PORT/DATABASE', Q, '', "sqlplus '…'", 'The last part is a service, not a SID. Double quotes around a password with an @ or a /.'),
    ('oracle', 'Node.js', 'oracledb', 'node', 'HOST:PORT/DATABASE', X, '', 'oracledb.getConnection({ user, password, connectString })', ''),
    ('oracle', 'Python', 'python-oracledb', 'python', 'HOST:PORT/DATABASE', X, '', 'oracledb.connect(user=…, password=…, dsn=…)', ''),
    ('oracle', 'Python', 'SQLAlchemy', 'python', 'oracle+oracledb://USER:PASSWORD@HOST:PORT/?service_name=DATABASE', P, '', 'create_engine(url)', 'What stands after / alone is a SID : name the service as an option.'),
    ('oracle', 'Go', 'go-ora', 'go', 'oracle://USER:PASSWORD@HOST:PORT/DATABASE', P, '', 'sql.Open("oracle", url)', ''),
    ('oracle', 'Java', 'JDBC thin', 'java', 'jdbc:oracle:thin:@//HOST:PORT/DATABASE', X, '', 'DriverManager.getConnection(url, user, password)', '@// is for a service, @HOST:PORT:SID for a SID.'),
    ('oracle', 'C#, .NET', 'ODP.NET Core', 'dotnet', 'User Id=USER;Password="PASSWORD";Data Source=//HOST:PORT/DATABASE', Q, '', 'new OracleConnection(text)', ''),

    ('mongodb', 'Command line', 'mongosh', 'mongosh', MO, P, '', 'mongosh "…"', 'mongodump and mongorestore take the same : --uri "…".'),
    ('mongodb', 'Node.js', 'mongodb', 'node', MO, P, '', 'new MongoClient(uri)', 'The database of the URI is the one client.db() gives.'),
    ('mongodb', 'Node.js', 'Mongoose', 'node', MO, P, '', 'await mongoose.connect(uri)', ''),
    ('mongodb', 'Node.js', 'Prisma 7', 'prisma', MO, P, '', 'DATABASE_URL', 'The database has to stand in the URI, and the server has to be a replica set.'),
    ('mongodb', 'Python', 'PyMongo', 'python', MO, P, '', 'MongoClient(uri)', ''),
    ('mongodb', 'Go', 'mongo-driver', 'go', MO, P, '', 'mongo.Connect(options.Client().ApplyURI(uri))', ''),
    ('mongodb', 'Java', 'mongodb-driver-sync', 'java', MO, P, '', 'MongoClients.create(uri)', 'Spring reads it from spring.data.mongodb.uri.'),
    ('mongodb', 'C#, .NET', 'MongoDB.Driver', 'dotnet', MO, P, '', 'new MongoClient(uri)', ''),
    ('mongodb', 'Rust', 'mongodb', 'rust', MO, P, '', 'Client::with_uri_str(uri)', ''),
]
