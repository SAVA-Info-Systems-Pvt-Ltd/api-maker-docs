"""Moves the values of every column type to the five other databases and says what came back : results/type_conversions.json.

    python3 build/database-facts/measure_types.py        (the servers of README.md have to run ; about a minute)
"""
import datetime
import json
import os
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal

import column_types
import servers
from servers import canonical

RESULTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'results')


class Refused(Exception):
    """The target does not take the value."""


# ── From the family of one database to the family of another ──────────────────────────────────────────────────────

def seconds_of(clock):
    hours, minutes, seconds = clock.split(':')
    sign = -1 if hours.startswith('-') else 1
    return servers.number(sign * (abs(int(hours)) * 3600 + int(minutes) * 60 + Decimal(seconds)))


def clock_of(seconds):
    value = Decimal(seconds)
    whole = int(abs(value))
    part = str(abs(value) - whole)[1:] if abs(value) != whole else ''
    return servers.clock(f'{"-" if value < 0 else ""}{whole // 3600:02d}:{whole % 3600 // 60:02d}:{whole % 60:02d}{part}')


def interval_seconds(text):
    if re.search(r'year|mon', text):
        raise Refused('no place for years and months')
    days, _, clock = text.partition(' days ')
    return servers.number(int(days) * 86400 + Decimal(seconds_of(clock)))


def interval_text(seconds):
    value = Decimal(seconds)
    return f'{int(value // 86400)} days {clock_of(value % 86400)}'


def list_of(array):
    """{1,NULL} and {"a, b",""} as a list."""
    parts = re.findall(r'"((?:[^"\\]|\\.)*)"|([^,{}]+)', array)
    return [quoted if not bare else None if bare == 'NULL' else int(bare) if re.fullmatch(r'-?\d+', bare) else bare for quoted, bare in parts]


def pg_shape(text):
    points = [(x, y) for x, y in re.findall(r'\((-?[\d.]+),(-?[\d.]+)\)', text)]
    if re.fullmatch(r'\([\d.-]+,[\d.-]+\)', text):
        return servers.shape(f'POINT({points[0][0]} {points[0][1]})')
    if text.startswith('('):
        if len(points) == 2:            # a box : its two corners
            (x2, y2), (x1, y1) = points
            points = [(x1, y1), (x2, y1), (x2, y2), (x1, y2)]
        return servers.shape('POLYGON((' + ','.join(f'{x} {y}' for x, y in points + points[:1]) + '))')
    return servers.shape('LINESTRING(' + ','.join(f'{x} {y}' for x, y in points) + ')')


def geojson_of(wkt):
    kind, body = re.match(r'([A-Z]+)(.*)$', wkt).groups()
    names = {'POINT': 'Point', 'LINESTRING': 'LineString', 'POLYGON': 'Polygon', 'MULTIPOINT': 'MultiPoint', 'MULTILINESTRING': 'MultiLineString', 'MULTIPOLYGON': 'MultiPolygon'}
    if kind == 'GEOMETRYCOLLECTION':
        return {'type': 'GeometryCollection', 'geometries': [geojson_of(part) for part in re.findall(r'[A-Z]+\([^A-Z]*\)(?=[,)])', body[1:])]}
    text = re.sub(r'(-?[\d.]+) (-?[\d.]+)', r'[\1,\2]', body).replace('(', '[').replace(')', ']')
    if kind == 'MULTIPOINT':
        text = re.sub(r'\[(\[[^\]]*\])\]', r'\1', text)
    value = json.loads(text)
    return {'type': names[kind], 'coordinates': value[0] if kind == 'POINT' else value}


def wkt_of(shape):
    def text(v):
        return f'{v[0]} {v[1]}' if not isinstance(v[0], list) else ','.join(text(x) if not isinstance(x[0], list) else f'({text(x)})' for x in v)
    if shape['type'] == 'GeometryCollection':
        return servers.shape('GEOMETRYCOLLECTION(' + ','.join(wkt_of(part) for part in shape['geometries']) + ')')
    inner = text(shape['coordinates'])
    return servers.shape(f'{shape["type"].upper()}({inner})')


def forward(value, a, b):
    """(the family the target writes, its text) of a value of the family a in a column of the family b."""
    if a == b:
        return b, value
    if b == 'bool':
        return 'bool', '0' if value == '0' else '1'
    if a == 'bits' and b == 'number':
        return b, str(int(value, 2))
    if a == 'date' and b == 'moment':
        return b, value + ' 00:00:00+00:00' if re.fullmatch(r'\d{4}-\d\d-\d\d', value) else value
    if a == 'datetime' and b == 'moment':
        return b, value + '+00:00' if re.match(r'\d{4}-\d\d-\d\d [\d:.]+$', value) else value
    if a == 'time' and b == 'seconds':
        return b, seconds_of(value)
    if a == 'text' and b == 'seconds':
        return b, interval_seconds(value)
    if b == 'pginterval_months':
        return b, f'{value} months'
    if b == 'pginterval_seconds':
        return b, f'{value} seconds'
    if b == 'setarray':
        return b, value
    if a == 'array' and b == 'json':
        return b, json.dumps(list_of(value))
    if b == 'uuidbytes':
        return 'bytes', value.replace('-', '')
    if a == 'text' and b == 'pgshape':
        return 'shape', pg_shape(value)
    if a == 'text' and b == 'geojson':
        return b, pg_shape(value)
    return {'pgshape': 'shape'}.get(b, b), value


def as_source(found, value, a, b):
    """What came back, as the source would write it, so the two can be compared."""
    if found is None:
        return None
    if a == 'array':
        return value if servers.document(found) == servers.document(json.dumps(list_of(value))) else found
    if a == b:
        return found
    if a == 'bits' and b == 'number':
        return bin(int(found))[2:].rjust(len(value), '0')
    if a == 'date' and b == 'moment':
        return found.replace(' 00:00:00+00:00', '')
    if a == 'datetime' and b == 'moment':
        return found.replace('+00:00', '')
    if a == 'time' and b == 'seconds':
        return clock_of(found)
    if a == 'text' and b == 'seconds':
        return interval_text(found)
    if b in ('pginterval_months', 'pginterval_seconds'):
        return servers.number(found)
    if b == 'uuidbytes':
        return re.sub(r'^(.{8})(.{4})(.{4})(.{4})(.{12})$', r'\1-\2-\3-\4-\5', found)
    if b in ('pgshape', 'geojson') and a == 'text':
        return value if found == pg_shape(value) else found
    if a == 'number' and b in ('float8', 'money', 'msmoney', 'bool'):
        return servers.number(found)
    if a in servers.CANONICAL:
        try:
            return canonical(a, found)
        except (ValueError, ArithmeticError):
            return found
    return found


# The families only one database has : how it writes and reads them
ODD = {
    ('postgresql', 'money'): ('%s', 'v::numeric::text', servers.number), ('sqlserver', 'msmoney'): ('CAST(%s AS money)', 'CONVERT(varchar(60), v, 2)', servers.number),
    ('postgresql', 'pginterval_months'): ('%s', '(EXTRACT(YEAR FROM v) * 12 + EXTRACT(MONTH FROM v))::text', servers.number), ('postgresql', 'pginterval_seconds'): ('%s', 'EXTRACT(EPOCH FROM v)::text', servers.number),
    ('postgresql', 'setarray'): ("string_to_array(%s, ',')", "array_to_string(v, ',')", str), ('postgresql', 'array'): ('%s', 'v::text', str), ('sqlserver', 'money'): ('CAST(%s AS money)', 'CONVERT(varchar(60), v, 2)', servers.number),
}


def store(server, table, family, text):
    odd = ODD.get((server.key, family))
    if not odd:
        return server.store(table, family, text)
    holder, read, clean = odd
    server.run(f'DELETE FROM {table}')
    server.run(f'INSERT INTO {table} (v) VALUES ({holder})', (servers._Unknown(text) if server.key == 'postgresql' else text,))
    return clean(server.run(f'SELECT {read} FROM {table}')[0][0])


# ── MongoDB : a value of BSON in place of a column ────────────────────────────────────────────────────────────────

def to_bson(kind, family, text):
    import bson
    from bson.binary import UUID_SUBTYPE, Binary
    from bson.decimal128 import Decimal128
    try:
        if kind in ('int', 'long'):
            value = int(text)
            if not -2 ** (31 if kind == 'int' else 63) <= value < 2 ** (31 if kind == 'int' else 63):
                raise Refused(f'too large for {kind}')
            return bson.Int64(value) if kind == 'long' else value
        if kind == 'double':
            return float(text)
        if kind == 'decimal':
            return Decimal128(text)
        if kind == 'bool':
            return text == '1'
        if kind == 'date':
            found = re.fullmatch(r'(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d)(\.\d+)?([+-]\d\d:\d\d)', text)
            if not found:
                raise Refused('no such moment in BSON')
            day, part, zone = found.groups()
            return datetime.datetime.fromisoformat(f'{day}.{((part or ".0")[1:] + "000000")[:6]}{zone}')
        if kind == 'binData':
            return Binary(bytes.fromhex(text.replace('-', '')), UUID_SUBTYPE if family == 'uuid' else 0)
        if family == 'geojson':
            return geojson_of(text)
        if family == 'setarray':
            return text.split(',') if text else []
        if family == 'array':
            return list_of(text)
        if kind in ('object', 'array'):
            return json.loads(text)
        return text
    except (OverflowError, ValueError, ArithmeticError) as e:
        raise Refused(str(e) or type(e).__name__) from e


def from_bson(value, family):
    from bson.decimal128 import Decimal128
    if isinstance(value, Decimal128):
        return servers.number(value.to_decimal())
    if isinstance(value, bool):
        return '1' if value else '0'
    if isinstance(value, datetime.datetime):
        return canonical('moment', value.isoformat(' '))
    if isinstance(value, float):
        return canonical(family if family in ('float4', 'float8') else 'number', repr(value))
    if family == 'uuid':
        return re.sub(r'^(.{8})(.{4})(.{4})(.{4})(.{12})$', r'\1-\2-\3-\4-\5', bytes(value).hex())
    if isinstance(value, bytes):
        return value.hex()
    if family == 'geojson':
        return wkt_of(value)
    if family == 'setarray':
        return ','.join(value)
    if family == 'vector':
        return servers.floats(json.dumps(value))
    if family in ('json', 'bson', 'array'):
        return servers.document(json.dumps(value))
    return str(value)


def store_field(server, table, kind, family, text):
    if family == 'vector':
        value = [float(x) for x in json.loads(text)]
    else:
        value = to_bson(kind, family, text)
    found, stored = server.put(table, value)
    if stored != kind:
        return f'a value of the type {stored}'
    return from_bson(found, family)


# ── Saying it in words ────────────────────────────────────────────────────────────────────────────────────────────

def label(value, family='text'):
    if value is None:
        return 'NULL'
    if family == 'bytes' and not value:
        return 'no bytes at all'
    known = {'': 'the empty text', 'ab  ': 'spaces at the end', 'a\x00b': 'the character U+0000', column_types.EMOJI: '40 emoji', '00ff' * 9000: 'the bytes'}
    if value in known:
        return known[value]
    if set(value) == {'😀'}:
        return f'{len(value)} emoji'
    if set(value) == {'?'}:
        return 'question marks'
    if re.fullmatch(r'[1-9]\d{30,}', value) and len(set(value)) == 1:
        return f'{len(value)} digits'
    if re.fullmatch(r'0\.\d{25,}', value):
        return f'{len(value) - 2} digits after the point'
    return value if len(value) <= 60 else value[:57] + '…'


def said(error):
    text = re.sub(r'\s+', ' ', str(error.args[-1] if error.args else error)).strip()
    text = re.sub(r"^b'|DB-Lib error.*$|\\n.*$|\s*Help: http\S+|^\(\d+, ", '', text)
    return re.split(r' LINE 1| CONTEXT:| HINT:| DETAIL:| in table ', text)[0].strip(" '\"")[:200]


FAMILY_WORDS = {'text': 'as text', 'json': 'as JSON', 'number': 'as a number', 'bytes': 'as bytes', 'float8': 'as a float', 'seconds': 'as an interval', 'geojson': 'as GeoJSON', 'array': 'as a list', 'setarray': 'as a list'}
# Another name of the same thing : no other form
ALIKE = {('bits', 'number'), ('number', 'bool'), ('bool', 'number'), ('number', 'money'), ('number', 'msmoney'), ('money', 'number'), ('msmoney', 'number'), ('date', 'moment'), ('datetime', 'moment'), ('uuid', 'bytes'),
         ('text', 'shape'), ('json', 'bson'), ('money', 'msmoney'), ('msmoney', 'money'), ('text', 'pgshape'), ('uuid', 'uuidbytes'), ('months', 'pginterval_months'), ('seconds', 'pginterval_seconds')}


def move(server, tables, source, name, sample):
    """One type of a database in another one."""
    ddl, family, usual, special, kind = sample
    to_name, to_ddl, to_family, _ = column_types.TARGETS[kind][server.key]
    row = {'from': source, 'type': name, 'to': server.key, 'becomes': to_name, 'column': to_ddl, 'result': '', 'exceptions': []}
    if to_ddl is None:
        return {**row, 'result': 'not tried'}
    table = tables.get(to_ddl)
    if not table:                       # one table for each column, whatever is moved into it
        table = tables[to_ddl] = f'c_{len(tables)}'
        server.drop(table)
        if server.key != 'mongodb':
            server.run(f'CREATE TABLE {table} (v {to_ddl}{"" if server.key == "oracle" else " NULL"})')
    changed = False
    for value in usual + special:
        value = canonical(family, value) if family in servers.CANONICAL else value
        try:
            wire, text = forward(value, family, to_family)
            found = store_field(server, table, to_ddl, wire, text) if server.key == 'mongodb' else store(server, table, wire, text)
            found = as_source(found, value, family, to_family)
        except Refused as e:
            row['exceptions'].append({'value': label(value, family), 'refused': str(e)})
            changed |= value in usual
            continue
        except Exception as e:                                                      # the error of the driver, whichever it is
            row['exceptions'].append({'value': label(value, family), 'refused': said(e)})
            changed |= value in usual
            continue
        if found != value:
            ordinary = value in [canonical(family, one) if family in servers.CANONICAL else one for one in usual]
            if to_family == 'text' and found is not None and found.rstrip(' ') == value.rstrip(' '):
                spaces = 'padded' if len(found) > len(value) else 'trimmed'
                row['exceptions'].append({'value': label(value, family), 'becomes': f'{spaces} : {len(value)} characters are {len(found)}'})
                row['result'] = spaces if ordinary else row['result']
                continue
            row['exceptions'].append({'value': label(value, family), 'becomes': {'1': 'true', '0': 'false'}[found] if to_family == 'bool' else label(found)})
            changed |= ordinary
    other = family != to_family and (family, to_family) not in ALIKE
    row['result'] = 'changed' if changed else row['result'] or (FAMILY_WORDS.get(to_family, 'same') if other else 'same')
    return row


def kept_values(key):
    """The values a type of this database gives back as they were written : only these are moved. And the name its catalog has for the type."""
    server = servers.open_server(key)
    if key in ('mysql', 'mariadb'):
        server.run("SET sql_mode = ''")            # as old servers were : 0000-00-00 is there in many of them
    kept, stored = {}, {}
    for number, (name, (ddl, family, usual, special, kind)) in enumerate(column_types.SAMPLES[key].items()):
        kept[name] = (ddl, family, usual, special, kind)
        if ddl is None or key == 'mongodb':
            continue
        table = f's_{number}'
        server.drop(table)
        server.run(f'CREATE TABLE {table} (v {ddl})')
        stored[name] = server.stored_as(table)
        good = []
        for value in usual + special:
            wanted = canonical(family, value) if family in servers.CANONICAL else value
            try:
                found = store(server, table, family, value)
            except Exception as e:
                found = f'refused : {said(e)}'
            if found == wanted:
                good.append(value)
            elif value in usual:
                print(f'{key} {name} : {label(value)} is read as {label(found)}', file=sys.stderr)
        kept[name] = (ddl, family, [v for v in usual if v in good], [v for v in special if v in good], kind)
        server.drop(table)
    return kept, stored


def main():
    started = time.time()
    with ThreadPoolExecutor(6) as pool:
        found = dict(zip(column_types.ALL, pool.map(kept_values, column_types.ALL)))

        print(f'types read back : {time.time() - started:.0f} s', file=sys.stderr)

        def to(key):
            server, tables = servers.open_server(key), {}
            begun = time.time()
            moved = [move(server, tables, source, name, sample) for source in column_types.ALL if source != key for name, sample in found[source][0].items()]
            print(f'moved to {servers.NAMES[key]} : {time.time() - begun:.0f} s', file=sys.stderr)
            return moved
        rows = [row for part in pool.map(to, column_types.ALL) for row in part]
    names = {(db, name): i for db in column_types.ALL for i, name in enumerate(column_types.SAMPLES[db])}
    rows.sort(key=lambda r: (column_types.ALL.index(r['from']), names[r['from'], r['type']], column_types.ALL.index(r['to'])))
    os.makedirs(RESULTS, exist_ok=True)
    out = {'measured': datetime.date.today().isoformat(), 'versions': {key: servers.version_of(key) for key in column_types.ALL}, 'stored_as': {key: found[key][1] for key in column_types.ALL}, 'rows': rows}
    head = json.dumps({k: v for k, v in out.items() if k != 'rows'}, ensure_ascii=False, indent=1)[:-2]
    with open(os.path.join(RESULTS, 'type_conversions.json'), 'w', encoding='utf-8') as f:
        f.write(head + ',\n "rows": [\n' + ',\n'.join('  ' + json.dumps(row, ensure_ascii=False) for row in rows) + '\n ]\n}\n')
    counts = {}
    for row in rows:
        counts[row['result']] = counts.get(row['result'], 0) + 1
    print(len(rows), 'moves', counts)


if __name__ == '__main__':
    main()
