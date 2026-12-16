# The calls of a table

After `/api/schema/<user path>/<instance>/<database>/<table>` (or the same under `/api/gen`) :

| Call | Method | Path | Body |
|---|---|---|---|
| Get all | GET | `/` | query params |
| Get by id | GET | `/get-by-id/:id[/:primaryKey]` | query params |
| Query | POST | `/query` | `{ find, select, sort, skip, limit, deep, getTotalCount }` |
| Count | POST | `/count` | `{ find }` |
| Distinct | GET | `/distinct/:field[/:order]` | |
| Aggregate (MongoDB) | POST | `/aggregate` | a pipeline array |
| Save single or multiple | POST | `/save-single-or-multiple` | an object or an array |
| Master save | POST | `/master-save` | objects with their related objects |
| Update by id | PUT | `/update-by-id/:id[/:primaryKey]` | the fields to change |
| Update many | PUT | `/update-many` | `{ find, updateData }` |
| Replace by id (MongoDB) | PUT | `/replace-by-id/:id[/:primaryKey]` | the whole document |
| Remove by id | DELETE | `/:id[/:primaryKey]` | |
| Remove by query | POST | `/query/delete` | `{ find }`, never empty |

## Query parameters

| | |
|---|---|
| `find={status:'ACTIVE'}` | a filter in JSON5, with MongoDB operators, on every database |
| `select=name,price` · `select=-password` | only these fields · all but these |
| `sort=-created_at,name` | `-` : descending |
| `skip=20&limit=10` | paging : add a `sort` |
| `getTotalCount=true` | adds `totalCount` |
| `deep=[{s_key:'category'}]` | the related rows, in the same call |
| `customer_id=42` · `price>=100` | any column is a filter |

- Encode the JSON of a query parameter (`encodeURIComponent`), or use the query API with a body.
- Page with `sort` + `skip` + `limit`.

```javascript
const base = 'https://api.example.com/api/schema/admin/mongodb/shop/products';
const answer = await fetch(`${base}/query`, {
    method: 'POST',
    headers: { 'content-type': 'application/json', 'x-am-authorization': appToken },
    body: JSON.stringify({ find: { price: { $lt: 50 } }, sort: 'price', limit: 20, getTotalCount: true }),
}).then(response => response.json());
if (!answer.success) throw new Error(answer.errors.map(error => error.message).join(' '));
```

Docs : https://docs.apimaker.dev/v4/docs/apis-all/overview.html
