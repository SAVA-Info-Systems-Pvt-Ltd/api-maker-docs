---
title: "MongoDB to PostgreSQL Data Types: BSON to SQL"
description: "Each BSON type of MongoDB and its PostgreSQL column, tried with real values: ObjectId, Date, Decimal128, documents as jsonb, and how to find mixed fields."
faq: true
keywords: mongodb to postgresql data types, bson to sql types, objectid postgres, mongodb document to jsonb, decimal128 to numeric, mongodb date to timestamptz, mongodb array to postgres, migrate mongodb to postgresql, mongoexport to postgres, mixed types mongodb
---

# MongoDB to PostgreSQL data types

What each type of a MongoDB field becomes as a column of PostgreSQL. Every line was tried : the values were moved from BSON to PostgreSQL 18 and read back.

!!! abstract "In short"
    - `ObjectId` becomes `char(24)`, `Date` becomes `timestamptz`, `Decimal128` becomes `numeric`.
    - A document inside a document becomes `jsonb`, or columns of its own.
    - **One field can hold two types** : a number here, a text there. A column takes one. Find those fields first.

## Every type { #types }

Bold : what happened to a value in the test. No bold : all values came back the same.

--8<-- "docs/v4/common/data/move-mongodb-postgresql.md"

## Find fields with two types { #check }

Nothing stops MongoDB from keeping `"12"` beside `12`. This says which types a field has, and how many documents have each :

```js
db.orders.aggregate([
  { $group: { _id: { $type: '$total' }, documents: { $sum: 1 } } },
  { $sort: { documents: -1 } }
])
```

```text
[
  { _id: 'decimal', documents: 3 },
  { _id: 'string', documents: 1 },
  { _id: 'missing', documents: 1 }
]
```

`missing` means the field is not there : the column has to take `NULL`. For all fields of a collection at once :

```js
db.orders.aggregate([
  { $project: { field: { $objectToArray: '$$ROOT' } } },
  { $unwind: '$field' },
  { $group: { _id: { name: '$field.k', type: { $type: '$field.v' } }, documents: { $sum: 1 } } },
  { $sort: { '_id.name': 1 } }
])
```

## An example { #example }

A document, with a list of lines inside :

```js
db.orders.insertOne({
  customer: { name: 'Ana', email: 'ana@example.com' },
  lines: [{ sku: 'mug', quantity: 2 }, { sku: 'pen', quantity: 1 }],
  total: NumberDecimal('24.90'),
  tags: ['gift'],
  createdAt: new Date()
})
```

What you filter and join by becomes a column. What you only show stays JSON :

```sql
CREATE TABLE orders (
  id char(24) PRIMARY KEY,
  customer_name text NOT NULL,
  customer_email text NOT NULL,
  total numeric(12,2) NOT NULL,
  tags text[] NOT NULL DEFAULT '{}',
  extra jsonb,
  created_at timestamptz(3) NOT NULL
);

CREATE TABLE order_lines (
  order_id char(24) NOT NULL REFERENCES orders ON DELETE CASCADE,
  position smallint NOT NULL,
  sku text NOT NULL,
  quantity integer NOT NULL CHECK (quantity > 0),
  PRIMARY KEY (order_id, position)
);
```

The lines keep their order through `position` : a table has none of its own.

## Move the documents { #move }

`mongoexport` writes one document a line, with the types in words : `{"$oid": "…"}`, `{"$numberDecimal": "24.90"}`, `{"$date": "…"}`.

```bash
mongoexport --uri "mongodb://127.0.0.1:27017/shop" --collection orders --out orders.json
```

Load the lines into a table with one `jsonb` column, then pick the fields :

```sql
CREATE TABLE orders_raw (doc jsonb);
\copy orders_raw FROM 'orders.json' WITH (FORMAT csv, QUOTE e'\x01', DELIMITER e'\x02')

INSERT INTO orders (id, customer_name, customer_email, total, tags, created_at)
SELECT doc->'_id'->>'$oid',
       doc->'customer'->>'name',
       doc->'customer'->>'email',
       (doc->'total'->>'$numberDecimal')::numeric,
       ARRAY(SELECT jsonb_array_elements_text(doc->'tags')),
       (doc->'createdAt'->>'$date')::timestamptz
FROM orders_raw;

INSERT INTO order_lines
SELECT doc->'_id'->>'$oid', line.position, line.value->>'sku', (line.value->>'quantity')::integer
FROM orders_raw, jsonb_array_elements(doc->'lines') WITH ORDINALITY AS line(value, position);
```

The odd `QUOTE` and `DELIMITER` are two characters which JSON never holds as they are, so each line stays whole.

## Questions

### Should the id stay an ObjectId?

Keep its 24 letters in a `char(24)` while links to it are out there. They sort like the ObjectId, by the time they were made. New tables are better off with a `bigint` identity or a `uuid`.

### Everything in one jsonb column?

It works, and a GIN index finds keys in it. But PostgreSQL then checks no type, no `NOT NULL` and no foreign key, which is often why one moves. Take `jsonb` for the part which differs from row to row.

### What happens to dates?

A date of MongoDB is a moment in UTC, to the millisecond. `timestamptz(3)` is the same thing. A `date` which was meant as a day, such as a birthday, may stand at 22:00 or 23:00 of the day before : look at the hours before you cut them off.

### Do NaN and Infinity move?

Yes, PostgreSQL has both, in `double precision` and in `numeric`. MySQL and SQL Server refuse them.

## As data { #data }

The rows of this page are part of our open dataset of 1,165 conversions : [JSON](/data/database_type_conversions.json), [CSV](/data/database_type_conversions.csv). [How it was measured](/v4/docs/databases/data-types.html#how).

## Related

- [All six databases side by side](/v4/docs/databases/data-types.html) · [MongoDB operators and their SQL](/v4/docs/apis-all/query-params/find.html) · [MongoDB connection string](/v4/docs/Database-connection-string/mongodb-connection-strings.html) · [Supabase or MongoDB](https://apimaker.dev/compare/supabase-vs-mongodb) · [A REST API on MongoDB](https://apimaker.dev/rest-api/mongodb)
- API Maker answers the same query on both : `{ "find": { "total": { "$gt": 20 } } }` works on a table of PostgreSQL too. [find](/v4/docs/apis-all/query-params/find.html)
