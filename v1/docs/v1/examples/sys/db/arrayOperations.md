---
title: Array Operations
description: Manipulate array fields within documents using operations like push, pull, and pop in API Maker.
keywords: array, operations, g.sys.db.arrayOperations, array operations from code, code example, API Maker
canonical: https://docs.apimaker.dev/v4/examples/sys/db/arrayOperations.html
---

<!-- --8<-- [start:body] -->

`g.sys.db.arrayOperations` calls the [array operations schema API](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-array-operations-api.html) of any table from your code, with the same headers and query parameters as over HTTP. It returns the data, or the whole envelope when `true` is passed as the second argument.


## Array operation [push]
```typescript title="Array operation push" linenums="1"
await g.sys.db.arrayOperations({
    --8<-- "docs/v1/common/commonText.md:insColDbRealMongoDB"
    find: {
        "customer_id": 1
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

## Array operation [pull]
```typescript title="Array operation pull" linenums="1"
await g.sys.db.arrayOperations({
    --8<-- "docs/v1/common/commonText.md:insColDbRealMongoDB"
    find: {
        "customer_id": 1
    },
    operations: [
        {
            operation: "pull",
            path: "ages",
            queryToRemove: {
                "age": 2,
                "birth_year": 1989,
                "country_id": 1
            }
        }
    ]
});
```

## Array operation [pullAll]
```typescript title="Array operation pullAll" linenums="1"
await g.sys.db.arrayOperations({
    --8<-- "docs/v1/common/commonText.md:insColDbRealMongoDB"
    find: {
        "customer_id": 1
    },
    operations: [
        {
            operation: "pullAll",
            path: "attributes.size",
            dataToPull: [
                3.5
            ]
        }
    ]
});
```

## Array operation [pop]
```typescript title="Array operation pop" linenums="1"
await g.sys.db.arrayOperations({
    --8<-- "docs/v1/common/commonText.md:insColDbRealMongoDB"
    find: {
        "customer_id": 1
    },
    operations: [
        {
            operation: "pop",
            path: "attributes.color",
            direction: 1
        }
    ]
});
```

## Array operation [set]
```typescript title="Array operation set" linenums="1"
await g.sys.db.arrayOperations({
    --8<-- "docs/v1/common/commonText.md:insColDbRealMongoDB"
    find: {
        "customer_id": 1
    },
    operations: [
        {
            operation: "set",
            dataToSet: {
                'ages.birth_year': 1890,
            },
            arrayFilters: [
                {
                    'item.age': 4,
                },
            ],
        }
    ]
});
```

## Array operation [addToSet]
```typescript title="Array operation addToSet" linenums="1"
await g.sys.db.arrayOperations({
    --8<-- "docs/v1/common/commonText.md:insColDbRealMongoDB"
    find: {
        "customer_id": 1
    },
    operations: [
        {
            operation: "addToSet",
            dataToSet: {
                'ages.birth_year': 1890,
            },
            arrayFilters: [
                {
                    'item.age': 4,
                },
            ],
        }
    ]
});
```

## Structure
```typescript title="Array operations" linenums="1"
await g.sys.db.arrayOperations({
    --8<-- "docs/v1/common/commonText.md:insColDbStructure"
    find: {
        "customer_id": 1
    },
    operations: [
        {
            operation: "push", // push | addToSet | pull | pullAll | pop | set
            path: "attributes.color",
            dataToPush: [
                "YELLOW",
                "SKY_BLUE"
            ]
        },
        {
            operation: "pull", // push | addToSet | pull | pullAll | pop | set
            path: "attributes.color",
            dataToPull: [
                "SKY_BLUE"
            ]
        }
    ],
    select: "COMMA_SEPARATED_COLUMN_NAMES",
    --8<-- "docs/v1/common/commonText.md:headerAll"
});
```

## Multi-tenant
--8<-- "docs/v1/common/commonText.md:multiTenantExample"

```typescript title="Array operations on a customer of the tenant acme" linenums="1"
let arrayOperations = await g.sys.db.arrayOperations({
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

- [Array operations API](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-array-operations-api.html) · [Generated API from code](/v1/examples/sys/db/gen/arrayOperationsGen.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
