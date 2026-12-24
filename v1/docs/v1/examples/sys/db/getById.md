---
title: Get by ID
description: Retrieve a single record from a collection based on its unique identifier using API Maker's g.sys.db.getById method.
keywords: get, g.sys.db.getById, get by id from code, code example, API Maker
canonical: https://docs.apimaker.dev/v4/examples/sys/db/getById.html
---

<!-- --8<-- [start:body] -->

`g.sys.db.getById` calls the [get by id schema API](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-get-by-id-api.html) of any table from your code, with the same headers and query parameters as over HTTP. It returns the data, or the whole envelope when `true` is passed as the second argument.


## Get by id
```typescript title="Get by id from table" linenums="1"
let getById = await g.sys.db.getById({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    id: 2
});
```
## With [primaryKey] override
```typescript title="Get by id with primary key override" linenums="1"
let getById= await g.sys.db.getById({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    id: "NICK",
    primaryKey:"first_name",
});
```
## With header
```typescript title="Get by id with header" linenums="1"
let getById = await g.sys.db.getById({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    id: 2,
    --8<-- "docs/v1/common/commonText.md:headerShort"
});
```

## Structure
```typescript title="Get by id with all params" linenums="1"
let getById = await g.sys.db.getById({
    --8<-- "docs/v1/common/commonText.md:insColDbStructure"
    id: 100050,
    primaryKey: 'COLUMN_NAME',
    select: "COMMA_SEPARATED_COLUMN_NAMES",
    deep: [{ // string, string[], array of objects are supported
        s_key: "customer_id",
        t_key: "owner_id",
        t_col: "products",
        select: "proName,proDescription,proPrice"
    }],
    --8<-- "docs/v1/common/commonText.md:headerAll"
});
```

## Multi-tenant
--8<-- "docs/v1/common/commonText.md:multiTenantExample"

```typescript title="Get the customer 1 of the tenant acme" linenums="1"
let getById = await g.sys.db.getById({
    --8<-- "docs/v1/common/commonText.md:insColDbMultiTenant"
    id: 1
});
```

<!-- --8<-- [end:body] -->

## Related

- [Get by id API](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-get-by-id-api.html) · [Generated API from code](/v1/examples/sys/db/gen/getByIdGen.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
