---
title: Array Field Operations API
description: Perform push, pull, pop, and other array operations on document fields—simplify array data handling via API.
keywords: array, field, operations, api, g.sys.db.gen.arrayOperationsGen, array operations from code, code example, API Maker
---

<!-- --8<-- [start:body] -->

`g.sys.db.gen.arrayOperationsGen` calls the [array operations generated API](/v1/docs/apis-all/generated-apis/auto-generated-array-operations-api.html) from your code : no schema, the data as it is in the table.


### Schema-less Array Operations API 

```typescript title="Array operations" linenums="1"
await g.sys.db.gen.arrayOperationsGen({
    instance: 'INSTANCE_NAME',
    database: 'DATABASE_NAME',
    collection: 'COLLECTION_NAME',
    find: {
        "id": 1
    },
    operations: [
        {
            operation: "push",
            path: "attributes.color",
            dataToPush: [
                "YELLOW",
                "SKY_BLUE"
            ]
        }
    ]
});
```

```typescript title="Array operations headers support" linenums="1"
await g.sys.db.gen.arrayOperationsGen({
    // ...
    headers: {
        "x-am-authorization": "TOKEN"
    }
});
```

## Multi-tenant
--8<-- "docs/v1/common/commonText.md:multiTenantExample"

```typescript title="Array operations on a customer of the tenant acme" linenums="1"
let arrayOperations = await g.sys.db.gen.arrayOperationsGen({
    --8<-- "docs/v1/common/commonText.md:insColDbMultiTenant"
    find: {
        "customer_id": 1
    },
    operations: [
        {
            operation: "push",
            path: "tags",
            dataToPush: ["vip"]
        }
    ]
});
```

<!-- --8<-- [end:body] -->

## Related

- [Array operations generated API](/v1/docs/apis-all/generated-apis/auto-generated-array-operations-api.html) · [Schema API from code](/v1/examples/sys/db/arrayOperations.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
