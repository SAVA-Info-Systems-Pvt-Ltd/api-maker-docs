| Type | What it holds |
|---|---|
| `tinyint` | 0 to 255.  |
| `smallint` | -32,768 to 32,767.  |
| `int` | -2,147,483,648 to 2,147,483,647. Also `integer`. |
| `bigint` | About ±9.2 × 10¹⁸.  |
| `bit` | 0, 1 or NULL.  |
| `decimal(p,s)` | Exact : up to 38 digits. Also `dec`. |
| `numeric(p,s)` | Exact : up to 38 digits, the same as decimal.  |
| `money` | An amount of money, 4 decimals.  |
| `smallmoney` | A small amount of money, 4 decimals.  |
| `float` | Floating point : 1 to 53 bits of mantissa.  |
| `real` | 4 bytes, 7 significant digits.  |
| `date` | A day : 0001-01-01 to 9999-12-31.  |
| `time(p)` | A time of day, up to 100 nanoseconds.  |
| `datetime2(p)` | A day and a time, up to 100 nanoseconds.  |
| `datetimeoffset(p)` | A day and a time with its offset from UTC.  |
| `datetime` | A day and a time, to 3.33 milliseconds.  |
| `smalldatetime` | A day and a time, to the minute.  |
| `char(n)` | A text of a fixed length, one byte per character.  |
| `varchar(n)` | A text up to a length, MAX for up to 2 GB.  |
| `varchar(max)` | A text up to 2 GB.  |
| `nchar(n)` | A Unicode text of a fixed length.  |
| `nvarchar(n)` | A Unicode text up to a length, MAX for up to 2 GB.  |
| `nvarchar(max)` | A Unicode text up to 2 GB.  |
| `text` | A text up to 2 GB : use varchar(MAX). A database of a UTF-8 collation (_SC_UTF8) refuses it. Deprecated. |
| `ntext` | A Unicode text up to 2 GB : use nvarchar(MAX). A database of a UTF-8 collation (_SC_UTF8) refuses it. Deprecated. |
| `binary(n)` | Bytes of a fixed length.  |
| `varbinary(n)` | Bytes up to a length, MAX for up to 2 GB.  |
| `varbinary(max)` | Bytes up to 2 GB.  |
| `image` | Bytes up to 2 GB : use varbinary(MAX). Deprecated. |
| `rowversion` | A number the server changes on every change of the row.  |
| `uniqueidentifier` | A GUID.  |
| `json` | A JSON document in a binary form. Since SQL Server 2025. |
| `xml` | An XML document.  |
| `geometry` | A shape of a plane.  |
| `geography` | A shape on the earth.  |
| `hierarchyid` | A place in a tree.  |
| `sql_variant` | A value of almost any type.  |
| `vector(n)` | A list of floats, for searches by similarity. Since SQL Server 2025. |
