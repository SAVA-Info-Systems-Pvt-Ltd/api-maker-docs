### Syntax error : 1064, 42601, 102, ORA-00900, 2 { #syntax-error data-toc-label="Syntax error" }

A statement which is written wrong. The message names the place where the parser gave up : the mistake stands there or just before.

Trying again does not help. An API answers `500 Internal Server Error`.

| Database | Code | What it says |
|---|---|---|
| MySQL | `1064`<br>`ER_PARSE_ERROR`, SQLSTATE `42000` | `You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near '…' at line 1` |
| MariaDB | `1064`<br>`ER_PARSE_ERROR`, SQLSTATE `42000` | `You have an error in your SQL syntax; check the manual that corresponds to your MariaDB server version for the right syntax to use near '…' at line 1` |
| PostgreSQL | `42601`<br>`syntax_error` | `syntax error at or near "…"` |
| SQL Server | `102` | `Incorrect syntax near '…'.` |
| Oracle | `ORA-00900` | `invalid SQL statement` |
| MongoDB | `2`<br>`BadValue` | `unknown operator: …` |

Seen with : `SELEC * FROM customers`

### Table does not exist : 1146, 42P01, 208, ORA-00942 { #unknown-table data-toc-label="Table does not exist" }

A table which is not there. Look at the schema, the letters (PostgreSQL makes names small, Oracle large) and the database the connection is in.

Trying again does not help. An API answers `500 Internal Server Error`.

| Database | Code | What it says |
|---|---|---|
| MySQL and MariaDB | `1146`<br>`ER_NO_SUCH_TABLE`, SQLSTATE `42S02` | `Table '…' doesn't exist` |
| PostgreSQL | `42P01`<br>`undefined_table` | `relation "…" does not exist` |
| SQL Server | `208` | `Invalid object name '…'.` |
| Oracle | `ORA-00942` | `table or view "…" does not exist` |

A collection which is not there is empty : no error.  

Seen with : `SELECT * FROM invoices`

### Column does not exist : 1054, 42703, 207, ORA-00904 { #unknown-column data-toc-label="Column does not exist" }

A column which is not there. Often a migration which did not run on this server. On PostgreSQL "text" in double quotes is a column too.

Trying again does not help. An API answers `500 Internal Server Error`.

| Database | Code | What it says |
|---|---|---|
| MySQL and MariaDB | `1054`<br>`ER_BAD_FIELD_ERROR`, SQLSTATE `42S22` | `Unknown column '…' in '…'` |
| PostgreSQL | `42703`<br>`undefined_column` | `column "…" does not exist` |
| SQL Server | `207` | `Invalid column name '…'.` |
| Oracle | `ORA-00904` | `"…": invalid identifier` |

A field which is not there is missing : no error.  

Seen with : `SELECT surname FROM customers`

### Function does not exist : 1305, 42883, 4121, ORA-00904 { #unknown-function data-toc-label="Function does not exist" }

A function which is not there. Look at its name, and on PostgreSQL at the types of its arguments.

Trying again does not help. An API answers `500 Internal Server Error`.

| Database | Code | What it says |
|---|---|---|
| MySQL and MariaDB | `1305`<br>`ER_SP_DOES_NOT_EXIST`, SQLSTATE `42000` | `FUNCTION … does not exist` |
| PostgreSQL | `42883`<br>`undefined_function` | `function …(…) does not exist` |
| SQL Server | `4121` | `Cannot find either column "…" or the user-defined function or aggregate "…", or the name is ambiguous.` |
| Oracle | `ORA-00904` | `"…": invalid identifier` |

Seen with : `SELECT no_such_function(1)`

### Ambiguous column : 1052, 42702, 209, ORA-00918 { #ambiguous-column data-toc-label="Ambiguous column" }

A column which two tables have. Write the table before it : customers.id.

Trying again does not help. An API answers `500 Internal Server Error`.

| Database | Code | What it says |
|---|---|---|
| MySQL | `1052`<br>`ER_NON_UNIQ_ERROR`, SQLSTATE `23000` | `Column '…' in field list is ambiguous` |
| MariaDB | `1052`<br>`ER_NON_UNIQ_ERROR`, SQLSTATE `23000` | `Column '…' in SELECT is ambiguous` |
| PostgreSQL | `42702`<br>`ambiguous_column` | `column reference "…" is ambiguous` |
| SQL Server | `209` | `Ambiguous column name '…'.` |
| Oracle | `ORA-00918` | `…: column ambiguously specified - appears in and` |

Seen with : `SELECT id FROM customers JOIN orders ON orders.customer_id = customers.id`

### Column not in GROUP BY : 1055, 42803, 8120, ORA-00979 { #not-in-group-by data-toc-label="Column not in GROUP BY" }

A column which is not in GROUP BY. Group by it too, or take MAX() of it.

Trying again does not help. An API answers `500 Internal Server Error`.

| Database | Code | What it says |
|---|---|---|
| MySQL | `1055`<br>`ER_WRONG_FIELD_WITH_GROUP`, SQLSTATE `42000` | `Expression #2 of SELECT list is not in GROUP BY clause and contains nonaggregated column '…' which is not functionally dependent on columns in GROUP BY clause;` |
| MariaDB | `1055`<br>`ER_WRONG_FIELD_WITH_GROUP`, SQLSTATE `42000` | `'…' isn't in GROUP BY` |
| PostgreSQL | `42803`<br>`grouping_error` | `column "…" must appear in the GROUP BY clause or be used in an aggregate function` |
| SQL Server | `8120` | `Column '…' is invalid in the select list because it is not contained in either an aggregate function or the GROUP BY clause.` |
| Oracle | `ORA-00979` | `"…": must appear in the GROUP BY clause or be used in an aggregate function` |

Seen with : `SELECT name, email, COUNT(*) FROM customers GROUP BY name`

### Subquery returns more than one row : 1242, 21000, 512, ORA-01427 { #subquery-many-rows data-toc-label="Subquery returns more than one row" }

A subquery gives more than one row. IN in place of =, or a LIMIT 1 with an ORDER BY.

Trying again does not help. An API answers `500 Internal Server Error`.

| Database | Code | What it says |
|---|---|---|
| MySQL and MariaDB | `1242`<br>`ER_SUBQUERY_NO_1_ROW`, SQLSTATE `21000` | `Subquery returns more than 1 row` |
| PostgreSQL | `21000`<br>`cardinality_violation` | `more than one row returned by a subquery used as an expression` |
| SQL Server | `512` | `Subquery returned more than 1 value. This is not permitted when the subquery follows =, !=, <, <= , >, >= or when the subquery is used as an expression.` |
| Oracle | `ORA-01427` | `single-row subquery returns more than one row` |

Seen with : `SELECT * FROM orders WHERE customer_id = (SELECT id FROM customers)`

### Column count does not match : 1136, 42601, 110, ORA-00913 { #column-count data-toc-label="Column count does not match" }

More values than columns. Name the columns in the INSERT : a new column then breaks nothing.

Trying again does not help. An API answers `500 Internal Server Error`.

| Database | Code | What it says |
|---|---|---|
| MySQL and MariaDB | `1136`<br>`ER_WRONG_VALUE_COUNT_ON_ROW`, SQLSTATE `21S01` | `Column count doesn't match value count at row 1` |
| PostgreSQL | `42601`<br>`syntax_error` | `INSERT has more expressions than target columns` |
| SQL Server | `110` | `There are fewer columns in the INSERT statement than values specified in the VALUES clause.` |
| Oracle | `ORA-00913` | `too many values` |

Seen with : `INSERT INTO orders (id, customer_id) VALUES (12, 1, 5)`

### UNION with different columns : 1222, 42601, 205, ORA-01789 { #union-columns data-toc-label="UNION with different columns" }

The parts of a UNION have different columns. Give each part the same number of columns.

Trying again does not help. An API answers `500 Internal Server Error`.

| Database | Code | What it says |
|---|---|---|
| MySQL and MariaDB | `1222`<br>`ER_WRONG_NUMBER_OF_COLUMNS_IN_SELECT`, SQLSTATE `21000` | `The used SELECT statements have a different number of columns` |
| PostgreSQL | `42601`<br>`syntax_error` | `each UNION query must have the same number of columns` |
| SQL Server | `205` | `All queries combined using a UNION, INTERSECT or EXCEPT operator must have an equal number of expressions in their target lists.` |
| Oracle | `ORA-01789` | `query block has incorrect number of result columns` |

Seen with : `SELECT id FROM customers UNION SELECT id, customer_id FROM orders`

### Table already exists : 1050, 42P07, 2714, ORA-00955, 48 { #table-exists data-toc-label="Table already exists" }

A table which is there already. A migration ran twice : CREATE TABLE IF NOT EXISTS, or a table which notes what ran.

Trying again does not help. An API answers `500 Internal Server Error`.

| Database | Code | What it says |
|---|---|---|
| MySQL and MariaDB | `1050`<br>`ER_TABLE_EXISTS_ERROR`, SQLSTATE `42S01` | `Table '…' already exists` |
| PostgreSQL | `42P07`<br>`duplicate_table` | `relation "…" already exists` |
| SQL Server | `2714` | `There is already an object named '…' in the database.` |
| Oracle | `ORA-00955` | `name is already used by an existing object` |
| MongoDB | `48`<br>`NamespaceExists` | `namespace … already exists, but with different options: …` |

Seen with : `CREATE TABLE orders (id INT)`

### Column already exists : 1060, 42701, 2705, ORA-01430 { #column-exists data-toc-label="Column already exists" }

A column which is there already. A migration ran twice.

Trying again does not help. An API answers `500 Internal Server Error`.

| Database | Code | What it says |
|---|---|---|
| MySQL and MariaDB | `1060`<br>`ER_DUP_FIELDNAME`, SQLSTATE `42S21` | `Duplicate column name '…'` |
| PostgreSQL | `42701`<br>`duplicate_column` | `column "…" of relation "…" already exists` |
| SQL Server | `2705` | `Column names in each table must be unique. Column name '…' in table '…' is specified more than once.` |
| Oracle | `ORA-01430` | `column being added already exists in table` |

Seen with : `ALTER TABLE orders ADD customer_id INT`

### Index already exists : 1061, 42P07, 1913, ORA-00955, 86 { #index-exists data-toc-label="Index already exists" }

An index which is there already. On PostgreSQL and Oracle a name is taken in the whole schema, elsewhere in the table.

Trying again does not help. An API answers `500 Internal Server Error`.

| Database | Code | What it says |
|---|---|---|
| MySQL and MariaDB | `1061`<br>`ER_DUP_KEYNAME`, SQLSTATE `42000` | `Duplicate key name '…'` |
| PostgreSQL | `42P07`<br>`duplicate_table` | `relation "…" already exists` |
| SQL Server | `1913` | `The operation failed because an index or statistics with name '…' already exists on table '…'.` |
| Oracle | `ORA-00955` | `name is already used by an existing object` |
| MongoDB | `86`<br>`IndexKeySpecsConflict` | `An existing index has the same name as the requested index. When index names are not specified, they are auto generated and can cause conflicts. Please refer to our documentation.` |

Seen with : `CREATE INDEX orders_by_id ON orders (id, customer_id)`

### Drop of a missing table : 1051, 42P01, 3701, ORA-00942 { #drop-missing-table data-toc-label="Drop of a missing table" }

A table is dropped which is not there. DROP TABLE IF EXISTS : Oracle has it since 23ai.

Trying again does not help. An API answers `500 Internal Server Error`.

| Database | Code | What it says |
|---|---|---|
| MySQL and MariaDB | `1051`<br>`ER_BAD_TABLE_ERROR`, SQLSTATE `42S02` | `Unknown table '…'` |
| PostgreSQL | `42P01`<br>`undefined_table` | `table "…" does not exist` |
| SQL Server | `3701` | `Cannot drop the table '…', because it does not exist or you do not have permission.` |
| Oracle | `ORA-00942` | `table or view "…" does not exist` |

Seen with : `DROP TABLE invoices`

### Drop of a table which is in use : 3730, 1451, 2BP01, 3726, ORA-02449 { #drop-used-table data-toc-label="Drop of a table which is in use" }

A table is dropped which others point at. Drop the foreign keys first. PostgreSQL : CASCADE drops them, Oracle : CASCADE CONSTRAINTS.

Trying again does not help. An API answers `500 Internal Server Error`.

| Database | Code | What it says |
|---|---|---|
| MySQL | `3730`<br>`ER_FK_CANNOT_DROP_PARENT`, SQLSTATE `HY000` | `Cannot drop table '…' referenced by a foreign key constraint '…' on table '…'.` |
| MariaDB | `1451`<br>`ER_ROW_IS_REFERENCED_2`, SQLSTATE `23000` | `Cannot delete or update a parent row: a foreign key constraint fails` |
| PostgreSQL | `2BP01`<br>`dependent_objects_still_exist` | `cannot drop table … because other objects depend on it` |
| SQL Server | `3726` | `Could not drop object '…' because it is referenced by a FOREIGN KEY constraint.` |
| Oracle | `ORA-02449` | `unique/primary keys in table referenced by foreign keys` |

Seen with : `DROP TABLE customers`

### Your own error : 1644, P0001, 50001, ORA-20001 { #own-error data-toc-label="Your own error" }

An error of your own, from a trigger or a procedure. The text is yours : give each rule a code of its own, so a program can tell them apart.

Trying again does not help. An API answers `400 Bad Request`.

| Database | Code | What it says |
|---|---|---|
| MySQL and MariaDB | `1644`<br>`ER_SIGNAL_EXCEPTION`, SQLSTATE `45000` | `…` |
| PostgreSQL | `P0001`<br>`raise_exception` | `…` |
| SQL Server | `50001` | `…` |
| Oracle | `ORA-20001` | `…` |

Seen with : `DO $$ BEGIN RAISE EXCEPTION 'The order is closed'; END $$`
