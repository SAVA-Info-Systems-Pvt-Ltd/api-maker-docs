---
title: Update by ID
description: Update a single record in a collection based on its unique identifier using API Maker's g.sys.db.updateById method.
keywords: update, g.sys.db.updateById, update by id from code, code example, API Maker
canonical: https://docs.apimaker.dev/v4/examples/sys/db/updateById.html
---

<!-- --8<-- [start:body] -->

`g.sys.db.updateById` calls the [update by id schema API](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-update-by-id-api.html) of any table from your code, with the same headers and query parameters as over HTTP. It returns the data, or the whole envelope when `true` is passed as the second argument.


## Update by id
```typescript title="Update By Id" linenums="1"
let updateById = await g.sys.db.updateById({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    id: 1,
    updateData: {
        "first_name": "MALLORY"
    }
});
```

## Update by id primaryKey override 
```typescript title="Update By Id primarykey override" linenums="1"
let updateById = await g.sys.db.updateById({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    id: "Alice",
    primaryKey: "first_name",
    updateData: {
        "first_name": "MALLORY"
    }
});
```

## Update by id [upsert]
```typescript title="Update By Id with upsert" linenums="1"
let updateById = await g.sys.db.updateById({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    id: "202",
    updateData: {
        "first_name": "MALLORY",
        "last_name": "ANI"
    },
    upsert: true
});
```

## Update by id [returnDocument]  
```typescript title="Update By Id with returnDocument" linenums="1"
let updateById = await g.sys.db.updateById({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    id: "202",
    updateData: {
        "first_name": "MALLORY"
    },
    returnDocument: 'before', // return old doc if value 'before'. Supported values are 'before' | 'after'.
});
```
## Structure
```typescript title="Update by id with all params" linenums="1"
let updateById = await g.sys.db.updateById({
    --8<-- "docs/v1/common/commonText.md:insColDbStructure"
    id: 1008,
    primaryKey: "id",
    updateData: {
        "first_name": "Tanmay",
    },
    returnDocument: 'before', // return old doc if value 'before'. Supported values are 'before' | 'after'.
    select: "COLUMN_NAMES",
    upsert: false,
    --8<-- "docs/v1/common/commonText.md:headerAll"
});
```

## Multi-tenant
--8<-- "docs/v1/common/commonText.md:multiTenantExample"

```typescript title="Update the customer 1 of the tenant acme" linenums="1"
let updateById = await g.sys.db.updateById({
    --8<-- "docs/v1/common/commonText.md:insColDbMultiTenant"
    id: 1,
    updateData: {
        "first_name": "MALLORY"
    }
});
```

<!-- --8<-- [end:body] -->

## Related

- [Update by id API](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-update-by-id-api.html) · [Generated API from code](/v1/examples/sys/db/gen/updateByIdGen.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
