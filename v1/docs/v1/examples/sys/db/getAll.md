---
title: Get All
description: Retrieve all records from a specified collection in your database using API Maker's `g.sys.db.getAll` method.
keywords: get, all, g.sys.db.getAll, get all from code, code example, API Maker
---

<!-- --8<-- [start:body] -->

`g.sys.db.getAll` calls the [get all schema API](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-get-all-api.html) of any table from your code, with the same headers and query parameters as over HTTP. It returns the data, or the whole envelope when `true` is passed as the second argument.


## Structure
```typescript title="Structure" linenums="1"
let getAll = await g.sys.db.getAll({
    instance: "INSTANCE_NAME", database: 'DB_NAME', collection: "COLLECTION_NAME",
    queryParams: {
        deep: JSON.stringify([{
            s_key: "SOURCE_COLLECTION_COLUMN_NAME",
            t_key: "TARGET_COLLECTION_COLUMN_NAME",
            t_col: "TARGET_COLLECTION_NAME",
            select: "COLUMN_NAMES"
        }]),
        select: "COLUMN_NAMES",
        limit: 2,
        sort: "COLUMN_NAME"
    }
});
```


## Get all data
```typescript title="Get all data from table 'customers'" linenums="1"
let getAll = await g.sys.db.getAll({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
});
```

## With header
```typescript title="Get all with header" linenums="1"
let getAll = await g.sys.db.getAll({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    --8<-- "docs/v1/common/commonText.md:headerShort"
});
```

## With queryParams
```typescript title="Get all with queryParams" linenums="1"
let getAll = await g.sys.db.getAll({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    --8<-- "docs/v1/common/commonText.md:queryParamsAll"
}, true);
```

## Structure
```typescript title="Structure of get all schema API" linenums="1"
let getAll = await g.sys.db.getAll({
    --8<-- "docs/v1/common/commonText.md:insColDbStructure"
    --8<-- "docs/v1/common/commonText.md:headerAll"
    --8<-- "docs/v1/common/commonText.md:queryParamsWithFullDeep"
}, true);
```

## Multi-tenant
--8<-- "docs/v1/common/commonText.md:multiTenantExample"

```typescript title="Get all customers of the tenant acme" linenums="1"
let getAll = await g.sys.db.getAll({
    --8<-- "docs/v1/common/commonText.md:insColDbMultiTenant"
    queryParams: {
        sort: "customer_id"
    }
});
```

```typescript title="Get all customers of the tenant globex, named with the header of the call" linenums="1"
let getAll = await g.sys.db.getAll({
    instance: "crm", database: "crm", collection: "customers",
    headers: {
        "x-am-tenant-username": "globex"
    }
});
```

<!-- --8<-- [end:body] -->

## Related

- [Get all API](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-get-all-api.html) · [Generated API from code](/v1/examples/sys/db/gen/getAllGen.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
