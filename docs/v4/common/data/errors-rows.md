### Duplicate key : 1062, 23505, 2627, ORA-00001, 11000 { #duplicate-key data-toc-label="Duplicate key" }

A value which has to be unique is there already. Say which field is taken, or update the row which is there : an upsert does both in one statement.

Trying again does not help. An API answers `409 Conflict`.

| Database | Code | What it says |
|---|---|---|
| MySQL and MariaDB | `1062`<br>`ER_DUP_ENTRY`, SQLSTATE `23000` | `Duplicate entry '…' for key '…'` |
| PostgreSQL | `23505`<br>`unique_violation` | `duplicate key value violates unique constraint "…"` |
| SQL Server | `2627` | `Violation of UNIQUE KEY constraint '…'. Cannot insert duplicate key in object '…'. The duplicate key value is (…).` |
| Oracle | `ORA-00001` | `unique constraint (…) violated on table … columns (…)` |
| MongoDB | `11000`<br>`DuplicateKey` | `E11000 duplicate key error collection: … index: … dup key: { … }` |

Seen with : `INSERT INTO customers (id, email, name) VALUES (3, 'ana@example.com', 'Eva')`

### Foreign key, the parent is missing : 1452, 23503, 547, ORA-02291 { #foreign-key-no-parent data-toc-label="Foreign key, the parent is missing" }

A row points at a row which is not there. Save the parent first, or check the id the caller sent.

Trying again does not help. An API answers `409 Conflict`.

| Database | Code | What it says |
|---|---|---|
| MySQL and MariaDB | `1452`<br>`ER_NO_REFERENCED_ROW_2`, SQLSTATE `23000` | `` Cannot add or update a child row: a foreign key constraint fails (`…`, CONSTRAINT `…` FOREIGN KEY (`…`) REFERENCES `…` (`…`)) `` |
| PostgreSQL | `23503`<br>`foreign_key_violation` | `insert or update on table "…" violates foreign key constraint "…"` |
| SQL Server | `547` | `The INSERT statement conflicted with the FOREIGN KEY constraint "…". The conflict occurred in database "…", table "…", column '…'.` |
| Oracle | `ORA-02291` | `integrity constraint (…) violated - parent key not found` |

MongoDB has no foreign keys.  

Seen with : `INSERT INTO orders (id, customer_id) VALUES (11, 99)`

### Foreign key, the row still has children : 1451, 23503, 547, ORA-02292 { #foreign-key-has-children data-toc-label="Foreign key, the row still has children" }

A row is deleted which others point at. Delete or move the children first, or declare the key ON DELETE CASCADE when they have no life of their own.

Trying again does not help. An API answers `409 Conflict`.

| Database | Code | What it says |
|---|---|---|
| MySQL and MariaDB | `1451`<br>`ER_ROW_IS_REFERENCED_2`, SQLSTATE `23000` | `` Cannot delete or update a parent row: a foreign key constraint fails (`…`, CONSTRAINT `…` FOREIGN KEY (`…`) REFERENCES `…` (`…`)) `` |
| PostgreSQL | `23503`<br>`foreign_key_violation` | `update or delete on table "…" violates foreign key constraint "…" on table "…"` |
| SQL Server | `547` | `The DELETE statement conflicted with the REFERENCE constraint "…". The conflict occurred in database "…", table "…", column '…'.` |
| Oracle | `ORA-02292` | `integrity constraint (…) violated - child record found` |

MongoDB has no foreign keys.  

Seen with : `DELETE FROM customers WHERE id = 1`

### NULL not allowed : 1048, 23502, 515, ORA-01400, 121 { #not-null data-toc-label="NULL not allowed" }

NULL in a column which takes none. Send the value, or give the column a default.

Trying again does not help. An API answers `400 Bad Request`.

| Database | Code | What it says |
|---|---|---|
| MySQL and MariaDB | `1048`<br>`ER_BAD_NULL_ERROR`, SQLSTATE `23000` | `Column '…' cannot be null` |
| PostgreSQL | `23502`<br>`not_null_violation` | `null value in column "…" of relation "…" violates not-null constraint` |
| SQL Server | `515` | `Cannot insert the value NULL into column '…', table '…'; column does not allow nulls. INSERT fails.` |
| Oracle | `ORA-01400` | `cannot insert NULL into ("…")` |
| MongoDB | `121`<br>`DocumentValidationFailure` | `Document failed validation` |

Seen with : `INSERT INTO customers (id, email, name) VALUES (3, 'eva@example.com', NULL)`

### No value for a required column : 1364, 23502, 515, ORA-01400 { #no-default data-toc-label="No value for a required column" }

A required column is left out. Send the value, or give the column a default.

Trying again does not help. An API answers `400 Bad Request`.

| Database | Code | What it says |
|---|---|---|
| MySQL and MariaDB | `1364`<br>`ER_NO_DEFAULT_FOR_FIELD`, SQLSTATE `HY000` | `Field '…' doesn't have a default value` |
| PostgreSQL | `23502`<br>`not_null_violation` | `null value in column "…" of relation "…" violates not-null constraint` |
| SQL Server | `515` | `Cannot insert the value NULL into column '…', table '…'; column does not allow nulls. INSERT fails.` |
| Oracle | `ORA-01400` | `cannot insert NULL into ("…")` |

Seen with : `INSERT INTO customers (id, email) VALUES (3, 'eva@example.com')`

### Check constraint : 3819, 4025, 23514, 547, ORA-02290, 121 { #check data-toc-label="Check constraint" }

A CHECK of the table says no. The name of the check says which rule : name your checks.

Trying again does not help. An API answers `400 Bad Request`.

| Database | Code | What it says |
|---|---|---|
| MySQL | `3819`<br>`ER_CHECK_CONSTRAINT_VIOLATED`, SQLSTATE `HY000` | `Check constraint '…' is violated.` |
| MariaDB | `4025`<br>`ER_CONSTRAINT_FAILED`, SQLSTATE `23000` | `` CONSTRAINT `…` failed for `…` `` |
| PostgreSQL | `23514`<br>`check_violation` | `new row for relation "…" violates check constraint "…"` |
| SQL Server | `547` | `The INSERT statement conflicted with the CHECK constraint "…". The conflict occurred in database "…", table "…", column '…'.` |
| Oracle | `ORA-02290` | `check constraint (…) violated` |
| MongoDB | `121`<br>`DocumentValidationFailure` | `Document failed validation` |

Seen with : `INSERT INTO customers (id, email, name, age) VALUES (3, 'eva@example.com', 'Eva', -1)`
