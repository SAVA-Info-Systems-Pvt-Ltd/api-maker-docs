"""What goes wrong in a database, and a statement which makes it go wrong on each of the six.

Each entry : the situation in words, whether trying again helps, the HTTP status an API should answer, what to do, and for each
database the statements which bring the error (the last one fails). A function takes the open server, for errors which need two
sessions (measure_errors.py). A database which is not named has no such error, `NOTES` says what it does in its place.
"""
AGAIN, LATER, NO = 'yes', 'later', 'no'
SQL = ('mysql', 'mariadb', 'postgresql', 'sqlserver', 'oracle')


def every(*sql, **own):
    """The same statements everywhere, but for the databases which are named."""
    return {db: own.get(db, list(sql)) for db in SQL} | {db: v for db, v in own.items() if db == 'mongodb'}


# The tables every statement finds
TABLES = {
    'mysql': ["CREATE TABLE customers (id INT PRIMARY KEY, email VARCHAR(40) UNIQUE, name VARCHAR(10) NOT NULL, status ENUM('new','paid'), age SMALLINT, born DATE, data JSON, CONSTRAINT customers_age CHECK (age > 0))",
              'CREATE TABLE orders (id INT PRIMARY KEY, customer_id INT, CONSTRAINT orders_customer FOREIGN KEY (customer_id) REFERENCES customers (id))'],
    'postgresql': ["CREATE TYPE status AS ENUM ('new', 'paid')", 'CREATE TABLE customers (id integer PRIMARY KEY, email varchar(40) UNIQUE, name varchar(10) NOT NULL, status status, age smallint, born date, data json, ref uuid, CONSTRAINT customers_age CHECK (age > 0))',
                   'CREATE TABLE orders (id integer PRIMARY KEY, customer_id integer, CONSTRAINT orders_customer FOREIGN KEY (customer_id) REFERENCES customers (id))'],
    'sqlserver': ['CREATE TABLE customers (id int PRIMARY KEY, email nvarchar(40) UNIQUE, name nvarchar(10) NOT NULL, age smallint, born date, data json, ref uniqueidentifier, CONSTRAINT customers_age CHECK (age > 0))',
                  'CREATE TABLE orders (id int PRIMARY KEY, customer_id int, CONSTRAINT orders_customer FOREIGN KEY (customer_id) REFERENCES customers (id))'],
    'oracle': ['CREATE TABLE customers (id NUMBER(10) PRIMARY KEY, email VARCHAR2(40) UNIQUE, name VARCHAR2(10) NOT NULL, age NUMBER(5), born DATE, data JSON, CONSTRAINT customers_age CHECK (age > 0))',
               'CREATE TABLE orders (id NUMBER(10) PRIMARY KEY, customer_id NUMBER(10), CONSTRAINT orders_customer FOREIGN KEY (customer_id) REFERENCES customers (id))'],
}
TABLES['mariadb'] = [TABLES['mysql'][0].replace('data JSON', 'data JSON, ref UUID'), TABLES['mysql'][1]]
ROWS = ["INSERT INTO customers (id, email, name) VALUES (1, 'ana@example.com', 'Ana')", "INSERT INTO customers (id, email, name) VALUES (2, 'ben@example.com', 'Ben')", 'INSERT INTO orders (id, customer_id) VALUES (10, 1)']

ERRORS = [
    # (id, group, in words, try again, HTTP, what to do, the statements)
    ('duplicate_key', 'Rows', 'A value which has to be unique is there already', NO, 409, 'Say which field is taken, or update the row which is there : an upsert does both in one statement.',
     every("INSERT INTO customers (id, email, name) VALUES (3, 'ana@example.com', 'Eva')", mongodb='duplicate')),
    ('foreign_key_no_parent', 'Rows', 'A row points at a row which is not there', NO, 409, 'Save the parent first, or check the id the caller sent.', every('INSERT INTO orders (id, customer_id) VALUES (11, 99)')),
    ('foreign_key_has_children', 'Rows', 'A row is deleted which others point at', NO, 409, 'Delete or move the children first, or declare the key ON DELETE CASCADE when they have no life of their own.', every('DELETE FROM customers WHERE id = 1')),
    ('not_null', 'Rows', 'NULL in a column which takes none', NO, 400, 'Send the value, or give the column a default.', every("INSERT INTO customers (id, email, name) VALUES (3, 'eva@example.com', NULL)", mongodb='validator')),
    ('no_default', 'Rows', 'A required column is left out', NO, 400, 'Send the value, or give the column a default.', every("INSERT INTO customers (id, email) VALUES (3, 'eva@example.com')")),
    ('check', 'Rows', 'A CHECK of the table says no', NO, 400, 'The name of the check says which rule : name your checks.', every("INSERT INTO customers (id, email, name, age) VALUES (3, 'eva@example.com', 'Eva', -1)", mongodb='validator_check')),

    ('text_too_long', 'Values', 'A text is longer than its column', NO, 400, 'Check the length before you save, or make the column longer.', every("INSERT INTO customers (id, email, name) VALUES (3, 'eva@example.com', 'A name of thirty letters or so')")),
    ('number_out_of_range', 'Values', 'A number is too large for its column', NO, 400, 'Take the next larger type : an id runs out of INT at 2,147,483,647.', every("INSERT INTO customers (id, email, name, age) VALUES (3, 'eva@example.com', 'Eva', 40000000)")),
    ('text_is_no_number', 'Values', 'A text where a number belongs', NO, 400, 'Check the input. In the address of an API it is often « undefined » or an empty text.', every("INSERT INTO customers (id, email, name) VALUES ('abc', 'eva@example.com', 'Eva')")),
    ('invalid_date', 'Values', 'A day which is not in the calendar', NO, 400, 'Send dates as 2026-12-31 : no other form means the same everywhere.',
     every("INSERT INTO customers (id, email, name, born) VALUES (3, 'eva@example.com', 'Eva', '2026-02-30')", oracle=["INSERT INTO customers (id, email, name, born) VALUES (3, 'eva@example.com', 'Eva', DATE '2026-02-30')"])),
    ('division_by_zero', 'Values', 'A division by zero', NO, 400, 'NULLIF(x, 0) makes the answer NULL.', every('SELECT 1/0', mysql=['INSERT INTO orders (id, customer_id) VALUES (12, 1/0)'], mariadb=['INSERT INTO orders (id, customer_id) VALUES (12, 1/0)'], mongodb='division')),
    ('invalid_uuid', 'Values', 'A text which is no UUID', NO, 400, 'Check the id before the query : « undefined » is the usual one.',
     {'mysql': ["SELECT UUID_TO_BIN('undefined')"], 'mariadb': ["INSERT INTO customers (id, email, name, ref) VALUES (3, 'eva@example.com', 'Eva', 'undefined')"], 'postgresql': ["SELECT * FROM customers WHERE ref = 'undefined'"], 'sqlserver': ["SELECT * FROM customers WHERE ref = 'undefined'"]}),
    ('invalid_json', 'Values', 'A text which is no JSON', NO, 400, 'Write it with JSON.stringify(), never by hand.', every("INSERT INTO customers (id, email, name, data) VALUES (3, 'eva@example.com', 'Eva', '{a:')")),
    ('not_in_enum', 'Values', 'A value which is not in the list', NO, 400, 'Add the value to the list first, then ship the code which writes it.', {db: ["INSERT INTO customers (id, email, name, status) VALUES (3, 'eva@example.com', 'Eva', 'lost')"] for db in ('mysql', 'mariadb', 'postgresql')}),

    ('syntax_error', 'Statements', 'A statement which is written wrong', NO, 500, 'The message names the place where the parser gave up : the mistake stands there or just before.', every('SELEC * FROM customers', mongodb='unknown_operator')),
    ('unknown_table', 'Statements', 'A table which is not there', NO, 500, 'Look at the schema, the letters (PostgreSQL makes names small, Oracle large) and the database the connection is in.', every('SELECT * FROM invoices')),
    ('unknown_column', 'Statements', 'A column which is not there', NO, 500, 'Often a migration which did not run on this server. On PostgreSQL "text" in double quotes is a column too.', every('SELECT surname FROM customers')),
    ('unknown_function', 'Statements', 'A function which is not there', NO, 500, 'Look at its name, and on PostgreSQL at the types of its arguments.', every('SELECT no_such_function(1)', sqlserver=['SELECT dbo.no_such_function(1)'])),
    ('ambiguous_column', 'Statements', 'A column which two tables have', NO, 500, 'Write the table before it : customers.id.', every('SELECT id FROM customers JOIN orders ON orders.customer_id = customers.id')),
    ('not_in_group_by', 'Statements', 'A column which is not in GROUP BY', NO, 500, 'Group by it too, or take MAX() of it.', every('SELECT name, email, COUNT(*) FROM customers GROUP BY name', mariadb=["SET sql_mode = CONCAT(@@sql_mode, ',ONLY_FULL_GROUP_BY')", 'SELECT name, email, COUNT(*) FROM customers GROUP BY name'])),
    ('subquery_many_rows', 'Statements', 'A subquery gives more than one row', NO, 500, 'IN in place of =, or a LIMIT 1 with an ORDER BY.', every('SELECT * FROM orders WHERE customer_id = (SELECT id FROM customers)')),
    ('column_count', 'Statements', 'More values than columns', NO, 500, 'Name the columns in the INSERT : a new column then breaks nothing.', every('INSERT INTO orders (id, customer_id) VALUES (12, 1, 5)')),
    ('union_columns', 'Statements', 'The parts of a UNION have different columns', NO, 500, 'Give each part the same number of columns.', every('SELECT id FROM customers UNION SELECT id, customer_id FROM orders')),
    ('table_exists', 'Statements', 'A table which is there already', NO, 500, 'A migration ran twice : CREATE TABLE IF NOT EXISTS, or a table which notes what ran.', every('CREATE TABLE orders (id INT)', mongodb='collection_exists')),
    ('column_exists', 'Statements', 'A column which is there already', NO, 500, 'A migration ran twice.', every('ALTER TABLE orders ADD customer_id INT')),
    ('index_exists', 'Statements', 'An index which is there already', NO, 500, 'On PostgreSQL and Oracle a name is taken in the whole schema, elsewhere in the table.', every('CREATE INDEX orders_by_id ON orders (id, customer_id)', 'CREATE INDEX orders_by_id ON orders (id, customer_id)', mongodb='index_exists')),
    ('drop_missing_table', 'Statements', 'A table is dropped which is not there', NO, 500, 'DROP TABLE IF EXISTS : Oracle has it since 23ai.', every('DROP TABLE invoices')),
    ('drop_used_table', 'Statements', 'A table is dropped which others point at', NO, 500, 'Drop the foreign keys first. PostgreSQL : CASCADE drops them, Oracle : CASCADE CONSTRAINTS.', every('DROP TABLE customers')),
    ('own_error', 'Statements', 'An error of your own, from a trigger or a procedure', NO, 400, 'The text is yours : give each rule a code of its own, so a program can tell them apart.',
     {'mysql': ["SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'The order is closed'"], 'mariadb': ["SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'The order is closed'"], 'postgresql': ["DO $$ BEGIN RAISE EXCEPTION 'The order is closed'; END $$"],
      'sqlserver': ["THROW 50001, 'The order is closed', 1"], 'oracle': ["BEGIN RAISE_APPLICATION_ERROR(-20001, 'The order is closed'); END;"]}),

    ('deadlock', 'Transactions', 'Two transactions wait for each other', AGAIN, 503, 'The database ended one of them, and all of its work is undone : run the whole transaction again. Touch the rows in the same order everywhere, and it becomes rare.',
     {'mysql': 'deadlock', 'mariadb': 'deadlock', 'postgresql': 'deadlock', 'sqlserver': 'deadlock', 'oracle': 'deadlock'}),
    ('lock_timeout', 'Transactions', 'Another transaction holds the row, and the wait is over', AGAIN, 503, 'Look for the transaction which stays open : often code which waits for something else between BEGIN and COMMIT.',
     {'mysql': 'lock_timeout', 'mariadb': 'lock_timeout', 'postgresql': 'lock_timeout', 'sqlserver': 'lock_timeout', 'oracle': 'lock_timeout'}),
    ('locked_nowait', 'Transactions', 'The row is locked, and the statement does not wait', AGAIN, 503, 'What NOWAIT is for. SKIP LOCKED passes over such rows : a queue of jobs wants that.',
     {'mysql': 'nowait', 'mariadb': 'nowait', 'postgresql': 'nowait', 'sqlserver': 'nowait', 'oracle': 'nowait'}),
    ('serialization', 'Transactions', 'Another transaction changed the row first', AGAIN, 503, 'Run the whole transaction again, its reads too : this is how these levels of isolation work.',
     {'mariadb': 'serialization', 'postgresql': 'serialization', 'sqlserver': 'serialization', 'oracle': 'serialization', 'mongodb': 'write_conflict'}),
    ('statement_timeout', 'Transactions', 'The statement ran longer than it may', LATER, 504, 'Read its plan : an index is missing, or it reads far more rows than it needs.',
     {'mysql': ['SET SESSION max_execution_time = 50', 'SELECT COUNT(*) FROM information_schema.columns a, information_schema.columns b, information_schema.columns c'], 'mariadb': ['SET SESSION max_statement_time = 0.05', 'SELECT COUNT(*) FROM information_schema.columns a, information_schema.columns b, information_schema.columns c'],
      'postgresql': ["SET statement_timeout = '50ms'", 'SELECT pg_sleep(1)'], 'mongodb': 'timeout'}),
    ('aborted_transaction', 'Transactions', 'A statement after one which failed, in the same transaction', NO, 500, 'Look at the first error, not at this one. ROLLBACK, then start again. A SAVEPOINT keeps the rest.',
     {'postgresql': 'aborted', 'sqlserver': 'aborted'}),
    ('read_only', 'Transactions', 'A write in a transaction which may only read', NO, 500, 'Often a write which went to a replica : send it to the primary.',
     {'mysql': ['SET TRANSACTION READ ONLY', 'START TRANSACTION', 'DELETE FROM orders'], 'mariadb': ['SET TRANSACTION READ ONLY', 'START TRANSACTION', 'DELETE FROM orders'], 'postgresql': ['BEGIN READ ONLY', 'DELETE FROM orders'],
      'oracle': 'read_only'}),

    ('wrong_password', 'Rights and connections', 'The user or the password is wrong', NO, 500, 'Percent-encode the password in a URL. The message never says which of the two is wrong.', {db: 'wrong_password' for db in SQL + ('mongodb',)}),
    ('no_right_on_table', 'Rights and connections', 'The user may not read the table', NO, 403, 'GRANT SELECT ON the table. On PostgreSQL the schema needs USAGE too. Oracle and SQL Server may say the table is not there.', {db: 'no_right' for db in SQL}),
    ('no_right_on_database', 'Rights and connections', 'The user may not open the database', NO, 500, 'Give the user the right to connect, or name another database in the connection string.', {db: 'no_database_right' for db in ('mysql', 'mariadb', 'postgresql', 'sqlserver')}),
    ('unknown_database', 'Rights and connections', 'A database which is not there', NO, 500, 'Look at the name in the connection string. MySQL on Linux tells large letters from small ones.', {db: 'unknown_database' for db in SQL}),
    ('too_many_connections', 'Rights and connections', 'All connections are taken', LATER, 503, 'Fewer connections for each program : a pool, and one pool for all of its requests. More than the server takes only moves the wait.', {db: 'too_many' for db in ('mysql', 'mariadb', 'postgresql', 'oracle')}),
    ('connection_ended', 'Rights and connections', 'The server ended the connection', AGAIN, 503, 'Open a new one : a pool does it. In a transaction all of its work is undone.', {db: 'ended' for db in ('mysql', 'mariadb', 'postgresql', 'oracle')}),
]

# What people call it : the headings of the page
TITLES = {
    'duplicate_key': 'Duplicate key', 'foreign_key_no_parent': 'Foreign key, the parent is missing', 'foreign_key_has_children': 'Foreign key, the row still has children', 'not_null': 'NULL not allowed', 'no_default': 'No value for a required column',
    'check': 'Check constraint', 'text_too_long': 'Text too long', 'number_out_of_range': 'Number out of range', 'text_is_no_number': 'Text is not a number', 'invalid_date': 'Invalid date', 'division_by_zero': 'Division by zero', 'invalid_uuid': 'Invalid UUID',
    'invalid_json': 'Invalid JSON', 'not_in_enum': 'Value not in the ENUM', 'syntax_error': 'Syntax error', 'unknown_table': 'Table does not exist', 'unknown_column': 'Column does not exist', 'unknown_function': 'Function does not exist', 'ambiguous_column': 'Ambiguous column',
    'not_in_group_by': 'Column not in GROUP BY', 'subquery_many_rows': 'Subquery returns more than one row', 'column_count': 'Column count does not match', 'union_columns': 'UNION with different columns', 'table_exists': 'Table already exists', 'column_exists': 'Column already exists',
    'index_exists': 'Index already exists', 'drop_missing_table': 'Drop of a missing table', 'drop_used_table': 'Drop of a table which is in use', 'own_error': 'Your own error', 'deadlock': 'Deadlock', 'lock_timeout': 'Lock wait timeout', 'locked_nowait': 'Row locked, NOWAIT',
    'serialization': 'Could not serialize', 'statement_timeout': 'Statement timeout', 'aborted_transaction': 'Transaction is aborted', 'read_only': 'Read-only transaction', 'wrong_password': 'Login failed', 'no_right_on_table': 'Permission denied for a table',
    'no_right_on_database': 'Access denied to a database', 'unknown_database': 'Unknown database', 'too_many_connections': 'Too many connections', 'connection_ended': 'Connection lost',
}

NOTES = {
    ('too_many_connections', 'mysql'): 'When only one user has reached its limit, MySQL says 1226. PostgreSQL has the same code for a full server, with the words « sorry, too many clients already ».',
    ('unknown_database', 'sqlserver'): 'SQL Server says 18456, login failed, right after it : some drivers show only that one.', ('no_right_on_database', 'sqlserver'): 'SQL Server says 18456, login failed, right after it : some drivers show only that one.',
    ('connection_ended', 'sqlserver'): 'No number of the server reaches the program : the driver says that the connection is broken.',
    ('foreign_key_no_parent', 'mongodb'): 'MongoDB has no foreign keys.', ('foreign_key_has_children', 'mongodb'): 'MongoDB has no foreign keys.',
    ('text_too_long', 'mongodb'): 'A field has no length, unless a $jsonSchema gives it one.', ('unknown_table', 'mongodb'): 'A collection which is not there is empty : no error.',
    ('unknown_column', 'mongodb'): 'A field which is not there is missing : no error.', ('not_in_enum', 'sqlserver'): 'No ENUM : a CHECK does it.', ('not_in_enum', 'oracle'): 'No ENUM : a CHECK does it.',
    ('invalid_uuid', 'oracle'): 'No type for it : HEXTORAW() of a wrong text is ORA-01465.', ('serialization', 'mysql'): 'REPEATABLE READ of MySQL lets the second write win. SERIALIZABLE makes it wait, or a deadlock.',
    ('statement_timeout', 'sqlserver'): 'The driver counts the time, not the server : -2 in .NET.', ('statement_timeout', 'oracle'): 'The driver counts the time, not the server.', ('aborted_transaction', 'mysql'): 'The transaction goes on without the statement which failed.',
    ('aborted_transaction', 'mariadb'): 'The transaction goes on without the statement which failed.', ('aborted_transaction', 'oracle'): 'The transaction goes on without the statement which failed.',
}
