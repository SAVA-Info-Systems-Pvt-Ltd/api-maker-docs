"""The six databases the facts are measured on, and how a value is written to and read from each of them as text.

A value has a family (a number, a text, a moment …) and a canonical text, so a value of Oracle and one of MySQL can be
compared. `Server.write` gives the SQL which puts such a text into a column, `Server.read` the SQL which reads it back.
"""
import decimal
import json
import os
import re
import struct
import xml.etree.ElementTree as ET
from decimal import Decimal

# 28 digits, the default, would round the values which are compared (DefaultContext : for the threads too)
decimal.getcontext().prec = decimal.DefaultContext.prec = 400

PORTS = {'mysql': 33917, 'mariadb': 33918, 'postgresql': 54917, 'sqlserver': 14917, 'oracle': 15917, 'mongodb': 27917}
PASSWORD = os.environ.get('AM_FACTS_PASSWORD', 'scratch')
SQLSERVER_PASSWORD = os.environ.get('AM_FACTS_SQLSERVER_PASSWORD', 'Scratch_2026x')
NAMES = {'mysql': 'MySQL', 'mariadb': 'MariaDB', 'postgresql': 'PostgreSQL', 'sqlserver': 'SQL Server', 'oracle': 'Oracle', 'mongodb': 'MongoDB'}


# ── The canonical text of a value ─────────────────────────────────────────────────────────────────────────────────

def number(text):
    text = str(text).strip().replace(',', '.')
    low = text.lower()
    if low in ('nan', 'inf', 'infinity', '-inf', '-infinity'):
        return {'nan': 'NaN', 'inf': 'Infinity', 'infinity': 'Infinity'}.get(low, '-Infinity')
    value = Decimal(text)
    return '0' if value == 0 else format(value.normalize(), 'f') if abs(value.adjusted()) < 60 else str(value.normalize())


def real(text, size=8):
    value = float(str(text).strip())
    if size == 4 and value == value and abs(value) != float('inf'):
        value = struct.unpack('f', struct.pack('f', value))[0]
        for digits in range(6, 10):         # the shortest text which is the same float of 4 bytes
            short = float(f'{value:.{digits}g}')
            if struct.unpack('f', struct.pack('f', short))[0] == value:
                value = short
                break
    return {'nan': 'NaN', 'inf': 'Infinity', '-inf': '-Infinity'}.get(repr(value), repr(value))


MOMENT = re.compile(r'^(-?\d{1,4}-\d\d-\d\d)(?:[T ]?(\d\d:\d\d:\d\d)(\.\d+)?)?\s*(Z|UTC|[+-]\d\d(?::?\d\d)?)?( BC)?$')


def moment(text):
    """2026-12-31 23:59:59.5+05:30 : no zeros at the end, the offset as +hh:mm."""
    found = MOMENT.match(str(text).strip())
    if not found:
        return str(text).strip()
    day, clock, part, zone, bc = found.groups()
    part = (part or '').rstrip('0').rstrip('.')
    if zone:
        zone = '+00:00' if zone in ('Z', 'UTC') else zone[:3] + ':' + (zone[3:].lstrip(':') or '00')
    return day + (f' {clock}{part}' if clock else '') + (zone or '') + (bc or '')


def clock(text):
    text = str(text).strip()
    found = re.match(r'^(-?\d+):(\d\d):(\d\d)(\.\d+)?(.*)$', text)
    if not found:
        return text
    hours, minutes, seconds, part, rest = found.groups()
    sign = '-' if hours.startswith('-') else ''
    return f'{sign}{int(hours.lstrip("-")):02d}:{minutes}:{seconds}{(part or "").rstrip("0").rstrip(".")}{rest}'


def document(text):
    """JSON without the spaces between its parts. Numbers keep their digits, and a key which is there twice stays twice."""
    value = json.loads(text, parse_float=lambda t: ('n', str(Decimal(t).normalize())), parse_int=lambda t: ('n', str(Decimal(t).normalize())), object_pairs_hook=lambda pairs: ('o', sorted(pairs, key=lambda p: p[0])))

    def write(v):
        if isinstance(v, tuple) and v[0] == 'n':
            d = Decimal(v[1])
            return format(d, 'f') if abs(d.adjusted()) < 60 else str(d)
        if isinstance(v, tuple):
            return '{' + ', '.join(f'{json.dumps(k, ensure_ascii=False)}: {write(x)}' for k, x in v[1]) + '}'
        if isinstance(v, list):
            return '[' + ', '.join(write(x) for x in v) + ']'
        return json.dumps(v, ensure_ascii=False)
    return write(value)


def markup(text):
    return ET.canonicalize(text, strip_text=True)


def shape(text):
    """WKT as every database can write it : no SRID, no spaces which say nothing, 1.0 as 1."""
    text = re.sub(r'^SRID=\d+;', '', text.strip()).upper()
    text = re.sub(r'-?\d+(?:\.\d+)?(?:E[+-]?\d+)?', lambda m: format(Decimal(m.group(0)).normalize(), 'f'), text)
    text = re.sub(r'\s*([(),])\s*', r'\1', text)
    return re.sub(r'MULTIPOINT\((?!\()(.*)\)$', lambda m: 'MULTIPOINT(' + ','.join(f'({p})' for p in m.group(1).split(',')) + ')', text)


def floats(text):
    return '[' + ','.join(real(x, 4) for x in json.loads(text)) + ']'


CANONICAL = {
    'number': number, 'float4': lambda t: real(t, 4), 'float8': real, 'moment': moment, 'datetime': moment, 'date': moment, 'time': clock,
    'json': document, 'xml': markup, 'shape': shape, 'vector': floats, 'uuid': lambda t: str(t).strip().lower(), 'bytes': lambda t: str(t).lower(),
    'bits': str, 'bool': str, 'text': str, 'seconds': number, 'months': number,
}


def canonical(family, text):
    return None if text is None else CANONICAL[family](text)


# ── The servers ───────────────────────────────────────────────────────────────────────────────────────────────────

class Server:
    key = ''

    def __init__(self):
        self.connection = self.connect()

    def run(self, sql, args=None):
        cursor = self.connection.cursor()
        try:
            cursor.execute(sql, args) if args is not None else cursor.execute(sql)
            return cursor.fetchall() if cursor.description else []
        finally:
            cursor.close()

    def drop(self, table):
        self.run(f'DROP TABLE IF EXISTS {table}')

    def store(self, table, family, text):
        """Puts one value into the column v of an empty table and reads it back, as canonical text."""
        self.run(f'DELETE FROM {table}')
        holder, value = self.write(family, text)
        self.run(f'INSERT INTO {table} (v) VALUES ({holder})', (value,))
        found = self.run(f'SELECT {self.read(family)} FROM {table}')[0][0]
        return canonical(family, self.back(family, found))

    def back(self, family, found):
        if family == 'bytes' and found is not None:
            return bytes(found).hex()
        return found


class MySql(Server):
    key = 'mysql'

    def connect(self):
        import pymysql
        c = pymysql.connect(host='127.0.0.1', port=PORTS[self.key], user='root', password=PASSWORD, autocommit=True, charset='utf8mb4', read_timeout=60)
        with c.cursor() as k:
            k.execute('CREATE DATABASE IF NOT EXISTS am_facts CHARACTER SET utf8mb4')
            k.execute('USE am_facts')
            k.execute("SET time_zone = '+00:00'")
        return c

    def write(self, family, text):
        if family == 'bytes':
            return 'UNHEX(%s)', text
        if family == 'bits':
            return 'CAST(CONV(%s, 2, 10) AS UNSIGNED)', text
        if family == 'shape':            # MariaDB reads MULTIPOINT(0 0,1 2) only
            return 'ST_GeomFromText(%s)', re.sub(r'(?<=[(,])\((-?[\d.]+ -?[\d.]+)\)', r'\1', text) if 'MULTIPOINT' in text else text
        if family == 'vector':
            return ('STRING_TO_VECTOR(%s)' if self.key == 'mysql' else 'VEC_FromText(%s)'), text
        if family == 'moment':
            if text.endswith('+00:00'):         # the session is in UTC
                return '%s', text[:-6]
            if self.key == 'mysql':
                return '%s', text
            zone = re.search(r'([+-]\d\d:\d\d)$', text)         # MariaDB reads no offset
            return (f"CONVERT_TZ(%s, '{zone.group(1)}', '+00:00')", text[:-6]) if zone else ('%s', text)
        return '%s', text

    def read(self, family):
        if family == 'float4':
            return 'CAST(CAST(v AS DOUBLE) AS CHAR)'
        if family == 'bits':
            return 'LPAD(BIN(v), 8, 0)'
        if family == 'shape':
            return 'ST_AsText(v)'
        if family == 'vector':
            return 'VECTOR_TO_STRING(v)' if self.key == 'mysql' else 'VEC_ToText(v)'
        if family == 'moment':
            return "CONCAT(CAST(v AS CHAR), '+00:00')"
        if family in ('text', 'bytes', 'json', 'xml'):
            return 'v'
        return 'CAST(v AS CHAR)'

    def stored_as(self, table):
        return self.run("SELECT column_type FROM information_schema.columns WHERE table_schema = 'am_facts' AND table_name = %s AND column_name = 'v'", (table,))[0][0]


class MariaDb(MySql):
    key = 'mariadb'


class PostgreSql(Server):
    key = 'postgresql'

    def connect(self):
        import psycopg
        c = psycopg.connect(f'postgresql://postgres:{PASSWORD}@127.0.0.1:{PORTS[self.key]}/postgres', autocommit=True)
        c.execute("SET timezone = 'UTC'")
        c.execute('SET client_min_messages = error')
        c.execute('CREATE SCHEMA IF NOT EXISTS am_facts')
        c.execute('SET search_path = am_facts, public')
        c.execute('CREATE EXTENSION IF NOT EXISTS vector')
        c.execute('CREATE EXTENSION IF NOT EXISTS postgis')
        c.execute("DO $$ BEGIN CREATE TYPE am_facts.color AS ENUM ('red', 'green', 'blue'); EXCEPTION WHEN duplicate_object THEN NULL; END $$")
        return c

    def write(self, family, text):
        if family == 'bytes':
            return "decode(%s, 'hex')", text
        if family == 'shape':
            return 'ST_GeomFromText(%s)', text
        if family == 'text' and '\x00' in text:            # libpq ends a text there : as bytes the server sees the whole value
            return "convert_from(decode(%s, 'hex'), 'UTF8')", text.encode().hex()
        return '%s', _Unknown(text)

    def read(self, family):
        # (v::text takes the spaces of a character(n) away, and gives an inet its /32)
        return {'bytes': 'v', 'shape': 'ST_AsText(v::geometry)', 'text': 'CASE WHEN v IS NOT NULL THEN concat(v) END'}.get(family, 'v::text')

    def back(self, family, found):
        if family == 'bool':
            return {'true': '1', 'false': '0'}.get(found, found)
        return super().back(family, found)

    def stored_as(self, table):
        return self.run("SELECT format_type(atttypid, atttypmod) FROM pg_attribute WHERE attrelid = %s::regclass AND attname = 'v'", (table,))[0][0]


class _Unknown(str):
    """A text PostgreSQL gives the type of the column, like a literal between quotes."""


def _register():
    import psycopg
    from psycopg.adapt import Dumper

    class Unknown(Dumper):
        oid = 0

        def dump(self, obj):
            return str(obj).encode()
    psycopg.adapters.register_dumper(_Unknown, Unknown)


class SqlServer(Server):
    key = 'sqlserver'

    def connect(self):
        import pymssql
        c = pymssql.connect(server='127.0.0.1', port=PORTS[self.key], user='sa', password=SQLSERVER_PASSWORD, autocommit=True, charset='UTF-8', timeout=60)
        k = c.cursor()
        k.execute("IF DB_ID('am_facts') IS NULL CREATE DATABASE am_facts")
        k.execute('USE am_facts')
        return c

    def write(self, family, text):
        if family == 'bytes':
            return 'CONVERT(varbinary(max), %s, 2)', text
        if family == 'shape':
            return 'geometry::STGeomFromText(%s, 0)', text
        if family == 'float8':
            return 'CAST(%s AS float)', text
        if family == 'text' and '\x00' in text:            # the driver writes the value into the statement, which would end there
            return 'CAST(CONVERT(varbinary(max), %s, 2) AS nvarchar(max))', text.encode('utf-16-le').hex()
        if family == 'number':
            return ('CAST(CAST(%s AS float) AS decimal(38,10))' if 'E' in text else '%s'), text
        return '%s', text

    def read(self, family):
        return {
            'bytes': 'CAST(v AS varbinary(max))', 'shape': 'v.STAsText()', 'float8': 'CONVERT(varchar(60), v, 3)', 'float4': 'CONVERT(varchar(60), v, 3)',
            'datetime': "CONVERT(varchar(40), v, 121)", 'moment': 'CONVERT(varchar(40), v, 121)', 'date': 'CONVERT(varchar(40), v, 23)', 'time': 'CONVERT(varchar(40), v, 121)',
            'number': 'CONVERT(varchar(60), v)', 'bool': 'CONVERT(varchar(5), v)', 'json': 'CAST(v AS nvarchar(max))', 'xml': 'CAST(v AS nvarchar(max))',
            'vector': 'CAST(v AS nvarchar(max))', 'uuid': 'CONVERT(varchar(40), v)',
        }.get(family, 'CAST(CAST(v AS nvarchar(max)) AS varbinary(max))')

    def back(self, family, found):
        return bytes(found).decode('utf-16-le') if family == 'text' and found is not None else super().back(family, found)

    def stored_as(self, table):
        name, length, precision, scale = self.run(
            "SELECT t.name, c.max_length, c.precision, c.scale FROM sys.columns c JOIN sys.types t ON t.user_type_id = c.user_type_id WHERE c.object_id = OBJECT_ID(%s) AND c.name = 'v'", (table,))[0]
        if name in ('decimal', 'numeric'):
            return f'{name}({precision},{scale})'
        if name in ('varchar', 'char', 'binary', 'varbinary', 'nvarchar', 'nchar'):
            return f"{name}({'max' if length == -1 else length // 2 if name.startswith('n') else length})"
        return f'{name}({scale})' if name in ('time', 'datetime2', 'datetimeoffset') else name


class Oracle(Server):
    key = 'oracle'

    def connect(self):
        import oracledb
        oracledb.defaults.fetch_lobs = False
        c = oracledb.connect(user='system', password=PASSWORD, dsn=f'127.0.0.1:{PORTS[self.key]}/FREEPDB1')
        k = c.cursor()
        k.execute("SELECT COUNT(*) FROM all_users WHERE username = 'AM_FACTS'")
        if not k.fetchone()[0]:
            k.execute(f'CREATE USER am_facts IDENTIFIED BY {PASSWORD} QUOTA UNLIMITED ON users')
            k.execute('GRANT CONNECT, RESOURCE, CREATE VIEW, CREATE TYPE TO am_facts')
        c.close()
        c = oracledb.connect(user='am_facts', password=PASSWORD, dsn=f'127.0.0.1:{PORTS[self.key]}/FREEPDB1')
        c.autocommit = True
        k = c.cursor()
        k.execute("ALTER SESSION SET TIME_ZONE = '+00:00'")
        k.execute("ALTER SESSION SET NLS_NUMERIC_CHARACTERS = '. '")
        return c

    def store(self, table, family, text):
        self.run(f'DELETE FROM {table}')
        holder, value = self.write(family, text)
        self.run(f'INSERT INTO {table} (v) VALUES ({holder})', [value])
        found = self.run(f'SELECT {self.read(family)} FROM {table} t')[0][0]
        return canonical(family, self.back(family, found))

    def write(self, family, text):
        zone = "FXYYYY-MM-DD HH24:MI:SS.FF9TZH:TZM"
        if family == 'bytes':
            return ':1', bytes.fromhex(text)
        if family == 'number':
            return ('TO_NUMBER(:1)', text) if text in ('NaN', 'Infinity', '-Infinity') else (':1', Decimal(text))
        if family in ('float4', 'float8'):
            return ('TO_BINARY_DOUBLE(:1)' if family == 'float8' else 'TO_BINARY_FLOAT(:1)'), text
        if family == 'bool':
            return 'TO_BOOLEAN(:1)', text
        if family in ('date', 'datetime') and text.endswith(' BC'):
            text = '-' + text[:-3]
        if family == 'date':
            return "TO_DATE(:1, 'SYYYY-MM-DD')", text
        if family == 'datetime':
            return "TO_TIMESTAMP(:1, 'SYYYY-MM-DD HH24:MI:SS.FF9')", text if ' ' in text else text + ' 00:00:00'
        if family == 'moment':
            return f"TO_TIMESTAMP_TZ(:1, '{zone[2:]}')", text
        if family == 'seconds':
            return "NUMTODSINTERVAL(:1, 'SECOND')", Decimal(text)
        if family == 'months':
            return "NUMTOYMINTERVAL(:1, 'MONTH')", Decimal(text)
        if family == 'vector':
            return 'TO_VECTOR(:1)', text
        if family == 'xml':
            return 'XMLTYPE(:1)', text
        if family == 'shape':
            return 'SDO_GEOMETRY(:1)', text
        return ':1', text

    def read(self, family):
        return {
            'number': "TO_CHAR(v, 'TM9')", 'float4': 'CAST(v AS BINARY_DOUBLE)', 'float8': 'CAST(v AS BINARY_DOUBLE)', 'bool': "CASE WHEN v THEN '1' WHEN NOT v THEN '0' END",
            'date': "TO_CHAR(v, 'SYYYY-MM-DD HH24:MI:SS')", 'datetime': "TO_CHAR(CAST(v AS TIMESTAMP(9)), 'SYYYY-MM-DD HH24:MI:SS.FF9')",
            'moment': "TO_CHAR(CAST(v AS TIMESTAMP(9) WITH TIME ZONE), 'YYYY-MM-DD HH24:MI:SS.FF9TZH:TZM')",
            'seconds': "TO_CHAR(EXTRACT(DAY FROM v) * 86400 + EXTRACT(HOUR FROM v) * 3600 + EXTRACT(MINUTE FROM v) * 60 + EXTRACT(SECOND FROM v), 'TM9')",
            'months': "TO_CHAR(EXTRACT(YEAR FROM v) * 12 + EXTRACT(MONTH FROM v), 'TM9')", 'vector': 'FROM_VECTOR(v RETURNING CLOB)', 'xml': 't.v.getClobVal()',
            'json': 'JSON_SERIALIZE(v RETURNING CLOB)', 'shape': 't.v.Get_WKT()',
        }.get(family, 'v')

    def back(self, family, found):
        if family in ('date', 'datetime') and found:
            found = found.strip()
            before = found.startswith('-')
            found = found.lstrip('-')
            return (found[:10] if family == 'date' and found.endswith(' 00:00:00') else found) + ' BC' * before
        return super().back(family, found)

    def stored_as(self, table):
        name, length, precision, scale, chars, used = self.run('SELECT data_type, data_length, data_precision, data_scale, char_length, char_used FROM user_tab_columns WHERE table_name = UPPER(:1)', [table])[0]
        if name == 'NUMBER':
            return f'NUMBER({precision if precision is not None else "*"},{scale})' if scale is not None else 'NUMBER'
        if name in ('VARCHAR2', 'CHAR'):
            return f"{name}({chars if used == 'C' else length} {'CHAR' if used == 'C' else 'BYTE'})"
        if name in ('NVARCHAR2', 'NCHAR'):
            return f'{name}({chars})'
        return f'{name}({length})' if name in ('RAW', 'UROWID') else f'{name}({precision})' if name == 'FLOAT' else name


class MongoDb(Server):
    """A field instead of a column : what a type of BSON gives back of a value."""
    key = 'mongodb'

    def connect(self):
        import pymongo
        from bson.codec_options import CodecOptions
        client = pymongo.MongoClient(f'mongodb://127.0.0.1:{PORTS[self.key]}/?directConnection=true', serverSelectionTimeoutMS=20000)
        return client.get_database('am_facts', codec_options=CodecOptions(tz_aware=True))

    def drop(self, table):
        self.connection[table].drop()

    def put(self, table, value):
        import bson
        at = self.connection[table]
        at.delete_many({})
        at.insert_one({'v': value})
        kind = at.aggregate([{'$project': {'k': {'$type': '$v'}}}]).next()['k']
        return at.find_one()['v'], kind


_register()


def open_server(key):
    return {'mysql': MySql, 'mariadb': MariaDb, 'postgresql': PostgreSql, 'sqlserver': SqlServer, 'oracle': Oracle, 'mongodb': MongoDb}[key]()


def version_of(key):
    server = open_server(key)
    if key == 'mongodb':
        return 'MongoDB ' + server.connection.client.server_info()['version']
    text = str(server.run({'oracle': 'SELECT version_full FROM product_component_version', 'sqlserver': "SELECT CONCAT('2025 (', CONVERT(varchar(40), SERVERPROPERTY('ProductVersion')), ')')"}.get(key, 'SELECT VERSION()'))[0][0])
    text = re.search(r'PostgreSQL ([\d.]+)', text).group(1) if key == 'postgresql' else text.split('-')[0]
    return f'{NAMES[key]} {text}'
