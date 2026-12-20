---
title: Delete Record by ID API
description: Securely delete specific records by ID with API Maker’s reliable remove API.
keywords: delete, record, api, g.sys.db.gen.removeByIdGen, remove by id from code, code example, API Maker
---

<!-- --8<-- [start:body] -->

`g.sys.db.gen.removeByIdGen` calls the [remove by id generated API](/v1/docs/apis-all/generated-apis/auto-generated-remove-by-id-api.html) from your code : no schema, the data as it is in the table.


## Structure
```typescript title="Remove by id" linenums="1"
let removeById = await g.sys.db.gen.removeByIdGen({
    instance: "INSTANCE_NAME", database: 'DB_NAME', collection: "COLLECTION_NAME",
    select: "COLUMN_NAMES",
    id: 7878,
    primaryKey: "COLUMN_NAME"
});
```

## Simple removeById
```typescript title="Remove By Id" linenums="1"
let updateById = await g.sys.db.gen.removeByIdGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    id: 1,
    updateData: {
        "first_name": "MALLORY"
    }
});
```

## removeById primaryKey override
```typescript title="Remove By Id primarykey override" linenums="1"
let updateById = await g.sys.db.gen.removeByIdGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    id: "Bob",
    primaryKey: "first_name",    
    updateData: {
        "first_name": "MALLORY"
    }
});
```

## removeById [header]
```typescript title="Remove By Id header" linenums="1"
let updateById = await g.sys.db.gen.removeByIdGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    id: "Bob",
    primaryKey: "first_name",    
    updateData: {
        "first_name": "MALLORY"
    },
    headers: {
        "x-am-response-case": "capitalCase"
    }
});
```

## removeById [select]
```typescript title="Remove By Id header" linenums="1"
let updateById = await g.sys.db.gen.removeByIdGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    id: "Bob",
    primaryKey: "first_name",    
    updateData: {
        "first_name": "MALLORY"
    },
    select: "first_name,last_name"
});
```

## Multi-tenant
--8<-- "docs/v1/common/commonText.md:multiTenantExample"

```typescript title="Remove the customer 101 of the tenant acme" linenums="1"
let removeById = await g.sys.db.gen.removeByIdGen({
    --8<-- "docs/v1/common/commonText.md:insColDbMultiTenant"
    id: 101
});
```

<!-- --8<-- [end:body] -->

## Related

- [Remove by id generated API](/v1/docs/apis-all/generated-apis/auto-generated-remove-by-id-api.html) · [Schema API from code](/v1/examples/sys/db/removeById.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
