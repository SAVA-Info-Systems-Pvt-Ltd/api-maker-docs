---
title: Get Record by ID API
description: Instantly retrieve records by unique ID for fast, targeted data access.
keywords: get, record, api, g.sys.db.gen.getByIdGen, get by id from code, code example, API Maker
---

<!-- --8<-- [start:body] -->

`g.sys.db.gen.getByIdGen` calls the [get by id generated API](/v1/docs/apis-all/generated-apis/auto-generated-get-by-id-api.html) from your code : no schema, the data as it is in the table.


## Structure
```typescript title="Get by id" linenums="1"
let getById = await g.sys.db.gen.getByIdGen({
    instance: "INSTANCE_NAME", database: 'DB_NAME', collection: "COLLECTION_NAME",
    id: 100050,
    primaryKey: 'COLUMN_NAME',
    select: "COLUMN_NAMES"
});
```

## Simple Get by id
```typescript title="Simple Get by id from table" linenums="1"
let getById = await g.sys.db.gen.getByIdGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    id: 2
});
```

## With header
```typescript title="Get by id with header" linenums="1"
let getById = await g.sys.db.gen.getByIdGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    id: 2,
    headers: {
        "x-am-response-case": "capitalCase"
    }
});
```

## With header and select
```typescript title="Get by id with header and select" linenums="1"
let getById = await g.sys.db.gen.getByIdGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    id: 2,
    headers: {
        "x-am-response-case": "capitalCase"
    },
    select:"first_name,last_name"
});
```

## With primary key override
```typescript title="Get by id with primary key override" linenums="1"
let getById= await g.sys.db.gen.getByIdGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    id: "NICK",
    primaryKey:"first_name",
});
```

## With all params
```typescript title="Get by id with all params" linenums="1"
let getAll = await g.sys.db.gen.getByIdGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    id: "NICK",
    headers: {
        "x-am-response-case": "capitalCase"
    },
    select: "first_name,last_name",
    deep: [{ // string, string[], array of objects are supported
        s_key: "customer_id",
        t_key: "owner_id",
        t_col: "products",
        select: "proName,proDescription,proPrice"
    }],
    primaryKey: "first_name"
});
```

## Multi-tenant
--8<-- "docs/v1/common/commonText.md:multiTenantExample"

```typescript title="Get the customer 1 of the tenant acme" linenums="1"
let getById = await g.sys.db.gen.getByIdGen({
    --8<-- "docs/v1/common/commonText.md:insColDbMultiTenant"
    id: 1
});
```

<!-- --8<-- [end:body] -->

## Related

- [Get by id generated API](/v1/docs/apis-all/generated-apis/auto-generated-get-by-id-api.html) · [Schema API from code](/v1/examples/sys/db/getById.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
