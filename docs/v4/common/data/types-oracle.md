| Type | What it holds |
|---|---|
| `NUMBER(p,s)` | A number : up to 38 digits, the scale from -84 to 127. Also `DECIMAL`, `NUMERIC`. |
| `NUMBER` | A number of up to 38 digits, the point anywhere.  |
| `INTEGER` | NUMBER(38) : a whole number. Also `INT`, `SMALLINT`. |
| `FLOAT` | A NUMBER of 1 to 126 binary digits. Also `DOUBLE PRECISION`, `REAL`. |
| `BINARY_FLOAT` | 4 bytes, IEEE floating point.  |
| `BINARY_DOUBLE` | 8 bytes, IEEE floating point.  |
| `BOOLEAN` | TRUE, FALSE or NULL. Since Oracle 23ai. |
| `VARCHAR2(n)` | A text up to 4,000 bytes (32,767 with extended sizes). Also `VARCHAR`. |
| `NVARCHAR2(n)` | A Unicode text up to a length.  |
| `CHAR(n)` | A text of a fixed length, up to 2,000 bytes.  |
| `NCHAR(n)` | A Unicode text of a fixed length.  |
| `CLOB` | A text up to 128 TB.  |
| `NCLOB` | A Unicode text up to 128 TB.  |
| `LONG` | A text up to 2 GB : use CLOB. Deprecated. |
| `RAW(n)` | Bytes up to 2,000 (32,767 with extended sizes).  |
| `BLOB` | Bytes up to 128 TB.  |
| `BFILE` | A file outside the database.  |
| `LONG RAW` | Bytes up to 2 GB : use BLOB. Deprecated. |
| `DATE` | A day and a time to the second.  |
| `TIMESTAMP(p)` | A day and a time, up to nanoseconds.  |
| `TIMESTAMP(p) WITH TIME ZONE` | A moment with its time zone.  |
| `TIMESTAMP(p) WITH LOCAL TIME ZONE` | A moment, shown in the time zone of the session.  |
| `INTERVAL YEAR TO MONTH` | A duration in years and months.  |
| `INTERVAL DAY TO SECOND` | A duration in days, hours, minutes and seconds.  |
| `JSON` | A JSON document in a binary form. Since Oracle 21c. |
| `XMLTYPE` | An XML document.  |
| `ROWID` | The address of a row.  |
| `UROWID` | The address of a row of any kind of table.  |
| `SDO_GEOMETRY` | A shape : needs Oracle Spatial (MDSYS) installed. Comes with Oracle Spatial. |
| `VECTOR(n)` | A list of numbers, for searches by similarity. Since Oracle 23ai. |
