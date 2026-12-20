---
title: sort Parameter
description: Order the rows of an answer with the sort parameter of API Maker - one or several columns, ascending or descending with a minus sign, as a string or as an object.
keywords: sort, order by, ascending, descending, multiple columns, API Maker query params
---

# sort

`sort` orders the rows. Name the columns, with `-` in front of a column for descending order.

```text title="Ascending"
GET /api/schema/admin/mysql8/inventory/customers?sort=customer_id
```

```text title="Descending"
GET /api/schema/admin/mysql8/inventory/customers?sort=-customer_id
```

```text title="Several columns : by last update, newest first, then by first name"
GET /api/schema/admin/mysql8/inventory/customers?sort=-last_update,first_name
```

```json title="Body of the query APIs : a string or an object"
{ "find": {}, "sort": "-last_update,first_name" }
{ "find": {}, "sort": { "last_update": -1, "first_name": 1 } }
```

```json title="Answer of ?sort=-customer_id"
{
    "success": true,
    "statusCode": 200,
    "data": [
        { "customer_id": 5, "first_name": "Eve", "last_name": "Page" },
        { "customer_id": 4, "first_name": "Eve", "last_name": "Mathly" },
        { "customer_id": 3, "first_name": "Mallory", "last_name": "Brown" }
    ]
}
```

- Spaces around the commas are fine : `-last_update, first_name`.
- On MongoDB a nested field sorts too : `sort=address.city`.
- Inside a `deep` item, `sort` orders the related rows of each parent.
- Sorting a big table on a column without an index is slow ; [Index Maker](/v1/extensions/index_maker/introduction.html) finds the queries which need one.

<div class="am-next">
    <a href="/v1/docs/apis-all/query-params/select.html">select →</a>
    <a href="/v1/docs/apis-all/query-params/limit.html">limit</a>
</div>
