---
title: Get All by Stream
description: Fetch all records from a collection in a streaming manner, useful for handling large datasets efficiently.
keywords: get, all, stream, g.sys.db.getAllByStream, get all by stream from code, code example, API Maker
canonical: https://docs.apimaker.dev/v4/examples/sys/db/getAllByStream.html
---

<!-- --8<-- [start:body] -->

`g.sys.db.getAllByStream` calls the [get all by stream schema API](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-get-all-by-stream-api.html) of any table from your code, with the same headers and query parameters as over HTTP. It returns the data, or the whole envelope when `true` is passed as the second argument.


## Get all using stream API
```typescript title="Get all from table" linenums="1"
let response = [];
await g.sys.db.getAllByStream({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
}, (item) => {
    response.push(item);
});
```

## With header
```typescript title="Get all with header" linenums="1"
let response = [];
await g.sys.db.getAllByStream({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    --8<-- "docs/v1/common/commonText.md:headerShort"
}, (item) => {
    response.push(item);
});
```

## With queryParams
```typescript title="Get all With queryParams" linenums="1"
let response = [];
await g.sys.db.getAllByStream({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    --8<-- "docs/v1/common/commonText.md:queryParamsWithPartialDeep"
}, (item) => {
    response.push(item);
});
```

## Structure
```typescript title="Get all by stream with all params" linenums="1"
let response = [];
await g.sys.db.getAllByStream({
    --8<-- "docs/v1/common/commonText.md:insColDbStructure"
    --8<-- "docs/v1/common/commonText.md:headerAll"
    --8<-- "docs/v1/common/commonText.md:queryParamsWithFullDeep"
}, (item) => {
    response.push(item);
});
```

## Multi-tenant
--8<-- "docs/v1/common/commonText.md:multiTenantExample"

```typescript title="Get all customers of the tenant acme by stream" linenums="1"
let response = [];
await g.sys.db.getAllByStream({
    --8<-- "docs/v1/common/commonText.md:insColDbMultiTenant"
}, (item) => {
    response.push(item);
});
```

<!-- --8<-- [end:body] -->

## Related

- [Get all by stream API](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-get-all-by-stream-api.html) · [Generated API from code](/v1/examples/sys/db/gen/getAllByStreamGen.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
