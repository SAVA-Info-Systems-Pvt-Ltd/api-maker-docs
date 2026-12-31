| PostgreSQL | MySQL | What to know |
|---|---|---|
| `smallint` | `SMALLINT` |  |
| `integer` | `INT` |  |
| `bigint` | `BIGINT` |  |
| `smallserial` | `SMALLINT AUTO_INCREMENT` | Set the counter to the largest value after the rows are in. |
| `serial` | `INT AUTO_INCREMENT` | Set the counter to the largest value after the rows are in. |
| `bigserial` | `BIGINT AUTO_INCREMENT` | Set the counter to the largest value after the rows are in. |
| `numeric(p,s)` | `DECIMAL(p,s)` | Up to 65 digits, 30 after the point. **NaN : refused** |
| `numeric` | `DECIMAL(65,30)` | A number without a size has no twin : look at the largest one, then choose the size. **`45 digits` : refused · 40 digits after the point becomes `30 digits after the point` · NaN : refused · Infinity : refused** |
| `money` | `DECIMAL(19,2)` | Cast it to numeric first : its text carries the sign of the currency. |
| `real` | `FLOAT` | No NaN and no Infinity. **NaN : refused · Infinity : refused** |
| `double precision` | `DOUBLE` | No NaN and no Infinity. **NaN : refused · Infinity : refused** |
| `boolean` | `BOOLEAN` | A TINYINT(1) : it reads as 1 and 0, not true and false. |
| `character varying(n)` | `VARCHAR(n)` |  |
| `character(n)` | `CHAR(n)` | Reads without the spaces at its end. Up to 255, then VARCHAR. |
| `text` | `LONGTEXT` | An index needs the length of the start of the text. |
| `enum type` | `ENUM('red', …)` | Sorts by the order of the list. |
| `bytea` | `LONGBLOB` | BLOB alone ends at 64 KB. |
| `bit(n)` | `BIT(n)` | Up to 64 bits. |
| `bit varying(n)` | `VARCHAR(n)` | No type with a changing number of bits : keep them as the text of 0 and 1. |
| `date` | `DATE` | **infinity : refused · `0044-03-15 BC` : refused** |
| `time(p)` | `TIME(6)` | Keeps 6 digits of a second : more are rounded. |
| `time(p) with time zone` | `VARCHAR(21)` | Nobody else has a time with an offset. Most of these columns want a moment, timestamp with time zone. |
| `timestamp(p)` | `DATETIME(6)` | Keeps 6 digits of a second : more are rounded. Write the (6) : DATETIME alone keeps whole seconds. **infinity : refused · `0044-03-15 12:00:00 BC` : refused** |
| `timestamp(p) with time zone` | `DATETIME(6)` | Has no time zone : write the time in UTC. TIMESTAMP keeps a moment too, but ends in January 2038. **infinity : refused** |
| `interval` | `VARCHAR(n)` | No type for a duration : the text, or a whole number of seconds when you calculate with it. |
| `json` | `JSON` | Checked when it is written. Large whole numbers become floats. **`{"a": 1, "a": 2}` becomes `{"a": 2}` · `{"n": 12345678901234567890123}` becomes `{"n": 12345678901234568000000}`** |
| `jsonb` | `JSON` | Checked when it is written. Large whole numbers become floats. **`{"n": 12345678901234567890123}` becomes `{"n": 12345678901234568000000}`** |
| `xml` | `LONGTEXT` | The text : ExtractValue() and UpdateXML() read it. |
| `integer[]`, `text[]` | `JSON` | Or a table of its own, a row for each value. |
| `uuid` | `CHAR(36)` | Or BINARY(16) with `UUID_TO_BIN()`, less than half the size. |
| `inet`, `cidr` | `VARCHAR(43)` | As text it no longer sorts or matches by network. |
| `macaddr`, `macaddr8` | `CHAR(23)` |  |
| `point` | `POINT` |  |
| `line` | `VARCHAR(n)` | A line without ends : nobody else has it. |
| `lseg` | `LINESTRING` |  |
| `box` | `POLYGON` |  |
| `path` | `LINESTRING` |  |
| `polygon` | `POLYGON` | The first point has to stand at the end again. |
| `circle` | `VARCHAR(n)` | Or a point and a radius, in two columns : a distance then finds what is inside. |
| `geometry` | `GEOMETRY` |  |
| `int4range`, `int8range`, `numrange`, `tsrange`, `tstzrange`, `daterange` | `VARCHAR(n)` | Better : two columns, start and end. An EXCLUDE constraint needs a trigger then. |
| `int4multirange`, `int8multirange`, `nummultirange`, `tsmultirange`, `tstzmultirange`, `datemultirange` | `VARCHAR(n)` | Better : a table of its own, a row for each range. |
| `tsvector`, `tsquery` | `LONGTEXT` | Do not move it : make the full text index of the new database on the text itself. |
| `pg_lsn`, `pg_snapshot` | `VARCHAR(n)` | It says something about its own server only : there is seldom a reason to move it. |
| `vector(n)` | `VECTOR(n)` | Since MySQL 9.0 : up to 16,383 numbers. |
