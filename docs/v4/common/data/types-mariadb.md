| Type | What it holds |
|---|---|
| `TINYINT` | -128 to 127.  |
| `TINYINT UNSIGNED` | 0 to 255.  |
| `SMALLINT` | -32,768 to 32,767.  |
| `SMALLINT UNSIGNED` | 0 to 65,535.  |
| `MEDIUMINT` | -8,388,608 to 8,388,607.  |
| `MEDIUMINT UNSIGNED` | 0 to 16,777,215.  |
| `INT` | -2,147,483,648 to 2,147,483,647. Also `INTEGER`. |
| `INT UNSIGNED` | 0 to 4,294,967,295.  |
| `BIGINT` | About ±9.2 × 10¹⁸.  |
| `BIGINT UNSIGNED` | 0 to 1.8 × 10¹⁹.  |
| `BIT(n)` | A field of 1 to 64 bits.  |
| `BOOLEAN` | TINYINT(1) : 0 is false, anything else true. Also `BOOL`. |
| `DECIMAL(p,s)` | Exact : up to 65 digits, 30 of them after the point. Also `NUMERIC`, `DEC`. |
| `FLOAT` | 4 bytes, about 7 significant digits.  |
| `DOUBLE` | 8 bytes, about 15 significant digits. Also `REAL`, `DOUBLE PRECISION`. |
| `DATE` | A day : 1000-01-01 to 9999-12-31.  |
| `DATETIME(p)` | A day and a time, without a time zone.  |
| `TIMESTAMP(p)` | A moment, kept in UTC : 1970 to 2038.  |
| `TIME(p)` | A time of day, or a duration up to ±838 hours.  |
| `YEAR` | A year : 1901 to 2155.  |
| `CHAR(n)` | A text of a fixed length, padded with spaces.  |
| `VARCHAR(n)` | A text up to a length, 65,535 bytes for the whole row.  |
| `TINYTEXT` | A text up to 255 bytes.  |
| `TEXT` | A text up to 64 KB.  |
| `MEDIUMTEXT` | A text up to 16 MB.  |
| `LONGTEXT` | A text up to 4 GB.  |
| `ENUM(…)` | One value of a list.  |
| `SET(…)` | Any of the values of a list of up to 64.  |
| `BINARY(n)` | Bytes of a fixed length.  |
| `VARBINARY(n)` | Bytes up to a length.  |
| `TINYBLOB` | Up to 255 bytes.  |
| `BLOB` | Up to 64 KB.  |
| `MEDIUMBLOB` | Up to 16 MB.  |
| `LONGBLOB` | Up to 4 GB.  |
| `JSON` | A LONGTEXT checked to hold JSON.  |
| `VECTOR(n)` | A list of floats, for searches by similarity. Since MariaDB 11.7. |
| `GEOMETRY` | Any shape.  |
| `POINT` | A point.  |
| `LINESTRING` | A line of points.  |
| `POLYGON` | A closed shape.  |
| `MULTIPOINT` | Several points.  |
| `MULTILINESTRING` | Several lines.  |
| `MULTIPOLYGON` | Several shapes.  |
| `GEOMETRYCOLLECTION` | Shapes of any kind.  |
| `UUID` | A UUID, kept in 16 bytes. Since MariaDB 10.7. |
| `INET4` | An IPv4 address. Since MariaDB 10.10. |
| `INET6` | An IPv6 address, or an IPv4 one. Since MariaDB 10.5. |
