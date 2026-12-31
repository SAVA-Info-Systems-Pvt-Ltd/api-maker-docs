---
title: "find Parameter: Filter Rows of Any Database"
description: Filter rows with the find parameter of API Maker - MongoDB query operators, translated to SQL for every SQL database, and filters on related tables.
keywords: find, filter, $in, $gt, $like, $regex, $or, $and, $nor, $not, $exists, $mod, $expr, $elemMatch, $isNull, MongoDB operators, SQL, find and join, nested find, JSON5, API Maker
---

# find

`find` filters the rows. You write it the way MongoDB writes a filter. API Maker translates it for MySQL, MariaDB, PostgreSQL, SQL Server and Oracle too. So one filter works on every database.

!!! abstract "In short"
    - `{ "first_name": "Bob" }` : equal. `{ "pincode": { "$gte": 382345 } }` : an operator.
    - `$and`, `$or`, `$nor` and `$not` combine conditions, on every database.
    - A key with dots reaches a column of a related table : `{ "customer_id.loyalty_tier": "GOLD" }`.
    - On SQL, every value is sent as a parameter of the statement, never as SQL. A text is always a text : `$expr` compares two columns.

```text title="As a query param (JSON5)"
GET /api/schema/admin/mysql8/inventory/customers?find={first_name:'Bob'}
```

```json title="In the body of the query APIs"
{ "find": { "first_name": "Bob" } }
```

--8<-- "docs/v4/common/c-instance-apis.md:tableStructure"

<!-- am-video: read-apis -->

## Operators

On a MongoDB instance every operator is the one of MongoDB. The last column says what a SQL instance is asked : **MongoDB** there means that no table answers it, and API Maker refuses it on a SQL instance with `Unknown Operator`.

### Comparison

| Operator | Example | Rows returned | SQL |
|---|---|---|---|
| a value | `{ "customer_id": 2 }` | equal to the value | `=` |
| `$eq` | `{ "customer_id": { "$eq": 2 } }` | equal | `=` |
| `$ne` | `{ "customer_id": { "$ne": 2 } }` | not equal | `!=` |
| `$gt`, `$gte` | `{ "customer_id": { "$gt": 2 } }` | greater than, greater or equal | `>`, `>=` |
| `$lt`, `$lte` | `{ "customer_id": { "$lte": 2 } }` | less than, less or equal | `<`, `<=` |
| `$in` | `{ "customer_id": { "$in": [ 1, 2 ] } }` | one of the values | `IN (...)` |
| `$nin` | `{ "customer_id": { "$nin": [ 2, 3, 4 ] } }` | none of the values | `NOT IN (...)` |

- Two keys in one object are both required : `{ "first_name": "Eve", "pincode": 382349 }`.
- Several operators on one field are all required, on every database : `{ "customer_id": { "$gte": 1, "$lte": 9 } }`.
- Comparisons work on numbers, strings and dates in ISO format : `{ "last_update": { "$gte": "2022-11-01T00:00:00.000Z" } }`.
- `$in` and `$nin` take an array of any length. `$in` of an empty array returns no row, `$nin` of one every row.
- On a SQL instance a long array of numbers or texts (over 1,000 values on Oracle, 2,000 on SQL Server, 10,000 on PostgreSQL) is sent as one value. Oracle reads it from version 12c on, SQL Server from 2016 on (compatibility level 130).
- A column without a condition (`{ "customer_id": {} }`, `{ "customer_id": [] }`) and an operand of the wrong kind (`{ "$gt": [ 1, 2 ] }`) are refused on a SQL instance with `400`, and the message names the operator.
- A number a column can not hold is a number all the same : `{ "customer_id": { "$gt": 1.5 } }` returns the customers from 2 on.

### Logical

| Operator | Example | Rows returned | SQL |
|---|---|---|---|
| `$and` | `{ "$and": [ { "customer_id": 1 }, { "pincode": 382345 } ] }` | every condition | `a AND b` |
| `$or` | `{ "$or": [ { "customer_id": 1 }, { "pincode": 382345 } ] }` | any condition | `(a OR b)` |
| `$nor` | `{ "$nor": [ { "customer_id": 1 }, { "pincode": 382345 } ] }` | none of the conditions | `NOT (a OR b)` |
| `$not` | `{ "customer_id": { "$not": { "$gt": 3 } } }` | the opposite of the operators | `NOT (a > ?)`, `NOT IN`, `NOT LIKE` |

`$and`, `$or` and `$nor` take an array of conditions, and go inside each other as deep as you need. Columns next to them are required too.

On a SQL instance an array can be empty, as code which collects conditions makes it. MongoDB refuses an empty array, and takes `{}` for a condition every row meets.

| find | Rows returned on a SQL instance |
|---|---|
| `{ "$or": [] }` | none : no condition is true |
| `{ "$and": [] }`, `{ "$nor": [] }` | every row : no condition is false |
| `{ "$or": [ {}, { "customer_id": 1 } ] }` | those of the other conditions : `{}` among conditions says nothing, and is left out |

```json title="Columns, $or, $and and $nor together"
{
    "isActive": 1,
    "$or": [
        { "first_name": "Eve", "pincode": { "$gte": 382348 } },
        { "$and": [ { "last_name": "Page" }, { "$or": [ { "customer_id": 2 }, { "customer_id": { "$in": [ 7, 9 ] } } ] } ] }
    ],
    "$nor": [ { "first_name": "Mallory" }, { "pincode": { "$lt": 382345 } } ]
}
```

```sql title="What a PostgreSQL instance is asked"
"isActive" = $1
AND (("first_name" = $2 AND "pincode" >= $3) OR ("last_name" = $4 AND ("customer_id" = $5 OR "customer_id" IN ($6, $7))))
AND NOT ("first_name" = $8 OR "pincode" < $9)
```

### Element

| Operator | Example | Rows returned | SQL |
|---|---|---|---|
| `$exists` | `{ "last_update": { "$exists": true } }` | with the field, or without it (`false`) | `IS NOT NULL`, `IS NULL` |
| `$type` | `{ "pincode": { "$type": "string" } }` | whose value is of a BSON type | MongoDB |

### Evaluation

| Operator | Example | Rows returned | SQL |
|---|---|---|---|
| `$regex`, `$options` | `{ "first_name": { "$regex": "^ma", "$options": "i" } }` | matching the regular expression | [by database](#regular-expressions) |
| `$mod` | `{ "customer_id": { "$mod": [ 2, 0 ] } }` | whose value divided by 2 leaves 0. What stands behind the point does not count : `5.7` is read as `5`, on every database. A divisor of 0 is refused | `MOD(a, 2) = 0`, `a % 2 = 0` |
| `$expr` | `{ "$expr": { "$gt": [ "$spent", "$budget" ] } }` | for which the expression is true : it compares fields | [comparisons and arithmetic](#expr-on-a-sql-instance) |
| `$text` | `{ "$text": { "$search": "coffee" } }` | found by the text index | MongoDB |
| `$where` | `{ "$where": "this.a > this.b" }` | for which the JavaScript is true | MongoDB |
| `$jsonSchema` | `{ "$jsonSchema": { "required": [ "name" ] } }` | valid against the schema | MongoDB |
| `$comment` | `{ "$comment": "nightly report", "isActive": 1 }` | a note next to the conditions, it filters nothing | left out |

### Array

A field of a MongoDB document can hold an array. A column of a SQL table holds one value, so these are for MongoDB instances.

| Operator | Example | Rows returned |
|---|---|---|
| a value | `{ "tags": "red" }` | whose array holds the value |
| an operator | `{ "scores": { "$gt": 80 } }` | whose array holds a value which meets it |
| `$all` | `{ "tags": { "$all": [ "red", "blue" ] } }` | whose array holds every value |
| `$elemMatch` | `{ "orders": { "$elemMatch": { "qty": { "$gt": 5 }, "status": "PAID" } } }` | with one item which meets every condition |
| `$elemMatch` | `{ "scores": { "$elemMatch": { "$gt": 80, "$lt": 90 } } }` | with one value which meets every operator |
| `$size` | `{ "tags": { "$size": 2 } }` | whose array has that many items |
| a position | `{ "orders.0.qty": { "$gt": 5 } }` | whose first item meets the condition |

`$all` takes `$elemMatch` items, and `$not` negates `$elemMatch` : `{ "orders": { "$not": { "$elemMatch": { "status": "PAID" } } } }`.

### Bitwise

| Operator | Example | Rows returned | SQL |
|---|---|---|---|
| `$bitsAllSet` | `{ "flags": { "$bitsAllSet": [ 1, 5 ] } }` | with every one of the bits set | `(a & 34) = 34` |
| `$bitsAnySet` | `{ "flags": { "$bitsAnySet": 34 } }` | with one of the bits set | `(a & 34) <> 0` |
| `$bitsAllClear` | `{ "flags": { "$bitsAllClear": [ 1, 5 ] } }` | with none of the bits set | `(a & 34) = 0` |
| `$bitsAnyClear` | `{ "flags": { "$bitsAnyClear": 34 } }` | with one of the bits not set | `(a & 34) <> 34` |

The bits are a number, or the array of their positions (the first one is 0). Oracle is asked with `BITAND(a, 34)`.

### Geospatial

For MongoDB instances, on a field with a `2dsphere` or `2d` index.

| Operator | Example | Rows returned |
|---|---|---|
| `$geoWithin` | `{ "place": { "$geoWithin": { "$centerSphere": [ [ 72.5, 23.0 ], 0.01 ] } } }` | whose place lies inside the area |
| `$geoIntersects` | `{ "place": { "$geoIntersects": { "$geometry": { "type": "Point", "coordinates": [ 72.5, 23.0 ] } } } }` | whose place has a point in common with the shape |
| `$near`, `$nearSphere` | `{ "place": { "$near": { "$geometry": { "type": "Point", "coordinates": [ 72.5, 23.0 ] }, "$maxDistance": 500 } } }` | around the point : the nearest first |

### Of API Maker

| Operator | Example | Rows returned |
|---|---|---|
| `$like` | `{ "first_name": { "$like": "Bob%" } }` | SQL pattern, `%` any text, `_` one character, on every database |
| `$isNull` | `{ "last_update": { "$isNull": true } }` | null, or not null with `false` (SQL databases) |

`$like` compares the whole value with the pattern, as `LIKE` of SQL does, and returns the same rows on every database :

| Pattern | Rows returned |
|---|---|
| `"Bob%"` | starting with `Bob` |
| `"%son"` | ending with `son` |
| `"%ar%"` | holding `ar` |
| `"Bob"` | which are `Bob` |
| `"B_b"`, `"B%b"` | `_` is any one character and `%` any text, wherever they stand |
| `"50\\%"`, `"a\\_b"` | which are `50%` and `a_b` : behind a backslash `%` and `_` are themselves, and so is a second backslash (JSON writes each backslash twice) |

- Every other character is itself, on every database : `"%1+1%"`, `"%a.b%"` and `"%[x]%"` need no escaping.
- **MongoDB** has no `LIKE` : API Maker asks it with the regular expression which matches the same values, `{ first_name: /^Bob/is }` for `"Bob%"`. The case is ignored.
- **SQL instances** are asked with `LIKE` and the pattern itself. The collation of the column decides about the case, as for `=` : see [Regular expressions](#regular-expressions).

## null on a SQL instance

A column of a table always exists : what it can lack is a value, and SQL calls that `NULL`.

| find | SQL |
|---|---|
| `{ "last_update": null }`, `{ "last_update": { "$eq": null } }` | `"last_update" IS NULL` |
| `{ "last_update": { "$ne": null } }` | `"last_update" IS NOT NULL` |
| `{ "last_update": { "$exists": false } }`, `{ "last_update": { "$isNull": true } }` | `"last_update" IS NULL` |
| `{ "pincode": { "$in": [ 382345, null ] } }` | `("pincode" IN (?) OR "pincode" IS NULL)` |
| `{ "pincode": { "$nin": [ 382345, null ] } }` | `"pincode" NOT IN (?)` |

On **Oracle** an empty text is `NULL` too : `{ "first_name": "" }` returns the rows without a value, `{ "first_name": { "$ne": "" } }` the ones with one. On the other databases an empty text is a value like any other.

!!! note "Rows without a value and the operators which negate"
    For SQL a comparison with `NULL` is neither true nor false. A row whose column is `NULL` is returned by none of `$ne`, `$nin`, `$not` and `$nor` on a SQL instance, where MongoDB returns a document without the field. Ask for those rows too with `$or` : `{ "$or": [ { "pincode": { "$ne": 382345 } }, { "pincode": null } ] }`.

## Regular expressions

`$regex` takes the regular expression as a string, with the options `i` (any case), `m` (`^` and `$` at every line), `s` (`.` matches a line break) and `x` (spaces in the expression are ignored) in `$options`. A query param takes it as `/^ma/i`.

| Database | `{ "first_name": { "$regex": "^ma", "$options": "i" } }` |
|---|---|
| MongoDB | `{ first_name: /^ma/i }` |
| MySQL, MariaDB | `` `first_name` REGEXP '(?i)^ma' `` |
| PostgreSQL | `"first_name" ~ '(?i)^ma'` |
| Oracle | `REGEXP_LIKE("first_name", '^ma', 'i')` |
| SQL Server | `[first_name] LIKE 'ma%'` |

- **Case** : without `i`, MongoDB, PostgreSQL and Oracle match the case as written. MySQL, MariaDB and SQL Server follow the collation of the column, as their `=` and `LIKE` do, and most collations ignore the case.
- **SQL Server** has no regular expressions. An expression which says no more than `LIKE` can is written as `LIKE` : a text, `.`, `.*`, `[a-z]`, `\d`, with `^` and `$` at the ends. `.*` goes over line breaks there. Any other expression is refused there with a message.
- **Oracle** has no `\b` and nothing which looks ahead or behind (`(?=`, `(?!`, `(?<`) : an expression with one of them is refused there with a message.
- **The options mean the same everywhere** : without `s`, `.` matches no line break ; with `x`, blanks and notes (`# …`) in the expression are left out.
- **`%` at an end** (`"%son"`, `"Ma%"`, `"%ar%"`) is read as the [`$like`](#of-api-maker) pattern, on every database. It takes `$options` too.
- An empty expression matches every text.
- `$not` takes a regular expression too : `{ "first_name": { "$not": { "$regex": "^ma" } } }`.

## $expr on a SQL instance

`$expr` compares fields with each other. On a MongoDB instance it takes every expression of MongoDB. On a SQL instance it takes :

- the comparisons `$eq`, `$ne`, `$gt`, `$gte`, `$lt`, `$lte`, and `$and`, `$or`, `$not` around them ;
- the arithmetic `$add`, `$subtract`, `$multiply`, `$divide`, `$mod`, `$abs` ;
- a field as `"$price"`, a value as it is, and a text which starts with `$` as `{ "$literal": "$5" }`.

Whole numbers are calculated with what stands behind the point, as MongoDB does : 5 divided by 2 is 2.5. A row whose calculation divides by 0, or has a column without a value in it, is not returned. A date next to a date column is that date, as in any other condition.

```json title="Orders which cost more than their budget, tax included"
{ "$expr": { "$gt": [ { "$multiply": [ "$price", 1.18 ] }, "$budget" ] } }
```

```sql title="What a MySQL instance is asked"
(`price` * ?) > `budget`
```

```json title="Two columns : the orders which were paid later than they were due"
{ "$expr": { "$gt": [ "$paid_at", "$due_at" ] } }
```

## Find and join : fields of related tables

A key with dots follows a column which refers to another table, as the [schema](/v4/docs/schema/schema.html) declares it, and reaches a field there. API Maker reads the related table with its own query API, keeps the ids which match, and filters the main table with them : a join across tables, databases and even instances.

<!-- am-video: find-and-join -->

--8<-- "docs/v4/common/diagrams/find-join.html"

```json title="Orders of gold customers : orders.customer_id refers to customers"
{ "find": { "customer_id.loyalty_tier": "GOLD" } }
```

```json title="Two levels, with $and and $or : orders of customers who live in Pune, paid or shipped"
{
    "find": { "$and": [ { "customer_id.city_id.name": "Pune" }, { "$or": [ { "status": "PAID" }, { "status": "SHIPPED" } ] } ] }
}
```

- The relation comes from the schema of the table only (`table` or `collection`, `column`, `database`, `instance` on the field), as many levels as the dots : a path the schema does not describe is refused. A `deep` item of the call does not make one.
- Schema APIs only : the generated APIs (`/api/gen`) read no schema, and a dotted key goes to the database as it is (a field of an embedded document on MongoDB, an unknown column on SQL).
- The related rows are read with the permissions of the caller : a field or a table the group can not read can not be filtered on.
- A virtual field can not be used in a find and join : `Virtual field can not be used in find join feature. 'orders' is virtual field.` Filter the table which holds the reference instead : the orders of a customer, not the customers of an order.

## Types

- **Schema APIs** convert the values to the types of the schema : `{ "customer_id": "8" }` matches the number 8, a date string becomes a date, an id string an ObjectId. That holds wherever a value stands : below an operator, in the array of `$in` or `$all`, inside `$not`, `$nor` and `$elemMatch`, and for the items of an array field (`{ "scores": { "$gt": "5" } }`). `null` stays `null`.
- **Generated APIs** compare what you send : `{ "customer_id": "8" }` looks for the string. Two texts are taken for what they look like : on MongoDB one of 24 characters which is an ObjectId or an ISO date, on a SQL instance an ISO date with its time and its zone (`2024-02-29T10:20:30.000Z`) next to a date-time column.

## A column as a query param

On get all, get all by stream and distinct, a column name in the URL is a filter too. No `find` is needed.

| Query param | The filter it makes |
|---|---|
| `?customer_id=1` | `{ "customer_id": 1 }` |
| `?first_name=Bob,Alice` | `{ "first_name": { "$in": [ "Bob", "Alice" ] } }` |
| `?first_name!=Bob,Alice` | `{ "first_name": { "$nin": [ "Bob", "Alice" ] } }` |
| `?pincode>=382345` | `{ "pincode": { "$gte": 382345 } }`. Also `>`, `<`, `<=` and `!=`. |
| `?first_name=/^ma/i` | A regular expression. |
| `?last_update` | MongoDB : the rows that have the field. SQL : the rows where it is an empty text. |
| `?!last_update` | The rows without the field. SQL : the rows where it is `NULL`. |

- A value becomes what it looks like : `5` a number, `true` a boolean, `2024-02-29` a date. `007` stays a text, because of its first zero.
- To say the type, wrap the value : `string(5)`, `number(5)`, `int(5)`, `boolean(true)`, `date(2024-02-29)`, `lowercase(ABC)`.
- The columns and `find` apply together : `?first_name=Bob&find={pincode:382345}`.

## From code

=== "TypeScript"

    ```typescript
    const rows = await g.sys.db.query({
        instance: 'mysql8', database: 'sales', collection: 'orders',
        find: { total: { $gte: 500 }, 'customer_id.loyalty_tier': 'GOLD' },
    });
    ```

=== "Python"

    ```python
    rows = await g.sys.db.query(
        'mysql8', 'sales', 'orders',
        find={'total': {'$gte': 500}, 'customer_id.loyalty_tier': 'GOLD'},
    )
    ```

=== "PHP"

    ```php
    $rows = $g->sys->db->query(
        'mysql8', 'sales', 'orders',
        find: ['total' => ['$gte' => 500], 'customer_id.loyalty_tier' => 'GOLD'],
    );
    ```

=== "C#"

    ```csharp
    var rows = await g.Sys.Db.Query(new Query("mysql8", "sales", "orders")
    {
        Find = new JsonObject { ["total"] = new JsonObject { ["$gte"] = 500 }, ["customer_id.loyalty_tier"] = "GOLD" },
    });
    ```

=== "Go"

    ```go
    rows, err := g.Sys.Db.Query(am.Query{
    	Instance: "mysql8", Database: "sales", Collection: "orders",
    	Find: am.M{"total": am.M{"$gte": 500}, "customer_id.loyalty_tier": "GOLD"},
    })
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust
    let rows = g.sys.db.query(
        Query::new("mysql8", "sales", "orders")
            .find(json!({ "total": { "$gte": 500 }, "customer_id.loyalty_tier": "GOLD" })),
    )?;
    ```

=== "Java"

    ```java
    var rows = g.sys.db.query(new Query("mysql8", "sales", "orders")
        .find(Map.of("total", Map.of("$gte", 500), "customer_id.loyalty_tier", "GOLD")));
    ```

=== "Kotlin"

    ```kotlin
    val rows = g.sys.db.query(
        Query("mysql8", "sales", "orders")
            .find(mapOf("total" to mapOf("\$gte" to 500), "customer_id.loyalty_tier" to "GOLD")),
    )
    ```

## As data { #data }

Every operator of this page, with its example and its SQL : [JSON](/data/mongodb_operators_to_sql.json) or [CSV](/data/mongodb_operators_to_sql.csv). Use it freely, with a link to this page ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). [All our datasets](https://apimaker.dev/datasets).

## Security

`find` is powerful : with it a caller reads every row a table has, unless a [pre hook](/v4/docs/apis-all/hooks/preHook-api.html) narrows it to their own rows. The [APIs Security Report](/v4/docs/apis-security/api-security-report.html) tells which tables need that hook and writes it for you. On SQL instances every value of a `find` is a parameter of the statement : a text which starts with `__:` or `~~` is a value like any other, which matches the rows holding that text, never SQL and never a column. A key is always the name of a column.
