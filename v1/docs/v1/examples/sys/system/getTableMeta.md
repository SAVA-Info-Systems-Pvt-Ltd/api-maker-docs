---
title: Get Table Meta Data Example
description: Example showing how to retrieve metadata for database tables using API Maker.
keywords: get, table, meta, data, example, g.sys.system.getTableMeta, get table meta from code, code example, API Maker
---

<!-- --8<-- [start:body] -->

`g.sys.system.getTableMeta` calls the [get table meta system API](/v1/docs/apis-all/system-apis/system-generated-get-table-meta-api.html) from your code, whatever the settings of that API say about HTTP callers.


### Get table metadata System API

Get table metadata using global object 'g'.

```ts linenums="1"
await g.sys.system.getTableMeta({
    instance: 'INSTANCE_NAME',
    database: 'DATABASE_NAME',
    collection: 'COLLECTION_NAME'
});
```

### Multi-tenant
- `instance: "crm::acme"` reads the table in the database of the tenant `acme` of the [multi-tenant](/v1/docs/features/multi-tenant.html) instance `crm`. In a custom API called for a tenant, `instance: "crm"` reads it in the database of that tenant.

```ts linenums="1"
await g.sys.system.getTableMeta({
    instance: 'crm::acme',
    database: 'crm',
    collection: 'customers'
});
```

<!-- --8<-- [end:body] -->

## Related

- [Get table meta system API](/v1/docs/apis-all/system-apis/system-generated-get-table-meta-api.html) · [All system APIs from code](/v1/examples/sys/system/system.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
