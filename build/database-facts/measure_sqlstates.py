"""The list of errors of PostgreSQL, and the HTTP status PostgREST (the REST API of Supabase) answers each one with, for a
visitor and for someone who is signed in : results/postgresql_errors.json. The list is the one of the server itself, errcodes.txt.

    python3 build/database-facts/measure_sqlstates.py <errcodes.txt>
"""
import base64
import datetime
import hashlib
import hmac
import http.client
import json
import os
import sys
import time
import urllib.error
import urllib.request

import servers

RESULTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'results')
REST = 'http://127.0.0.1:33019'
SECRET = b'a-secret-of-at-least-32-characters-for-tests'


def token(role):
    part = lambda value: base64.urlsafe_b64encode(value).rstrip(b'=')
    head = part(b'{"alg":"HS256","typ":"JWT"}') + b'.' + part(json.dumps({'role': role}).encode())
    return (head + b'.' + part(hmac.new(SECRET, head, hashlib.sha256).digest())).decode()


def status(code, signed_in):
    request = urllib.request.Request(f'{REST}/rpc/raise_code', json.dumps({'code': code}).encode(), {'Content-Type': 'application/json'})
    if signed_in:
        request.add_header('Authorization', 'Bearer ' + token('am_member'))
    for _ in range(2):
        try:
            with urllib.request.urlopen(request, timeout=10) as answer:
                return answer.status, answer.read().decode()
        except urllib.error.HTTPError as answer:
            return answer.code, answer.read().decode()
        except (http.client.RemoteDisconnected, ConnectionError, urllib.error.URLError):
            wait()                  # PostgREST ended : it does for an error of a prepared statement. Docker starts it again
    return None, None


def wait():
    for _ in range(100):
        time.sleep(0.1)
        try:
            with urllib.request.urlopen(REST, timeout=5):
                return
        except urllib.error.HTTPError:
            return
        except OSError:
            continue
    raise SystemExit('PostgREST did not come back')


def prepare():
    run = servers.open_server('postgresql').run
    for role in ('am_anon', 'am_member'):
        run(f"DO $$ BEGIN CREATE ROLE {role} NOLOGIN; EXCEPTION WHEN duplicate_object THEN NULL; END $$")
    run('CREATE SCHEMA IF NOT EXISTS am_facts_api')
    run("CREATE OR REPLACE FUNCTION am_facts_api.raise_code(code text) RETURNS void LANGUAGE plpgsql AS $$ BEGIN RAISE EXCEPTION 'x' USING ERRCODE = code; END $$")
    run('GRANT USAGE ON SCHEMA am_facts_api TO am_anon, am_member')
    run("NOTIFY pgrst, 'reload schema'")


def main(file):
    prepare()
    wait()
    rows, section = [], ''
    with open(file, encoding='utf-8') as f:
        for line in f:
            if line.startswith('Section:'):
                section = line[8:].strip()
            parts = line.split()
            if len(parts) < 3 or line.startswith(('#', 'Section:')) or parts[1] != 'E':
                continue
            code = parts[0]
            answers = [status(code, signed_in) for signed_in in (False, True)]
            if any(text is not None and json.loads(text).get('code') != code for _, text in answers):
                raise SystemExit(f'{code} : PostgREST answered {answers}')
            rows.append({'code': code, 'name': parts[3] if len(parts) > 3 else parts[2].removeprefix('ERRCODE_').lower(), 'section': section, 'anonymous': answers[0][0], 'signed_in': answers[1][0]})
    with urllib.request.urlopen(REST) as answer:
        server = answer.headers['Server']
    out = {'measured': datetime.date.today().isoformat(), 'versions': {'postgresql': servers.version_of('postgresql'), 'postgrest': server}}
    os.makedirs(RESULTS, exist_ok=True)
    with open(os.path.join(RESULTS, 'postgresql_errors.json'), 'w', encoding='utf-8') as f:
        f.write(json.dumps(out, ensure_ascii=False, indent=1)[:-2] + ',\n "rows": [\n' + ',\n'.join('  ' + json.dumps(row, ensure_ascii=False) for row in rows) + '\n ]\n}\n')
    print(len(rows), 'codes', out)


if __name__ == '__main__':
    main(sys.argv[1])
