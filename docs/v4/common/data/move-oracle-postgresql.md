| Oracle | PostgreSQL | What to know |
|---|---|---|
| `NUMBER(p,s)` | `numeric(p,s)` |  |
| `NUMBER` | `numeric` |  |
| `INTEGER` | `numeric(38,0)` | Most columns need no 38 digits : take bigint when the largest value fits. |
| `FLOAT` | `numeric` | FLOAT of Oracle is a decimal number, not a binary one : numeric keeps every digit. |
| `BINARY_FLOAT` | `real` |  |
| `BINARY_DOUBLE` | `double precision` |  |
| `BOOLEAN` | `boolean` |  |
| `VARCHAR2(n)` | `character varying(n)` | A length without CHAR counts bytes on Oracle, and characters elsewhere. An empty text is NULL on Oracle : decide what those rows become. **the character U+0000 : refused** |
| `NVARCHAR2(n)` | `character varying(n)` | An empty text is NULL on Oracle : decide what those rows become. **the character U+0000 : refused** |
| `CHAR(n)`, `NCHAR(n)` | `character(n)` | Padded with spaces to n. text takes no more room. |
| `CLOB`, `NCLOB` | `text` | **the character U+0000 : refused** |
| `LONG` | `text` |  |
| `RAW(n)` | `bytea` |  |
| `BLOB` | `bytea` | Up to 1 GB. |
| `BFILE` | `bytea` | It points at a file on the server of Oracle : read the file and store its bytes, or its path. |
| `LONG RAW` | `bytea` | Up to 1 GB. |
| `DATE` | `timestamp(0)` | DATE of Oracle has a time : a date elsewhere would lose it. |
| `TIMESTAMP(p)` | `timestamp` | Keeps 6 digits of a second : more are rounded. **`2026-12-31 23:59:59.123456789` becomes `2026-12-31 23:59:59.123457` · `2026-12-31 23:59:59.999999999` becomes `2027-01-01 00:00:00`** |
| `TIMESTAMP(p) WITH TIME ZONE` | `timestamp with time zone` | Keeps the moment, not the offset it was written with. Keeps 6 digits of a second : more are rounded. **`2026-12-31 23:59:59.5+05:30` becomes `2026-12-31 18:29:59.5+00:00` · `2026-12-31 23:59:59.123456789+00:00` becomes `2026-12-31 23:59:59.123457+00:00`** |
| `TIMESTAMP(p) WITH LOCAL TIME ZONE` | `timestamp with time zone` | Keeps the moment, not the offset it was written with. Keeps 6 digits of a second : more are rounded. **`2026-12-31 23:59:59.123456789+00:00` becomes `2026-12-31 23:59:59.123457+00:00`** |
| `INTERVAL YEAR TO MONTH` | `interval` | make_interval(months => v) makes it of a number of months. |
| `INTERVAL DAY TO SECOND` | `interval` | make_interval(secs => v) makes it of a number of seconds. |
| `JSON` | `jsonb` | jsonb can have a GIN index. It keeps the last of two equal keys, and not the order of the keys. |
| `XMLTYPE` | `xml` | xpath() reads it. It has no index of its own. |
| `ROWID`, `UROWID` | `varchar(18)` | The address of a row in Oracle : it points at nothing elsewhere. Use the primary key. |
| `SDO_GEOMETRY` | `geometry` | geometry comes with the extension PostGIS. The own point and polygon of PostgreSQL know no maps. |
| `VECTOR(n)` | `vector(n)` | vector comes with the extension pgvector. |
