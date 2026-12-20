---
title: Distinct Values Retrieval API
description: Fetch unique field values easily—optimize filters and UI dropdowns with distinct data.
keywords: distinct, values, retrieval, api, g.sys.db.gen.distinctGen, distinct from code, code example, API Maker
---

<!-- --8<-- [start:body] -->

`g.sys.db.gen.distinctGen` calls the [distinct generated API](/v1/docs/apis-all/generated-apis/auto-generated-distinct-api.html) from your code : no schema, the data as it is in the table.


## Structure
```typescript title="Distinct method" linenums="1"
let distinct = await g.sys.db.gen.distinctGen({
    instance: "INSTANCE_NAME", database: 'DB_NAME', collection: "COLLECTION_NAME",
    distinctField: "COLUMN_NAME",
    order: "asc"
});
```

## Simple distinct
```typescript title="Simple distinct" linenums="1"
let distinct = await g.sys.db.gen.distinctGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    distinctField: "first_name"
});
```

## distinct with header
```typescript title="distinct with header" linenums="1"
let distinct = await g.sys.db.gen.distinctGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    distinctField: "first_name",
    headers: {
        "x-am-response-case": "capitalCase"
    }
});
```

## distinct with order
### ascending
```typescript title="distinct with order" linenums="1"
let distinct = await g.sys.db.gen.distinctGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    distinctField: "first_name",
    order: "asc"
});
```
### descending
```typescript title="distinct with header" linenums="1"
let distinct = await g.sys.db.gen.distinctGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    distinctField: "first_name",
    order: "desc"
});
```


## distinct with headers and order
```typescript title="distinct with header & order" linenums="1"
let distinct = await g.sys.db.gen.distinctGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    distinctField: "first_name",
    headers: {
        "x-am-response-case": "capitalCase"
    },
    order: "asc"
});
```

## Multi-tenant
--8<-- "docs/v1/common/commonText.md:multiTenantExample"

```typescript title="Distinct first names of the customers of the tenant acme" linenums="1"
let distinct = await g.sys.db.gen.distinctGen({
    --8<-- "docs/v1/common/commonText.md:insColDbMultiTenant"
    distinctField: "first_name"
});
```

<!-- --8<-- [end:body] -->

## Related

- [Distinct generated API](/v1/docs/apis-all/generated-apis/auto-generated-distinct-api.html) · [Schema API from code](/v1/examples/sys/db/distinct.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
