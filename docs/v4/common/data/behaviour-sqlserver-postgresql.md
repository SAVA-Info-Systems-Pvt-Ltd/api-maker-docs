| | SQL Server | PostgreSQL |
|---|---|---|
| `'ANA' = 'ana'` | yes | no |
| `'a' = 'a '`, with a space at the end | yes | no |
| `NULL` in `ORDER BY v` | first | last |
| Two rows with `NULL` in a `UNIQUE` column | refused | allowed |
| A name in capitals, `CREATE TABLE Orders` | `Orders` | `orders` |
