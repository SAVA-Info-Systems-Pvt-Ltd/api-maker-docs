"""The same question to five databases, as each one is after its installation : results/behaviour.json.

    python3 build/database-facts/measure_behaviour.py
"""
import datetime
import json
import os

import servers

RESULTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'results')
KEYS = ['mysql', 'mariadb', 'postgresql', 'sqlserver', 'oracle']
WHEN = "SELECT CASE WHEN {} THEN 'yes' ELSE 'no' END{}"

# (the question, the statement, or one for each database)
QUESTIONS = [
    ("'ANA' = 'ana'", WHEN.format("a = 'ana'", " FROM am_texts WHERE id = 1")),
    ("'é' = 'e'", WHEN.format("a = 'e'", " FROM am_texts WHERE id = 2")),
    ("'a' = 'a ', with a space at the end", WHEN.format("a = 'a '", " FROM am_texts WHERE id = 3")),
    ("'' is NULL", WHEN.format('a IS NULL', ' FROM am_texts WHERE id = 4')),
    ('5 / 2', 'SELECT 5/2'),
    ('NULL in ORDER BY v', 'SELECT CASE WHEN n IS NULL THEN 1 ELSE 0 END FROM am_numbers ORDER BY n'),
    ('Two rows with NULL in a UNIQUE column', None),
    ('A name in capitals, CREATE TABLE Orders', None),
]
CATALOG = {'mysql': "SELECT table_name FROM information_schema.tables WHERE table_schema = 'am_facts' AND LOWER(table_name) = 'am_names'", 'postgresql': "SELECT relname FROM pg_class WHERE LOWER(relname) = 'am_names' AND relkind = 'r'",
           'sqlserver': "SELECT name FROM sys.tables WHERE LOWER(name) = 'am_names'", 'oracle': "SELECT table_name FROM user_tables WHERE LOWER(table_name) = 'am_names'"}
CATALOG['mariadb'] = CATALOG['mysql']


def ask(key):
    server = servers.open_server(key)
    run = server.run
    for name in ('am_texts', 'am_numbers', 'am_unique', 'Am_Names'):
        server.drop(name)
    run('CREATE TABLE am_texts (id INT, a VARCHAR(20))')
    run('CREATE TABLE am_numbers (n INT NULL)' if key != 'oracle' else 'CREATE TABLE am_numbers (n INT)')
    run('CREATE TABLE am_unique (n INT NULL UNIQUE)' if key != 'oracle' else 'CREATE TABLE am_unique (n INT UNIQUE)')
    run('CREATE TABLE Am_Names (n INT)')
    for number, text in ((1, 'ANA'), (2, 'é'), (3, 'a'), (4, '')):
        run(f"INSERT INTO am_texts VALUES ({number}, {'N' if key in ('sqlserver', 'oracle') else ''}'{text}')")
    for number in ('1', 'NULL'):
        run(f'INSERT INTO am_numbers VALUES ({number})')
    found = {}
    for question, sql in QUESTIONS:
        if question.startswith('Two rows'):
            try:
                run('INSERT INTO am_unique VALUES (NULL)')
                run('INSERT INTO am_unique VALUES (NULL)')
                found[question] = 'allowed'
            except Exception:
                found[question] = 'refused'
        elif question.startswith('A name'):
            name = run(CATALOG[key])[0][0]
            found[question] = {'Am_Names': 'Orders', 'am_names': 'orders', 'AM_NAMES': 'ORDERS'}[name]
        elif question.startswith('NULL'):
            found[question] = 'first' if run(sql)[0][0] == 1 else 'last'
        else:
            value = run(sql)[0][0]
            found[question] = value if isinstance(value, str) else servers.number(value)
    for name in ('am_texts', 'am_numbers', 'am_unique', 'Am_Names'):
        server.drop(name)
    return found


if __name__ == '__main__':
    answers = {key: ask(key) for key in KEYS}
    out = {'measured': datetime.date.today().isoformat(), 'versions': {key: servers.version_of(key) for key in KEYS}, 'rows': [{'question': question, **{key: answers[key][question] for key in KEYS}} for question, _ in QUESTIONS]}
    with open(os.path.join(RESULTS, 'behaviour.json'), 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
        f.write('\n')
    for row in out['rows']:
        print(row)
