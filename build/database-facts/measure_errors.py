"""Brings about every error of errors_list.py on the six databases and keeps what they say : results/database_errors.json.

    python3 build/database-facts/measure_errors.py       (the servers of README.md have to run ; about half a minute)
"""
import datetime
import json
import os
import re
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor

import errors_list
import servers

RESULTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'results')
DB = 'shop'


# ── What an error of each driver holds ────────────────────────────────────────────────────────────────────────────

def _mysql_states():
    """PyMySQL leaves the SQLSTATE of the server out of its error : it is put back."""
    import pymysql
    from pymysql import connections, protocol
    raised = pymysql.err.raise_mysql_exception

    def with_state(data):
        try:
            raised(data)
        except Exception as e:
            e.sqlstate = data[4:9].decode() if data[3:4] == b'#' else ''
            raise
    protocol.err.raise_mysql_exception = connections.err.raise_mysql_exception = with_state


def facts(key, error):
    """{code, sqlstate, name, message} of an error."""
    if key == 'postgresql':
        import psycopg
        state = getattr(error, 'sqlstate', None)
        if state:
            return {'code': state, 'sqlstate': state, 'name': snake(psycopg.errors.lookup(state).__name__), 'message': error.diag.message_primary}
        said = error.args[0]                    # pg8000 : the fields of the answer
        return {'code': said['C'], 'sqlstate': said['C'], 'name': snake(psycopg.errors.lookup(said['C']).__name__), 'message': said['M']}
    if key in ('mysql', 'mariadb'):
        from mysql.connector import errorcode
        names = {number: name for name, number in vars(errorcode).items() if isinstance(number, int)}
        own = {1969: 'ER_STATEMENT_TIMEOUT', 1020: 'ER_CHECKREAD', 1292: 'ER_TRUNCATED_WRONG_VALUE', 4025: 'ER_CONSTRAINT_FAILED', 1927: 'ER_CONNECTION_KILLED', 4078: 'ER_ILLEGAL_PARAMETER_DATA_TYPES2_FOR_OPERATION'}       # MariaDB numbers some its own way
        number, message = error.args[0], str(error.args[1])
        return {'code': str(number), 'sqlstate': getattr(error, 'sqlstate', ''), 'name': (own.get(number) if key == 'mariadb' else None) or names.get(number, ''), 'message': message}
    if key == 'sqlserver' and type(error).__module__.startswith('pytds'):
        first = getattr(error, 'first', None) or {'msgno': error.msg_no, 'message': error.text}
        return {'code': str(first['msgno']), 'sqlstate': '', 'name': '', 'message': first['message']}
    if key == 'sqlserver':
        cause = error.__cause__ or error
        number, message = cause.args if len(cause.args) == 2 else error.args[:2] if len(error.args) > 1 else (error.args[0] if isinstance(error.args[0], tuple) else (0, str(error)))
        message = message.decode(errors='replace') if isinstance(message, bytes) else str(message)
        return {'code': str(number), 'sqlstate': '', 'name': '', 'message': message.split('DB-Lib error')[0].strip()}
    if key == 'oracle':
        text = str(error)
        code = getattr(error.args[0], 'full_code', '') if error.args else ''
        return {'code': code, 'sqlstate': '', 'name': '', 'message': re.sub(r'^\S+: ', '', re.sub(r'\s*Help: \S+', '', text).split('\n')[0]).strip()}
    details = getattr(error, 'details', None) or {}
    inner = (details.get('writeErrors') or [details])[0]
    code = getattr(error, 'code', None) or inner.get('code') or ''
    return {'code': str(code), 'sqlstate': '', 'name': inner.get('codeName') or details.get('codeName') or MONGO_NAMES.get(code, ''), 'message': inner.get('errmsg') or str(error).split(', full error')[0]}


MONGO_NAMES = {11000: 'DuplicateKey', 121: 'DocumentValidationFailure', 112: 'WriteConflict', 18: 'AuthenticationFailed', 50: 'MaxTimeMSExpired', 2: 'BadValue'}


# What is of this run only : the name of its user, its address, the numbers a server makes up
def tidy(text):
    for pattern, short in ((r'(?i)am_reader_\d+_\d+', 'app'), (r'192\.168\.\d+\.\d+|172\.\d+\.\d+\.\d+', '10.0.0.2'), (r'(UQ__\w+?__)[0-9A-F]{16}', r'\1…'), (r'SYS_C\d+', 'SYS_C…'), (r'UUID\("[^"]*"\)', 'UUID("…")'),
                           (r'Process ID \d+', 'Process ID …'), (r'CONNECTION_ID=[^)]*', 'CONNECTION_ID=…'), (r'\s+', ' ')):
        text = re.sub(pattern, short, str(text or ''))
    return text.strip()


def snake(name):
    return re.sub(r'(?<!^)(?=[A-Z])', '_', name).lower()


# ── A database with the two tables ────────────────────────────────────────────────────────────────────────────────

class Place:
    """One database : `open` gives a session in it, and the errors which need more than statements are its methods."""

    def __init__(self, key):
        self.key, self.count = key, 0
        self.admin = servers.open_server(key)
        self.open_sessions = []

    def run(self, session, *statements):
        found = None
        for sql in statements:
            cursor = session.cursor()
            try:
                cursor.execute(sql)
                found = cursor.fetchall() if cursor.description else None
            finally:
                try:
                    cursor.close()
                except Exception:
                    pass
        return found

    def login(self, user, password, database):
        """The first connection of a session, by a driver which tells the code of a refused one (libpq and DB-Lib keep it for themselves)."""
        if self.key == 'postgresql':
            import pg8000.dbapi
            pg8000.dbapi.connect(host='127.0.0.1', port=servers.PORTS[self.key], user=user, password=password, database=database).close()
        elif self.key == 'sqlserver':
            import pytds
            from pytds.tds_session import _TdsSession
            said, process = [], _TdsSession.process_msg

            def listen(session, marker):
                process(session, marker)
                said.extend(m for m in session.messages if m['severity'] > 10 and m not in said)
            _TdsSession.process_msg = listen
            try:
                pytds.connect(dsn='127.0.0.1', port=servers.PORTS[self.key], user=user, password=password, database=database, login_timeout=10).close()
            except pytds.Error as e:
                e.first = said[0] if said else None         # SQL Server says why, then « login failed » : the first one counts
                raise
            finally:
                _TdsSession.process_msg = process

    def open(self, user=None, password=None, database=DB, autocommit=True):
        key, port = self.key, servers.PORTS[self.key]
        if user or database != DB:
            self.login(user or {'postgresql': 'postgres', 'sqlserver': 'sa'}.get(key), password or (servers.SQLSERVER_PASSWORD if key == 'sqlserver' else servers.PASSWORD), database)
        if key in ('mysql', 'mariadb'):
            import pymysql
            session = pymysql.connect(host='127.0.0.1', port=port, user=user or 'root', password=password or servers.PASSWORD, database=database, autocommit=autocommit, charset='utf8mb4', read_timeout=30)
        elif key == 'postgresql':
            import psycopg
            session = psycopg.connect(host='127.0.0.1', port=port, user=user or 'postgres', password=password or servers.PASSWORD, dbname=database, autocommit=True)
        elif key == 'sqlserver':
            import pymssql
            session = pymssql.connect(server='127.0.0.1', port=port, user=user or 'sa', password=password or servers.SQLSERVER_PASSWORD, database=database, autocommit=autocommit, charset='UTF-8', timeout=30, login_timeout=10)
        else:
            import oracledb
            session = oracledb.connect(user=user or DB, password=password or servers.PASSWORD, dsn=f'127.0.0.1:{port}/{"FREEPDB1" if database == DB else database}')
            session.autocommit = autocommit
        self.open_sessions.append(session)
        return session

    def fresh(self):
        """The two tables with their three rows."""
        run = self.admin.run
        if self.key == 'oracle':
            for name in ('ORDERS', 'CUSTOMERS'):
                try:
                    run(f'DROP TABLE {DB}.{name} CASCADE CONSTRAINTS PURGE')
                except Exception:
                    pass
        elif self.key == 'postgresql':
            run(f'DROP DATABASE IF EXISTS {DB} WITH (FORCE)')
            run(f'CREATE DATABASE {DB}')
        elif self.key == 'sqlserver':
            run('USE master')
            run(f"IF DB_ID('{DB}') IS NOT NULL BEGIN ALTER DATABASE {DB} SET SINGLE_USER WITH ROLLBACK IMMEDIATE; DROP DATABASE {DB} END")
            run(f'CREATE DATABASE {DB}')
            run(f'ALTER DATABASE {DB} SET ALLOW_SNAPSHOT_ISOLATION ON')
        else:
            run(f'DROP DATABASE IF EXISTS {DB}')
            run(f'CREATE DATABASE {DB}')
        session = self.open()
        self.run(session, *errors_list.TABLES[self.key], *errors_list.ROWS)
        session.close()

    def close_all(self):
        for session in self.open_sessions:
            try:
                session.rollback()
            except Exception:
                pass
            try:
                session.close()
            except Exception:
                pass
        self.open_sessions = []

    # A second session in the way of the first
    begin = property(lambda self: {'mysql': ['START TRANSACTION'], 'mariadb': ['START TRANSACTION'], 'postgresql': ['BEGIN'], 'sqlserver': ['BEGIN TRANSACTION'], 'oracle': []}[self.key])

    def change(self, row):
        self.changes = getattr(self, 'changes', 0) + 1          # another value each time : a row which stays the same is no change
        return f"UPDATE customers SET name = 'x{self.changes}' WHERE id = {row}"

    def deadlock(self):
        one, two = self.open(autocommit=False), self.open(autocommit=False)
        if self.key in ('mysql', 'mariadb', 'postgresql', 'sqlserver'):
            self.run(one, *self.begin)
            self.run(two, *self.begin)
        self.run(one, self.change(1))
        self.run(two, self.change(2))
        met = []

        def cross(session, row):
            try:
                self.run(session, self.change(row))
                session.commit() if self.key != 'postgresql' else self.run(session, 'COMMIT')
            except Exception as e:
                met.append(e)
                try:
                    session.rollback()
                except Exception:
                    pass
        first = threading.Thread(target=cross, args=(one, 2))
        first.start()
        time.sleep(0.5)
        cross(two, 1)
        first.join(30)
        raise met[0]

    def held(self):
        """Row 1, changed in a transaction which stays open."""
        one = self.open(autocommit=False)
        self.run(one, *self.begin, self.change(1))
        return self.open(autocommit=False)

    def lock_timeout(self):
        two = self.held()
        self.run(two, *{'mysql': ['SET SESSION innodb_lock_wait_timeout = 1'], 'mariadb': ['SET SESSION innodb_lock_wait_timeout = 1'], 'postgresql': ["SET lock_timeout = '300ms'"], 'sqlserver': ['SET LOCK_TIMEOUT 300'], 'oracle': ['ALTER SESSION SET DDL_LOCK_TIMEOUT = 0']}[self.key])
        self.run(two, 'SELECT * FROM customers WHERE id = 1 FOR UPDATE WAIT 1' if self.key == 'oracle' else self.change(1))

    def nowait(self):
        two = self.held()
        self.run(two, 'SELECT * FROM customers WITH (UPDLOCK, NOWAIT) WHERE id = 1' if self.key == 'sqlserver' else 'SELECT * FROM customers WHERE id = 1 FOR UPDATE NOWAIT')

    def serialization(self):
        one, two = self.open(autocommit=self.key == 'sqlserver'), self.open()
        level = {'mariadb': ['SET SESSION innodb_snapshot_isolation = ON', 'SET TRANSACTION ISOLATION LEVEL REPEATABLE READ', 'START TRANSACTION'], 'postgresql': ['BEGIN ISOLATION LEVEL REPEATABLE READ'],
                 'sqlserver': ['SET TRANSACTION ISOLATION LEVEL SNAPSHOT', 'BEGIN TRANSACTION'], 'oracle': ['SET TRANSACTION ISOLATION LEVEL SERIALIZABLE']}[self.key]
        self.run(one, *level, 'SELECT * FROM customers')
        self.run(two, self.change(1))
        self.run(one, self.change(1))

    def read_only(self):
        self.run(self.open(autocommit=False), 'SET TRANSACTION READ ONLY', 'DELETE FROM orders')

    def aborted(self):
        one = self.open(autocommit=False)
        if self.key == 'sqlserver':
            self.run(one, "SET XACT_ABORT ON; BEGIN TRANSACTION; BEGIN TRY SELECT 1/0 END TRY BEGIN CATCH UPDATE customers SET name = 'x' WHERE id = 1 END CATCH")
        self.run(one, 'BEGIN')
        try:
            self.run(one, 'SELECT 1/0')
        except Exception:
            pass
        self.run(one, 'SELECT 1')

    def user(self, *more):
        """A user who may connect and nothing else. Another one each time : a pool of the server may still hold the last."""
        self.count += 1
        name = f'am_reader_{os.getpid() % 1000}_{self.count}'
        password = 'Reader_2026x'
        run = self.admin.run
        if self.key in ('mysql', 'mariadb'):
            run(f"CREATE USER '{name}'@'%' IDENTIFIED BY '{password}' {' '.join(more)}")
        elif self.key == 'postgresql':
            run(f"CREATE ROLE {name} LOGIN PASSWORD '{password}' {' '.join(more)}")
        elif self.key == 'sqlserver':
            run('USE master')
            run(f"CREATE LOGIN {name} WITH PASSWORD = '{password}'")
        else:
            run(f'CREATE USER {name} IDENTIFIED BY {password} {" ".join(more)}')
            run(f'GRANT CREATE SESSION TO {name}')
        return name, password

    def leave(self, name):
        for sql in {'mysql': [f"DROP USER '{name}'@'%'"], 'mariadb': [f"DROP USER '{name}'@'%'"], 'postgresql': [f'DROP ROLE {name}'], 'sqlserver': [f'DROP LOGIN {name}'], 'oracle': [f'DROP USER {name} CASCADE']}[self.key]:
            try:
                self.admin.run(sql)
            except Exception:
                pass

    def wrong_password(self):
        name, _ = self.user()
        self.open(name, 'not-the-password', {'mysql': None, 'mariadb': None, 'postgresql': 'postgres', 'sqlserver': 'master', 'oracle': 'FREEPDB1'}[self.key])

    def no_right(self):
        name, password = self.user()
        run = self.admin.run
        if self.key in ('mysql', 'mariadb'):
            run(f"GRANT SELECT ON {DB}.orders TO '{name}'@'%'")
        elif self.key == 'sqlserver':
            run(f'USE {DB}')
            run(f'CREATE USER {name} FOR LOGIN {name}')
            run('USE master')
        elif self.key == 'oracle':
            run(f'GRANT SELECT ON {DB}.orders TO {name}')
        self.run(self.open(name, password), f'SELECT * FROM {DB + "." if self.key == "oracle" else ""}customers')

    def no_database_right(self):
        name, password = self.user()
        if self.key == 'postgresql':
            self.admin.run(f'REVOKE CONNECT ON DATABASE {DB} FROM PUBLIC')
        self.open(name, password)

    def unknown_database(self):
        self.open(database='no_such_database')

    def too_many(self):
        if self.key in ('mysql', 'mariadb'):            # the whole server, for a moment
            before = self.admin.run('SELECT @@max_connections')[0][0]
            self.admin.run(f'SET GLOBAL max_connections = {1 if self.key == "mysql" else 10}')
            name, password = self.user()
            try:
                for _ in range(15):
                    self.open(name, password, None)
            finally:
                self.admin.run(f'SET GLOBAL max_connections = {before}')
            return
        limit = {'postgresql': 'CONNECTION LIMIT 1', 'oracle': 'PROFILE am_one'}[self.key]
        if self.key == 'oracle':
            for sql in ('ALTER SYSTEM SET RESOURCE_LIMIT = TRUE', 'CREATE PROFILE am_one LIMIT SESSIONS_PER_USER 1'):
                try:
                    self.admin.run(sql)
                except Exception:
                    pass
        name, password = self.user(limit)
        at = {'postgresql': 'postgres', 'oracle': DB}[self.key]
        self.open(name, password, at)
        self.open(name, password, at)

    def ended(self):
        one = self.open()
        if self.key == 'oracle':
            sid, serial = self.admin.run("SELECT sid, serial# FROM v$session WHERE username = 'SHOP' ORDER BY logon_time DESC FETCH FIRST 1 ROWS ONLY")[0]
            self.admin.run(f"ALTER SYSTEM KILL SESSION '{sid},{serial}' IMMEDIATE")
        else:
            number = self.run(one, {'postgresql': 'SELECT pg_backend_pid()', 'sqlserver': 'SELECT @@SPID'}.get(self.key, 'SELECT CONNECTION_ID()'))[0][0]
            self.admin.run({'postgresql': f'SELECT pg_terminate_backend({number})', 'sqlserver': f'KILL {number}'}.get(self.key, f'KILL {number}'))
        time.sleep(0.3)
        self.run(one, 'SELECT 1 FROM dual' if self.key == 'oracle' else 'SELECT 1')


class MongoPlace:
    key = 'mongodb'

    def __init__(self):
        import pymongo
        self.client = pymongo.MongoClient(f'mongodb://127.0.0.1:{servers.PORTS["mongodb"]}/?directConnection=true', serverSelectionTimeoutMS=10000)
        self.db = self.client[DB]

    def fresh(self):
        self.client.drop_database(DB)
        self.db.create_collection('customers', validator={'$jsonSchema': {'required': ['name'], 'properties': {'name': {'bsonType': 'string'}, 'age': {'minimum': 1}}}})
        self.db.customers.create_index('email', unique=True)
        self.db.customers.insert_many([{'_id': 1, 'email': 'ana@example.com', 'name': 'Ana'}, {'_id': 2, 'email': 'ben@example.com', 'name': 'Ben'}])
        self.db.create_collection('orders')

    def close_all(self):
        pass

    def duplicate(self):
        self.example = "db.customers.insertOne({ email: 'ana@example.com', name: 'Eva' })"
        self.db.customers.insert_one({'email': 'ana@example.com', 'name': 'Eva'})

    def validator(self):
        self.example = "db.customers.insertOne({ email: 'eva@example.com', name: null })   // name is required by a $jsonSchema"
        self.db.customers.insert_one({'email': 'eva@example.com', 'name': None})

    def validator_check(self):
        self.example = "db.customers.insertOne({ email: 'eva@example.com', name: 'Eva', age: -1 })   // the $jsonSchema says minimum : 1"
        self.db.customers.insert_one({'email': 'eva@example.com', 'name': 'Eva', 'age': -1})

    def division(self):
        self.example = 'db.customers.aggregate([{ $project: { x: { $divide: [1, 0] } } }])'
        list(self.db.customers.aggregate([{'$project': {'x': {'$divide': [1, 0]}}}]))

    def unknown_operator(self):
        self.example = 'db.customers.find({ age: { $greater: 5 } })'
        list(self.db.customers.find({'age': {'$greater': 5}}))

    def collection_exists(self):
        self.example = "db.createCollection('customers')"
        self.db.command('create', 'customers')

    def index_exists(self):
        self.example = "db.customers.createIndex({ name: 1 }, { name: 'email_1' })"
        self.db.customers.create_index('name', name='email_1')

    def write_conflict(self):
        self.example = 'two transactions which update the same document'
        with self.client.start_session() as one, self.client.start_session() as two:
            one.start_transaction()
            two.start_transaction()
            self.db.customers.update_one({'_id': 1}, {'$set': {'name': 'x'}}, session=one)
            try:
                self.db.customers.update_one({'_id': 1}, {'$set': {'name': 'y'}}, session=two)
            finally:
                one.abort_transaction()

    def timeout(self):
        self.example = "db.customers.find({ $where: 'sleep(500) || true' }).maxTimeMS(50)"
        list(self.db.customers.find({'$where': 'sleep(500) || true'}).max_time_ms(50))

    def wrong_password(self):
        import pymongo
        self.example = 'a connection string with another password'
        pymongo.MongoClient(f'mongodb://nobody:wrong@127.0.0.1:{servers.PORTS["mongodb"]}/?directConnection=true', serverSelectionTimeoutMS=10000).admin.command('ping')


EXAMPLES = {
    'deadlock': 'two transactions, each changes the row the other one changed', 'lock_timeout': 'an UPDATE of a row which an open transaction changed', 'nowait': 'SELECT … FOR UPDATE NOWAIT of a row which an open transaction changed',
    'serialization': 'an UPDATE of a row which another transaction changed after this one read it', 'read_only': 'SET TRANSACTION READ ONLY, then DELETE FROM orders', 'aborted': 'any statement after one which failed, before ROLLBACK', 'wrong_password': 'a connection with another password',
    'no_right': 'SELECT * FROM customers, by a user without the right', 'no_database_right': 'a connection to a database of others', 'unknown_database': 'a connection to a database which is not there',
    'too_many': 'one connection more than the limit', 'ended': 'a statement after the server closed the session',
}


def measure(key):
    place = MongoPlace() if key == 'mongodb' else Place(key)
    if key == 'oracle':
        import oracledb
        place.admin.connection.close()
        place.admin.connection = oracledb.connect(user='system', password=servers.PASSWORD, dsn=f'127.0.0.1:{servers.PORTS[key]}/FREEPDB1')
        place.admin.connection.autocommit = True
        if not place.admin.run("SELECT COUNT(*) FROM all_users WHERE username = 'SHOP'")[0][0]:
            place.admin.run(f'CREATE USER {DB} IDENTIFIED BY {servers.PASSWORD} QUOTA UNLIMITED ON users')
            place.admin.run(f'GRANT CONNECT, RESOURCE TO {DB}')
    rows, begun = [], time.time()
    place.fresh()                   # once : a statement which fails leaves the tables as they are
    for error, group, title, again, http, todo, ways in errors_list.ERRORS:
        way = ways.get(key)
        if not way:
            continue
        example = way[-1] if isinstance(way, list) else getattr(place, 'example', '') or EXAMPLES.get(way, '')
        try:
            if isinstance(way, list):
                place.run(place.open(), *way)
            else:
                getattr(place, way)()
            print(f'{key} : {error} brought no error', file=sys.stderr)
            continue
        except Exception as e:
            if type(e).__module__ in ('builtins', '__main__', 'json'):
                print(f'{key} : {error} : {type(e).__name__} {e}', file=sys.stderr)
                continue
            found = facts(key, e)
            example = getattr(place, 'example', '') if key == 'mongodb' else example
        finally:
            place.close_all()
        rows.append({'error': error, 'database': key, **{k: tidy(v) for k, v in found.items()}, 'example': example})
    if key != 'mongodb':
        for i in range(place.count):
            place.leave(f'am_reader_{os.getpid() % 1000}_{i + 1}')
    print(f'{servers.NAMES[key]} : {len(rows)} errors, {time.time() - begun:.0f} s', file=sys.stderr)
    return rows


def main():
    _mysql_states()
    if os.environ.get('AM_FACTS_ORACLE_CLIENT'):            # with the client of Oracle a broken connection has a code of Oracle, not of the driver
        import oracledb
        oracledb.init_oracle_client(os.environ['AM_FACTS_ORACLE_CLIENT'])
    keys = sys.argv[1:] or list(servers.PORTS)
    with ThreadPoolExecutor(6) as pool:
        rows = [row for part in pool.map(measure, keys) for row in part]
    if sys.argv[1:]:
        print(json.dumps(rows, ensure_ascii=False, indent=1))
        return
    order = [entry[0] for entry in errors_list.ERRORS]
    rows.sort(key=lambda r: (order.index(r['error']), keys.index(r['database'])))
    os.makedirs(RESULTS, exist_ok=True)
    out = {'measured': datetime.date.today().isoformat(), 'versions': {key: servers.version_of(key) for key in keys}}
    with open(os.path.join(RESULTS, 'database_errors.json'), 'w', encoding='utf-8') as f:
        f.write(json.dumps(out, ensure_ascii=False, indent=1)[:-2] + ',\n "rows": [\n' + ',\n'.join('  ' + json.dumps(row, ensure_ascii=False) for row in rows) + '\n ]\n}\n')
    print(len(rows), 'errors')


if __name__ == '__main__':
    main()
