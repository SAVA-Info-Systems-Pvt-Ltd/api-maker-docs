// Opens every connection string of cases.json for Node.js : node run.mjs <cases.json> <out.json>, beside a node_modules with the drivers.
import fs from 'node:fs';
import { createRequire } from 'node:module';
import path from 'node:path';

const [, , file, out] = process.argv;
const require = createRequire(path.join(process.cwd(), 'x.js'));
const load = async name => { const m = await import(require.resolve(name)); return m.default && (typeof m.default === 'function' || Object.keys(m.default).length) ? m.default : m; };
const version = name => { let at = path.dirname(require.resolve(name)); while (!fs.existsSync(path.join(at, 'package.json')) || JSON.parse(fs.readFileSync(path.join(at, 'package.json'), 'utf8')).name !== name) at = path.dirname(at); return JSON.parse(fs.readFileSync(path.join(at, 'package.json'), 'utf8')).version; };

const IS_ENCRYPTED = {
    postgresql: 'SELECT ssl AS e FROM pg_stat_ssl WHERE pid = pg_backend_pid()', mysql: "SHOW SESSION STATUS LIKE 'Ssl_cipher'", mariadb: "SHOW SESSION STATUS LIKE 'Ssl_cipher'",
    sqlserver: 'SELECT encrypt_option AS e FROM sys.dm_exec_connections WHERE session_id = @@SPID', oracle: "SELECT SYS_CONTEXT('USERENV', 'NETWORK_PROTOCOL') FROM dual",
};
const yes = row => { const v = Object.values(row).pop(); return v === true || v === 'TRUE' || v === 'tcps' || (typeof v === 'string' && !['FALSE', 'tcp', ''].includes(v)); };
const DUPLICATE = 'INSERT INTO am_items (id) VALUES (1)';
const picked = (e, names) => Object.fromEntries(names.map(name => [name, e[name] ?? e.cause?.[name] ?? e.original?.[name] ?? null]));

// driver : what is loaded, then (string, case) => a function which runs one statement and gives its first row, and one which closes
const orm = async (name, make, run, close) => { const lib = await load(name); return async (text, c) => { const db = await make(lib, text, c); return [sql => run(db, sql, lib), () => close(db)]; }; };
const DRIVERS = {
    pg: ['pg', async () => orm('pg', async (pg, url) => new pg.Pool({ connectionString: url, max: 1 }), async (db, sql) => (await db.query(sql)).rows[0], db => db.end())],
    postgres: ['postgres', async () => orm('postgres', async (postgres, url) => postgres(url, { max: 1 }), async (db, sql) => (await db.unsafe(sql))[0], db => db.end())],
    mysql2: ['mysql2', async () => orm('mysql2/promise', async (mysql, url) => mysql.createPool(url), async (db, sql) => (await db.query(sql))[0][0], db => db.end())],
    mariadb: ['mariadb', async () => orm('mariadb', async (mariadb, url) => mariadb.createPool(url), async (db, sql) => (await db.query(sql))[0], db => db.end())],
    mssql: ['mssql', async () => orm('mssql', async (sql, text) => new sql.ConnectionPool(text).connect(), async (db, sql) => (await db.request().query(sql)).recordset?.[0], db => db.close())],
    oracledb: ['oracledb', async () => orm('oracledb', async (oracledb, text, c) => oracledb.getConnection({ user: c.user, password: c.password, connectString: text }), async (db, sql) => (await db.execute(sql)).rows?.[0], db => db.close())],
    Knex: ['knex', async () => orm('knex', async (knex, url, c) => (knex.knex ?? knex)({ client: { postgresql: 'pg', mysql: 'mysql2', sqlserver: 'mssql' }[c.database_kind], connection: url, pool: { min: 0, max: 1 } }), async (db, sql) => { const r = await db.raw(sql); return (r.rows ?? (Array.isArray(r[0]) ? r[0] : r))[0]; }, db => db.destroy())],
    Sequelize: ['sequelize', async () => orm('sequelize', async (s, url, c) => new s.Sequelize(url, { logging: false, ...(c.database_kind === 'sqlserver' ? { dialectOptions: { options: { trustServerCertificate: true } } } : {}) }), async (db, sql) => { const [r] = await db.query(sql); return Array.isArray(r) ? r[0] : r; }, db => db.close())],
    TypeORM: ['typeorm', async () => { await load('reflect-metadata').catch(() => 0); return orm('typeorm', async (t, url, c) => new t.DataSource({ type: { postgresql: 'postgres' }[c.database_kind] ?? c.database_kind, url }).initialize(), async (db, sql) => (await db.query(sql))[0], db => db.destroy()); }],
    Drizzle: ['drizzle-orm', async c => orm(c.database_kind === 'postgresql' ? 'drizzle-orm/node-postgres' : 'drizzle-orm/mysql2', async (d, url) => d.drizzle(url), async (db, sql) => { const { sql: raw } = await load('drizzle-orm'); const r = await db.execute(raw.raw(sql)); return (r.rows ?? r[0])[0]; }, db => db.$client.end())],
};
const FIELDS = { postgresql: ['code'], mysql: ['errno', 'code', 'sqlState'], mariadb: ['errno', 'code', 'sqlState'], sqlserver: ['number'], oracle: ['errorNum', 'code'], mongodb: ['code'] };

async function mongo(c) {
    const name = c.driver === 'Mongoose' ? 'mongoose' : 'mongodb', lib = await load(name);
    const client = name === 'mongoose' ? (await lib.connect(c.string)).connection.getClient() : await new lib.MongoClient(c.string).connect();
    const found = { version: version(name), database: client.db().databaseName, encrypted: false };
    await client.db().collection('am_items').deleteMany({});
    await client.db().collection('am_items').insertOne({ _id: 1 });
    await client.db().collection('am_items').insertOne({ _id: 1 }).catch(e => { found.error = picked(e, ['code']); });
    await (name === 'mongoose' ? lib.disconnect() : client.close());
    return found;
}

async function open(c, text, probe) {
    const [name, make] = DRIVERS[c.driver], opened = await (await make(c))(text, c);
    const [run, close] = opened;
    try {
        const found = { version: version(name), encrypted: yes(await run(IS_ENCRYPTED[c.database_kind])) };
        if (probe) await run(DUPLICATE).then(() => 0, e => { found.error = picked(e, FIELDS[c.database_kind]); });
        return found;
    } finally {
        await close()?.catch?.(() => 0);
    }
}

const words = e => String(e.errors?.[0]?.message || e.message || e.code || e).split('\n')[0].slice(0, 200);
const results = [];
for (const c of JSON.parse(fs.readFileSync(file, 'utf8')).filter(one => one.runner === 'node')) {
    const row = { id: c.id };
    try { Object.assign(row, c.database_kind === 'mongodb' ? await mongo(c) : await open(c, c.string, true), { ok: true }); } catch (e) { Object.assign(row, { ok: false, says: words(e) }); }
    if (c.tls) try { row.tls = (await open(c, c.tls, false)).encrypted; } catch (e) { row.tls_says = words(e) + (e.cause ? ' : ' + words(e.cause) : ''); }
    results.push(row);
}
fs.writeFileSync(out, JSON.stringify(results, null, 1));
process.exit(0);
