"""Tests of build/datasets.py : python3 build/datasets_test.py (npm run test-datasets)."""
import csv
import json
import os
import re
import unittest

import database_facts
import datasets


def data(name):
    with open(os.path.join(datasets.DATA_DIR, f'{name}.json'), encoding='utf-8') as f:
        return json.load(f)


class Markdown(unittest.TestCase):
    def test_a_pipe_in_code_or_behind_a_backslash_is_no_border(self):
        self.assertEqual(datasets.cells_of('| `a || b` | c \\| d | |'), ['`a || b`', 'c | d', ''])

    def test_plain_text_keeps_the_words(self):
        self.assertEqual(datasets.plain('**One** [link](x.md#y) and `code [a](b)` ([Storage](storage.md))'), 'One link and code [a](b)')

    def test_commas_in_brackets_and_code_stay_together(self):
        self.assertEqual(datasets.items_of('`a, b`, lists (`c`, `d`), e'), ['`a, b`', 'lists (`c`, `d`)', 'e'])

    def test_several_messages_are_told_apart(self):
        self.assertEqual(datasets.messages_of('`one, two`, `three`'), 'one, two | three')
        self.assertEqual(datasets.messages_of('One, and `two`'), 'One, and two')

    def test_tables_in_a_code_block_are_no_tables(self):
        self.assertEqual(datasets.tables('```\n| a |\n|---|\n| b |\n```\n'), [])


class Files(unittest.TestCase):
    def test_the_files_are_the_ones_of_the_pages(self):
        self.assertEqual(datasets.write_if_changed(), [], 'the files of docs/data were older than the pages : commit them')

    def test_every_row_of_a_table_is_there(self):
        """A code which stands in a table of a page stands in its file."""
        codes = {row['code'] for row in data('supabase_error_codes')['rows']}
        self.assertLessEqual({'PGRST116', 'PGRST205', '42501', '23505', 'invalid_credentials', 'NoSuchKey', 'WORKER_ERROR'}, codes)
        page = datasets.read_page(datasets.MESSAGES_PAGE).split('## Messages API Maker 4 never sends')[0]
        self.assertEqual(set(re.findall(r'^\| (AM_\d+)', page, re.M)) - {row['code'] for row in data('api_maker_error_messages')['rows']}, set())
        page = datasets.read_page(datasets.SECURITY_PAGE)
        self.assertEqual({row['rule'] for row in data('api_security_checks')['rows']},
                         {rule for line in page.split('\n') if line.startswith('|') for rule in re.findall(r'`([A-Z]+_[A-Z_]+)`', line.split('|')[1])})

    def test_the_page_says_how_many_lines_the_lists_have(self):
        count = f'{len(data("supabase_api_surface")["rows"]):,}'
        page = datasets.read_page(datasets.COMPATIBILITY_PAGE)
        self.assertEqual({number for number in re.findall(r'(\d,\d{3}) lines', page)}, {count}, 'the lists changed : the page says another number')
        self.assertIn(f'for each of the {count} lines', page)

    def test_no_markdown_is_left_and_no_row_is_there_twice(self):
        for dataset in datasets.DATASETS:
            rows = data(dataset['name'])['rows']
            texts = [json.dumps(row, ensure_ascii=False) for row in rows]
            self.assertEqual([text for text in texts if re.search(r'\]\([^)]*\.(?:md|html)|\*\*|\x00', text)], [], dataset['name'])
            self.assertEqual(len(texts), len(set(texts)), dataset['name'])

    def test_csv_and_json_say_the_same(self):
        for dataset in datasets.DATASETS:
            with open(os.path.join(datasets.DATA_DIR, f'{dataset["name"]}.csv'), encoding='utf-8', newline='') as f:
                self.assertEqual(list(csv.DictReader(f)), data(dataset['name'])['rows'], dataset['name'])

    def test_the_anchors_are_on_the_pages(self):
        for dataset in datasets.DATASETS:
            self.assertIn(f'#{dataset["anchor"]} }}', datasets.read_page(dataset['page']), dataset['name'])
            for kind in ('json', 'csv'):
                self.assertIn(f'(/data/{dataset["name"]}.{kind})', datasets.read_page(dataset['page']), 'the page links its files')
        page = datasets.read_page(datasets.ERRORS_PAGE)
        for row in data('supabase_error_codes')['rows']:
            self.assertIn(f'#{row["url"].split("#")[1]} }}', page)


class DatabaseFacts(unittest.TestCase):
    """The pages of docs/v4/docs/databases/ : what they say in words is what was measured."""

    def rows(self, name, **wanted):
        return [row for row in data(name)['rows'] if all(row[key] == value for key, value in wanted.items())]

    def test_the_numbers_of_the_pages(self):
        moves, types, errors = (len(data(name)['rows']) for name in ('database_type_conversions', 'database_column_types', 'database_error_codes'))
        page = datasets.read_page(datasets.COLUMN_TYPES_PAGE)
        self.assertEqual(set(re.findall(r'(\d,\d{3}) conversions', page)), {f'{moves:,}'})
        self.assertEqual(set(re.findall(r'(?:all |\*\*)(\d+) types', page)), {str(types)})
        self.assertEqual(moves, types * 5, 'every type goes to the five other databases')
        for name in os.listdir(os.path.join(datasets.DOCS_DIR, 'v4', 'docs', 'databases')):
            self.assertLessEqual(set(re.findall(r'(\d,\d{3}) conversions', datasets.read_page(f'v4/docs/databases/{name}'))), {f'{moves:,}'}, name)
        page = datasets.read_page(datasets.DATABASE_ERRORS_PAGE)
        self.assertIn(f'puts {len({row["error"] for row in data("database_error_codes")["rows"]})} errors side by side', page)
        self.assertIn(f'All {errors} answers', page)
        page = datasets.read_page(datasets.POSTGRESQL_ERRORS_PAGE)
        self.assertEqual(set(re.findall(r'[Aa]ll (\d+)', page)), {str(len(data('postgresql_error_codes')['rows']))})
        strings = data('database_connection_strings')['rows']
        page = datasets.read_page(datasets.STRINGS_PAGE)
        asked = re.compile(r'encrypt=(?:true|yes)', re.I)
        self.assertEqual(set(re.findall(r'(\d+) (?:drivers|of the \d+)', page)), {str(len(strings)), str(sum(row['encrypted'] == 'yes' and not asked.search(row['connection_string']) for row in strings))})

    def test_what_the_pages_say_of_the_test(self):
        def change(source, name, target):
            return self.rows('database_type_conversions', from_database=source, from_type=name, to_database=target)[0]['what_changes']
        for target in ('PostgreSQL', 'SQL Server', 'Oracle', 'MongoDB'):
            self.assertIn('0000-00-00 : refused', change('MySQL', 'DATE', target))
        for source, name in (('MySQL', 'VARCHAR(n)'), ('PostgreSQL', 'text'), ('SQL Server', 'nvarchar(n)'), ('MongoDB', 'string')):
            self.assertIn('the empty text becomes NULL', change(source, name, 'Oracle'))
        self.assertIn('40 emoji : refused', change('MySQL', 'VARCHAR(n)', 'SQL Server'))
        self.assertIn('the character U+0000 : refused', change('MySQL', 'TEXT', 'PostgreSQL'))
        self.assertIn('2026-12-31 23:59:59.9999999 becomes 2027-01-01 00:00:00', change('SQL Server', 'datetime2(p)', 'PostgreSQL'))
        self.assertIn('{"a": 1, "a": 2} becomes {"a": 1}', change('PostgreSQL', 'json', 'SQL Server'))
        self.assertIn('{"a": 1, "a": 2} : refused', change('PostgreSQL', 'json', 'Oracle'))
        self.assertIn('2 becomes true', change('MySQL', 'BOOLEAN', 'PostgreSQL'))
        for target in ('MySQL', 'MariaDB', 'SQL Server'):
            self.assertIn('NaN : refused ; Infinity : refused', change('PostgreSQL', 'double precision', target))
        for target in ('MySQL', 'MariaDB', 'SQL Server', 'Oracle', 'MongoDB'):
            self.assertIn('infinity : refused', change('PostgreSQL', 'date', target))
        password = self.rows('database_connection_strings', database='MariaDB', language='Java')[0]['password']
        self.assertEqual(password, 'as it is', "MariaDB's JDBC driver does not decode its URL : the page and connection-builder.ts say so")

    def test_every_anchor_of_a_link_is_on_its_page(self):
        overview = database_facts.errors_overview()
        page = '\n'.join(database_facts.errors_of(group) for group in database_facts.GROUPS)
        for anchor in re.findall(r'\(#([\w-]+)\)', overview):
            self.assertIn(f'{{ #{anchor} ', page)
        page, table = datasets.read_page(datasets.POSTGRESQL_ERRORS_PAGE), database_facts.postgresql_table()
        for anchor in re.findall(r'\(#(\w{5})\)', page):
            self.assertIn(f'<span id="{anchor}">', table)

    def test_no_name_of_the_test_is_left_in_a_message(self):
        for row in data('database_error_codes')['rows']:
            self.assertNotRegex(row['message'], r'customers|orders\b|am_|shop|ana@|surname|invoices', row['message'])


class StructuredData(unittest.TestCase):
    def test_what_google_asks_of_a_dataset(self):
        for dataset in datasets.DATASETS:
            found = [one for one in datasets.json_ld(dataset['page']) if one['name'] == dataset['title']]
            self.assertEqual(len(found), 1)
            one = found[0]
            self.assertTrue(50 <= len(one['description']) <= 5000)
            self.assertTrue(one['license'] and one['creator'] and one['distribution'] and one['includedInDataCatalog'])
            for file in one['distribution']:
                self.assertTrue(os.path.isfile(os.path.join(datasets.DOCS_DIR, file['contentUrl'][len(datasets.SITE):])))

    def test_a_page_without_data_has_none(self):
        self.assertEqual(datasets.json_ld('index.md'), [])


if __name__ == '__main__':
    unittest.main()
