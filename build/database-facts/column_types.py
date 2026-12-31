"""The column types of six databases, and the type each one becomes on the other five.

types.json says what each type is, the list the table designer of API Maker offers. SAMPLES gives each type a column to make and the values to try : the first list holds ordinary values and the
edges of the type, the second what often goes wrong in a move. TARGETS says what a kind of value becomes on each database.
"""
import json
import os

SQL = ['mysql', 'mariadb', 'postgresql', 'sqlserver', 'oracle']
ALL = SQL + ['mongodb']

EMOJI = '😀' * 40
TEXTS = ['', 'ab  ', EMOJI, 'a\x00b']
LONG = 'Grüße, 你好 ' * 900                                   # more than 4,000 characters, more than 8,000 bytes
DOC, DOCS = ['{"a": 1, "b": [true, null, "x"]}'], ['{"a": 1, "a": 2}', '{"n": 12345678901234567890123}', '"text"']
MOMENTS = ['2026-12-31 23:59:59.123456+00:00', '1970-01-02 00:00:00+00:00']
UUID = ['0f8fad5b-d9cb-469f-a165-70867728950e']
POINT, LINE, AREA = 'POINT(1 2.5)', 'LINESTRING(0 0,1 1,2 1)', 'POLYGON((0 0,4 0,4 3,0 0))'
SHAPES = {'GEOMETRY': POINT, 'POINT': POINT, 'LINESTRING': LINE, 'POLYGON': AREA, 'MULTIPOINT': 'MULTIPOINT((0 0),(1 2))', 'MULTILINESTRING': 'MULTILINESTRING((0 0,1 1),(2 2,3 3))',
          'MULTIPOLYGON': 'MULTIPOLYGON(((0 0,4 0,4 3,0 0)),((9 9,10 9,10 10,9 9)))', 'GEOMETRYCOLLECTION': 'GEOMETRYCOLLECTION(POINT(1 2),LINESTRING(0 0,1 1))'}


def _mysql(json_kind):
    """name : (the column, the family of its values, ordinary values, values to watch, what it is)."""
    whole = {'TINYINT': (8, 'int1'), 'SMALLINT': (16, 'int2'), 'MEDIUMINT': (24, 'int3'), 'INT': (32, 'int4'), 'BIGINT': (64, 'int8')}
    found = {}
    for name, (bits, kind) in whole.items():
        found[name] = (name, 'number', [str(-2 ** (bits - 1)), str(2 ** (bits - 1) - 1)], [], kind)
        found[f'{name} UNSIGNED'] = (f'{name} UNSIGNED', 'number', ['0', str(2 ** bits - 1)], [], kind + 'u')
    found |= {
        'BIT(n)': ('BIT(8)', 'bits', ['10100101', '00000001'], [], 'bits'),
        'BOOLEAN': ('BOOLEAN', 'number', ['0', '1'], ['2'], 'mybool'),
        'DECIMAL(p,s)': ('DECIMAL(30,4)', 'number', ['12345678901234567890123456.7891', '-0.0001'], [], 'decimal'),
        'FLOAT': ('FLOAT', 'float4', ['0.1', '-3.4028233e38', '1.1754944e-38'], [], 'float4'),
        'DOUBLE': ('DOUBLE', 'float8', ['0.1', '1.7976931348623157e308', '2.2250738585072014e-308'], [], 'float8'),
        'DATE': ('DATE', 'date', ['1000-01-01', '9999-12-31'], ['0000-00-00', '2026-00-00'], 'date'),
        'DATETIME(p)': ('DATETIME(6)', 'datetime', ['1000-01-01 00:00:00', '9999-12-31 23:59:59.499999', '2026-12-31 23:59:59.123456'], ['0000-00-00 00:00:00'], 'datetime'),
        'TIMESTAMP(p)': ('TIMESTAMP(6)', 'moment', MOMENTS, [], 'mytimestamp'),
        'TIME(p)': ('TIME(6)', 'time', ['23:59:59.123456', '00:00:00'], ['838:59:59', '-01:00:00'], 'time'),
        'YEAR': ('YEAR', 'number', ['1901', '2155'], [], 'year'),
        'CHAR(n)': ('CHAR(40)', 'text', ['Grüße 你好'], TEXTS, 'char'),
        'VARCHAR(n)': ('VARCHAR(40)', 'text', ['Grüße 你好'], TEXTS, 'varchar'),
        'TINYTEXT': ('TINYTEXT', 'text', ['Grüße 你好'], TEXTS, 'tinytext'),
        'TEXT': ('TEXT', 'text', [LONG], TEXTS, 'text'), 'MEDIUMTEXT': ('MEDIUMTEXT', 'text', [LONG], TEXTS, 'text'), 'LONGTEXT': ('LONGTEXT', 'text', [LONG], TEXTS, 'text'),
        'ENUM(…)': ("ENUM('red','green','blue')", 'text', ['red', 'blue'], [''], 'enum'),
        'SET(…)': ("SET('red','green','blue')", 'text', ['red,blue'], [''], 'set'),
        'BINARY(n)': ('BINARY(16)', 'bytes', ['00ff' * 8], ['00ff'], 'binary'), 'VARBINARY(n)': ('VARBINARY(16)', 'bytes', ['00ff' * 8, '00ff'], [''], 'varbinary'),
        'TINYBLOB': ('TINYBLOB', 'bytes', ['00ff'], [''], 'blob'), 'BLOB': ('BLOB', 'bytes', ['00ff' * 9000], [''], 'blob'),
        'MEDIUMBLOB': ('MEDIUMBLOB', 'bytes', ['00ff' * 9000], [''], 'blob'), 'LONGBLOB': ('LONGBLOB', 'bytes', ['00ff' * 9000], [''], 'blob'),
        'JSON': ('JSON', 'json', DOC, DOCS, json_kind), 'VECTOR(n)': ('VECTOR(3)', 'vector', ['[0.12, 0.5, -0.33]'], [], 'vector'),
    }
    return found | {name: (name, 'shape', [wkt], [], 'shape') for name, wkt in SHAPES.items()}


SAMPLES = {
    'mysql': _mysql('json'),
    'mariadb': _mysql('jsontext') | {
        'UUID': ('UUID', 'uuid', UUID, [], 'uuid'), 'INET4': ('INET4', 'text', ['192.168.0.1'], [], 'inet'), 'INET6': ('INET6', 'text', ['2001:db8::1'], [], 'inet'),
    },
    'postgresql': {
        'smallint': ('smallint', 'number', ['-32768', '32767'], [], 'int2'), 'integer': ('integer', 'number', ['-2147483648', '2147483647'], [], 'int4'),
        'bigint': ('bigint', 'number', ['-9223372036854775808', '9223372036854775807'], [], 'int8'),
        'smallserial': ('smallserial', 'number', ['1', '32767'], [], 'serial2'), 'serial': ('serial', 'number', ['1', '2147483647'], [], 'serial4'), 'bigserial': ('bigserial', 'number', ['1', '9223372036854775807'], [], 'serial8'),
        'numeric(p,s)': ('numeric(30,4)', 'number', ['12345678901234567890123456.7891', '-0.0001'], ['NaN'], 'decimal'),
        'numeric': ('numeric', 'number', ['1234567890.123456789'], ['1' * 45, '0.' + '1' * 40, 'NaN', 'Infinity'], 'anynumber'),
        'money': ('money', 'money', ['92233720368547758.07', '-0.01'], [], 'pgmoney'),
        'real': ('real', 'float4', ['0.1', '-3.4028233e38'], ['NaN', 'Infinity'], 'float4'), 'double precision': ('double precision', 'float8', ['0.1', '1.7976931348623157e308'], ['NaN', 'Infinity'], 'float8'),
        'boolean': ('boolean', 'bool', ['1', '0'], [], 'bool'),
        'character varying(n)': ('character varying(40)', 'text', ['Grüße 你好'], TEXTS, 'varchar'), 'character(n)': ('character(40)', 'text', ['Grüße 你好'.ljust(40)], [EMOJI], 'char'),
        'text': ('text', 'text', [LONG], TEXTS, 'text'), 'bytea': ('bytea', 'bytes', ['00ff' * 9000], [''], 'blob'),
        'bit(n)': ('bit(8)', 'bits', ['10100101', '00000001'], [], 'bits'), 'bit varying(n)': ('bit varying(8)', 'bits', ['101', '10100101'], [], 'varbits'),
        'date': ('date', 'date', ['0001-01-01', '9999-12-31'], ['infinity', '0044-03-15 BC'], 'date'), 'time(p)': ('time', 'time', ['23:59:59.123456', '00:00:00'], ['24:00:00'], 'time'),
        'time(p) with time zone': ('time with time zone', 'time', ['23:59:59.123456+05:30'], [], 'timetz'),
        'timestamp(p)': ('timestamp', 'datetime', ['0001-01-01 00:00:00', '9999-12-31 23:59:59.499999', '2026-12-31 23:59:59.123456'], ['infinity', '0044-03-15 12:00:00 BC'], 'datetime'),
        'timestamp(p) with time zone': ('timestamp with time zone', 'moment', MOMENTS + ['2100-01-01 00:00:00+00:00'], ['infinity'], 'moment'),
        'interval': ('interval', 'text', ['3 days 04:05:06.5'], ['1 year 2 mons 3 days'], 'interval'),
        'json': ('json', 'json', DOC, DOCS, 'json'), 'jsonb': ('jsonb', 'json', DOC, DOCS[1:], 'json'), 'xml': ('xml', 'xml', ['<a x="1"><b>é</b></a>'], [], 'xml'),
        'uuid': ('uuid', 'uuid', UUID, [], 'uuid'), 'inet': ('inet', 'text', ['192.168.0.1', '10.1.2.3/8', '2001:db8::1'], [], 'inet'), 'cidr': ('cidr', 'text', ['10.0.0.0/8', '2001:db8::/32'], [], 'cidr'),
        'macaddr': ('macaddr', 'text', ['08:00:2b:01:02:03'], [], 'mac'), 'macaddr8': ('macaddr8', 'text', ['08:00:2b:01:02:03:04:05'], [], 'mac'),
        'point': ('point', 'text', ['(1,2.5)'], [], 'pgpoint'), 'line': ('line', 'text', ['{1,-1,0}'], [], 'pgline'), 'lseg': ('lseg', 'text', ['[(0,0),(1,1)]'], [], 'pglseg'), 'box': ('box', 'text', ['(4,3),(0,0)'], [], 'pgbox'),
        'path': ('path', 'text', ['[(0,0),(1,1),(2,1)]'], [], 'pgpath'), 'polygon': ('polygon', 'text', ['((0,0),(4,0),(4,3))'], [], 'pgpolygon'), 'circle': ('circle', 'text', ['<(1,2),3>'], [], 'pgcircle'),
        'int4range': ('int4range', 'text', ['[1,10)'], [], 'range'), 'int8range': ('int8range', 'text', ['[1,10)'], [], 'range'), 'numrange': ('numrange', 'text', ['[1.5,2.5)'], [], 'range'),
        'tsrange': ('tsrange', 'text', ['["2026-01-01 00:00:00","2026-02-01 00:00:00")'], [], 'range'), 'tstzrange': ('tstzrange', 'text', ['["2026-01-01 00:00:00+00","2026-02-01 00:00:00+00")'], [], 'range'),
        'daterange': ('daterange', 'text', ['[2026-01-01,2026-02-01)'], [], 'range'),
        'int4multirange': ('int4multirange', 'text', ['{[1,3),[5,8)}'], [], 'multirange'), 'int8multirange': ('int8multirange', 'text', ['{[1,3),[5,8)}'], [], 'multirange'), 'nummultirange': ('nummultirange', 'text', ['{[1.5,2.5)}'], [], 'multirange'),
        'tsmultirange': ('tsmultirange', 'text', ['{["2026-01-01 00:00:00","2026-02-01 00:00:00")}'], [], 'multirange'), 'tstzmultirange': ('tstzmultirange', 'text', ['{["2026-01-01 00:00:00+00","2026-02-01 00:00:00+00")}'], [], 'multirange'),
        'datemultirange': ('datemultirange', 'text', ['{[2026-01-01,2026-02-01)}'], [], 'multirange'),
        'tsvector': ('tsvector', 'text', ["'cat':3 'fat':2"], [], 'search'), 'tsquery': ('tsquery', 'text', ["'fat' & 'cat'"], [], 'search'),
        'pg_lsn': ('pg_lsn', 'text', ['16/B374D848'], [], 'internal'), 'pg_snapshot': ('pg_snapshot', 'text', ['10:20:10,14,15'], [], 'internal'),
        'enum type': ('color', 'text', ['red', 'blue'], [], 'enum'),
        'integer[]': ('integer[]', 'array', ['{1,2,3}'], ['{1,NULL}'], 'intarray'), 'text[]': ('text[]', 'array', ['{red,blue}'], ['{"a, b",""}'], 'textarray'),
        'vector(n)': ('vector(3)', 'vector', ['[0.12, 0.5, -0.33]'], [], 'vector'), 'geometry': ('geometry', 'shape', [POINT, AREA], [], 'shape'),
    },
    'sqlserver': {
        'tinyint': ('tinyint', 'number', ['0', '255'], [], 'int1u'), 'smallint': ('smallint', 'number', ['-32768', '32767'], [], 'int2'), 'int': ('int', 'number', ['-2147483648', '2147483647'], [], 'int4'),
        'bigint': ('bigint', 'number', ['-9223372036854775808', '9223372036854775807'], [], 'int8'), 'bit': ('bit', 'bool', ['1', '0'], [], 'bool'),
        'decimal(p,s)': ('decimal(30,4)', 'number', ['12345678901234567890123456.7891', '-0.0001'], [], 'decimal'), 'numeric(p,s)': ('numeric(30,4)', 'number', ['12345678901234567890123456.7891', '-0.0001'], [], 'decimal'),
        'money': ('money', 'msmoney', ['922337203685477.5807', '-0.0001'], [], 'msmoney'), 'smallmoney': ('smallmoney', 'msmoney', ['214748.3647', '-0.0001'], [], 'mssmallmoney'),
        'float': ('float', 'float8', ['0.1', '1.7976931348623157e308'], [], 'float8'), 'real': ('real', 'float4', ['0.1', '-3.4028233e38'], [], 'float4'),
        'date': ('date', 'date', ['0001-01-01', '9999-12-31'], [], 'date'), 'time(p)': ('time(7)', 'time', ['23:59:59.1234560', '00:00:00'], ['23:59:59.9999999'], 'time'),
        'datetime2(p)': ('datetime2(7)', 'datetime', ['0001-01-01 00:00:00', '2026-12-31 23:59:59.123456'], ['2026-12-31 23:59:59.1234567', '2026-12-31 23:59:59.9999999'], 'datetime'),
        'datetimeoffset(p)': ('datetimeoffset(7)', 'moment', ['2026-12-31 23:59:59.123456+00:00'], ['2026-12-31 23:59:59.5+05:30', '2026-12-31 23:59:59.1234567+00:00'], 'moment'),
        'datetime': ('datetime', 'datetime', ['1753-01-01 00:00:00', '2026-12-31 23:59:59.997'], [], 'datetime3'), 'smalldatetime': ('smalldatetime', 'datetime', ['1900-01-01 00:00:00', '2079-06-06 23:59:00'], [], 'datetime0'),
        'char(n)': ('char(40)', 'text', ['Grüße'.ljust(40)], [], 'char'), 'varchar(n)': ('varchar(40)', 'text', ['Grüße'], ['', 'ab  ', 'a\x00b'], 'varchar'),
        'varchar(max)': ('varchar(max)', 'text', ['Grüße ' * 2000], ['', 'a\x00b'], 'text'),
        'nchar(n)': ('nchar(40)', 'text', ['Grüße 你好'.ljust(40)], [], 'char'), 'nvarchar(n)': ('nvarchar(40)', 'text', ['Grüße 你好'], ['', 'ab  ', '😀' * 20, 'a\x00b'], 'varchar'),
        'nvarchar(max)': ('nvarchar(max)', 'text', [LONG], ['', 'a\x00b'], 'text'), 'text': ('text', 'text', ['Grüße ' * 2000], [''], 'text'), 'ntext': ('ntext', 'text', [LONG], [''], 'text'),
        'binary(n)': ('binary(16)', 'bytes', ['00ff' * 8], [], 'binary'), 'varbinary(n)': ('varbinary(16)', 'bytes', ['00ff' * 8, '00ff'], [''], 'varbinary'),
        'varbinary(max)': ('varbinary(max)', 'bytes', ['00ff' * 9000], [''], 'blob'), 'image': ('image', 'bytes', ['00ff' * 9000], [''], 'blob'), 'rowversion': (None, 'bytes', ['00000000000007d1'], [], 'rowversion'),
        'uniqueidentifier': ('uniqueidentifier', 'uuid', UUID, [], 'uuid'), 'json': ('json', 'json', DOC, DOCS[1:2], 'json'), 'xml': ('xml', 'xml', ['<a x="1"><b>é</b></a>'], [], 'xml'),
        'geometry': ('geometry', 'shape', [POINT, AREA], [], 'shape'), 'geography': (None, 'shape', [POINT], [], 'geography'), 'hierarchyid': ('hierarchyid', 'text', ['/1/2/'], [], 'tree'),
        'sql_variant': ('sql_variant', 'text', ['any value'], [], 'variant'), 'vector(n)': ('vector(3)', 'vector', ['[0.12, 0.5, -0.33]'], [], 'vector'),
    },
    'oracle': {
        'NUMBER(p,s)': ('NUMBER(30,4)', 'number', ['12345678901234567890123456.7891', '-0.0001'], [], 'decimal'), 'NUMBER': ('NUMBER', 'number', ['1234567890.123456789'], ['1' * 38, '0.' + '1' * 38, '1E+100'], 'anynumber'),
        'INTEGER': ('INTEGER', 'number', ['-' + '9' * 38, '9' * 38], [], 'int38'), 'FLOAT': ('FLOAT', 'number', ['1234567.891'], ['0.12345678901234567890123456789'], 'orafloat'),
        'BINARY_FLOAT': ('BINARY_FLOAT', 'float4', ['0.1', '-3.4028233e38'], ['NaN', 'Infinity'], 'float4'), 'BINARY_DOUBLE': ('BINARY_DOUBLE', 'float8', ['0.1', '1.7976931348623157e308'], ['NaN', 'Infinity'], 'float8'),
        'BOOLEAN': ('BOOLEAN', 'bool', ['1', '0'], [], 'bool'), 'VARCHAR2(n)': ('VARCHAR2(160 CHAR)', 'text', ['Grüße 你好'], ['ab  ', EMOJI, 'a\x00b'], 'varchar2'), 'NVARCHAR2(n)': ('NVARCHAR2(80)', 'text', ['Grüße 你好'], ['ab  ', EMOJI, 'a\x00b'], 'nvarchar2'),
        'CHAR(n)': ('CHAR(40 CHAR)', 'text', ['Grüße 你好'.ljust(40)], [], 'char'), 'NCHAR(n)': ('NCHAR(40)', 'text', ['Grüße 你好'.ljust(40)], [], 'char'),
        'CLOB': ('CLOB', 'text', [LONG], ['a\x00b'], 'text'), 'NCLOB': ('NCLOB', 'text', [LONG], ['a\x00b'], 'text'), 'LONG': ('LONG', 'text', [LONG], [], 'text'),
        'RAW(n)': ('RAW(16)', 'bytes', ['00ff' * 8, '00ff'], [], 'varbinary'), 'BLOB': ('BLOB', 'bytes', ['00ff' * 9000], [], 'blob'), 'BFILE': (None, 'bytes', ['00ff'], [], 'bfile'), 'LONG RAW': ('LONG RAW', 'bytes', ['00ff' * 9000], [], 'blob'),
        'DATE': ('DATE', 'datetime', ['0001-01-01 00:00:00', '2026-12-31 23:59:59'], [], 'oradate'),
        'TIMESTAMP(p)': ('TIMESTAMP(9)', 'datetime', ['0001-01-01 00:00:00', '2026-12-31 23:59:59.123456'], ['2026-12-31 23:59:59.123456789', '2026-12-31 23:59:59.999999999'], 'datetime'),
        'TIMESTAMP(p) WITH TIME ZONE': ('TIMESTAMP(9) WITH TIME ZONE', 'moment', ['2026-12-31 23:59:59.123456+00:00'], ['2026-12-31 23:59:59.5+05:30', '2026-12-31 23:59:59.123456789+00:00'], 'moment'),
        'TIMESTAMP(p) WITH LOCAL TIME ZONE': ('TIMESTAMP(9) WITH LOCAL TIME ZONE', 'moment', ['2026-12-31 23:59:59.123456+00:00'], ['2026-12-31 23:59:59.123456789+00:00'], 'moment'),
        'INTERVAL YEAR TO MONTH': ('INTERVAL YEAR(4) TO MONTH', 'months', ['14', '-3'], [], 'months'), 'INTERVAL DAY TO SECOND': ('INTERVAL DAY(4) TO SECOND(6)', 'seconds', ['273906.5', '-60'], [], 'seconds'),
        'JSON': ('JSON', 'json', DOC, DOCS[1:], 'json'), 'XMLTYPE': ('XMLTYPE', 'xml', ['<a x="1"><b>é</b></a>'], [], 'xml'), 'ROWID': (None, 'text', ['AAAR3sAAEAAAACXAAA'], [], 'rowid'), 'UROWID': (None, 'text', ['AAAR3sAAEAAAACXAAA'], [], 'rowid'),
        'SDO_GEOMETRY': (None, 'shape', [POINT, AREA], [], 'shape'), 'VECTOR(n)': ('VECTOR(3, FLOAT32)', 'vector', ['[0.12, 0.5, -0.33]'], [], 'vector'),
    },
    'mongodb': {
        'string': ('string', 'text', [LONG], TEXTS, 'text'), 'int': ('int', 'number', ['-2147483648', '2147483647'], [], 'int4'), 'long': ('long', 'number', ['-9223372036854775808', '9223372036854775807'], [], 'int8'),
        'double': ('double', 'float8', ['0.1', '1.7976931348623157e308'], ['NaN', 'Infinity'], 'float8'), 'decimal': ('decimal', 'number', ['1234567890.123456789'], ['0.' + '1' * 34, '1E+100', 'NaN'], 'anynumber'),
        'bool': ('bool', 'bool', ['1', '0'], [], 'bool'), 'date': ('date', 'moment', ['0001-01-01 00:00:00+00:00', '2026-12-31 23:59:59.123+00:00'], [], 'mongodate'), 'timestamp': (None, 'number', ['7589646268055355393'], [], 'mongotimestamp'),
        'objectId': (None, 'text', ['507f1f77bcf86cd799439011'], [], 'objectid'), 'binData': ('binData', 'bytes', ['00ff' * 9000], [''], 'blob'), 'object': ('object', 'json', DOC, ['{"$ref": "a"}'], 'json'),
        'array': ('array', 'json', ['[1, "two", {"a": 3}]'], [], 'json'), 'regex': (None, 'text', ['/^a.*b$/i'], [], 'code'), 'javascript': (None, 'text', ['function () { return 1; }'], [], 'code'),
    },
}


# ── What each kind of value becomes ───────────────────────────────────────────────────────────────────────────────
# (the type as a person writes it, the column which was tried, the family of its values, what to know)

def _row(mysql, postgresql, sqlserver, oracle, mongodb, family, /, note='', mariadb=None, **notes):
    """A line of the table. `mariadb` when it is not what MySQL has ; a value may be (name, column, family)."""
    line = {'mysql': mysql, 'mariadb': mariadb or mysql, 'postgresql': postgresql, 'sqlserver': sqlserver, 'oracle': oracle, 'mongodb': mongodb}
    found = {}
    for db, one in line.items():
        name, ddl, kind = (one + (family,))[:3] if isinstance(one, tuple) else (one, one, family)
        said = notes.get(db, notes.get('mysql') if db == 'mariadb' and not mariadb else None)     # a column of its own : what is said of MySQL does not hold
        found[db] = (name, ddl, kind, note if said is None else said)
    return found


NO_COUNTER = 'MongoDB has no counter of its own : its _id is an ObjectId.'
P38 = 'Holds up to 38 digits.'
IN_UTC = 'Has no time zone : write the time in UTC.'
MICRO = 'Keeps 6 digits of a second : more are rounded.'
MILLI = 'Keeps milliseconds : finer digits are cut.'
CHECK = 'Add a CHECK for the list of values.'
GIN = 'jsonb can have a GIN index. It keeps the last of two equal keys, and not the order of the keys.'
JSON2025 = 'Since SQL Server 2025. Before : nvarchar(max) with `CHECK (ISJSON(v) = 1)`.'
BOOL23 = 'Since Oracle 23ai. Before : NUMBER(1).'
JSON21 = 'Since Oracle 21c. Before : CLOB with `CHECK (v IS JSON)`.'
EMPTY = "Oracle keeps the empty text '' as NULL."
UNITS = 'n counts UTF-16 units : an emoji takes two. Up to 4,000, then nvarchar(max).'
VARCHAR2 = "Write CHAR after the length, or it counts bytes. Up to 4,000 bytes, then CLOB. The empty text '' becomes NULL."
POSTGIS = 'geometry comes with the extension PostGIS. The own point and polygon of PostgreSQL know no maps.'
SPATIAL = 'Needs Oracle Spatial.'
GEOJSON = 'As GeoJSON, for a 2dsphere index. That index wants longitude and latitude.'
PGVECTOR = 'vector comes with the extension pgvector.'

TARGETS = {
    'int1': _row('TINYINT', 'smallint', 'smallint', 'NUMBER(3)', 'int', 'number', postgresql='PostgreSQL has no whole number of one byte.', sqlserver='tinyint of SQL Server starts at 0 : it refuses negative numbers.'),
    'int1u': _row('TINYINT UNSIGNED', 'smallint', 'tinyint', 'NUMBER(3)', 'int', 'number'),
    'int2': _row('SMALLINT', 'smallint', 'smallint', 'NUMBER(5)', 'int', 'number'), 'int2u': _row('SMALLINT UNSIGNED', 'integer', 'int', 'NUMBER(5)', 'int', 'number', postgresql='No unsigned types : one size up.', sqlserver='No unsigned types : one size up.'),
    'int3': _row('MEDIUMINT', 'integer', 'int', 'NUMBER(7)', 'int', 'number'), 'int3u': _row('MEDIUMINT UNSIGNED', 'integer', 'int', 'NUMBER(8)', 'int', 'number'),
    'int4': _row('INT', 'integer', 'int', 'NUMBER(10)', 'int', 'number'), 'int4u': _row('INT UNSIGNED', 'bigint', 'bigint', 'NUMBER(10)', 'long', 'number', postgresql='No unsigned types : integer ends at 2,147,483,647.', sqlserver='No unsigned types : int ends at 2,147,483,647.'),
    'int8': _row('BIGINT', 'bigint', 'bigint', 'NUMBER(19)', 'long', 'number', mongodb='A driver of JavaScript gives a long as a number : digits after 2^53 are lost unless it is told to keep Long.'),
    'int8u': _row('BIGINT UNSIGNED', 'numeric(20,0)', 'decimal(20,0)', 'NUMBER(20)', 'decimal', 'number', note='bigint ends at half of it.'),
    'int38': _row('DECIMAL(38,0)', 'numeric(38,0)', 'decimal(38,0)', 'NUMBER(38)', 'decimal', 'number', note='Most columns need no 38 digits : take bigint when the largest value fits.', mongodb='decimal holds 34 digits : a longer number is refused.'),
    'serial2': _row(('SMALLINT AUTO_INCREMENT', 'SMALLINT'), 'smallserial', ('smallint IDENTITY', 'smallint'), ('NUMBER(5) GENERATED BY DEFAULT AS IDENTITY', 'NUMBER(5)'), 'int', 'number', note='Set the counter to the largest value after the rows are in.', mongodb=NO_COUNTER),
    'serial4': _row(('INT AUTO_INCREMENT', 'INT'), 'serial', ('int IDENTITY', 'int'), ('NUMBER(10) GENERATED BY DEFAULT AS IDENTITY', 'NUMBER(10)'), 'int', 'number', note='Set the counter to the largest value after the rows are in.', mongodb=NO_COUNTER),
    'serial8': _row(('BIGINT AUTO_INCREMENT', 'BIGINT'), 'bigserial', ('bigint IDENTITY', 'bigint'), ('NUMBER(19) GENERATED BY DEFAULT AS IDENTITY', 'NUMBER(19)'), 'long', 'number', note='Set the counter to the largest value after the rows are in.', mongodb=NO_COUNTER),
    'mybool': _row('BOOLEAN', ('boolean', 'boolean', 'bool'), ('bit', 'bit', 'bool'), ('BOOLEAN', 'BOOLEAN', 'bool'), ('bool', 'bool', 'bool'), 'number', note='It is a TINYINT(1) : look for values other than 0 and 1 first.', oracle='It is a TINYINT(1) : look for values other than 0 and 1 first. BOOLEAN is there since Oracle 23ai, before : NUMBER(1).'),
    'bool': _row(('BOOLEAN', 'BOOLEAN', 'number'), 'boolean', 'bit', 'BOOLEAN', 'bool', 'bool', mysql='A TINYINT(1) : it reads as 1 and 0, not true and false.', sqlserver='Reads as 1 and 0. There is no literal TRUE.', oracle=BOOL23),
    'bits': _row(('BIT(n)', 'BIT(8)'), ('bit(n)', 'bit(8)'), ('bigint', 'bigint', 'number'), ('NUMBER(20)', 'NUMBER(20)', 'number'), ('long', 'long', 'number'), 'bits', mysql='Up to 64 bits.', sqlserver='bit of SQL Server is a boolean. Over 63 bits : varbinary(n).'),
    'varbits': _row(('VARCHAR(n)', 'VARCHAR(40)', 'text'), ('bit varying(n)', 'bit varying(8)'), ('varchar(n)', 'varchar(40)', 'text'), ('VARCHAR2(n)', 'VARCHAR2(40)', 'text'), ('string', 'string', 'text'), 'bits', note='No type with a changing number of bits : keep them as the text of 0 and 1.'),
    'decimal': _row(('DECIMAL(p,s)', 'DECIMAL(30,4)'), ('numeric(p,s)', 'numeric(30,4)'), ('decimal(p,s)', 'decimal(30,4)'), ('NUMBER(p,s)', 'NUMBER(30,4)'), 'decimal', 'number', mysql='Up to 65 digits, 30 after the point.', sqlserver=P38, oracle=P38, mongodb='Holds 34 digits.'),
    'anynumber': _row('DECIMAL(65,30)', 'numeric', ('decimal(38,s)', 'decimal(38,10)'), 'NUMBER', 'decimal', 'number', mysql='A number without a size has no twin : look at the largest one, then choose the size.', sqlserver='A number without a size has no twin : 38 digits, and you choose how many stand after the point.', oracle='Keeps about 38 digits.', mongodb='Holds 34 digits.'),
    'pgmoney': _row('DECIMAL(19,2)', ('money', 'money', 'money'), 'decimal(19,2)', 'NUMBER(19,2)', 'decimal', 'number', note='Cast it to numeric first : its text carries the sign of the currency.', sqlserver='Not money : the one of SQL Server ends a hundred times earlier. Cast it to numeric first, its text carries the sign of the currency.'),
    'msmoney': _row('DECIMAL(19,4)', 'numeric(19,4)', ('money', 'money', 'msmoney'), 'NUMBER(19,4)', 'decimal', 'number', postgresql='Not money : the one of PostgreSQL keeps 2 decimals.'),
    'mssmallmoney': _row('DECIMAL(10,4)', 'numeric(10,4)', ('smallmoney', 'smallmoney', 'msmoney'), 'NUMBER(10,4)', 'decimal', 'number', postgresql='Not money : the one of PostgreSQL keeps 2 decimals.'),
    'float4': _row('FLOAT', 'real', 'real', 'BINARY_FLOAT', ('double', 'double', 'float4'), 'float4', mysql='No NaN and no Infinity.', sqlserver='No NaN and no Infinity.', mongodb='BSON has floats of 8 bytes only.'),
    'float8': _row('DOUBLE', 'double precision', 'float', 'BINARY_DOUBLE', 'double', 'float8', mysql='No NaN and no Infinity.', sqlserver='No NaN and no Infinity.'),
    'orafloat': _row(('DOUBLE', 'DOUBLE', 'float8'), 'numeric', ('float', 'float', 'float8'), 'FLOAT', ('double', 'double', 'float8'), 'number', note='FLOAT of Oracle is a decimal number with up to 38 digits : a double keeps about 15 of them.', postgresql='FLOAT of Oracle is a decimal number, not a binary one : numeric keeps every digit.'),
    'date': _row('DATE', 'date', 'date', 'DATE', ('date', 'date', 'moment'), 'date', oracle='DATE of Oracle has a time too : it is midnight.', mongodb='A moment at midnight UTC : a browser west of London shows the day before.'),
    'time': _row('TIME(6)', ('time', 'time'), ('time', 'time(7)'), ('INTERVAL DAY TO SECOND', 'INTERVAL DAY(4) TO SECOND(9)', 'seconds'), ('string', 'string', 'text'), 'time', oracle='No type for a time of day : an interval since midnight, or the text.', mongodb='No type for a time of day : the text sorts right.', mysql=MICRO, postgresql=MICRO),
    'timetz': _row(('VARCHAR(21)', 'VARCHAR(21)', 'text'), 'time with time zone', ('varchar(21)', 'varchar(21)', 'text'), ('VARCHAR2(21)', 'VARCHAR2(21)', 'text'), ('string', 'string', 'text'), 'time', note='Nobody else has a time with an offset. Most of these columns want a moment, timestamp with time zone.'),
    'datetime': _row('DATETIME(6)', 'timestamp', ('datetime2', 'datetime2(7)'), ('TIMESTAMP(p)', 'TIMESTAMP(9)'), ('date', 'date', 'moment'), 'datetime', mysql=MICRO + ' Write the (6) : DATETIME alone keeps whole seconds.', postgresql=MICRO, sqlserver='Not datetime : that one starts in 1753 and rounds to 3 milliseconds.', mongodb=MILLI + ' It is a moment in UTC.'),
    'datetime3': _row('DATETIME(3)', 'timestamp(3)', 'datetime', 'TIMESTAMP(3)', ('date', 'date', 'moment'), 'datetime'), 'datetime0': _row('DATETIME', 'timestamp(0)', 'smalldatetime', 'TIMESTAMP(0)', ('date', 'date', 'moment'), 'datetime'),
    'oradate': _row('DATETIME', 'timestamp(0)', 'datetime2(0)', 'DATE', ('date', 'date', 'moment'), 'datetime', note='DATE of Oracle has a time : a date elsewhere would lose it.', mongodb='A moment in UTC.'),
    'mytimestamp': _row('TIMESTAMP(6)', 'timestamp with time zone', ('datetimeoffset', 'datetimeoffset(7)'), 'TIMESTAMP(6) WITH TIME ZONE', 'date', 'moment', note='Read the rows with `time_zone = \'+00:00\'`, so no hour is moved.', mongodb=MILLI),
    'moment': _row('DATETIME(6)', 'timestamp with time zone', ('datetimeoffset', 'datetimeoffset(7)'), ('TIMESTAMP(p) WITH TIME ZONE', 'TIMESTAMP(9) WITH TIME ZONE'), 'date', 'moment', mysql=IN_UTC + ' TIMESTAMP keeps a moment too, but ends in January 2038.', postgresql='Keeps the moment, not the offset it was written with. ' + MICRO, mongodb='Keeps the moment, not the offset. ' + MILLI),
    'mongodate': _row('DATETIME(3)', 'timestamp(3) with time zone', 'datetimeoffset(3)', 'TIMESTAMP(3) WITH TIME ZONE', 'date', 'moment', mysql=IN_UTC),
    'mongotimestamp': _row('BIGINT', 'bigint', 'bigint', 'NUMBER(20)', 'timestamp', 'number', note='A value MongoDB makes for its own log : seconds in the upper 32 bits, a counter in the lower.'),
    'year': _row('YEAR', 'smallint', 'smallint', 'NUMBER(4)', 'int', 'number'),
    'interval': _row(('VARCHAR(n)', 'VARCHAR(100)'), 'interval', ('varchar(n)', 'varchar(100)'), ('INTERVAL DAY TO SECOND', 'INTERVAL DAY(9) TO SECOND(6)', 'seconds'), 'string', 'text', note='No type for a duration : the text, or a whole number of seconds when you calculate with it.', oracle='Months do not fit beside days : a second column INTERVAL YEAR TO MONTH holds them.'),
    'months': _row(('INT', 'INT', 'number'), ('interval', 'interval', 'pginterval_months'), ('int', 'int', 'number'), 'INTERVAL YEAR TO MONTH', ('int', 'int', 'number'), 'months', note='No type for a duration : the number of months.', postgresql='make_interval(months => v) makes it of a number of months.'),
    'seconds': _row(('DECIMAL(p,s)', 'DECIMAL(20,6)', 'number'), ('interval', 'interval', 'pginterval_seconds'), ('decimal(p,s)', 'decimal(20,6)', 'number'), 'INTERVAL DAY TO SECOND', ('decimal', 'decimal', 'number'), 'seconds', note='No type for a duration : the number of seconds. TIME of MySQL ends at 838 hours.', postgresql='make_interval(secs => v) makes it of a number of seconds.', sqlserver='No type for a duration : the number of seconds.', mongodb='No type for a duration : the number of seconds.'),
    'char': _row(('CHAR(n)', 'CHAR(40)'), ('character(n)', 'character(40)'), ('nchar(n)', 'nchar(40)'), ('CHAR(n CHAR)', 'CHAR(40 CHAR)'), 'string', 'text', mysql='Reads without the spaces at its end. Up to 255, then VARCHAR.', postgresql='Padded with spaces to n. text takes no more room.', sqlserver='Padded with spaces to n. ' + UNITS, oracle="Padded with spaces to n. The empty text '' becomes NULL."),
    'varchar': _row(('VARCHAR(n)', 'VARCHAR(40)'), ('character varying(n)', 'character varying(40)'), ('nvarchar(n)', 'nvarchar(40)'), ('VARCHAR2(n CHAR)', 'VARCHAR2(40 CHAR)'), 'string', 'text', sqlserver=UNITS, oracle=VARCHAR2, postgresql='n counts characters.'),
    'varchar2': _row(('VARCHAR(n)', 'VARCHAR(160)'), ('character varying(n)', 'character varying(160)'), ('nvarchar(n)', 'nvarchar(160)'), ('VARCHAR2(n CHAR)', 'VARCHAR2(160 CHAR)'), 'string', 'text', sqlserver=UNITS, note='A length without CHAR counts bytes on Oracle, and characters elsewhere. An empty text is NULL on Oracle : decide what those rows become.'),
    'nvarchar2': _row(('VARCHAR(n)', 'VARCHAR(80)'), ('character varying(n)', 'character varying(80)'), ('nvarchar(n)', 'nvarchar(80)'), ('NVARCHAR2(n)', 'NVARCHAR2(80)'), 'string', 'text', note='An empty text is NULL on Oracle : decide what those rows become.'),
    'tinytext': _row('TINYTEXT', ('character varying(255)', 'character varying(255)'), ('nvarchar(255)', 'nvarchar(255)'), ('VARCHAR2(255 CHAR)', 'VARCHAR2(255 CHAR)'), 'string', 'text', oracle=EMPTY),
    'text': _row('LONGTEXT', 'text', 'nvarchar(max)', 'CLOB', 'string', 'text', mysql='An index needs the length of the start of the text.', oracle='CLOB takes no plain index and no DISTINCT. Up to 4,000 bytes a VARCHAR2 is easier. ' + EMPTY, sqlserver='No index on it : nvarchar(n) up to 4,000 can have one.', mongodb='A document ends at 16 MB.'),
    'enum': _row(("ENUM('red', …)", "ENUM('red','green','blue')"), ('CREATE TYPE … AS ENUM', 'color'), ('nvarchar(n)', 'nvarchar(40)'), ('VARCHAR2(n CHAR)', 'VARCHAR2(40 CHAR)'), 'string', 'text', note=CHECK, mysql='Sorts by the order of the list.', postgresql='Sorts by the order of the list. A text with a CHECK is easier to change later.', mongodb='Add enum to the `$jsonSchema` of the collection.'),
    'set': _row(("SET('red', …)", "SET('red','green','blue')"), ('text[]', 'text[]', 'setarray'), ('nvarchar(n)', 'nvarchar(40)'), ('VARCHAR2(n CHAR)', 'VARCHAR2(40 CHAR)'), ('array', 'array', 'setarray'), 'text', note='A table of its own, a row for each value, lets you search.', postgresql='`string_to_array(v, \',\')` makes the list.'),
    'binary': _row(('BINARY(n)', 'BINARY(16)'), 'bytea', ('binary(n)', 'binary(16)'), ('RAW(n)', 'RAW(16)'), 'binData', 'bytes', postgresql='bytea has no length : add `CHECK (length(v) = n)` when it matters.'),
    'varbinary': _row(('VARBINARY(n)', 'VARBINARY(16)'), 'bytea', ('varbinary(n)', 'varbinary(16)'), ('RAW(n)', 'RAW(16)'), 'binData', 'bytes', oracle='Up to 2,000 bytes, then BLOB. No bytes at all become NULL.'),
    'blob': _row('LONGBLOB', 'bytea', 'varbinary(max)', 'BLOB', 'binData', 'bytes', mysql='BLOB alone ends at 64 KB.', postgresql='Up to 1 GB.', mongodb='A document ends at 16 MB : GridFS holds larger files.'),
    'rowversion': _row('BINARY(8)', 'bytea', 'rowversion', 'RAW(8)', 'binData', 'bytes', note='Only the bytes move. A new value on each change needs a trigger, or a column updated_at.', postgresql='Only the bytes move. The hidden column xmin changes with every update.'),
    'bfile': _row('LONGBLOB', 'bytea', 'varbinary(max)', 'BLOB', 'binData', 'bytes', note='It points at a file on the server of Oracle : read the file and store its bytes, or its path.'),
    'json': _row('JSON', 'jsonb', 'json', 'JSON', ('object', 'object', 'bson'), 'json', postgresql=GIN, sqlserver=JSON2025, oracle=JSON21, mysql='Checked when it is written. Large whole numbers become floats.', mariadb='JSON', mongodb='A list or a plain value is a type of its own there. A document ends at 16 MB.'),
    'jsontext': _row('JSON', 'jsonb', 'json', 'JSON', ('object', 'object', 'bson'), 'json', postgresql=GIN, sqlserver=JSON2025, oracle=JSON21, note='MariaDB keeps JSON as the text you wrote.', mongodb='A document ends at 16 MB.'),
    'xml': _row(('LONGTEXT', 'LONGTEXT', 'text'), 'xml', 'xml', 'XMLTYPE', ('string', 'string', 'text'), 'xml', note='The text : ExtractValue() and UpdateXML() read it.', mongodb='The text.', postgresql='xpath() reads it. It has no index of its own.', sqlserver='Has XML indexes and XQuery.', oracle='Has XMLIndex and XQuery.'),
    'uuid': _row(('CHAR(36)', 'CHAR(36)', 'text'), 'uuid', 'uniqueidentifier', ('RAW(16)', 'RAW(16)', 'uuidbytes'), ('binData', 'binData', 'uuid'), 'uuid', mariadb=('UUID', 'UUID', 'uuid'), mysql='Or BINARY(16) with `UUID_TO_BIN()`, less than half the size.', sqlserver='Sorts by its last 6 bytes first. As raw bytes its first three groups are turned around.', oracle='`HEXTORAW(REPLACE(v, \'-\'))`.', mongodb='Bytes of the subtype 4.'),
    'inet': _row(('VARCHAR(43)', 'VARCHAR(43)'), 'inet', ('varchar(43)', 'varchar(43)'), ('VARCHAR2(43)', 'VARCHAR2(43)'), 'string', 'text', note='As text it no longer sorts or matches by network.', postgresql='Knows networks : `v << \'10.0.0.0/8\'`.'),
    'cidr': _row(('VARCHAR(43)', 'VARCHAR(43)'), 'cidr', ('varchar(43)', 'varchar(43)'), ('VARCHAR2(43)', 'VARCHAR2(43)'), 'string', 'text', note='As text it no longer sorts or matches by network.'),
    'mac': _row(('CHAR(23)', 'CHAR(23)'), 'macaddr8', ('varchar(23)', 'varchar(23)'), ('VARCHAR2(23)', 'VARCHAR2(23)'), 'string', 'text'),
    'pgpoint': _row(('POINT', 'POINT', 'pgshape'), 'point', ('geometry', 'geometry', 'pgshape'), ('SDO_GEOMETRY', None, 'pgshape'), ('object', 'object', 'geojson'), 'text', oracle=SPATIAL, mongodb=GEOJSON),
    'pgline': _row(('VARCHAR(n)', 'VARCHAR(100)'), 'line', ('varchar(n)', 'varchar(100)'), ('VARCHAR2(n)', 'VARCHAR2(100)'), 'string', 'text', note='A line without ends : nobody else has it.'),
    'pgcircle': _row(('VARCHAR(n)', 'VARCHAR(100)'), 'circle', ('varchar(n)', 'varchar(100)'), ('VARCHAR2(n)', 'VARCHAR2(100)'), 'string', 'text', note='Or a point and a radius, in two columns : a distance then finds what is inside.'),
    'pglseg': _row(('LINESTRING', 'LINESTRING', 'pgshape'), 'lseg', ('geometry', 'geometry', 'pgshape'), ('SDO_GEOMETRY', None, 'pgshape'), ('object', 'object', 'geojson'), 'text', oracle=SPATIAL, mongodb=GEOJSON),
    'pgbox': _row(('POLYGON', 'POLYGON', 'pgshape'), 'box', ('geometry', 'geometry', 'pgshape'), ('SDO_GEOMETRY', None, 'pgshape'), ('object', 'object', 'geojson'), 'text', oracle=SPATIAL, mongodb=GEOJSON),
    'pgpath': _row(('LINESTRING', 'LINESTRING', 'pgshape'), 'path', ('geometry', 'geometry', 'pgshape'), ('SDO_GEOMETRY', None, 'pgshape'), ('object', 'object', 'geojson'), 'text', oracle=SPATIAL, mongodb=GEOJSON),
    'pgpolygon': _row(('POLYGON', 'POLYGON', 'pgshape'), 'polygon', ('geometry', 'geometry', 'pgshape'), ('SDO_GEOMETRY', None, 'pgshape'), ('object', 'object', 'geojson'), 'text', oracle=SPATIAL, mongodb=GEOJSON, mysql='The first point has to stand at the end again.', sqlserver='The first point has to stand at the end again.'),
    'range': _row(('VARCHAR(n)', 'VARCHAR(100)'), 'range', ('varchar(n)', 'varchar(100)'), ('VARCHAR2(n)', 'VARCHAR2(100)'), 'string', 'text', note='Better : two columns, start and end. An EXCLUDE constraint needs a trigger then.'),
    'multirange': _row(('VARCHAR(n)', 'VARCHAR(200)'), 'multirange', ('varchar(n)', 'varchar(200)'), ('VARCHAR2(n)', 'VARCHAR2(200)'), 'string', 'text', note='Better : a table of its own, a row for each range.'),
    'search': _row('LONGTEXT', 'tsvector', 'nvarchar(max)', 'CLOB', 'string', 'text', note='Do not move it : make the full text index of the new database on the text itself.'),
    'internal': _row(('VARCHAR(n)', 'VARCHAR(200)'), 'pg_lsn', ('varchar(n)', 'varchar(200)'), ('VARCHAR2(n)', 'VARCHAR2(200)'), 'string', 'text', note='It says something about its own server only : there is seldom a reason to move it.'),
    'intarray': _row(('JSON', 'JSON', 'json'), 'integer[]', ('json', 'json', 'json'), ('JSON', 'JSON', 'json'), 'array', 'array', note='Or a table of its own, a row for each value.', sqlserver='Or a table of its own, a row for each value. ' + JSON2025),
    'textarray': _row(('JSON', 'JSON', 'json'), 'text[]', ('json', 'json', 'json'), ('JSON', 'JSON', 'json'), 'array', 'array', note='Or a table of its own, a row for each value.', sqlserver='Or a table of its own, a row for each value. ' + JSON2025),
    'vector': _row(('VECTOR(n)', 'VECTOR(3)'), ('vector(n)', 'vector(3)'), ('vector(n)', 'vector(3)'), ('VECTOR(n, FLOAT32)', 'VECTOR(3, FLOAT32)'), 'array', 'vector', postgresql=PGVECTOR, mysql='Since MySQL 9.0 : up to 16,383 numbers.', mariadb=('VECTOR(n)', 'VECTOR(3)'), sqlserver='Since SQL Server 2025 : up to 1,998 numbers.', oracle='Since Oracle 23ai.', mongodb='A list of doubles, or binData of the subtype 9.'),
    'shape': _row('GEOMETRY', 'geometry', 'geometry', ('SDO_GEOMETRY', None), ('object', 'object', 'geojson'), 'shape', postgresql=POSTGIS, oracle=SPATIAL, mongodb=GEOJSON, sqlserver='geography for places on the earth.'),
    'geography': _row('GEOMETRY', 'geography', 'geography', ('SDO_GEOMETRY', None), ('object', 'object', 'geojson'), 'shape', postgresql='geography comes with the extension PostGIS.', oracle=SPATIAL, mongodb=GEOJSON, mysql='With SRID 4326 a point is written latitude first in MySQL.'),
    'tree': _row(('VARCHAR(n)', 'VARCHAR(200)'), ('text', 'text'), 'hierarchyid', ('VARCHAR2(n)', 'VARCHAR2(200)'), 'string', 'text', note='`v.ToString()` gives the path, /1/2/. A column parent_id does the same work everywhere.', postgresql='`v.ToString()` gives the path, /1/2/. The extension ltree has paths of its own, 1.2.'),
    'variant': _row(('VARCHAR(n)', 'VARCHAR(200)'), 'text', 'sql_variant', ('VARCHAR2(n)', 'VARCHAR2(200)'), 'string', 'text', note='The text loses the type inside : keep `SQL_VARIANT_PROPERTY(v, \'BaseType\')` beside it.'),
    'rowid': _row(('VARCHAR(18)', 'VARCHAR(18)'), ('varchar(18)', 'varchar(18)'), ('varchar(18)', 'varchar(18)'), 'ROWID', 'string', 'text', note='The address of a row in Oracle : it points at nothing elsewhere. Use the primary key.'),
    'objectid': _row('CHAR(24)', 'char(24)', 'char(24)', 'CHAR(24)', 'objectId', 'text', note='The 24 letters sort like the ObjectId. BINARY(12) is half as long.', postgresql='The 24 letters sort like the ObjectId. bytea is half as long.', sqlserver='The 24 letters sort like the ObjectId. binary(12) is half as long.', oracle='The 24 letters sort like the ObjectId. RAW(12) is half as long.'),
    'code': _row('LONGTEXT', 'text', 'nvarchar(max)', 'CLOB', 'string', 'text', note='Only the text : nothing runs it there.'),
}



# ── What each type is ─────────────────────────────────────────────────────────────────────────────────────────────

def known_types():
    """{database: {type: {group, holds, since, deprecated, also}}} : what the manuals say of each type of SAMPLES."""
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'types.json'), encoding='utf-8') as f:
        found = json.load(f)
    for db, samples in SAMPLES.items():
        if set(samples) != set(found[db]):
            raise ValueError(f'types.json and SAMPLES do not name the same types of {db} : {set(samples) ^ set(found[db])}')
    return found
