---
title: Distinct with Query
description: Fetch distinct values for a field based on a query filter using API Maker's g.sys.db.distinctWithQuery method.
keywords: distinct, with, query, g.sys.db.distinctQuery, distinct with query from code, code example, API Maker
canonical: https://docs.apimaker.dev/v4/examples/sys/db/distinctQuery.html
---

<!-- --8<-- [start:body] -->

`g.sys.db.distinctQuery` calls the [distinct with query schema API](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-distinct-with-query-api.html) of any table from your code, with the same headers and query parameters as over HTTP. It returns the data, or the whole envelope when `true` is passed as the second argument.


## Simple get distinctWithQuery
```typescript title="Simple distinctWithQuery" linenums="1"
let distinctQuery = await g.sys.db.distinctQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    distinctField: "first_name"
});
```

## distinctWithQuery with multiple distinctField
```typescript title="distinctWithQuery with multiple distinctField" linenums="1"
let distinctQuery = await g.sys.db.distinctQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    distinctField: "first_name,last_name"
});
```

## distinctWithQuery with headers
```typescript title="distinctWithQuery with headers" linenums="1"
let distinctQuery = await g.sys.db.distinctQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    distinctField: "first_name",
    --8<-- "docs/v1/common/commonText.md:headerShort"
});
```

## distinctWithQuery with order
### ascending
```typescript title="distinctWithQuery with ascending order" linenums="1"
let distinctQuery = await g.sys.db.distinctQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    distinctField: "first_name",
    order: "asc"
});
```
### descending
```typescript title="distinctWithQuery with descending order" linenums="1"
let distinctQuery = await g.sys.db.distinctQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    distinctField: "first_name",
    order: "desc"
});
```

## distinctWithQuery with find
```typescript title="distinctWithQuery with find" linenums="1"
let distinctQuery = await g.sys.db.distinctQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    distinctField: "first_name",
    find: {
        first_name: "Bob"
    }
});
```

## $lt distinctWithQuery
```typescript title="distinctWithQuery with $lt" linenums="1"
let distinctQuery = await g.sys.db.distinctQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    distinctField: "first_name",
    find: {
        customer_id: {
            "$lt": 2
        }
    }
});
```

## $lte distinctWithQuery
```typescript title="distinctWithQuery with $lte" linenums="1"
let distinctQuery = await g.sys.db.distinctQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    distinctField: "first_name",
    find: {
        customer_id: {
            "$lte": 2
        }
    }
});
```

## $gt distinctWithQuery
```typescript title="distinctWithQuery with $gt" linenums="1"
let distinctQuery = await g.sys.db.distinctQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    distinctField: "first_name",
    find: {
        customer_id: {
            "$gt": 2
        }
    }
});
```

## $gte distinctWithQuery
```typescript title="distinctWithQuery with $gte" linenums="1"
let distinctQuery = await g.sys.db.distinctQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    distinctField: "first_name",
    find: {
        customer_id: {
            "$gte": 2
        }
    }
});
```

## $eq distinctWithQuery
```typescript title="distinctWithQuery with $eq" linenums="1"
let distinctQuery = await g.sys.db.distinctQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    distinctField: "first_name",
    find: {
        customer_id: {
            "$eq": 2
        }
    }
});
```

## $ne distinctWithQuery
```typescript title="distinctWithQuery with $ne" linenums="1"
let distinctQuery = await g.sys.db.distinctQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    distinctField: "first_name",
    find: {
        customer_id: {
            "$ne": 2
        }
    }
});
```

## $not distinctWithQuery
```typescript title="distinctWithQuery with $not" linenums="1"
let distinctQuery = await g.sys.db.distinctQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    distinctField: "first_name",
    find: {
        customer_id: {
            "$not": {
                "$in": [1,2,3]
            }
        }
    }
});
```

## $and distinctWithQuery
```typescript title="distinctWithQuery with $and" linenums="1"
let distinctQuery = await g.sys.db.distinctQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    distinctField: "first_name",
    find: {
        "$and": [
            {
                "customer_id": 1
            },
            {
                "zipcode": 382345
            }
        ]
    }
});
```

## $or distinctWithQuery
```typescript title="distinctWithQuery with $or" linenums="1"
let distinctQuery = await g.sys.db.distinctQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    distinctField: "first_name",
    find: {
        "$or": [
            {
                "customer_id": 1
            },
            {
                "zipcode": 382345
            }
        ]
    }
});
```

## $in distinctWithQuery
```typescript title="distinctWithQuery with $in" linenums="1"
let distinctQuery = await g.sys.db.distinctQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    distinctField: "first_name",
    find: {
        customer_id: {
            "$in": [1, 2,3]
        }
    }
});
```

## $nin distinctWithQuery
```typescript title="distinctWithQuery with $nin" linenums="1"
let distinctQuery = await g.sys.db.distinctQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    distinctField: "first_name",
    find: {
        customer_id: {
            "$nin": [1, 2,3]
        }
    }
});
```

## $like distinctWithQuery
```typescript title="distinctWithQuery with $like" linenums="1"
let distinctQuery = await g.sys.db.distinctQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    distinctField: "first_name",
    find: {
        first_name: {
            "$like": "Bob%"
        }
    }
});
```

## Structure
```typescript title="Distinct Query" linenums="1"
let distinctQuery = await g.sys.db.distinctQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbStructure"
    distinctField: "COLUMN_NAME",
    order: "asc", // asc | desc
    find: {
        "COLUMN_NAME": "VALUE",
    },
    --8<-- "docs/v1/common/commonText.md:headerAll"
});
```

## Multi-tenant
--8<-- "docs/v1/common/commonText.md:multiTenantExample"

```typescript title="Distinct first names of some customers of the tenant acme" linenums="1"
let distinctQuery = await g.sys.db.distinctQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbMultiTenant"
    distinctField: "first_name",
    find: {
        "last_name": "Lin"
    }
});
```

<!-- --8<-- [end:body] -->

## Related

- [Distinct with query API](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-distinct-with-query-api.html) · [Generated API from code](/v1/examples/sys/db/gen/distinctQueryGen.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
