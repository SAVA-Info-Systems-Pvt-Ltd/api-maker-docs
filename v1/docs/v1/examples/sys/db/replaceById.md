---
title: Replace by ID
description: Replace a record in a collection with a new document based on its unique identifier using API Maker's g.sys.db.replaceById method.
keywords: replace, g.sys.db.replaceById, replace by id from code, code example, API Maker
canonical: https://docs.apimaker.dev/v4/examples/sys/db/replaceById.html
---

<!-- --8<-- [start:body] -->

`g.sys.db.replaceById` calls the [replace by id schema API](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-replace-by-id-api.html) of any table from your code, with the same headers and query parameters as over HTTP. It returns the data, or the whole envelope when `true` is passed as the second argument.


## Replace By Id
```typescript title="Replace By Id" linenums="1"
let replaceById = await g.sys.db.replaceById({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    id: 1,
    updateData: {
        "first_name": "MALLORY"
    }
});
```

## Replace By Id [primaryKey] override
```typescript title="Replace By Id primary key override" linenums="1"
let replaceById = await g.sys.db.replaceById({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    id: "Bob",
    primaryKey: "first_name",    
    updateData: {
        "first_name": "MALLORY"
    }
});
```

## Replace By Id [header]
```typescript title="Replace By Id header" linenums="1"
let replaceById = await g.sys.db.replaceById({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    id: 606,
    updateData: {
        "first_name": "MALLORY"
    },
    --8<-- "docs/v1/common/commonText.md:headerShort"
});
```

## Replace By Id [upsert]
```typescript title="Replace By Id upsert" linenums="1"
let replaceById = await g.sys.db.replaceById({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    id: 505,
    updateData: {
        "first_name": "MALLORY"
    },
    upsert: true
});
```

## Replace By Id [returnDocument]
```typescript title="Replace By Id returnDocument" linenums="1"
let replaceById = await g.sys.db.replaceById({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    id: 80,
    updateData: {
        "first_name": "MALLORY"
    },
    returnDocument: 'before', // return old doc if value 'before'. Supported values are 'before' | 'after'.
});
```

## Structure
```typescript title="Replace by id with all params" linenums="1"
let replaceById = await g.sys.db.replaceById({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    id: 45855,
    primaryKey: "pincode",
    updateData: {
        "first_name": "Elonn",
        "last_name": "Mask"
    },
    returnDocument: 'before', // return old doc if value 'before'. Supported values are 'before' | 'after'.
    select: "COMMA_SEPARATED_COLUMN_NAMES",
    upsert: false,
    --8<-- "docs/v1/common/commonText.md:headerAll"
});
```

## Multi-tenant
--8<-- "docs/v1/common/commonText.md:multiTenantExample"

```typescript title="Replace the customer 1 of the tenant acme" linenums="1"
let replaceById = await g.sys.db.replaceById({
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

- [Replace by id API](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-replace-by-id-api.html) · [Generated API from code](/v1/examples/sys/db/gen/replaceByIdGen.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
