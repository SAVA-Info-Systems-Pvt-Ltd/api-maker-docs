"""
The tables of the docs as data : docs/data/<name>.json and <name>.csv, served at https://docs.apimaker.dev/data/.

A page keeps its tables in Markdown, and this reads them there, so a page and its files never say different things.
`build/mkdocs_hooks.py` runs it before every build and serve (write_if_changed) and gives each of those pages the
schema.org Dataset of its files (json_ld), which Google Dataset Search and AI assistants read.

Five datasets are measured on real databases : build/database_facts.py makes their rows, and the tables of their pages too.

One dataset does not come from a page : `supabase_api_surface`, the lists the engine is tested with
(crates/am-supabase/surface of the open repository). They are read again only by hand, when the engine is next to this
repository, since the docs must say what the released version does :

    python3 build/datasets.py      (npm run generate-datasets)

docs/data/index.json lists them all. The page https://apimaker.dev/datasets of the website is made from it.
The files are free to use with a link to API Maker (CC BY 4.0), like the ones of the website.
"""
import csv
import datetime
import io
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import database_facts  # noqa: E402

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS_DIR = os.path.join(ROOT_DIR, 'docs')
DATA_DIR = os.path.join(DOCS_DIR, 'data')
SURFACE_DIR = os.path.join(ROOT_DIR, '..', 'api-maker-community', 'api_maker_be', 'crates', 'am-supabase', 'surface')
SITE = 'https://docs.apimaker.dev/'
LICENSE = {'name': 'CC BY 4.0', 'url': 'https://creativecommons.org/licenses/by/4.0/'}
CREDIT = 'Credit API Maker (https://apimaker.dev) when you use this data.'
CATALOG = {'@type': 'DataCatalog', '@id': 'https://apimaker.dev/datasets#catalog', 'name': 'API Maker datasets',
           'url': 'https://apimaker.dev/datasets'}

# ── Reading the Markdown ──────────────────────────────────────────────────────────────────────────────────────────

FENCE_RE = re.compile(r'^\s*(```|~~~)')
HEADING_RE = re.compile(r'^(#{2,4})\s+(.+?)\s*(?:\{[^}]*#([\w-]+)[^}]*\})?\s*$')
CODE_RE = re.compile(r'(`+)\s?(.+?)\s?\1')
RULE_RE = re.compile(r'^\s*\|[\s:|-]+\|\s*$')


def read_page(page):
    with open(os.path.join(DOCS_DIR, *page.split('/')), encoding='utf-8') as f:
        return f.read()


def slug(title):
    """The anchor MkDocs gives a heading without one of its own."""
    text = re.sub(r'[^\w\s-]', '', re.sub(r'`', '', title)).strip().lower()
    return re.sub(r'[-\s]+', '-', text)


def cells_of(line):
    """The cells of a row. A pipe of a cell is written \\| ; one inside `code` is part of the code."""
    cells, cell, ticks, i = [], '', 0, 0
    line = line.strip()[1:]
    while i < len(line):
        if line.startswith('\\|', i):
            cell, i = cell + '|', i + 2
            continue
        if line[i] == '`':
            run = len(re.match(r'`+', line[i:]).group(0))
            ticks = 0 if ticks == run else ticks or run
            cell, i = cell + '`' * run, i + run
            continue
        if line[i] == '|' and not ticks:
            cells.append(cell.strip())
            cell = ''
        else:
            cell += line[i]
        i += 1
    if cell.strip():
        cells.append(cell.strip())
    return cells


def tables(markdown):
    """Every table of a page : its heading, the anchor of that heading, its columns, its rows as {column: cell}."""
    found, fenced, title, anchor, lines = [], False, '', '', markdown.split('\n')
    i = 0
    while i < len(lines):
        line = lines[i]
        if FENCE_RE.match(line):
            fenced = not fenced
        heading = None if fenced else HEADING_RE.match(line)
        if heading:
            title, anchor = heading.group(2), heading.group(3) or slug(heading.group(2))
        if not fenced and line.lstrip().startswith('|') and i + 1 < len(lines) and RULE_RE.match(lines[i + 1]):
            columns, rows = cells_of(line), []
            i += 2
            while i < len(lines) and lines[i].lstrip().startswith('|'):
                cells = cells_of(lines[i])
                if len(cells) > len(columns):
                    raise ValueError(f'datasets.py : a row under "{title}" has more cells than columns : {lines[i][:120]}')
                rows.append(dict(zip(columns, cells + [''] * (len(columns) - len(cells)))))
                i += 1
            found.append({'title': plain(title), 'anchor': anchor, 'columns': columns, 'rows': rows})
            continue
        i += 1
    return found


def plain(text):
    """Markdown as plain text : links as their words, code and bold without their marks."""
    codes = []

    def keep(m):
        codes.append(m.group(2))
        return f'\x00{len(codes) - 1}\x00'

    text = re.sub(r'\s*\(\[[^\]]*\]\([^)]*\)\)', '', text)     # « … ([Storage](storage.md)) » : a link which only says where to read on
    text = CODE_RE.sub(keep, text)
    text = re.sub(r'!?\[([^\]]*)\]\([^)]*\)', r'\1', text)
    text = re.sub(r'<br\s*/?>', ' ', text)
    text = re.sub(r'</?[a-z][^>]*>', '', text).replace('**', '')
    text = re.sub(r'\x00(\d+)\x00', lambda m: codes[int(m.group(1))], text)
    return re.sub(r'\s+', ' ', text).strip()


def codes_in(cell):
    return [m.group(2) for m in CODE_RE.finditer(cell)]


def items_of(cell):
    """The parts of a cell between its commas, a comma in brackets or in `code` left alone."""
    parts, part, depth, code = [], '', 0, False
    for char in cell:
        if char == '`':
            code = not code
        elif not code and char in '([{':
            depth += 1
        elif not code and char in ')]}':
            depth -= 1
        if char == ',' and not depth and not code:
            parts.append(part.strip())
            part = ''
        else:
            part += char
    return [p for p in parts + [part.strip()] if p]


def messages_of(cell):
    """The messages of a cell : several in `code` with commas between them are told apart by a bar."""
    items = items_of(cell)
    return ' | '.join(plain(item) for item in items) if len(items) > 1 and all(CODE_RE.fullmatch(item) for item in items) else plain(cell)


def section_text(markdown, anchor):
    """What a page says under one heading, as plain text : its code blocks left out."""
    out, inside, fenced = [], False, False
    for line in markdown.split('\n'):
        if FENCE_RE.match(line):
            fenced = not fenced
            if out:
                out[-1] = re.sub(r'\s*:$', '.', out[-1])     # « … like this : », and the code is left out
            continue
        heading = None if fenced else HEADING_RE.match(line)
        if heading:
            if inside:
                break
            inside = (heading.group(3) or slug(heading.group(2))) == anchor
            continue
        if inside and not fenced and line.strip() and not line.lstrip().startswith(('<', '---', '|')):
            out.append(re.sub(r'^\s*(?:[-*]|\d+\.)\s+', '', line.strip()))
    return plain(' '.join(out))


def url_of(page, anchor=''):
    return SITE + re.sub(r'\.md$', '.html', page) + (f'#{anchor}' if anchor else '')


# ── The rows of each dataset ──────────────────────────────────────────────────────────────────────────────────────

ERRORS_PAGE = 'v4/docs/supabase/error-codes.md'
COMPATIBILITY_PAGE = 'v4/docs/supabase/compatibility.md'
TYPES_PAGE = 'v4/docs/schema/data-types.md'
FIND_PAGE = 'v4/docs/apis-all/query-params/find.md'
SECURITY_PAGE = 'v4/docs/apis-security/api-security-report-reference.md'
MESSAGES_PAGE = 'v4/docs/apis-all/error-codes.md'
COLUMN_TYPES_PAGE = 'v4/docs/databases/data-types.md'
DATABASE_ERRORS_PAGE = 'v4/docs/databases/error-codes.md'
POSTGRESQL_ERRORS_PAGE = 'v4/docs/databases/postgresql-error-codes.md'
STRINGS_PAGE = 'v4/docs/Database-connection-string/index.md'


def supabase_error_codes():
    markdown = read_page(ERRORS_PAGE)
    services = {'rest': 'Database REST (PostgREST)', 'postgresql': 'PostgreSQL', 'auth': 'Auth', 'storage': 'Storage', 'functions': 'Edge Functions'}
    rows = []
    for table in tables(markdown):
        if table['anchor'] not in services:
            continue
        code, status, says, fix = table['columns']
        for row in table['rows']:
            above = re.fullmatch(r'\[Above\]\(#([\w-]+)\)', row[fix])
            text = section_text(markdown, above.group(1)) if above else re.sub(r'\s*:\s*above$', '', plain(row[fix]))
            if not text:
                raise ValueError(f'datasets.py : no fix for {row[code]} of {ERRORS_PAGE}')
            for one in codes_in(row[code]) or ['']:
                rows.append({
                    'service': services[table['anchor']], 'code': one, 'http_status': plain(row[status]), 'message': messages_of(row[says]),
                    'fix': text, 'url': url_of(ERRORS_PAGE, above.group(1) if above else table['anchor']),
                })
    return rows


def supabase_compatibility():
    rows = []
    for table in tables(read_page(COMPATIBILITY_PAGE)):
        for cells in table['rows']:
            row = {name: plain(cell) for name, cell in cells.items()}
            if table['anchor'] == 'works':
                rows.append({'part': row['Supabase'], 'state': 'done' if row['State'] == 'Done' else 'not needed', 'on_supabase': '', 'on_api_maker': row['API Maker']})
            elif table['anchor'] == 'not-yet':
                rows.append({'part': row['Part'], 'state': 'not there', 'on_supabase': row['What is not there'], 'on_api_maker': row['In its place']})
            elif table['anchor'] == 'different':
                rows.append({'part': row['Part'], 'state': 'different on purpose', 'on_supabase': row['On Supabase'], 'on_api_maker': row['On API Maker']})
    return rows


def database_types_as_json():
    enterprise = {'SQL Server', 'Oracle'}
    rows = []
    for table in tables(read_page(TYPES_PAGE)):
        if table['columns'] != ['Type', 'Read as']:
            continue
        for row in table['rows']:
            items, read_as = items_of(row['Type']), items_of(row['Read as'])
            paired = len(items) == len(read_as) > 1 and all(CODE_RE.fullmatch(one) for one in read_as)     # `point`, `circle`
            for i, item in enumerate(items):
                named = re.match(r'^(`[^`]+`|[^(`]+?)…?(?:\s*\((.*)\))?$', item)
                rows.append({
                    'database': table['title'], 'type': plain(named.group(1)), 'detail': plain(named.group(2) or ''),
                    'json': plain(read_as[i] if paired else row['Read as']), 'edition': 'API Maker Enterprise' if table['title'] in enterprise else 'API Maker',
                })
    return rows


def mongodb_operators_to_sql():
    markdown = read_page(FIND_PAGE)
    found = tables(markdown)
    regex = next(t for t in found if t['anchor'] == 'regular-expressions')
    database, example = regex['columns']
    of_regex = ' ; '.join(f'{plain(row[database])} : {plain(row[example])}' for row in regex['rows'] if row[database] != 'MongoDB')
    groups = {'comparison', 'logical', 'element', 'evaluation', 'array', 'bitwise', 'geospatial', 'of-api-maker'}
    mongodb_only = {'array', 'geospatial'}
    rows = []
    for table in found:
        if table['anchor'] not in groups or table['columns'][:2] != ['Operator', 'Example']:
            continue
        for row in table['rows']:
            operators = codes_in(row['Operator']) or [plain(row['Operator'])]
            sql_cell = row.get('SQL', '')
            alone = table['anchor'] in mongodb_only or sql_cell == 'MongoDB'
            sqls, returned = codes_in(sql_cell), items_of(row.get('Rows returned', ''))
            for i, operator in enumerate(operators):
                if alone:
                    sql = ''
                elif '#regular-expressions' in sql_cell:
                    sql = of_regex
                elif operator == '$like':
                    sql = "LIKE 'Bob%'"
                elif operator == '$isNull':
                    sql = 'IS NULL, IS NOT NULL'
                elif len(operators) > 1 and len(sqls) == len(operators):
                    sql = sqls[i]       # `$gt`, `$gte` : `>`, `>=`
                else:
                    sql = plain(sql_cell)
                # `$gt`, `$gte` share an example : each row has its own
                example = plain(row['Example'])
                if len(operators) > 1 and f'"{operator}"' not in example:
                    example = example.replace(f'"{operators[0]}"', f'"{operator}"').replace(f'"{operators[-1]}"', f'"{operator}"')
                rows.append({
                    'group': 'API Maker' if table['anchor'] == 'of-api-maker' else table['title'], 'operator': operator, 'example': example,
                    'rows_returned': plain(returned[i] if len(operators) > 1 and len(returned) == len(operators) else row.get('Rows returned', '')), 'on_sql_databases': 'no' if alone else 'yes', 'sql': sql,
                })
    return rows


def api_security_checks():
    rows, category = [], ''
    for table in tables(read_page(SECURITY_PAGE)):
        if table['columns'][:3] != ['Finding', 'Severity', 'What it means']:
            continue
        code_scan = 'One click fix' in table['columns']
        for row in table['rows']:
            if not row['Severity']:
                category = plain(row['Finding'])
                continue
            for rule in [code for code in codes_in(row['Finding']) if re.fullmatch(r'[A-Z][A-Z_]{5,}', code)]:
                rows.append({
                    'rule': rule, 'category': 'Code' if code_scan else category, 'finding': re.sub(r'\s*\([A-Z_, ]+\)$', '', plain(row['Finding'])),
                    'severity': plain(row['Severity']), 'what_it_means': plain(row['What it means']), 'one_click_fix': plain(row.get('One click fix', '')),
                })
    return rows


def api_maker_error_messages():
    rows = []
    for table in tables(read_page(MESSAGES_PAGE)):
        if table['columns'] != ['Code', 'Message', 'When']:
            continue
        for row in table['rows']:
            for code in re.findall(r'AM_\d{5}', row['Code']):
                rows.append({'code': code, 'area': table['title'], 'message': plain(row['Message']), 'when': plain(row['When'])})
    return sorted(rows, key=lambda row: row['code'])


# The lists of the engine : the name of the file, what it is about, where its names come from
SURFACE = [
    ('settings', 'Settings', 'Supabase CLI 3.8.0'), ('auth', 'Auth', 'GoTrue 2.200.0'), ('data_api', 'Database REST', 'PostgREST 16.8'),
    ('storage', 'Storage', 'storage-api 1.112.34'), ('realtime', 'Realtime', 'Realtime 2.194.4'), ('functions', 'Edge Functions', 'Documentation of Supabase'),
    ('client', 'supabase-js', 'supabase-js 2.121.0'), ('cli', 'Command line', 'Supabase CLI 3.6.0'),
]
STATES = {
    'same': 'Works as on Supabase : the comparison asked both and found no difference',
    'local': "Only for Supabase's own programs or the client itself : an app sees no difference",
    'different': 'Done in another way, on purpose : on_api_maker says how',
    'absent': 'API Maker has no such thing : on_api_maker says why',
}


def supabase_api_surface():
    """The lists of the engine, or None when it is not next to this repository."""
    if not os.path.isdir(SURFACE_DIR):
        return None
    rows = []
    for name, area, source in SURFACE:
        with open(os.path.join(SURFACE_DIR, f'{name}.txt'), encoding='utf-8') as f:
            head, _, body = f.read().partition('\n\n')
        # The version is written here too, since it is a word of the page : an engine which moved on is told
        version = re.search(r'\d+(?:\.\d+)+$', source)
        if version and version.group(0) not in head:
            raise ValueError(f'datasets.py : {name}.txt is no longer about {source} : change SURFACE')
        group = ''
        for line in body.split('\n'):
            line = line.strip()
            if line.startswith('#'):
                group = plain(line.lstrip('# '))
            if not line or line.startswith('#'):
                continue
            named, state, *said = line.split(' | ')
            if state not in STATES:
                raise ValueError(f'datasets.py : {name}.txt : "{state}" of {named} is no state')
            thing, _, default = named.partition(' = ') if name == 'settings' else (named, '', '')
            rows.append({
                'area': area, 'group': group[:1].upper() + group[1:], 'name': thing, 'default': default, 'state': state,
                'on_api_maker': plain(' | '.join(said)), 'read_from': source,
            })
    return rows


# ── The datasets ──────────────────────────────────────────────────────────────────────────────────────────────────

DATASETS = [
    {
        'name': 'supabase_api_surface', 'page': COMPATIBILITY_PAGE, 'anchor': 'data', 'rows': supabase_api_surface, 'by_hand': True,
        'title': 'Supabase API surface : every setting, endpoint, operator, method and command',
        'description': 'Everything Supabase exposes to an app, one row each : the settings of config.toml with their defaults, the endpoints of Auth, '
                       'Storage, Realtime and Edge Functions, the operators, headers and error codes of the REST API (PostgREST), the methods of '
                       'supabase-js and the commands of the Supabase CLI. Each row says whether API Maker does the same, does it in another way, or '
                       'has no such thing. The names were read out of the sources and the documentation of Supabase, with their versions.',
        'keywords': ['Supabase', 'PostgREST', 'GoTrue', 'supabase-js', 'Supabase CLI', 'config.toml', 'API reference', 'compatibility', 'API Maker'],
        'published': '2026-12-31', 'legend': STATES,
        'technique': "A program reads the names out of Supabase's sources. A row which says « same » was asked of Supabase and of API Maker, and the answers were compared.",
        'columns': {
            'area': 'The part of Supabase', 'group': 'The kind of thing inside that part, where the list has kinds', 'name': 'The setting, endpoint, operator, method or command',
            'default': 'The default value of a setting', 'state': 'same, local, different or absent', 'on_api_maker': 'What API Maker does, when it is not the same',
            'read_from': 'The program and the version the name was read from',
        },
    },
    {
        'name': 'supabase_compatibility', 'page': COMPATIBILITY_PAGE, 'anchor': 'works', 'rows': supabase_compatibility,
        'title': 'Supabase features on API Maker : what works, what is different, what is not there',
        'description': 'The parts of Supabase, from the database REST API to Auth, Storage, Realtime, Edge Functions, Queues and the command line, and what '
                       'each one is on API Maker : done, not needed, not there, or different on purpose, with what to use in its place.',
        'keywords': ['Supabase', 'Supabase alternative', 'Supabase compatible', 'feature comparison', 'self-hosted', 'API Maker'],
        'published': '2026-12-31',
        'columns': {
            'part': 'The part of Supabase', 'state': 'done, not needed, not there, or different on purpose',
            'on_supabase': 'What Supabase does, for a part which is not there or different', 'on_api_maker': 'Where API Maker does it, or what to use in its place',
        },
    },
    {
        'name': 'supabase_error_codes', 'page': ERRORS_PAGE, 'anchor': 'data', 'rows': supabase_error_codes,
        'title': 'Supabase error codes : status, message and fix',
        'description': 'The errors of Supabase an app meets : the PGRST codes of the REST API, the codes of PostgreSQL behind them, the codes of Auth, Storage '
                       'and Edge Functions. Each row has the HTTP status, the message as the server says it, and how to fix it.',
        'keywords': ['Supabase', 'error codes', 'PostgREST', 'PGRST116', 'PGRST205', '42501', 'row level security', 'Supabase Auth', 'Supabase Storage', 'Edge Functions'],
        'published': '2026-12-31',
        'columns': {
            'service': 'The part of Supabase which answers the error', 'code': 'The code of the error, empty when the error has none', 'http_status': 'The HTTP status of the answer',
            'message': 'What the error says, « … » for what differs from case to case, a bar between several messages', 'fix': 'What it means and what to do', 'url': 'The place in the docs which explains it',
        },
    },
    {
        'name': 'database_type_conversions', 'page': COLUMN_TYPES_PAGE, 'anchor': 'data', 'rows': database_facts.conversions,
        'title': 'Column types from one database to another : 1,165 conversions, each one tried',
        'description': 'What each column type of MySQL, MariaDB, PostgreSQL, SQL Server, Oracle and MongoDB becomes on the five others. The edge values of every type were stored, '
                       'moved and read back on real servers : each row says whether they came back the same, which values the new database refuses, and which ones it changes.',
        'keywords': ['data type mapping', 'MySQL to PostgreSQL', 'SQL Server to PostgreSQL', 'Oracle to PostgreSQL', 'PostgreSQL to MySQL', 'MongoDB to PostgreSQL', 'database migration', 'column types', 'schema conversion'],
        'published': '2026-12-31', 'legend': database_facts.RESULTS_LEGEND, 'legend_name': 'results',
        'technique': 'A program makes a column of the type in the first database and stores the smallest, the largest and awkward values. It writes what it reads there into the new column, reads it back, and compares.',
        'columns': {
            'from_database': 'The database the column is in', 'from_type': 'Its type', 'to_database': 'The database it goes to', 'to_type': 'The type to give it there', 'result': 'What happened to the values : see results',
            'what_changes': 'The values which came back different, or which the new database refused', 'note': 'What to know before the move',
        },
    },
    {
        'name': 'database_column_types', 'page': COLUMN_TYPES_PAGE, 'anchor': 'all', 'rows': database_facts.types,
        'title': 'Column types of six databases, side by side',
        'description': 'Every column type of MySQL, MariaDB, PostgreSQL, SQL Server and Oracle, and every type of a MongoDB field : what it holds, its other names, since which version it is there, '
                       'what the catalog of the database calls it, and its equivalent on each of the other databases.',
        'keywords': ['data types', 'SQL data types', 'MySQL', 'MariaDB', 'PostgreSQL', 'SQL Server', 'Oracle', 'MongoDB', 'BSON types', 'equivalent types', 'information_schema'],
        'published': '2026-12-31',
        'columns': {
            'database': 'The database', 'type': 'The type : n is a length, p a precision, s a scale', 'also_called': 'Other names of the same type', 'group': 'The kind of values', 'holds': 'What it holds',
            'since': 'The first version which has it, when it is a recent one, or the extension it comes with', 'deprecated': 'yes when the database says not to use it any more', 'tried_as': 'The column which was made for the test', 'catalog_says': 'What the catalog of the database calls that column',
            **{f'on_{key}': f'The type to use on {name}' for key, name in database_facts.NAMES.items()},
        },
    },
    {
        'name': 'database_error_codes', 'page': DATABASE_ERRORS_PAGE, 'anchor': 'data', 'rows': database_facts.errors,
        'title': 'Database error codes compared : MySQL, MariaDB, PostgreSQL, SQL Server, Oracle and MongoDB',
        'description': 'The same mistake on six databases : a duplicate key, a deadlock, a missing table, a wrong password and 38 more. Each row has the code, the SQLSTATE and the message as the server '
                       'said it when the mistake was made on purpose, whether trying again helps, the HTTP status an API should answer, and what to do.',
        'keywords': ['database error codes', 'SQLSTATE', 'MySQL error 1062', 'PostgreSQL 23505', 'SQL Server 2627', 'ORA-00001', 'MongoDB E11000', 'deadlock', 'error handling', 'retry', 'HTTP status'],
        'published': '2026-12-31',
        'technique': 'Each error was brought about on purpose on a server of each database, with the statement in the column example, and the answer was kept.',
        'columns': {
            'error': 'The error, the same name on every database', 'what_happened': 'The error in a sentence', 'database': 'The database', 'code': 'The code its drivers give', 'sqlstate': 'The SQLSTATE, on databases which send one', 'name': 'The name of the code, where it has one',
            'message': 'What the server says, « … » for what differs from case to case', 'example_message': 'What it said in the test', 'example': 'The statement which brings the error', 'try_again': 'yes, later or no : whether the same statement can succeed the next time',
            'http_status': 'The HTTP status an API should answer', 'what_to_do': 'What to do', 'group': 'The kind of error', 'seen_on': 'The version it was seen on',
        },
    },
    {
        'name': 'postgresql_error_codes', 'page': POSTGRESQL_ERRORS_PAGE, 'anchor': 'data', 'rows': database_facts.postgresql_errors,
        'title': 'PostgreSQL error codes with their HTTP status and what to do',
        'description': 'Every error code (SQLSTATE) of PostgreSQL 18 : its name, its class, what it means and what to do, whether trying again helps, and the HTTP status PostgREST, the REST API of Supabase, '
                       'answers it with, for a visitor and for someone who is signed in. The statuses were measured, one call for each code.',
        'keywords': ['PostgreSQL error codes', 'SQLSTATE', 'PostgREST', 'Supabase', 'HTTP status', '23505', '42P01', '42501', '40001', 'error handling'],
        'published': '2026-12-31',
        'technique': 'The list is errcodes.txt of the server. A function raises each code, and is called through PostgREST 16.8 without and with a signed-in role.',
        'columns': {
            'code': 'The code, five characters', 'name': 'Its name : two when PostgreSQL has two', 'class': 'Its first two characters', 'class_name': 'What the class is about', 'rest_status_visitor': 'The HTTP status PostgREST answers a visitor', 'rest_status_signed_in': 'The HTTP status it answers someone who is signed in',
            'try_again': 'yes, later or no', 'what_to_do': 'What it means and what to do',
        },
    },
    {
        'name': 'database_connection_strings', 'page': STRINGS_PAGE, 'anchor': 'data', 'rows': database_facts.strings,
        'title': 'Connection strings of six databases for 73 drivers and tools',
        'description': 'The connection string of PostgreSQL, MySQL, MariaDB, SQL Server, Oracle and MongoDB for Node.js, Python, Go, Java, .NET, PHP, Ruby, Rust and the command line. Every one was opened '
                       'against a real server with a password full of special characters. Each row says how to write the password, whether the connection is encrypted, and where the driver puts the code of an error.',
        'keywords': ['connection string', 'PostgreSQL', 'MySQL', 'MariaDB', 'SQL Server', 'Oracle', 'MongoDB', 'JDBC', 'SQLAlchemy', 'Prisma', 'ODBC', 'sslmode', 'default port', 'percent-encode password'],
        'published': '2026-12-31',
        'technique': 'A program in each language opens the string with its driver, on a server which offers TLS with a certificate nobody signed, and asks the server whether the connection is encrypted.',
        'columns': {
            'database': 'The database', 'language': 'Where it is used', 'driver': 'The driver or the tool', 'driver_version': 'The version which was tried', 'connection_string': 'The string : USER, PASSWORD, HOST, PORT and DATABASE stand for yours',
            'password': 'How the password is written in it', 'default_port': 'The usual port of the database', 'used_as': 'Where the string goes', 'encrypted': 'Whether the connection was encrypted with this very string', 'with_tls': 'The string which asks for TLS, where the string can',
            'tls_checks_certificate': 'Whether that one refused the certificate nobody signed', 'duplicate_key_error': 'The fields of the error of this driver which hold the code, with their values for a duplicate key', 'note': 'What to know',
        },
    },
    {
        'name': 'mongodb_operators_to_sql', 'page': FIND_PAGE, 'anchor': 'data', 'rows': mongodb_operators_to_sql,
        'title': 'MongoDB query operators and their SQL',
        'description': 'The query operators of a MongoDB filter ($in, $gt, $regex, $not, $exists, $bitsAllSet and the others), each with an example, the rows it '
                       'returns, and the SQL API Maker writes for it on MySQL, MariaDB, PostgreSQL, SQL Server and Oracle. It also says which operators no SQL table can answer.',
        'keywords': ['MongoDB', 'query operators', 'SQL', 'MongoDB to SQL', 'PostgreSQL', 'MySQL', 'SQL Server', 'Oracle', '$regex', '$in', 'filter'],
        'published': '2026-12-31',
        'columns': {
            'group': 'The kind of operator', 'operator': 'The operator', 'example': 'A filter which uses it', 'rows_returned': 'Which rows the example returns',
            'on_sql_databases': 'yes when API Maker answers it on a SQL database too', 'sql': 'The SQL written for it',
        },
    },
    {
        'name': 'database_types_as_json', 'page': TYPES_PAGE, 'anchor': 'data', 'rows': database_types_as_json,
        'title': 'Database column types as JSON : MongoDB, MySQL, MariaDB, PostgreSQL, SQL Server and Oracle',
        'description': 'How the column types with no obvious JSON form come out of a REST API : vectors, JSON, bytes, shapes, intervals, arrays, decimals and '
                       'large numbers of six databases, one row for each type, with the JSON value API Maker reads it as.',
        'keywords': ['data types', 'JSON', 'PostgreSQL', 'MySQL', 'MariaDB', 'SQL Server', 'Oracle', 'MongoDB', 'pgvector', 'VECTOR', 'jsonb', 'bytea', 'REST API'],
        'published': '2026-12-31',
        'columns': {
            'database': 'The database', 'type': 'The column type', 'detail': 'The version which has it, or which of its kinds are meant',
            'json': 'The JSON value it is read as', 'edition': 'The edition of API Maker which connects to that database',
        },
    },
    {
        'name': 'api_security_checks', 'page': SECURITY_PAGE, 'anchor': 'data', 'rows': api_security_checks,
        'title': 'API security checks : findings, severity and what they mean',
        'description': 'The checks the APIs Security Report of API Maker makes on the settings and the code of a backend : rows open to everybody, public APIs, '
                       'broad rights, weak tokens, secrets in code, SQL injection, SSRF, mass assignment and the others. Each row has its rule, severity and meaning.',
        'keywords': ['API security', 'security checklist', 'broken object level authorization', 'SQL injection', 'SSRF', 'mass assignment', 'code scan', 'REST API', 'API Maker'],
        'published': '2026-12-31',
        'columns': {
            'rule': 'The name of the rule', 'category': 'What is checked : rows, public access, rights, auth providers, hygiene or code', 'finding': 'The finding in words',
            'severity': 'How bad it is, and when it is worse', 'what_it_means': 'What an attacker or a caller could do', 'one_click_fix': 'What the fix button does, when there is one',
        },
    },
    {
        'name': 'api_maker_error_messages', 'page': MESSAGES_PAGE, 'anchor': 'data', 'rows': api_maker_error_messages,
        'title': 'API Maker error messages, AM_00001 to AM_00125',
        'description': 'The error messages of the API Maker engine : the code, the text of the message with its variables, the part of the engine it belongs to, '
                       'and when it is answered. Made for error handling in apps, translations and AI assistants.',
        'keywords': ['API Maker', 'error codes', 'error messages', 'REST API', 'validation errors'],
        'published': '2026-12-31',
        'columns': {'code': 'The code of the message', 'area': 'What it is about', 'message': 'The text, {…} for a value of the request', 'when': 'When it is answered, and what to check'},
    },
]


# ── Writing the files ─────────────────────────────────────────────────────────────────────────────────────────────

def _read_json(name):
    try:
        with open(os.path.join(DATA_DIR, f'{name}.json'), encoding='utf-8') as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def _write(file, text):
    path = os.path.join(DATA_DIR, file)
    if os.path.isfile(path):
        with open(path, encoding='utf-8', newline='') as f:
            if f.read() == text:
                return False
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(text)
    return True


def _json_text(head, key, rows):
    """The head as JSON, then a line for each row : a change of one row is a change of one line."""
    text = json.dumps(head, ensure_ascii=False, indent=2)[:-2]
    return text + f',\n  "{key}": [\n' + ',\n'.join('    ' + json.dumps(row, ensure_ascii=False) for row in rows) + '\n  ]\n}\n'


def _csv_text(columns, rows):
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=columns, lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue()


def _entry(dataset, kept, today):
    """What index.json says of a dataset, and its rows. The day is the one its rows changed on."""
    name, columns = dataset['name'], list(dataset['columns'])
    rows = dataset['rows']()
    if rows is None:
        if not kept:
            raise ValueError(f'datasets.py : {name} needs the engine next to this repository : {SURFACE_DIR}')
        rows = kept['rows']
    if not rows or any(list(row) != columns for row in rows):
        raise ValueError(f'datasets.py : the rows of {name} are not the ones its columns name')
    date = kept['date'] if kept and kept['rows'] == rows else today
    return {
        'name': name, 'title': dataset['title'], 'description': dataset['description'], 'page': url_of(dataset['page'], dataset['anchor']),
        'published': dataset['published'], 'date': max(date, dataset['published']), 'rows': len(rows), 'columns': dataset['columns'],
        'keywords': dataset['keywords'],
        'files': [{'format': kind, 'url': f'{SITE}data/{name}.{kind}'} for kind in ('json', 'csv')],
    }, rows


def write_if_changed(by_hand=False):
    """Writes the files which changed, and gives their names. `by_hand` reads the lists of the engine again too."""
    written, entries, today = [f'{file} (docs/v4/common/data)' for file in database_facts.write_parts()], [], datetime.date.today().isoformat()
    for dataset in DATASETS:
        kept = _read_json(dataset['name'])
        if dataset.get('by_hand') and not by_hand and kept:
            dataset = {**dataset, 'rows': lambda: None}
        entry, rows = _entry(dataset, kept, today)
        entries.append(entry)
        head = {
            'name': entry['title'], 'description': entry['description'], 'page': entry['page'], 'license': LICENSE, 'credit': CREDIT, 'date': entry['date'],
            'columns': entry['columns'], **({dataset.get('legend_name', 'states'): dataset['legend']} if dataset.get('legend') else {}),
        }
        for file, text in ((f'{entry["name"]}.json', _json_text(head, 'rows', rows)), (f'{entry["name"]}.csv', _csv_text(list(entry['columns']), rows))):
            if _write(file, text):
                written.append(file)
    index = {'name': CATALOG['name'], 'page': CATALOG['url'], 'license': LICENSE, 'credit': CREDIT}
    if _write('index.json', _json_text(index, 'datasets', entries)):
        written.append('index.json')
    return written


# ── The structured data of the pages ──────────────────────────────────────────────────────────────────────────────

def json_ld(src_uri, version=''):
    """The schema.org Dataset of each dataset of a page (theme_overrides/main.html writes them). `version` : the release of
    API Maker the docs are about."""
    listed = {entry['name']: entry for entry in (_read_json('index') or {}).get('datasets', [])}
    found = []
    for dataset in DATASETS:
        entry = listed.get(dataset['name'])
        if dataset['page'] != src_uri or not entry:
            continue
        found.append({
            '@type': 'Dataset', '@id': f'{url_of(src_uri)}#dataset-{dataset["name"].replace("_", "-")}', 'name': entry['title'], 'description': entry['description'],
            'url': entry['page'], 'datePublished': entry['published'], 'dateModified': entry['date'], 'inLanguage': 'en',
            'creator': {'@id': 'https://apimaker.dev/#organization'}, 'publisher': {'@id': 'https://apimaker.dev/#organization'},
            'license': LICENSE['url'], 'isAccessibleForFree': True, 'keywords': entry['keywords'], 'includedInDataCatalog': CATALOG,
            **({'version': version} if version else {}),
            **({'measurementTechnique': dataset['technique']} if dataset.get('technique') else {}),
            'variableMeasured': [{'@type': 'PropertyValue', 'name': name, 'description': text} for name, text in entry['columns'].items()],
            'distribution': [
                {'@type': 'DataDownload', 'encodingFormat': {'json': 'application/json', 'csv': 'text/csv'}[file['format']], 'contentUrl': file['url'],
                 'contentSize': _size(f'{dataset["name"]}.{file["format"]}')}
                for file in entry['files']
            ],
        })
    return found


def _size(file):
    return f'{max(1, round(os.path.getsize(os.path.join(DATA_DIR, file)) / 1024))} KB'


if __name__ == '__main__':
    changed = write_if_changed(by_hand=True)
    print('\n'.join(f'docs/data/{file}' for file in changed) or 'docs/data is up to date')
    for item in _read_json('index')['datasets']:
        print(f'{item["rows"]:>5} rows  {item["name"]}')
