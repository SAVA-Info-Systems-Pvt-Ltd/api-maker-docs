---
title: Update Record by ID API
description: Quickly update a record by its ID using API Maker—ensuring precise, efficient data modification.
keywords: update, record, api, g.sys.db.gen.updateByIdGen, update by id from code, code example, API Maker
---

<!-- --8<-- [start:body] -->

`g.sys.db.gen.updateByIdGen` calls the [update by id generated API](/v1/docs/apis-all/generated-apis/auto-generated-update-by-id-api.html) from your code : no schema, the data as it is in the table.


## Structure
```typescript title="Update by id" linenums="1"
let updateById = await g.sys.db.gen.updateByIdGen({
    instance: "INSTANCE_NAME", database: 'DB_NAME', collection: "COLLECTION_NAME",
    id: 1008,
    primaryKey: "id",
    updateData: {
        "first_name": "Tanmay",
        "last_name": "Samay"
    },
    returnOriginal: true,
    select: "COLUMN_NAMES",
    upsert: false
});
```

## Simple updateById
```typescript title="Update By Id" linenums="1"
let updateById = await g.sys.db.gen.updateByIdGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    id: 1,
    updateData: {
        "first_name": "MALLORY"
    }
});
```

## updateById primaryKey override
```typescript title="Update By Id primarykey override" linenums="1"
let updateById = await g.sys.db.gen.updateByIdGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    id: "Alice",
    primaryKey: "first_name",
    updateData: {
        "first_name": "MALLORY"
    }
});
```

## updateById [select]
```typescript title="Update By Id with select" linenums="1"
let updateById = await g.sys.db.gen.updateByIdGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    id: "Alice",
    primaryKey: "first_name",
    updateData: {
        "first_name": "MALLORY"
    },
    select: "first_name,last_name"
});
```

## updateById [headers]
```typescript title="Update By Id with select" linenums="1"
let updateById = await g.sys.db.gen.updateByIdGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    id: "Alice",
    primaryKey: "first_name",
    updateData: {
        "first_name": "MALLORY"
    },
    select: "first_name,last_name",
    headers: {
        "x-am-response-case": "capitalCase"
    }
});
```

## updateById [upsert]
```typescript title="Update By Id with upsert" linenums="1"
let updateById = await g.sys.db.gen.updateByIdGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    id: "Alice",
    primaryKey: "first_name",
    updateData: {
        "first_name": "MALLORY"
    },
    select: "first_name,last_name",
    headers: {
        "x-am-response-case": "capitalCase"
    },
    upsert: true
});
```

## updateById [returnDocument]
```typescript title="Update By Id with upsert" linenums="1"
let updateById = await g.sys.db.gen.updateByIdGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    id: "Alice",
    primaryKey: "first_name",
    updateData: {
        "first_name": "MALLORY"
    },
    select: "first_name,last_name",
    headers: {
        "x-am-response-case": "capitalCase"
    },
    returnDocument: true 
});
```

## Multi-tenant
--8<-- "docs/v1/common/commonText.md:multiTenantExample"

```typescript title="Update the customer 1 of the tenant acme" linenums="1"
let updateById = await g.sys.db.gen.updateByIdGen({
    --8<-- "docs/v1/common/commonText.md:insColDbMultiTenant"
    id: 1,
    updateData: {
        "first_name": "MALLORY"
    }
});
```

<!-- --8<-- [end:body] -->

## Related

- [Update by id generated API](/v1/docs/apis-all/generated-apis/auto-generated-update-by-id-api.html) · [Schema API from code](/v1/examples/sys/db/updateById.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
