---
title: Remove by Query
description: Delete records from a collection based on specified criteria using API Maker's g.sys.db.removeByQuery method.
keywords: remove, query, g.sys.db.removeByQuery, remove by query from code, code example, API Maker
canonical: https://docs.apimaker.dev/v4/examples/sys/db/removeByQuery.html
---

<!-- --8<-- [start:body] -->

`g.sys.db.removeByQuery` calls the [remove by query schema API](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-remove-by-query-api.html) of any table from your code, with the same headers and query parameters as over HTTP. It returns the data, or the whole envelope when `true` is passed as the second argument.


## Simple removeByQuery
```typescript title="Remove by query" linenums="1"
let updateById = await g.sys.db.removeByQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "first_name": "Bob"
    }
});
```

## removeByQuery with headers
```typescript title="Remove by query with headers" linenums="1"
let updateById = await g.sys.db.removeByQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "first_name": "Bob"
    },
    --8<-- "docs/v1/common/commonText.md:headerShort"
});
```

## $lt removeByQuery
```typescript title="$lt Remove by query" linenums="1"
let updateById = await g.sys.db.removeByQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        customer_id: {
            "$lt": 2
        }
    }
});
```

## $lte removeByQuery
```typescript title="$lte Remove by query" linenums="1"
let updateById = await g.sys.db.removeByQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        customer_id: {
            "$lte": 2
        }
    }
});
```

## $gt removeByQuery
```typescript title="$gt Remove by query" linenums="1"
let updateById = await g.sys.db.removeByQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        customer_id: {
            "$gt": 2
        }
    }
});
```

## $gte removeByQuery
```typescript title="$gte Remove by query" linenums="1"
let updateById = await g.sys.db.removeByQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        customer_id: {
            "$gte": 2
        }
    }
});
```

## $eq removeByQuery
```typescript title="$eq Remove by query" linenums="1"
let updateById = await g.sys.db.removeByQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        customer_id: {
            "$eq": 2
        }
    }
});
```

## $ne removeByQuery
```typescript title="$ne Remove by query" linenums="1"
let updateById = await g.sys.db.removeByQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        customer_id: {
            "$ne": 2
        }
    }
});
```

## $not removeByQuery
```typescript title="$not Remove by query" linenums="1"
let updateById = await g.sys.db.removeByQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        customer_id: {
            "$not": {
                "$in": [1, 2, 3, 4]
            }
        }
    }
});
```

## $and removeByQuery
```typescript title="$and Remove by query" linenums="1"
let updateById = await g.sys.db.removeByQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "$and": [
            {
                "customer_id": 2
            },
            {
                "pincode": 7171
            }
        ]
    }
});
```

## $or removeByQuery
```typescript title="$or Remove by query" linenums="1"
let updateById = await g.sys.db.removeByQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "$or": [
            {
                "customer_id": 2
            },
            {
                "pincode": 7171
            }
        ]
    }
});
```

## $in removeByQuery
```typescript title="$in Remove by query" linenums="1"
let updateById = await g.sys.db.removeByQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "customer_id": {
            "$in": [1, 2]
        }
    }
});
```

## $nin removeByQuery
```typescript title="$nin Remove by query" linenums="1"
let updateById = await g.sys.db.removeByQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "customer_id": {
            "$nin": [1, 2]
        }
    }
});
```

## $like removeByQuery
```typescript title="$nin Remove by query" linenums="1"
let updateById = await g.sys.db.removeByQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "first_name": {
            "$like": "Bob%"
        }
    }
});
```

## MongoDB $in operator in nested find
```typescript title="$in operator in nested find" linenums="1"
let updateById = await g.sys.db.removeByQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "eventListeners.versions.name": {
            "$in": [
                "Original",
                "1"
            ]
        }
    }
});
```

## MongoDB $nin operator in nested find
```typescript title="$nin operator in nested find" linenums="1"
let updateById = await g.sys.db.removeByQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "eventListeners.versions.name": {
            "$nin": [
                "Original",
                "1"
            ]
        }
    }
});
```

## MongoDB $and operator in nested find
```typescript title="$and operator in nested find" linenums="1"
let updateById = await g.sys.db.removeByQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "$and": [
            {
                "eventListeners.versions.name": "Original"
            },
            {
                "eventListeners.versions.version": "-1"
            }
        ]
    }
});
```

## MongoDB $or operator in nested find
```typescript title="$or operator in nested find" linenums="1"
let updateById = await g.sys.db.removeByQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "$or": [
            {
                "eventListeners.versions.name": "Original"
            },
            {
                "eventListeners.versions.version": "-1"
            }
        ]
    }
});
```

## Structure
```typescript title="Remove by query" linenums="1"
let updateById = await g.sys.db.removeByQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbStructure"
    find: {
        "COLUMN_NAME": "VALUE"
    },
    --8<-- "docs/v1/common/commonText.md:headerAll"
});
```

## Multi-tenant
--8<-- "docs/v1/common/commonText.md:multiTenantExample"

```typescript title="Remove customers of the tenant acme by query" linenums="1"
let removeByQuery = await g.sys.db.removeByQuery({
    --8<-- "docs/v1/common/commonText.md:insColDbMultiTenant"
    find: {
        "first_name": "Bob"
    }
});
```

<!-- --8<-- [end:body] -->

## Related

- [Remove by query API](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-remove-by-query-api.html) · [Generated API from code](/v1/examples/sys/db/gen/removeByQueryGen.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
