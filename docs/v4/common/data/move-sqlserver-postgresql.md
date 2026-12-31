| SQL Server | PostgreSQL | What to know |
|---|---|---|
| `tinyint`, `smallint` | `smallint` |  |
| `int` | `integer` |  |
| `bigint` | `bigint` |  |
| `bit` | `boolean` |  |
| `decimal(p,s)`, `numeric(p,s)` | `numeric(p,s)` |  |
| `money` | `numeric(19,4)` | Not money : the one of PostgreSQL keeps 2 decimals. |
| `smallmoney` | `numeric(10,4)` | Not money : the one of PostgreSQL keeps 2 decimals. |
| `float` | `double precision` |  |
| `real` | `real` |  |
| `date` | `date` |  |
| `time(p)` | `time` | Keeps 6 digits of a second : more are rounded. **`23:59:59.9999999` becomes `24:00:00`** |
| `datetime2(p)` | `timestamp` | Keeps 6 digits of a second : more are rounded. **`2026-12-31 23:59:59.1234567` becomes `2026-12-31 23:59:59.123457` · `2026-12-31 23:59:59.9999999` becomes `2027-01-01 00:00:00`** |
| `datetimeoffset(p)` | `timestamp with time zone` | Keeps the moment, not the offset it was written with. Keeps 6 digits of a second : more are rounded. **`2026-12-31 23:59:59.5+05:30` becomes `2026-12-31 18:29:59.5+00:00` · `2026-12-31 23:59:59.1234567+00:00` becomes `2026-12-31 23:59:59.123457+00:00`** |
| `datetime` | `timestamp(3)` |  |
| `smalldatetime` | `timestamp(0)` |  |
| `char(n)` | `character(n)` | Padded with spaces to n. text takes no more room. |
| `varchar(n)` | `character varying(n)` | n counts characters. **the character U+0000 : refused** |
| `varchar(max)` | `text` | **the character U+0000 : refused** |
| `nchar(n)` | `character(n)` | Padded with spaces to n. text takes no more room. |
| `nvarchar(n)` | `character varying(n)` | n counts characters. **the character U+0000 : refused** |
| `nvarchar(max)` | `text` | **the character U+0000 : refused** |
| `text`, `ntext` | `text` |  |
| `binary(n)` | `bytea` | bytea has no length : add `CHECK (length(v) = n)` when it matters. |
| `varbinary(n)` | `bytea` |  |
| `varbinary(max)`, `image` | `bytea` | Up to 1 GB. |
| `rowversion` | `bytea` | Only the bytes move. The hidden column xmin changes with every update. |
| `uniqueidentifier` | `uuid` |  |
| `json` | `jsonb` | jsonb can have a GIN index. It keeps the last of two equal keys, and not the order of the keys. |
| `xml` | `xml` | xpath() reads it. It has no index of its own. |
| `geometry` | `geometry` | geometry comes with the extension PostGIS. The own point and polygon of PostgreSQL know no maps. |
| `geography` | `geography` | geography comes with the extension PostGIS. |
| `hierarchyid` | `text` | `v.ToString()` gives the path, /1/2/. The extension ltree has paths of its own, 1.2. |
| `sql_variant` | `text` | The text loses the type inside : keep `SQL_VARIANT_PROPERTY(v, 'BaseType')` beside it. |
| `vector(n)` | `vector(n)` | vector comes with the extension pgvector. |
