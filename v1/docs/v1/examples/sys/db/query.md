---
title: Query for Get Data
description: Perform complex queries to retrieve data from a collection with filtering, sorting, and pagination using API Maker.
keywords: query, for, get, data, g.sys.db.query, query for get data from code, code example, API Maker
canonical: https://docs.apimaker.dev/v4/examples/sys/db/query.html
---

## Simple query
```typescript title="Simple query to get data" linenums="1"
let query = await g.sys.db.query({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    --8<-- "docs/v1/examples/sys/db/query.md:queryFindObj"
});
```

## query [headers]
```typescript title="query headers" linenums="1"
let query = await g.sys.db.query({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    --8<-- "docs/v1/examples/sys/db/query.md:queryFindObj"
    --8<-- "docs/v1/common/commonText.md:headerShort"
});
```

## query [select]
```typescript title="query select" linenums="1"
let query = await g.sys.db.query({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    --8<-- "docs/v1/examples/sys/db/query.md:queryFindObj"
    select: "first_name"
});
```

## query [limit]
```typescript title="query limit" linenums="1"
let query = await g.sys.db.query({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    --8<-- "docs/v1/examples/sys/db/query.md:queryFindObj"
    limit: 2
});
```

## query [skip]
```typescript title="query skip" linenums="1"
let query = await g.sys.db.query({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    --8<-- "docs/v1/examples/sys/db/query.md:queryFindObj"
    skip: 1
});
```

## query [sort]
```typescript title="query sort" linenums="1"
let query = await g.sys.db.query({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    --8<-- "docs/v1/examples/sys/db/query.md:queryFindObj"
    sort: "first_name"
});
```

## query [deep]
```typescript title="query deep" linenums="1"
let query = await g.sys.db.query({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    --8<-- "docs/v1/examples/sys/db/query.md:queryFindObj"
    --8<-- "docs/v1/common/commonText.md:deepShort"
});
```

## $lt [less than] query
```typescript title="less than query" linenums="1"
let query = await g.sys.db.query({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        customer_id: {
            "$lt": 2
        }
    }
});
```

## $lte [less than equal] query
```typescript title="less than equal query" linenums="1"
let query = await g.sys.db.query({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        customer_id: {
            "$lte": 2
        }
    }
});
```

## $gt [greater than] query
```typescript title="greater than query" linenums="1"
let query = await g.sys.db.query({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        customer_id: {
            "$gt": 2
        }
    }
});
```

## $gte [greater than equal] query
```typescript title="greater than equal query" linenums="1"
let query = await g.sys.db.query({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        customer_id: {
            "$gte": 2
        }
    }
});
```

## $eq [equal to] query
```typescript title="$eq query" linenums="1"
let query = await g.sys.db.query({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        customer_id: {
            "$eq": 2
        }
    }
});
```

## $ne [not equal to] query
```typescript title="$ne query" linenums="1"
let query = await g.sys.db.query({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        customer_id: {
            "$ne": 2
        }
    }
});
```

## $not [not] query
```typescript title="$not query" linenums="1"
let query = await g.sys.db.query({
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

## $and [and] query
```typescript title="$and query" linenums="1"
let query = await g.sys.db.query({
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

Find-join example
```typescript title="find join $and query" linenums="1"
let query = await g.sys.db.query({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "$and": [
            {
                "first_name.customer_id.shipping_id": 2
            },
            {
                "first_name.customer_id.order_id": 58
            }
        ]
    }
});
```


## $or [or] query
```typescript title="$or query" linenums="1"
let query = await g.sys.db.query({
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


Find-join example
```typescript title="find join $or query" linenums="1"
let query = await g.sys.db.query({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "$or": [
            {
                "first_name.customer_id.shipping_id": 2
            },
            {
                "first_name.customer_id.order_id": 58
            }
        ]
    }
});
```

## $in [in] query
```typescript title="$in query" linenums="1"
let query = await g.sys.db.query({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "customer_id": {
            "$in": [1, 2]
        }
    }
});
```

## $nin [not in] query
```typescript title="$nin query" linenums="1"
let query = await g.sys.db.query({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "customer_id": {
            "$nin": [1, 2]
        }
    }
});
```

## $like [like] query
```typescript title="$like query" linenums="1"
let query = await g.sys.db.query({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "first_name": {
            "$like": "Bob%"
        }
    }
});
```

## $isNull [null check] with sql databases
```typescript title="$isNull use" linenums="1"
let query = await g.sys.db.query({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "first_name": {
            "$isNull": true
        }
    }
});
```

## MongoDB $in operator in nested find
```typescript title="$in operator in nested find" linenums="1"
let query = await g.sys.db.query({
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
let query = await g.sys.db.query({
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
let query = await g.sys.db.query({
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
let query = await g.sys.db.query({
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
```typescript title="query with all params " linenums="1"
let query = await g.sys.db.query({
    --8<-- "docs/v1/common/commonText.md:insColDbStructure"
    find: {
        "COLUMN_NAME": "VALUE"
    },
    limit: 10,
    select: "COMMA_SEPARATED_COLUMN_NAMES",
    --8<-- "docs/v1/common/commonText.md:deepWithoutInsideDeep"
    skip: 1,
    sort: "COLUMN_NAME",
    groupBy: "COLUMN_NAME",
    getTotalCount: true,
    --8<-- "docs/v1/common/commonText.md:headerAll"
}, true);
```
<!--
--8<-- [start:queryFindObj]
find:{
    "first_name": "Bob"
},
--8<-- [end:queryFindObj]
-->

## Multi-tenant
--8<-- "docs/v1/common/commonText.md:multiTenantExample"

```typescript title="Query the customers of the tenant acme" linenums="1"
let query = await g.sys.db.query({
    --8<-- "docs/v1/common/commonText.md:insColDbMultiTenant"
    find: {
        "first_name": "Bob"
    },
    sort: "customer_id",
    limit: 10
});
```
