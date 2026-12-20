---
title: Replace Record by ID API
description: Replace entire records by ID with new data—useful for complete record refreshes or corrections.
keywords: replace, record, api, g.sys.db.gen.replaceByIdGen, replace by id from code, code example, API Maker
---

<!-- --8<-- [start:body] -->

`g.sys.db.gen.replaceByIdGen` calls the [replace by id generated API](/v1/docs/apis-all/generated-apis/auto-generated-replace-by-id-api.html) from your code : no schema, the data as it is in the table.


## Structure
```typescript title="Replace by id" linenums="1"
let replaceById = await g.sys.db.gen.replaceByIdGen({
    instance: "INSTANCE_NAME", database: 'DB_NAME', collection: "COLLECTION_NAME",
    id: 45855,
    primaryKey: "pincode",
    updateData: {
        "first_name": "Elonn",
        "last_name": "Mask"
    },
    returnOriginal: true,
    select: "COLUMN_NAMES",
    upsert: false
});
```

## Simple replaceById
```typescript title="Replace By Id" linenums="1"
let replaceById = await g.sys.db.gen.replaceByIdGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    id: 1,
    updateData: {
        "first_name": "MALLORY"
    }
});
```

## replaceById primaryKey override
```typescript title="Replace By Id primarykey override" linenums="1"
let replaceById = await g.sys.db.gen.replaceByIdGen({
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

## replaceById [header]
```typescript title="Replace By Id header" linenums="1"
let replaceById = await g.sys.db.gen.replaceByIdGen({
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

## replaceById [select]
```typescript title="Replace By Id select" linenums="1"
let replaceById = await g.sys.db.gen.replaceByIdGen({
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

## replaceById [upsert]
```typescript title="Replace By Id upsert" linenums="1"
let replaceById = await g.sys.db.gen.replaceByIdGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    id: "Bob",
    primaryKey: "first_name",    
    updateData: {
        "first_name": "MALLORY"
    },
    select: "first_name,last_name",
    upsert: true
});
```

## replaceById [returnDocument]
```typescript title="Replace By Id returnDocument" linenums="1"
let replaceById = await g.sys.db.gen.replaceByIdGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    id: "Bob",
    primaryKey: "first_name",    
    updateData: {
        "first_name": "MALLORY"
    },
    select: "first_name,last_name",
    returnDocument: true
});
```

## Multi-tenant
--8<-- "docs/v1/common/commonText.md:multiTenantExample"

```typescript title="Replace the customer 1 of the tenant acme" linenums="1"
let replaceById = await g.sys.db.gen.replaceByIdGen({
    --8<-- "docs/v1/common/commonText.md:insColDbMultiTenant"
    id: 1,
    updateData: {
        "first_name": "MALLORY",
        "last_name": "Lin"
    }
});
```

<!-- --8<-- [end:body] -->

## Related

- [Replace by id generated API](/v1/docs/apis-all/generated-apis/auto-generated-replace-by-id-api.html) · [Schema API from code](/v1/examples/sys/db/replaceById.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
