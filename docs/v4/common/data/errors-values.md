### Text too long : 1406, 22001, 2628, ORA-12899 { #text-too-long data-toc-label="Text too long" }

A text is longer than its column. Check the length before you save, or make the column longer.

Trying again does not help. An API answers `400 Bad Request`.

| Database | Code | What it says |
|---|---|---|
| MySQL and MariaDB | `1406`<br>`ER_DATA_TOO_LONG`, SQLSTATE `22001` | `Data too long for column '…' at row 1` |
| PostgreSQL | `22001`<br>`string_data_right_truncation` | `value too long for type character varying(…)` |
| SQL Server | `2628` | `String or binary data would be truncated in table '…', column '…'. Truncated value: '…'.` |
| Oracle | `ORA-12899` | `value too large for column "…" (actual: …, maximum: …)` |

A field has no length, unless a $jsonSchema gives it one.  

Seen with : `INSERT INTO customers (id, email, name) VALUES (3, 'eva@example.com', 'A name of thirty letters or so')`

### Number out of range : 1264, 22003, 220, ORA-01438 { #number-out-of-range data-toc-label="Number out of range" }

A number is too large for its column. Take the next larger type : an id runs out of INT at 2,147,483,647.

Trying again does not help. An API answers `400 Bad Request`.

| Database | Code | What it says |
|---|---|---|
| MySQL and MariaDB | `1264`<br>`ER_WARN_DATA_OUT_OF_RANGE`, SQLSTATE `22003` | `Out of range value for column '…' at row 1` |
| PostgreSQL | `22003`<br>`numeric_value_out_of_range` | `smallint out of range` |
| SQL Server | `220` | `Arithmetic overflow error for data type smallint, value = ….` |
| Oracle | `ORA-01438` | `value … greater than specified precision (…) for column` |

Seen with : `INSERT INTO customers (id, email, name, age) VALUES (3, 'eva@example.com', 'Eva', 40000000)`

### Text is not a number : 1366, 22P02, 245, ORA-01722 { #text-is-no-number data-toc-label="Text is not a number" }

A text where a number belongs. Check the input. In the address of an API it is often « undefined » or an empty text.

Trying again does not help. An API answers `400 Bad Request`.

| Database | Code | What it says |
|---|---|---|
| MySQL | `1366`<br>`ER_TRUNCATED_WRONG_VALUE_FOR_FIELD`, SQLSTATE `HY000` | `Incorrect integer value: '…' for column '…' at row 1` |
| MariaDB | `1366`<br>`ER_TRUNCATED_WRONG_VALUE_FOR_FIELD`, SQLSTATE `22007` | `` Incorrect integer value: '…' for column `…` at row 1 `` |
| PostgreSQL | `22P02`<br>`invalid_text_representation` | `invalid input syntax for type integer: "…"` |
| SQL Server | `245` | `Conversion failed when converting the varchar value '…' to data type int.` |
| Oracle | `ORA-01722` | `unable to convert string value containing … to a number:` |

Seen with : `INSERT INTO customers (id, email, name) VALUES ('abc', 'eva@example.com', 'Eva')`

### Invalid date : 1292, 22008, 241, ORA-01847 { #invalid-date data-toc-label="Invalid date" }

A day which is not in the calendar. Send dates as 2026-12-31 : no other form means the same everywhere.

Trying again does not help. An API answers `400 Bad Request`.

| Database | Code | What it says |
|---|---|---|
| MySQL | `1292`<br>`ER_TRUNCATED_WRONG_VALUE`, SQLSTATE `22007` | `Incorrect date value: '…' for column '…' at row 1` |
| MariaDB | `1292`<br>`ER_TRUNCATED_WRONG_VALUE`, SQLSTATE `22007` | `` Incorrect date value: '…' for column `…` at row 1 `` |
| PostgreSQL | `22008`<br>`datetime_field_overflow` | `date/time field value out of range: "…"` |
| SQL Server | `241` | `Conversion failed when converting date and/or time from character string.` |
| Oracle | `ORA-01847` | `day of month must be between 1 and last day of month` |

Seen with : `INSERT INTO customers (id, email, name, born) VALUES (3, 'eva@example.com', 'Eva', '2026-02-30')`

### Division by zero : 1365, 22012, 8134, ORA-01476, 2 { #division-by-zero data-toc-label="Division by zero" }

A division by zero. NULLIF(x, 0) makes the answer NULL.

Trying again does not help. An API answers `400 Bad Request`.

| Database | Code | What it says |
|---|---|---|
| MySQL and MariaDB | `1365`<br>`ER_DIVISION_BY_ZERO`, SQLSTATE `22012` | `Division by 0` |
| PostgreSQL | `22012`<br>`division_by_zero` | `division by zero` |
| SQL Server | `8134` | `Divide by zero error encountered.` |
| Oracle | `ORA-01476` | `divisor is equal to zero` |
| MongoDB | `2`<br>`BadValue` | `Failed to optimize pipeline :: caused by :: can't $divide by zero` |

Seen with : `SELECT 1/0`

### Invalid UUID : 1411, 1292, 22P02, 8169 { #invalid-uuid data-toc-label="Invalid UUID" }

A text which is no UUID. Check the id before the query : « undefined » is the usual one.

Trying again does not help. An API answers `400 Bad Request`.

| Database | Code | What it says |
|---|---|---|
| MySQL | `1411`<br>`ER_WRONG_VALUE_FOR_TYPE`, SQLSTATE `HY000` | `Incorrect string value: '…' for function uuid_to_bin` |
| MariaDB | `1292`<br>`ER_TRUNCATED_WRONG_VALUE`, SQLSTATE `22007` | `` Incorrect uuid value: '…' for column `…` at row 1 `` |
| PostgreSQL | `22P02`<br>`invalid_text_representation` | `invalid input syntax for type uuid: "…"` |
| SQL Server | `8169` | `Conversion failed when converting from a character string to uniqueidentifier.` |

No type for it : HEXTORAW() of a wrong text is ORA-01465.  

Seen with : `SELECT * FROM customers WHERE ref = 'undefined'`

### Invalid JSON : 3140, 4025, 22P02, 13609, ORA-40441 { #invalid-json data-toc-label="Invalid JSON" }

A text which is no JSON. Write it with JSON.stringify(), never by hand.

Trying again does not help. An API answers `400 Bad Request`.

| Database | Code | What it says |
|---|---|---|
| MySQL | `3140`<br>`ER_INVALID_JSON_TEXT`, SQLSTATE `22032` | `Invalid JSON text: "…" at position 1 in value for column '…'.` |
| MariaDB | `4025`<br>`ER_CONSTRAINT_FAILED`, SQLSTATE `23000` | `` CONSTRAINT `…` failed for `…` `` |
| PostgreSQL | `22P02`<br>`invalid_text_representation` | `invalid input syntax for type json` |
| SQL Server | `13609` | `JSON text is not properly formatted. Unexpected character '…' is found at position 1.` |
| Oracle | `ORA-40441` | `JSON syntax error` |

Seen with : `INSERT INTO customers (id, email, name, data) VALUES (3, 'eva@example.com', 'Eva', '{a:')`

### Value not in the ENUM : 1265, 22P02 { #not-in-enum data-toc-label="Value not in the ENUM" }

A value which is not in the list. Add the value to the list first, then ship the code which writes it.

Trying again does not help. An API answers `400 Bad Request`.

| Database | Code | What it says |
|---|---|---|
| MySQL and MariaDB | `1265`<br>`WARN_DATA_TRUNCATED`, SQLSTATE `01000` | `Data truncated for column '…' at row 1` |
| PostgreSQL | `22P02`<br>`invalid_text_representation` | `invalid input value for enum status: "…"` |

No ENUM : a CHECK does it.  

Seen with : `INSERT INTO customers (id, email, name, status) VALUES (3, 'eva@example.com', 'Eva', 'lost')`
