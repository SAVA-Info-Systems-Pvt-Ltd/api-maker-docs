---
title: Get Indexes Example
description: Example showing how to list the indexes of a table on any database from custom code with g.sys.system.getIndexes.
keywords: get, indexes, example, g.sys.system.getIndexes, get indexes from code, code example, API Maker
---

<!-- --8<-- [start:body] -->

`g.sys.system.getIndexes` calls the [get indexes system API](/v1/docs/apis-all/system-apis/system-generated-get-indexes-api.html) from your code, whatever the settings of that API say about HTTP callers.


### Get indexes System API

List the indexes of a table using global object 'g', in the same format for every database.

```ts linenums="1"
const indexes = await g.sys.system.getIndexes({
    instance: 'mysql8',
    database: 'inventory',
    table: 'orders',
});
// [
//     { name: 'PRIMARY', key: { id: 1 }, unique: true },
//     { name: 'am_ix_orders_customer_id_status_3f9a1c', key: { customer_id: 1, status: -1 }, unique: false, method: 'BTREE' },
// ]
```

- `key` holds the fields in order with their direction : `1` ascending, `-1` descending, `hashed` or `text` on MongoDB.
- Several tables at once : give a list of such objects, the answer is a list of lists in the same order.
- `instance: "crm::acme"` reads the table in the database of the tenant `acme` of the multi-tenant instance `crm`.

<!-- --8<-- [end:body] -->

## Related

- [Get indexes system API](/v1/docs/apis-all/system-apis/system-generated-get-indexes-api.html) · [All system APIs from code](/v1/examples/sys/system/system.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
