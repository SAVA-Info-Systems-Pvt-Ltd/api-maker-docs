"""Three subjects about databases, measured on real servers (build/database-facts/) : the types of a column and what they become on
another database, the errors, and the connection strings. This makes the rows of their datasets (datasets.py) and the tables of their pages :

    docs/v4/common/data/<name>.md      brought into a page with  --8<-- "docs/v4/common/data/<name>.md"

so a page and its data file never say different things. `mkdocs build` writes them again when a list or a result changed.
"""
import json
import os
import re
import sys

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FACTS_DIR = os.path.join(ROOT_DIR, 'build', 'database-facts')
PARTS_DIR = os.path.join(ROOT_DIR, 'docs', 'v4', 'common', 'data')
sys.path.insert(0, FACTS_DIR)
import column_types  # noqa: E402
import errors_list  # noqa: E402
import postgresql_help  # noqa: E402
import strings_list  # noqa: E402

NAMES = {'mysql': 'MySQL', 'mariadb': 'MariaDB', 'postgresql': 'PostgreSQL', 'sqlserver': 'SQL Server', 'oracle': 'Oracle', 'mongodb': 'MongoDB'}
_results = {}


def results(name):
    if name not in _results:
        with open(os.path.join(FACTS_DIR, 'results', f'{name}.json'), encoding='utf-8') as f:
            _results[name] = json.load(f)
    return _results[name]


# ── Column types ──────────────────────────────────────────────────────────────────────────────────────────────────

RESULTS_LEGEND = {
    'same': 'Every value came back as it was, but for the ones which what_changes names',
    'padded': 'The text comes back with spaces up to the length of the column', 'trimmed': 'The text comes back without the spaces at its end',
    'changed': 'Ordinary values come back different : what_changes says how',
    'as text': 'No such type there : the value is kept as a text', 'as JSON': 'No such type there : the value is kept as JSON', 'as a list': 'The value becomes a list', 'as a number': 'No such type there : a number says the same',
    'as a float': 'A decimal number becomes a binary one, with about 15 digits', 'as an interval': 'No such type there : a duration says the same', 'as GeoJSON': 'The shape becomes a document in the form of GeoJSON',
    'not tried': 'The server of the test had no such type',
}


def change_text(one, code=False):
    """« 0000-00-00 : refused » : what happened to one value."""
    value = f'`{one["value"]}`' if code and re.search(r'\d|[{(/"]', one['value']) and not re.search(r'[a-z]{4,} ', one['value']) else one['value']
    if 'refused' in one:
        return f'{value} : refused'
    after = f'`{one["becomes"]}`' if code and re.search(r'\d|[{(/"]', one['becomes']) and ' : ' not in one['becomes'] else one['becomes']
    return f'{value} : {"NULL" if after == "NULL" else after}' if one['becomes'].startswith(('padded', 'trimmed')) else f'{value} becomes {after}'


def move_note(row):
    """What the list says of a move. A type which was renamed or given another twin since the measurement has to be measured again."""
    twin = column_types.TARGETS[column_types.SAMPLES[row['from']][row['type']][4]][row['to']]
    if twin[0] != row['becomes'] or twin[1] != row['column']:
        raise ValueError(f'database_facts.py : {row["type"]} of {row["from"]} is {twin[0]} on {row["to"]} now : run measure_types.py')
    return twin[3]


def conversions():
    rows = []
    for row in results('type_conversions')['rows']:
        rows.append({
            'from_database': NAMES[row['from']], 'from_type': row['type'], 'to_database': NAMES[row['to']], 'to_type': row['becomes'], 'result': row['result'],
            'what_changes': ' ; '.join(change_text(one) for one in row['exceptions']), 'note': move_note(row).replace('`', ''),
        })
    return rows


def types():
    known, stored = column_types.known_types(), results('type_conversions')['stored_as']
    becomes = {(row['from'], row['type'], row['to']): row['becomes'] for row in results('type_conversions')['rows']}
    rows = []
    for db in column_types.ALL:
        for name, said in known[db].items():
            made = column_types.SAMPLES[db][name][0]
            rows.append({
                'database': NAMES[db], 'type': name, 'also_called': ', '.join(said['also']), 'group': said['group'], 'holds': said['holds'], 'since': said['since'], 'deprecated': 'yes' if said['deprecated'] else '',
                'tried_as': made or '', 'catalog_says': stored[db].get(name, ''), **{f'on_{to}': name if to == db else becomes[db, name, to] for to in column_types.ALL},
            })
    return rows


# The kinds of values of the table which shows all six databases : what they are, then the kind of column_types.TARGETS
COMPARED = [
    ('Whole number, 2 bytes', 'int2', '#numbers'), ('Whole number, 4 bytes', 'int4', '#numbers'), ('Whole number, 8 bytes', 'int8', '#numbers'), ('Whole number, 8 bytes, unsigned', 'int8u', '#unsigned'), ('A number the database counts', 'serial4', '#counters'),
    ('Exact decimal', 'decimal', '#numbers'), ('Exact decimal of any size', 'anynumber', '#numbers'), ('Floating point, 4 bytes', 'float4', '#numbers'), ('Floating point, 8 bytes', 'float8', '#numbers'), ('Yes or no', 'bool', '#yes-or-no'),
    ('Text up to a length', 'varchar', '#texts'), ('Text of a fixed length', 'char', '#texts'), ('Long text', 'text', '#texts'), ('One value of a list', 'enum', ''), ('Day', 'date', '#dates'), ('Time of day', 'time', '#dates'),
    ('Day and time, no time zone', 'datetime', '#dates'), ('Moment, with a time zone', 'moment', '#dates'), ('Duration', 'seconds', ''), ('Bytes up to a length', 'varbinary', ''), ('Many bytes', 'blob', ''),
    ('JSON', 'json', '#json'), ('XML', 'xml', ''), ('UUID', 'uuid', '#uuid'), ('List', 'textarray', ''), ('Vector', 'vector', ''), ('Shape', 'shape', ''), ('Address of a network', 'inet', ''),
]


def cell(text):
    return str(text).replace('|', '\\|').replace('\n', ' ')


def compared_table():
    out = ['| What it holds | ' + ' | '.join(NAMES[db] for db in column_types.ALL) + ' |', '|---|' + '---|' * len(column_types.ALL)]
    for title, kind, anchor in COMPARED:
        out.append(f'| {f"[{title}]({anchor})" if anchor else title} | ' + ' | '.join(f'`{cell(column_types.TARGETS[kind][db][0])}`' for db in column_types.ALL) + ' |')
    return '\n'.join(out)


def types_table(db):
    out = ['| Type | What it holds |', '|---|---|']
    known = column_types.known_types()[db]
    done = set()
    for group in dict.fromkeys(said['group'] for said in known.values()):
        for name, said in known.items():
            if said['group'] != group or name in done:
                continue
            done.add(name)
            more = [f'Also {", ".join(f"`{one}`" for one in said["also"])}.' if said['also'] else '', f'Since {said["since"]}.' if re.search(r'\d', said['since']) else f'Comes with {said["since"]}.' if said['since'] else '', 'Deprecated.' if said['deprecated'] else '']
            out.append(f'| `{cell(name)}` | {cell(said["holds"])}. {" ".join(one for one in more if one)} |')
    return '\n'.join(out).replace('.. ', '. ').replace(' |', ' |')


def moves_table(source, target):
    """Every type of one database on another one. Types next to each other which say the same share a row."""
    known, lines = column_types.known_types()[source], []
    for row in results('type_conversions')['rows']:
        if (row['from'], row['to']) != (source, target):
            continue
        shown = [change_text(one, code=True) for one in row['exceptions']]
        note = move_note(row)
        padded = {'padded': 'Comes back padded with spaces.', 'trimmed': 'Comes back without the spaces at its end.'}.get(row['result'])
        if padded:
            shown = [text for text in shown if ' : padded' not in text and ' : trimmed' not in text]
        if row['result'] == 'not tried':
            shown = ['Not measured']
        parts = [note, padded if padded and 'added' not in note and 'spaces at its end' not in note else '', ('**' + ' · '.join(shown) + '**') if shown else '']
        lines.append((known[row['type']]['group'], row['type'], row['becomes'], ' '.join(part for part in parts if part)))
    out, group = [f'| {NAMES[source]} | {NAMES[target]} | What to know |', '|---|---|---|'], ''
    merged = []
    for of, name, becomes, text in lines:
        if merged and merged[-1][0] == of and merged[-1][2:] == [becomes, text]:
            merged[-1][1].append(name)
        else:
            merged.append([of, [name], becomes, text])
    order = list(dict.fromkeys(line[0] for line in merged))
    for of in order:
        for line in merged:
            if line[0] == of:
                out.append('| ' + ', '.join(f'`{cell(name)}`' for name in line[1]) + f' | `{cell(line[2])}` | {cell(line[3])} |')
    return '\n'.join(out)


# ── Errors ────────────────────────────────────────────────────────────────────────────────────────────────────────

def general(message):
    """A message of the test without the names of the test : « … » for what differs each time."""
    text = re.sub(r"(?<![a-z])'[^']*'", "'…'", message)
    text = re.sub(r'"[^"]*"', '"…"', text)
    text = re.sub(r'`[^`]*`', '`…`', text)
    for pattern, short in ((r'\((?:SHOP\.[^)]*|EMAIL|ana@[^)]*|\'…\')\)', '(…)'), (r'\bSHOP\.\w+', '…'), (r'"…"(?:\."…")+', '"…"'), (r'`…`(?:\.`…`)+', '`…`'), (r'\bshop\.\w+', '…'), (r'(on relation|for table) (?!\')\w+', r'\1 …'),
                           (r'(table|of relation) (?=customers\b)\w+', r'\1 …'), (r'\(actual: \d+, maximum: \d+\)', '(actual: …, maximum: …)'), (r'value = \d+', 'value = …'), (r'value 40000000', 'value …'), (r'precision \(5, 0\)', 'precision (…)'),
                           (r'\bno_such_function\([a-z]*\)', '…(…)'), (r'index: \w+ dup key: \{[^}]*\}', 'index: … dup key: { … }'), (r'\{ uuid: .*$', '…'), (r'character varying\(\d+\)', 'character varying(…)'), (r'Service \S+', 'Service …'), (r'host \S+ port \d+', 'host … port …'),
                           (r'unknown operator: \S+', 'unknown operator: …'), (r'containing …|value containing \S+ to', 'value containing … to'), (r'^ID: ', '…: '), (r'^The order is closed$', '…')):
        text = re.sub(pattern, short, text)
    return text.strip()


def short(message, most=190):
    """The first sentences of a long message."""
    if len(message) <= most:
        return message
    cut = message[:most]
    at = max(cut.rfind('. '), cut.rfind('; '))
    return cut[:at + 1] if at > 60 else cut[:cut.rfind(' ')] + ' …'


SITUATIONS = {entry[0]: entry for entry in errors_list.ERRORS}


def errors():
    versions = results('database_errors')['versions']
    rows = []
    for row in results('database_errors')['rows']:
        name, group, title, again, http, todo, _ = SITUATIONS[row['error']]
        rows.append({
            'error': errors_list.TITLES[name], 'what_happened': title, 'database': NAMES[row['database']], 'code': row['code'], 'sqlstate': row['sqlstate'], 'name': row['name'], 'message': general(row['message']), 'example_message': row['message'],
            'example': row['example'], 'try_again': again, 'http_status': str(http), 'what_to_do': todo, 'group': group, 'seen_on': versions[row['database']],
        })
    return rows


def error_anchor(name):
    return name.replace('_', '-')


def errors_overview():
    """One line for each error : its code on each database."""
    codes = {}
    for row in results('database_errors')['rows']:
        codes[row['error'], row['database']] = row['code']
    out, group = [], ''
    out += ['| What happened | ' + ' | '.join(NAMES[db] for db in column_types.ALL) + ' |', '|---|' + '---|' * 6]
    for name, of, title, *_ in errors_list.ERRORS:
        out.append(f'| [{errors_list.TITLES[name]}](#{error_anchor(name)}) | ' + ' | '.join(f'`{codes[name, db]}`' if (name, db) in codes else '—' for db in column_types.ALL) + ' |')
    return '\n'.join(out)


AGAIN = {'yes': 'Trying again helps.', 'later': 'Trying again helps later, not at once.', 'no': 'Trying again does not help.'}
STATUS = {400: '400 Bad Request', 403: '403 Forbidden', 409: '409 Conflict', 500: '500 Internal Server Error', 503: '503 Service Unavailable', 504: '504 Gateway Timeout'}


def errors_of(group):
    """The errors of one group, each with its heading, what to do, and what each database says."""
    found = {}
    for row in results('database_errors')['rows']:
        found.setdefault(row['error'], []).append(row)
    out = []
    for name, of, title, again, http, todo, _ in errors_list.ERRORS:
        if of != group:
            continue
        codes = ', '.join(dict.fromkeys(row['code'] for row in found[name]))
        out += [f'### {errors_list.TITLES[name]} : {codes} {{ #{error_anchor(name)} data-toc-label="{errors_list.TITLES[name]}" }}', '', f'{title}. {todo}', '', f'{AGAIN[again]} An API answers `{STATUS[http]}`.', '', '| Database | Code | What it says |', '|---|---|---|']
        merged = []
        for row in found[name]:
            said = short(general(row['message']))
            if merged and merged[-1][1:3] == [row['code'], said]:
                merged[-1][0] += f' and {NAMES[row["database"]]}'
            else:
                merged.append([NAMES[row['database']], row['code'], said, row['name'], row['sqlstate']])
        for database, code, said, label, state in merged:
            more = ', '.join([f'`{label}`'] * bool(label) + [f'SQLSTATE `{state}`'] * bool(state and state != code))
            out.append(f'| {database} | `{code}`{"<br>" + more if more else ""} | `` {cell(said)} `` |' if '`' in said else f'| {database} | `{code}`{"<br>" + more if more else ""} | `{cell(said)}` |')
        notes = [text for (error, _), text in errors_list.NOTES.items() if error == name]
        example = next((row['example'] for row in found[name] if row['database'] == 'postgresql'), found[name][0]['example'])
        out += ['', *(f'{text}  ' for text in dict.fromkeys(notes)), *([''] if notes else []), f'Seen with : `` {example} ``' if '`' in example else f'Seen with : `{example}`', '']
    return '\n'.join(out)


def postgresql_errors():
    found = {}
    for row in results('postgresql_errors')['rows']:
        if row['code'] in found:                # PostgreSQL has two names for some codes
            found[row['code']]['name'] += ', ' + row['name']
            continue
        of, text, again = postgresql_help.CLASSES[row['code'][:2]]
        own = postgresql_help.CODES.get(row['code'], '')
        own, again = own if isinstance(own, tuple) else (own, again)
        found[row['code']] = {'code': row['code'], 'name': row['name'], 'class': row['code'][:2], 'class_name': of, 'rest_status_visitor': str(row['anonymous']), 'rest_status_signed_in': str(row['signed_in']), 'try_again': again, 'what_to_do': own or text}
    return sorted(found.values(), key=lambda row: row['code'])


def postgresql_table():
    """A heading and a table for each class."""
    out, now = [], ''
    for row in postgresql_errors():
        if row['class'] != now:
            now = row['class']
            of, text, _ = postgresql_help.CLASSES[now]
            out += ['', f'### Class {now} : {of} {{ #class-{now.lower()} }}', '', text, '', '| Code | Status | What it means |', '|---|---|---|']
        status = row['rest_status_visitor'] if row['rest_status_visitor'] == row['rest_status_signed_in'] else f'{row["rest_status_signed_in"]}, visitor {row["rest_status_visitor"]}'
        names = ', '.join(f'`{name}`' for name in row['name'].split(', '))
        own = row['what_to_do'] if row['code'] in postgresql_help.CODES else ''
        out.append(f'| <span id="{row["code"].lower()}"></span>`{row["code"]}`<br>{names} | {status} | {cell(own) or humanised(row["name"])} |')
    return '\n'.join(out).strip()


def humanised(name):
    text = name.split(', ')[0].replace('_', ' ').replace('fdw ', '').replace('sql json', 'SQL/JSON').replace('json', 'JSON').replace('xml', 'XML').replace('xquery', 'XQuery').replace('srf', 'set-returning function').replace('sqlstate', 'SQLSTATE')
    text = re.sub(r'\bsql\b', 'SQL', text)
    return text[:1].upper() + text[1:] + '.'


# ── Connection strings ────────────────────────────────────────────────────────────────────────────────────────────

def strings():
    tried = {(row['database'], row['driver'], i): row for i, row in enumerate(results('connection_strings')['rows'])}
    rows = []
    for i, (database, language, driver, _, text, password, tls, use, note) in enumerate(strings_list.STRINGS):
        row = tried.get((database, driver, i))
        if not row or not row['ok']:
            raise ValueError(f'database_facts.py : the string of {driver} for {database} was not opened : measure_strings.py')
        if tls and not row.get('tls') and 'certificate' not in row.get('tls_says', ''):
            raise ValueError(f'database_facts.py : the TLS string of {driver} for {database} failed : {row.get("tls_says")}')
        error = row.get('error') or {}
        rows.append({
            'database': NAMES[database], 'language': language, 'driver': driver, 'driver_version': row['version'], 'connection_string': text, 'password': password, 'default_port': str(strings_list.PORTS[database]), 'used_as': use,
            'encrypted': 'yes' if row['encrypted'] else 'no', 'with_tls': tls, 'tls_checks_certificate': '' if not tls else 'no' if row.get('tls') else 'yes',
            'duplicate_key_error': ', '.join(f'{name} = {value}' for name, value in error.items() if value is not None), 'note': note,
        })
    return rows


def strings_table(database):
    out = ['| Used from | Connection string | Password | Encrypted |', '|---|---|---|---|']
    for row in strings():
        if row['database'] == NAMES[database]:
            text = f'`` {cell(row["connection_string"])} ``' if '`' in row['connection_string'] else f'`{cell(row["connection_string"])}`'
            out.append(f'| {row["language"]}<br>**{row["driver"]}** | {text}{"<br>" + cell(row["note"]) if row["note"] else ""} | {row["password"]} | {row["encrypted"]} |')
    return '\n'.join(out)


def tls_table():
    """What each string needs for TLS, for the drivers which read it from the string."""
    out = ['| Database | Driver | With TLS | Checks the certificate |', '|---|---|---|---|']
    merged = []
    for row in strings():
        if not row['with_tls']:
            continue
        plain, tls = row['connection_string'], row['with_tls']
        add = tls[len(plain):] if tls.startswith(plain) else next((word for word in re.split(r'[\s&?]', tls) if word not in re.split(r'[\s&?]', plain)), tls)
        add = add.lstrip('?&; ')
        if merged and merged[-1][0] == row['database'] and merged[-1][2:] == [add, row['tls_checks_certificate']]:
            merged[-1][1].append(f'{row["driver"]} ({row["language"]})')
        else:
            merged.append([row['database'], [f'{row["driver"]} ({row["language"]})'], add, row['tls_checks_certificate']])
    for database, drivers, add, checks in merged:
        out.append(f'| {database} | {", ".join(drivers)} | `{cell(add)}` | {checks} |')
    return '\n'.join(out)


def driver_errors_table():
    """Where the code of an error is, in each driver."""
    out = ['| Database | Language | Driver | A duplicate key |', '|---|---|---|---|']
    for row in strings():
        if row['duplicate_key_error'] and row['driver'] not in ('Drizzle', 'Knex', 'Sequelize', 'TypeORM', 'SQLAlchemy', 'Mongoose'):
            out.append(f'| {row["database"]} | {row["language"]} | {row["driver"]} | {", ".join(f"`{one}`" for one in row["duplicate_key_error"].split(", "))} |')
    return '\n'.join(out)


# ── The same question, another answer ─────────────────────────────────────────────────────────────────────────────

def behaviour_table(databases=column_types.SQL):
    out = ['| | ' + ' | '.join(NAMES[db] for db in databases) + ' |', '|---|' + '---|' * len(databases)]
    for row in results('behaviour')['rows']:
        if len({row[db] for db in databases}) > 1:
            question = re.sub(r"('[^']*' = '[^']*'|'' is NULL|5 / 2|NULL|UNIQUE|ORDER BY v|CREATE TABLE Orders)", r'`\1`', row['question'])
            out.append(f'| {question} | ' + ' | '.join(f'`{row[db]}`' if re.search(r'rders|ORDERS', row[db]) else row[db] for db in databases) + ' |')
    return '\n'.join(out)


# ── The tool which converts a table ───────────────────────────────────────────────────────────────────────────────

def converter(source, target):
    """The box of docs/assets/ts/type-converter.ts, with two databases chosen."""
    def options(databases, chosen):
        return ''.join(f'<option{" selected" if db == chosen else ""}>{NAMES[db]}</option>' for db in databases)
    return f'''<div class="am-types" markdown="0" data-twin="On the page, a box turns the columns of a pasted CREATE TABLE into the ones of another database. In this text, look each type up in the table, or in https://docs.apimaker.dev/data/database_type_conversions.json.">
<div class="am-types__pick">
<label class="am-conn__field"><span>From</span><select name="from">{options(column_types.SQL, source)}</select></label>
<label class="am-conn__field"><span>To</span><select name="to">{options(column_types.ALL, target)}</select></label>
</div>
<label class="am-find__label" for="am-types-sql">Your CREATE TABLE</label>
<textarea id="am-types-sql" name="sql" rows="9" autocomplete="off" autocapitalize="off" spellcheck="false"></textarea>
<div class="am-types__out" hidden>
<div class="am-types__scroll"><table class="am-types__table"><thead><tr><th>Column</th><th>Now</th><th>Becomes</th><th>What to know</th></tr></thead><tbody></tbody></table></div>
<div class="am-conn__out"><div class="am-conn__code"><code></code></div><button type="button" class="am-conn__copy">Copy</button></div>
<p class="am-types__left" aria-live="polite"></p>
</div>
<p class="am-conn__safe">Made in your browser. Nothing you paste is sent or kept.</p>
</div>
<script src="/assets/ts/type-converter.js" defer></script>'''


# ── The parts of the pages ────────────────────────────────────────────────────────────────────────────────────────

GROUPS = list(dict.fromkeys(entry[1] for entry in errors_list.ERRORS))
MOVES = [('mysql', 'postgresql'), ('sqlserver', 'postgresql'), ('oracle', 'postgresql'), ('mongodb', 'postgresql'), ('postgresql', 'mysql')]


def parts():
    found = {'types-compared': compared_table(), 'errors-overview': errors_overview(), 'postgresql-errors': postgresql_table(), 'driver-errors': driver_errors_table(), 'strings-tls': tls_table()}
    found |= {'behaviour': behaviour_table()} | {f'behaviour-{source}-{target}': behaviour_table([source, target]) for source, target in MOVES if source != 'mongodb'}
    found |= {f'converter-{source}-{target}.html': converter(source, target) for source, target in MOVES if source != 'mongodb'}
    found |= {f'types-{db}': types_table(db) for db in column_types.ALL}
    found |= {f'move-{source}-{target}': moves_table(source, target) for source, target in MOVES}
    found |= {f'errors-{group.split()[0].lower()}': errors_of(group) for group in GROUPS}
    found |= {f'strings-{db}': strings_table(db) for db in column_types.ALL}
    return found


def write_parts():
    """Writes the parts which changed, and gives their names."""
    written = []
    os.makedirs(PARTS_DIR, exist_ok=True)
    for name, text in parts().items():
        name = name if name.endswith('.html') else f'{name}.md'
        path, text = os.path.join(PARTS_DIR, name), text.rstrip() + '\n'
        if os.path.isfile(path):
            with open(path, encoding='utf-8') as f:
                if f.read() == text:
                    continue
        with open(path, 'w', encoding='utf-8') as f:
            f.write(text)
        written.append(name)
    return written


if __name__ == '__main__':
    print('\n'.join(write_parts()) or 'docs/v4/common/data is up to date')
