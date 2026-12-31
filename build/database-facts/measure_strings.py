"""Opens every string of strings_list.py with its driver, on databases whose user has the password below : results/connection_strings.json.

    python3 build/database-facts/measure_strings.py <folder>      (README.md says what the folder holds : the drivers of each language)

For each string : does it connect, is the connection encrypted when the string says nothing of it, and does the string which asks for TLS
take a certificate nobody signed (the databases have such a one).
"""
import datetime
import json
import os
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import quote

import servers
import strings_list

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, 'results')
PASSWORD = 'P@ss:w/rd#1%?'              # every letter which has a meaning in a URL
NETWORK = 'am_facts'                     # the containers find the databases by their names there
HOSTS = {'mysql': 'db-mysql', 'mariadb': 'db-mariadb', 'postgresql': 'db-postgres', 'sqlserver': 'db-sqlserver', 'oracle': 'db-oracle', 'mongodb': 'db-mongo'}
CONTAINERS = {'mysql': 'am_facts_mysql', 'mariadb': 'am_facts_mariadb', 'postgresql': 'am_facts_pg', 'sqlserver': 'am_facts_mssql', 'oracle': 'am_facts_oracle', 'mongodb': 'am_facts_mongo'}
IN_CONTAINER = {'java', 'dotnet', 'ruby', 'odbc', 'psql', 'mysql', 'mariadb', 'sqlcmd', 'sqlplus', 'mongosh'}


def filled(text, database, how, runner):
    """The string with the values of the scratch database."""
    password = {'percent-encoded': quote(PASSWORD, safe=''), 'in braces': '{' + PASSWORD.replace('}', '}}') + '}'}.get(how, PASSWORD)
    host, port = (HOSTS[database], strings_list.PORTS[database]) if runner in IN_CONTAINER else ('127.0.0.1', servers.PORTS[database])
    name = 'FREEPDB1' if database == 'oracle' else 'inventory'
    for word, value in (('DATABASE', name), ('HOST', host), ('PORT', str(port)), ('USER', 'app'), ('PASSWORD', password)):
        text = text.replace(word, value)
    # Outside of Docker a driver would follow the name the replica set gives itself, to whatever listens there
    return text + '&directConnection=true' if database == 'mongodb' and runner not in IN_CONTAINER else text


def cases():
    found = []
    for i, (database, language, driver, runner, text, how, tls, use, note) in enumerate(strings_list.STRINGS):
        inside = runner in IN_CONTAINER
        found.append({'id': i, 'database_kind': database, 'driver': driver, 'runner': runner, 'string': filled(text, database, how, runner), 'tls': filled(tls, database, how, runner) if tls else '',
                      'host': HOSTS[database] if inside else '127.0.0.1', 'port': strings_list.PORTS[database] if inside else servers.PORTS[database], 'user': 'app', 'password': PASSWORD,
                      'database': 'FREEPDB1' if database == 'oracle' else 'inventory', 'how': how})
    return found


def prepare():
    """The table with one row, in which a second row with the same key is refused."""
    for key in ('mysql', 'mariadb', 'postgresql', 'sqlserver'):
        run = servers.open_server(key).run
        if key == 'postgresql':
            import psycopg
            with psycopg.connect(f'postgresql://postgres:{servers.PASSWORD}@127.0.0.1:{servers.PORTS[key]}/inventory', autocommit=True) as c:
                c.execute('DROP TABLE IF EXISTS am_items')
                c.execute('CREATE TABLE am_items (id integer PRIMARY KEY)')
                c.execute('INSERT INTO am_items VALUES (1)')
                c.execute('ALTER TABLE am_items OWNER TO app')
            continue
        for sql in ('USE inventory', 'DROP TABLE IF EXISTS am_items', 'CREATE TABLE am_items (id INT PRIMARY KEY)', 'INSERT INTO am_items VALUES (1)'):
            run(sql)
    import oracledb
    with oracledb.connect(user='app', password=PASSWORD, dsn=f'127.0.0.1:{servers.PORTS["oracle"]}/FREEPDB1') as c:
        k = c.cursor()
        for sql in ('DROP TABLE IF EXISTS am_items', 'CREATE TABLE am_items (id NUMBER(10) PRIMARY KEY)', 'INSERT INTO am_items VALUES (1)'):
            k.execute(sql)
        c.commit()


ENCRYPTED = {'psql': 'SELECT ssl FROM pg_stat_ssl WHERE pid = pg_backend_pid()', 'mysql': "SHOW SESSION STATUS LIKE 'Ssl_cipher'", 'mariadb': "SHOW SESSION STATUS LIKE 'Ssl_cipher'"}


def command(c, text):
    """A program of the command line, run in the container of its database."""
    runner = c['runner']
    if runner == 'psql':
        got = subprocess.run(['docker', 'exec', CONTAINERS['postgresql'], 'psql', '-w', text, '-Atc', ENCRYPTED['psql']], capture_output=True, text=True, timeout=30)
        return got, got.stdout.strip() == 't', ['psql', '--version']
    if runner in ('mysql', 'mariadb'):
        words = [w for w in text.split() if w != '-p']
        got = subprocess.run(['docker', 'exec', '-e', f'MYSQL_PWD={PASSWORD}', CONTAINERS[runner], *words[:-1], '-N', '-e', ENCRYPTED[runner], words[-1]], capture_output=True, text=True, timeout=30)
        return got, len(got.stdout.split()) > 1, [runner, '--version']
    if runner == 'sqlcmd':
        got = subprocess.run(['docker', 'exec', CONTAINERS['sqlserver'], 'bash', '-c', '/opt/mssql-tools18/bin/' + text + ' -h -1 -Q "SET NOCOUNT ON; SELECT encrypt_option FROM sys.dm_exec_connections WHERE session_id = @@SPID"'], capture_output=True, text=True, timeout=30)
        return got, 'TRUE' in got.stdout, ['/opt/mssql-tools18/bin/sqlcmd', '-?']
    if runner == 'sqlplus':
        got = subprocess.run(['docker', 'exec', '-i', CONTAINERS['oracle'], 'sqlplus', '-S', '-L', text], input="SELECT SYS_CONTEXT('USERENV', 'NETWORK_PROTOCOL') FROM dual;\nEXIT\n", capture_output=True, text=True, timeout=60)
        got.returncode = got.returncode or ('ORA-' in got.stdout)
        return got, 'tcps' in got.stdout, ['sqlplus', '-V']
    got = subprocess.run(['docker', 'exec', CONTAINERS['mongodb'], 'mongosh', '--quiet', text, '--eval', 'db.getName()'], capture_output=True, text=True, timeout=60)
    return got, False, ['mongosh', '--version']


def by_command(c):
    row = {'id': c['id']}
    got, encrypted, version = command(c, c['string'])
    row |= {'ok': got.returncode == 0, 'encrypted': encrypted} if got.returncode == 0 else {'ok': False, 'says': (got.stderr or got.stdout).strip()[:200]}
    if c['tls']:
        got, encrypted, _ = command(c, c['tls'])
        row |= {'tls': encrypted} if got.returncode == 0 else {'tls_says': (got.stderr or got.stdout).strip()[:200]}
    said = subprocess.run(['docker', 'exec', CONTAINERS[c['database_kind']], *version], capture_output=True, text=True, timeout=60).stdout
    row['version'] = (re.search(r'\d+\.\d+(?:\.\d+)*', said) or [''])[0]
    return row


def by_prisma(c, folder):
    """Prisma reads the string with its own engine : `db execute` for SQL, `db push` for MongoDB."""
    provider = {'postgresql': 'postgresql', 'mysql': 'mysql', 'mariadb': 'mysql', 'sqlserver': 'sqlserver', 'mongodb': 'mongodb'}[c['database_kind']]
    row = {'id': c['id'], 'version': json.load(open(os.path.join(folder, 'node', 'node_modules', 'prisma7', 'package.json')))['version']}
    ask = {'postgresql': "DO $$ BEGIN IF NOT (SELECT ssl FROM pg_stat_ssl WHERE pid = pg_backend_pid()) THEN RAISE EXCEPTION 'plain'; END IF; END $$",
           'mysql': "SELECT IF((SELECT VARIABLE_VALUE FROM performance_schema.session_status WHERE VARIABLE_NAME = 'Ssl_cipher') = '', (SELECT 'plain' UNION SELECT 'x'), 1)",
           'mariadb': "SELECT IF((SELECT VARIABLE_VALUE FROM information_schema.session_status WHERE VARIABLE_NAME = 'SSL_CIPHER') = '', (SELECT 'plain' UNION SELECT 'x'), 1)",
           'sqlserver': "IF (SELECT encrypt_option FROM sys.dm_exec_connections WHERE session_id = @@SPID) = 'FALSE' THROW 50001, 'plain', 1"}

    def execute(text, sql):
        at = os.path.join(folder, 'node', f'prisma_{c["id"]}')
        os.makedirs(at, exist_ok=True)
        with open(os.path.join(at, 'schema.prisma'), 'w') as f:
            f.write(f'datasource db {{\n  provider = "{provider}"\n}}\n' + ('model items {\n  id Int @id @map("_id")\n}\n' if provider == 'mongodb' else ''))
        with open(os.path.join(at, 'prisma.config.ts'), 'w') as f:
            f.write("import { defineConfig } from 'prisma7/config';\nexport default defineConfig({ schema: 'schema.prisma', datasource: { url: process.env.DATABASE_URL! } });\n")
        do = ['db', 'push'] if provider == 'mongodb' else ['db', 'execute', '--stdin']
        return subprocess.run(['node', os.path.join('..', 'node_modules', 'prisma7', 'build', 'index.js'), *do], cwd=at, input=sql, capture_output=True, text=True, timeout=60, env={**os.environ, 'DATABASE_URL': text, 'CHECKPOINT_DISABLE': '1'})

    def error(got):
        lines = [line.strip() for line in (got.stderr + got.stdout).split('\n') if line.strip() and 'prisma.config' not in line and 'Prisma schema' not in line]
        return ' '.join(lines)[:250]
    if provider == 'mongodb':
        got = execute(c['string'], '')
        return row | ({'ok': True, 'encrypted': False} if got.returncode == 0 else {'ok': False, 'says': error(got)})
    got = execute(c['string'], 'SELECT 1')
    if got.returncode:
        return row | {'ok': False, 'says': error(got)}
    row |= {'ok': True, 'encrypted': execute(c['string'], ask[c['database_kind']]).returncode == 0}
    if c['tls']:
        got = execute(c['tls'], ask[c['database_kind']])
        row |= {'tls': True} if got.returncode == 0 else {'tls_says': error(got)}
    return row


def main(folder):
    prepare()
    found = cases()
    with open(os.path.join(folder, 'cases.json'), 'w', encoding='utf-8') as f:
        json.dump(found, f, indent=1)
    with open(os.path.join(folder, 'cases.tsv'), 'w', encoding='utf-8') as f:
        f.writelines('\t'.join(str(c[k]) for k in ('id', 'runner', 'database_kind', 'string', 'tls', 'user', 'password', 'database', 'how')) + '\n' for c in found)
    code = os.path.join(HERE, 'strings')
    box = ['docker', 'run', '--rm', '--network', NETWORK, '-v', f'{folder}:/w', '-v', f'{code}:/code:ro']
    programs = {
        'node': (['node', os.path.join(code, 'run.mjs'), '../cases.json', '../out_node.json'], 'node'), 'python': ([sys.executable, os.path.join(code, 'run.py'), 'cases.json', 'out_python.json', 'python'], ''),
        'go': (['./run', '../cases.json', '../out_go.json'], 'go'), 'php': (['php', os.path.join(code, 'run.php'), 'cases.json', 'out_php.json'], ''),
        'rust': (['./target/debug/amstrings', '../cases.json', '../out_rust.json'], 'rust'),
        'java': ([*box, '-w', '/w/java', 'eclipse-temurin:25-jdk', 'java', '-cp', 'jars/*', '/code/Run.java', '/w/cases.tsv', '/w/out_java.json'], ''),
        'dotnet': ([*box, '-w', '/w/dotnet', 'mcr.microsoft.com/dotnet/sdk:10.0', 'dotnet', 'out/w.dll', '/w/cases.json', '/w/out_dotnet.json'], ''),
        'ruby': ([*box, 'am_facts_ruby:1', 'ruby', '/code/run.rb', '/w/cases.json', '/w/out_ruby.json'], ''), 'odbc': ([*box, 'am_facts_odbc:1', 'python', '/code/run.py', '/w/cases.json', '/w/out_odbc.json', 'odbc'], ''),
    }

    def program(name):
        words, at = programs[name]
        begun, out = time.time(), os.path.join(folder, f'out_{name}.json')
        if os.path.exists(out):
            os.remove(out)
        got = subprocess.run(words, cwd=os.path.join(folder, at), capture_output=True, text=True, timeout=100)
        print(f'{name} : {time.time() - begun:.0f} s' + (f' : {(got.stderr or got.stdout).strip()[-400:]}' if not os.path.exists(out) else ''), file=sys.stderr)
        return json.load(open(out)) if os.path.exists(out) else []
    with ThreadPoolExecutor(5) as pool:
        rows = [row for part in pool.map(program, programs) for row in part]
        rows += pool.map(by_command, [c for c in found if c['runner'] in ('psql', 'mysql', 'mariadb', 'sqlcmd', 'sqlplus', 'mongosh')])
        rows += pool.map(lambda c: by_prisma(c, folder), [c for c in found if c['runner'] == 'prisma'])
    rows.sort(key=lambda r: r['id'])
    packages = dict(re.findall(r'Include="([^"]+)" Version="([^"]+)"', open(os.path.join(folder, 'dotnet', 'w.csproj')).read()))
    for row in rows:
        c = found[row.pop('id')]
        jar = next((name for name in os.listdir(os.path.join(folder, 'java', 'jars')) if name.startswith(c['driver'])), '')
        row['version'] = packages.get({'ODP.NET Core': 'Oracle.ManagedDataAccess.Core'}.get(c['driver'], c['driver'])) or (re.search(r'\d+(?:\.\d+)+', str(row.get('version') or jar)) or [''])[0]
        row |= {'database': c['database_kind'], 'driver': c['driver']}
    os.makedirs(RESULTS, exist_ok=True)
    out = {'measured': datetime.date.today().isoformat(), 'versions': {key: servers.version_of(key) for key in HOSTS}}
    with open(os.path.join(RESULTS, 'connection_strings.json'), 'w', encoding='utf-8') as f:
        f.write(json.dumps(out, ensure_ascii=False, indent=1)[:-2] + ',\n "rows": [\n' + ',\n'.join('  ' + json.dumps(row, ensure_ascii=False) for row in rows) + '\n ]\n}\n')
    print(len(rows), 'of', len(found), 'tried,', sum(row.get('ok', False) for row in rows), 'connected')


if __name__ == '__main__':
    main(os.path.abspath(sys.argv[1]))
