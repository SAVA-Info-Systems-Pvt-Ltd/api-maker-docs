| | MySQL | MariaDB | PostgreSQL | SQL Server | Oracle |
|---|---|---|---|---|---|
| `'ANA' = 'ana'` | yes | yes | no | yes | no |
| `'é' = 'e'` | yes | yes | no | no | no |
| `'a' = 'a '`, with a space at the end | no | yes | no | yes | no |
| `'' is NULL` | no | no | no | no | yes |
| `5 / 2` | 2.5 | 2.5 | 2 | 2 | 2.5 |
| `NULL` in `ORDER BY v` | first | first | last | first | last |
| Two rows with `NULL` in a `UNIQUE` column | allowed | allowed | allowed | refused | allowed |
| A name in capitals, `CREATE TABLE Orders` | `Orders` | `Orders` | `orders` | `Orders` | `ORDERS` |
