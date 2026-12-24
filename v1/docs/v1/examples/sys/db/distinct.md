---
title: Distinct
description: Retrieve distinct values for a specified field in a collection using API Maker's g.sys.db.distinct method.
keywords: distinct, g.sys.db.distinct, distinct from code, code example, API Maker
canonical: https://docs.apimaker.dev/v4/examples/sys/db/distinct.html
---

<!-- --8<-- [start:body] -->

`g.sys.db.distinct` calls the [distinct schema API](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-distinct-api.html) of any table from your code, with the same headers and query parameters as over HTTP. It returns the data, or the whole envelope when `true` is passed as the second argument.


## Simple distinct
```typescript title="Simple distinct" linenums="1"
let distinct = await g.sys.db.distinct({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    distinctField: "first_name"
});
```

## distinct with header
```typescript title="distinct with header" linenums="1"
let distinct = await g.sys.db.distinct({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    distinctField: "first_name",
    --8<-- "docs/v1/common/commonText.md:headerShort"
});
```

## distinct with order
### ascending
```typescript title="distinct with order" linenums="1"
let distinct = await g.sys.db.distinct({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    distinctField: "first_name",
    order: "asc"
});
```
### descending
```typescript title="distinct with header" linenums="1"
let distinct = await g.sys.db.distinct({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    distinctField: "first_name",
    order: "desc"
});
```

## Structure
```typescript title="Distinct method" linenums="1"
let distinct = await g.sys.db.distinct({
    --8<-- "docs/v1/common/commonText.md:insColDbStructure"
    distinctField: "COLUMN_NAME",
    order: "asc", // asc | desc
    --8<-- "docs/v1/common/commonText.md:headerAll"
});
```

## Multi-tenant
--8<-- "docs/v1/common/commonText.md:multiTenantExample"

```typescript title="Distinct first names of the customers of the tenant acme" linenums="1"
let distinct = await g.sys.db.distinct({
    --8<-- "docs/v1/common/commonText.md:insColDbMultiTenant"
    distinctField: "first_name"
});
```

<!-- --8<-- [end:body] -->

## Related

- [Distinct API](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-distinct-api.html) · [Generated API from code](/v1/examples/sys/db/gen/distinctGen.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
