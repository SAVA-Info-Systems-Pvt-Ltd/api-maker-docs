| Type | What it holds |
|---|---|
| `smallint` | -32,768 to 32,767. Also `int2`. |
| `integer` | -2,147,483,648 to 2,147,483,647. Also `int`, `int4`. |
| `bigint` | About ±9.2 × 10¹⁸. Also `int8`. |
| `smallserial` | A smallint the database numbers itself. Also `serial2`. |
| `serial` | An integer the database numbers itself. Also `serial4`. |
| `bigserial` | A bigint the database numbers itself. Also `serial8`. |
| `numeric(p,s)` | Exact : up to 131,072 digits before the point. Also `decimal`. |
| `numeric` | Exact, of any size.  |
| `money` | An amount of money, written with the currency of the server.  |
| `real` | 4 bytes, 6 significant digits. Also `float4`. |
| `double precision` | 8 bytes, 15 significant digits. Also `float8`. |
| `boolean` | true, false or null. Also `bool`. |
| `character varying(n)` | A text up to a length, of any length without one. Also `varchar`. |
| `character(n)` | A text of a fixed length, padded with spaces. Also `char`. |
| `text` | A text of any length.  |
| `enum type` | One value of a list you name with CREATE TYPE.  |
| `bytea` | Bytes of any length.  |
| `bit(n)` | A fixed number of bits.  |
| `bit varying(n)` | Bits up to a number. Also `varbit`. |
| `date` | A day.  |
| `time(p)` | A time of day, without a time zone. Also `time without time zone`. |
| `time(p) with time zone` | A time of day with a time zone. Also `timetz`. |
| `timestamp(p)` | A day and a time, without a time zone. Also `timestamp without time zone`. |
| `timestamp(p) with time zone` | A moment, kept in UTC (timestamptz). Also `timestamptz`. |
| `interval` | A duration.  |
| `json` | A JSON document, kept as it was written.  |
| `jsonb` | A JSON document in a binary form, which GIN indexes.  |
| `xml` | An XML document.  |
| `integer[]` | A list of integers. Every type has a list like it.  |
| `text[]` | A list of texts.  |
| `uuid` | A UUID.  |
| `inet` | An IPv4 or IPv6 host, with its network.  |
| `cidr` | An IPv4 or IPv6 network.  |
| `macaddr` | A MAC address.  |
| `macaddr8` | A MAC address in EUI-64 form.  |
| `point` | A point of a plane.  |
| `line` | An infinite line.  |
| `lseg` | A segment of a line.  |
| `box` | A rectangle.  |
| `path` | An open or closed path.  |
| `polygon` | A polygon.  |
| `circle` | A circle.  |
| `geometry` | A shape of a plane. Comes with extension PostGIS. |
| `int4range` | A range of integer.  |
| `int8range` | A range of bigint.  |
| `numrange` | A range of numeric.  |
| `tsrange` | A range of timestamp.  |
| `tstzrange` | A range of timestamp with time zone.  |
| `daterange` | A range of date.  |
| `int4multirange` | Ranges of integer. Since PostgreSQL 14. |
| `int8multirange` | Ranges of bigint. Since PostgreSQL 14. |
| `nummultirange` | Ranges of numeric. Since PostgreSQL 14. |
| `tsmultirange` | Ranges of timestamp. Since PostgreSQL 14. |
| `tstzmultirange` | Ranges of timestamp with time zone. Since PostgreSQL 14. |
| `datemultirange` | Ranges of date. Since PostgreSQL 14. |
| `tsvector` | A document prepared for a full text search.  |
| `tsquery` | A query of a full text search.  |
| `pg_lsn` | A position in the write-ahead log.  |
| `pg_snapshot` | A snapshot of the ids of transactions. Since PostgreSQL 13. |
| `vector(n)` | A list of floats, for searches by similarity. Comes with extension pgvector. |
