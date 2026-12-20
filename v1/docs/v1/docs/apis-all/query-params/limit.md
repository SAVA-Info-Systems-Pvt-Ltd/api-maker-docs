---
title: limit Parameter
description: Cap the number of rows of an answer with the limit parameter of API Maker - the page size of a list, and a safety net on tables which grow.
keywords: limit, page size, pagination, max rows, API Maker query params
---

# limit

`limit` caps the number of rows in the answer. Without it, get all and the query APIs return every row which matches, so give a `limit` as soon as a table can grow.

```text title="Query param"
GET /api/schema/admin/mysql8/inventory/customers?limit=2&sort=customer_id
```

```json title="Body of the query APIs"
{ "find": {}, "limit": 2, "sort": "customer_id" }
```

```json title="Answer"
{
    "success": true,
    "statusCode": 200,
    "data": [
        { "customer_id": 1, "first_name": "Bob", "last_name": "Lin" },
        { "customer_id": 2, "first_name": "Alice", "last_name": "Page" }
    ]
}
```

- A whole number greater than zero.
- With `skip`, it pages : `skip=(page - 1) * limit`.
- With `getTotalCount=true`, the answer also says how many rows match in total.
- Inside a `deep` item, `limit` applies to the related rows of each parent : the 5 latest orders of every customer, for example.
- The streams ([get all by stream](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-get-all-by-stream-api.html), query by stream) send big results without a limit and without holding them in memory.

<div class="am-next">
    <a href="/v1/docs/apis-all/query-params/sort.html">sort →</a>
    <a href="/v1/docs/apis-all/query-params/skip.html">skip</a>
</div>
