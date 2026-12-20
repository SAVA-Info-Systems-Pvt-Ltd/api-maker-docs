---
title: Get All Records API
description: Fetch all collection records quickly—perfect for admin panels and bulk processing.
keywords: get, all, records, api, g.sys.db.gen.getAllGen, get all from code, code example, API Maker
---

<!-- --8<-- [start:body] -->

`g.sys.db.gen.getAllGen` calls the [get all generated API](/v1/docs/apis-all/generated-apis/auto-generated-get-all-api.html) from your code : no schema, the data as it is in the table.


## Structure
```typescript title="Structure" linenums="1"
let getAll = await g.sys.db.gen.getAllGen({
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

## Simple Get all with one condition
```typescript title="Simple Get all from table" linenums="1"
let getAll = await g.sys.db.gen.getAllGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    queryParams: {
        find: {
            first_name: 'James'
        }
    }
});
```

## With header
```typescript title="Get all with header" linenums="1"
let getAll = await g.sys.db.gen.getAllGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    headers: {
        "x-am-response-case": "capitalCase"
    }
});
```

## With header and queryParams
```typescript title="Get all with header and queryParams" linenums="1"
let getAll = await g.sys.db.gen.getAllGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    headers: {
        "x-am-meta": "true"
    },
    queryParams: {
        select: "first_name,last_name"
    }
});
```

## With multiple queryParams
```typescript title="Get all with multiple queryParams" linenums="1"
let getAll = await g.sys.db.gen.getAllGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    headers: {
        "x-am-response-case": "capitalCase"
    },
    queryParams: {
        select: "first_name,last_name",
        limit: 2
    }
});
```

## With all params
```typescript title="Get all with all params" linenums="1"
let getAll = await g.sys.db.gen.getAllGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    headers: {
        "x-am-response-case": "capitalCase"
    },
    queryParams: {
        select: "first_name,last_name",
        limit: 1,
        sort: "customer_id",
        deep: [{
            s_key: "customer_id",
            t_key: "owner_id",
            t_col: "products",
            select: "proName,proDescription,proPrice"
        }]
    }
});
```

## Multi-tenant
--8<-- "docs/v1/common/commonText.md:multiTenantExample"

```typescript title="Get all customers of the tenant acme" linenums="1"
let getAll = await g.sys.db.gen.getAllGen({
    --8<-- "docs/v1/common/commonText.md:insColDbMultiTenant"
    queryParams: {
        sort: "customer_id"
    }
});
```

```typescript title="Get all customers of the tenant globex, named with the header of the call" linenums="1"
let getAll = await g.sys.db.gen.getAllGen({
    instance: "crm", database: "crm", collection: "customers",
    headers: {
        "x-am-tenant-username": "globex"
    }
});
```

<!-- --8<-- [end:body] -->

## Related

- [Get all generated API](/v1/docs/apis-all/generated-apis/auto-generated-get-all-api.html) · [Schema API from code](/v1/examples/sys/db/getAll.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
