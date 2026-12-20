---
title: Get All Records via Stream API
description: Stream all collection data to handle large datasets without memory overload.
keywords: get, all, records, via, stream, api, g.sys.db.gen.getAllByStreamGen, get all by stream from code, code example, API Maker
---

<!-- --8<-- [start:body] -->

`g.sys.db.gen.getAllByStreamGen` calls the [get all by stream generated API](/v1/docs/apis-all/generated-apis/auto-generated-get-all-by-stream-api.html) from your code : no schema, the data as it is in the table.


## Structure
```typescript title="Get all by stream" linenums="1"
let response = [];
await g.sys.db.gen.getAllByStreamGen({
    instance: "INSTANCE_NAME", database: 'DB_NAME', collection: "COLLECTION_NAME",
    queryParams: {
        deep: `[{
            s_key: "SOURCE_COLLECTION_COLUMN_NAME",
            t_key: "TARGET_COLLECTION_COLUMN_NAME",
            t_col: "TARGET_COLLECTION_NAME",
            select: "COLUMN_NAMES"  
        }]`,
        select: "COLUMN_NAMES",
        sort: "-COLUMN_NAME",
        limit: 2,
        find: `{"price": 42187}`,
        skip: 1,
    }
}, (item) => {
    response.push(item);
});
```

## Simple Get all
```typescript title="Simple Get all from table" linenums="1"
let response = [];
await g.sys.db.gen.getAllByStreamGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
}, (item) => {
    response.push(item);
});
```

## With header
```typescript title="Get all with header" linenums="1"
let response = [];
await g.sys.db.gen.getAllByStreamGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    headers: {
        "x-am-response-case": "capitalCase"
    }
}, (item) => {
    response.push(item);
});
```

## With header and queryParams
```typescript title="Get all with header and queryParams" linenums="1"
let response = [];
await g.sys.db.gen.getAllByStreamGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    headers: {
        "x-am-response-case": "capitalCase"
    },
    queryParams: {
        select: "first_name,last_name"
    }
}, (item) => {
    response.push(item);
});
```

## With multiple queryParams
```typescript title="Get all With multiple queryParams" linenums="1"
let response = [];
await g.sys.db.gen.getAllByStreamGen({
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
}, (item) => {
    response.push(item);
});
```

## With all params
```typescript title="Get all With all params" linenums="1"
let response = [];
await g.sys.db.gen.getAllByStreamGen({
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
    }
}, (item) => {
    response.push(item);
});
```

## Multi-tenant
--8<-- "docs/v1/common/commonText.md:multiTenantExample"

```typescript title="Get all customers of the tenant acme by stream" linenums="1"
let response = [];
await g.sys.db.gen.getAllByStreamGen({
    --8<-- "docs/v1/common/commonText.md:insColDbMultiTenant"
}, (item) => {
    response.push(item);
});
```

<!-- --8<-- [end:body] -->

## Related

- [Get all by stream generated API](/v1/docs/apis-all/generated-apis/auto-generated-get-all-by-stream-api.html) · [Schema API from code](/v1/examples/sys/db/getAllByStream.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
