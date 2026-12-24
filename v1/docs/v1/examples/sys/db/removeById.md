---
title: Remove by ID
description: Delete a single record from a collection based on its unique identifier using API Maker's g.sys.db.removeById method.
keywords: remove, g.sys.db.removeById, remove by id from code, code example, API Maker
canonical: https://docs.apimaker.dev/v4/examples/sys/db/removeById.html
---

<!-- --8<-- [start:body] -->

`g.sys.db.removeById` calls the [remove by id schema API](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-remove-by-id-api.html) of any table from your code, with the same headers and query parameters as over HTTP. It returns the data, or the whole envelope when `true` is passed as the second argument.


## Remove By Id
```typescript title="Remove By Id" linenums="1"
let removeById = await g.sys.db.removeById({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    id: 101
});
```

## Remove By Id [primaryKey] override
```typescript title="Remove By Id primary key override" linenums="1"
let removeById = await g.sys.db.removeById({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    id: "Bob",
    primaryKey: "first_name"
});
```

## removeById [header]
```typescript title="Remove By Id header" linenums="1"
let removeById = await g.sys.db.removeById({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    id: "Bob",
    primaryKey: "first_name",
    --8<-- "docs/v1/common/commonText.md:headerShort"
});
```

## Structure
```typescript title="Remove by id with all params" linenums="1"
let removeById = await g.sys.db.removeById({
    --8<-- "docs/v1/common/commonText.md:insColDbStructure"
    id: 7878,
    primaryKey: "COLUMN_NAME",
    select: "COMMA_SEPARATED_COLUMN_NAMES",
    --8<-- "docs/v1/common/commonText.md:headerAll"
});
```

## Multi-tenant
--8<-- "docs/v1/common/commonText.md:multiTenantExample"

```typescript title="Remove the customer 101 of the tenant acme" linenums="1"
let removeById = await g.sys.db.removeById({
    --8<-- "docs/v1/common/commonText.md:insColDbMultiTenant"
    id: 101
});
```

<!-- --8<-- [end:body] -->

## Related

- [Remove by id API](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-remove-by-id-api.html) · [Generated API from code](/v1/examples/sys/db/gen/removeByIdGen.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
