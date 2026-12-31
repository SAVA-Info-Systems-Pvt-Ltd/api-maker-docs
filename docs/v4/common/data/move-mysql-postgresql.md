| MySQL | PostgreSQL | What to know |
|---|---|---|
| `TINYINT` | `smallint` | PostgreSQL has no whole number of one byte. |
| `TINYINT UNSIGNED`, `SMALLINT` | `smallint` |  |
| `SMALLINT UNSIGNED` | `integer` | No unsigned types : one size up. |
| `MEDIUMINT`, `MEDIUMINT UNSIGNED`, `INT` | `integer` |  |
| `INT UNSIGNED` | `bigint` | No unsigned types : integer ends at 2,147,483,647. |
| `BIGINT` | `bigint` |  |
| `BIGINT UNSIGNED` | `numeric(20,0)` | bigint ends at half of it. |
| `BIT(n)` | `bit(n)` |  |
| `BOOLEAN` | `boolean` | It is a TINYINT(1) : look for values other than 0 and 1 first. **`2` becomes true** |
| `DECIMAL(p,s)` | `numeric(p,s)` |  |
| `FLOAT` | `real` |  |
| `DOUBLE` | `double precision` |  |
| `DATE` | `date` | **`0000-00-00` : refused · `2026-00-00` : refused** |
| `DATETIME(p)` | `timestamp` | Keeps 6 digits of a second : more are rounded. **`0000-00-00 00:00:00` : refused** |
| `TIMESTAMP(p)` | `timestamp with time zone` | Read the rows with `time_zone = '+00:00'`, so no hour is moved. |
| `TIME(p)` | `time` | Keeps 6 digits of a second : more are rounded. **`838:59:59` : refused · `-01:00:00` : refused** |
| `YEAR` | `smallint` |  |
| `CHAR(n)` | `character(n)` | Padded with spaces to n. text takes no more room. **the character U+0000 : refused** |
| `VARCHAR(n)` | `character varying(n)` | n counts characters. **the character U+0000 : refused** |
| `TINYTEXT` | `character varying(255)` | **the character U+0000 : refused** |
| `TEXT`, `MEDIUMTEXT`, `LONGTEXT` | `text` | **the character U+0000 : refused** |
| `ENUM(…)` | `CREATE TYPE … AS ENUM` | Sorts by the order of the list. A text with a CHECK is easier to change later. **the empty text : refused** |
| `SET(…)` | `text[]` | `string_to_array(v, ',')` makes the list. |
| `BINARY(n)` | `bytea` | bytea has no length : add `CHECK (length(v) = n)` when it matters. |
| `VARBINARY(n)` | `bytea` |  |
| `TINYBLOB`, `BLOB`, `MEDIUMBLOB`, `LONGBLOB` | `bytea` | Up to 1 GB. |
| `JSON` | `jsonb` | jsonb can have a GIN index. It keeps the last of two equal keys, and not the order of the keys. |
| `VECTOR(n)` | `vector(n)` | vector comes with the extension pgvector. |
| `GEOMETRY`, `POINT`, `LINESTRING`, `POLYGON`, `MULTIPOINT`, `MULTILINESTRING`, `MULTIPOLYGON`, `GEOMETRYCOLLECTION` | `geometry` | geometry comes with the extension PostGIS. The own point and polygon of PostgreSQL know no maps. |
