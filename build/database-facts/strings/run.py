"""Opens every connection string of cases.json for Python : python run.py <cases.json> <out.json> <runner>."""
import asyncio
import json
import sys
from importlib.metadata import version

IS_ENCRYPTED = {
    'postgresql': 'SELECT ssl FROM pg_stat_ssl WHERE pid = pg_backend_pid()', 'mysql': "SHOW SESSION STATUS LIKE 'Ssl_cipher'", 'mariadb': "SHOW SESSION STATUS LIKE 'Ssl_cipher'",
    'sqlserver': 'SELECT encrypt_option FROM sys.dm_exec_connections WHERE session_id = @@SPID', 'oracle': "SELECT SYS_CONTEXT('USERENV', 'NETWORK_PROTOCOL') FROM dual",
}
DUPLICATE = 'INSERT INTO am_items (id) VALUES (1)'


def yes(row):
    return row[-1] not in (False, 'FALSE', 'tcp', '', None)


def code_of(kind, error):
    error = getattr(error, 'orig', None) or error
    if kind == 'postgresql':
        return {name: getattr(error, name) for name in ('sqlstate', 'pgcode') if getattr(error, name, None)}
    if kind == 'oracle':
        return {'args[0].code': error.args[0].code, 'args[0].full_code': error.args[0].full_code}
    if hasattr(error, 'errno') and hasattr(error, 'sqlstate'):
        return {'errno': error.errno, 'sqlstate': error.sqlstate}
    return {'args[0]': error.args[0]}


def by_cursor(connection, kind, probe):
    cursor = connection.cursor()
    cursor.execute(IS_ENCRYPTED[kind])
    found = {'encrypted': yes(cursor.fetchone())}
    if probe:
        try:
            cursor.execute(DUPLICATE)
        except Exception as e:
            found['error'] = code_of(kind, e)
    connection.close()
    return found


async def by_asyncpg(url, probe):
    import asyncpg
    connection = await asyncpg.connect(url)
    found = {'version': version('asyncpg'), 'encrypted': await connection.fetchval(IS_ENCRYPTED['postgresql'])}
    if probe:
        try:
            await connection.execute(DUPLICATE)
        except Exception as e:
            found['error'] = {'sqlstate': e.sqlstate}
    await connection.close()
    return found


def open_one(c, text, probe):
    kind, driver = c['database_kind'], c['driver']
    if driver == 'asyncpg':
        return asyncio.run(by_asyncpg(text, probe))
    if driver == 'PyMongo':
        import pymongo
        db = pymongo.MongoClient(text).get_default_database()
        db.am_items.delete_many({})
        db.am_items.insert_one({'_id': 1})
        try:
            db.am_items.insert_one({'_id': 1})
        except Exception as e:
            return {'version': version('pymongo'), 'database': db.name, 'encrypted': False, 'error': {'code': e.code}}
    if driver == 'SQLAlchemy':
        import sqlalchemy
        with sqlalchemy.create_engine(text).connect() as connection:
            return {'version': version('sqlalchemy'), **by_cursor(connection.connection, kind, probe)}
    if driver == 'psycopg 3':
        import psycopg
        return {'version': version('psycopg'), **by_cursor(psycopg.connect(text), kind, probe)}
    if driver == 'psycopg2':
        import psycopg2
        return {'version': version('psycopg2-binary'), **by_cursor(psycopg2.connect(text), kind, probe)}
    if driver == 'MySQL Connector':
        import mysql.connector
        return {'version': version('mysql-connector-python'), **by_cursor(mysql.connector.connect(host=c['host'], port=c['port'], user=c['user'], password=c['password'], database=c['database']), kind, probe)}
    if driver == 'python-oracledb':
        import oracledb
        return {'version': version('oracledb'), **by_cursor(oracledb.connect(user=c['user'], password=c['password'], dsn=text), kind, probe)}
    import pyodbc
    return {'version': version('pyodbc'), **by_cursor(pyodbc.connect(text, timeout=10), kind, probe)}


results = []
with open(sys.argv[1], encoding='utf-8') as f:
    cases = [c for c in json.load(f) if c['runner'] == sys.argv[3]]
for c in cases:
    row = {'id': c['id']}
    try:
        row |= open_one(c, c['string'], True) | {'ok': True}
    except Exception as e:
        row |= {'ok': False, 'says': str(e).split('\n')[0][:200]}
    if c['tls']:
        try:
            row['tls'] = open_one(c, c['tls'], False)['encrypted']
        except Exception as e:
            row['tls_says'] = str(e).split('\n')[0][:200]
    results.append(row)
with open(sys.argv[2], 'w', encoding='utf-8') as f:
    json.dump(results, f, indent=1)
