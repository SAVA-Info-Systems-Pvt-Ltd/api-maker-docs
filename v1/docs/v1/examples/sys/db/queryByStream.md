---
title: Query for Get Data by Stream
description: Fetch data from a collection in a streaming manner with complex queries for efficient data retrieval.
keywords: query, for, get, data, stream, g.sys.db.queryByStream, query for get data by stream from code, code example, API Maker
canonical: https://docs.apimaker.dev/v4/examples/sys/db/queryByStream.html
---

## Simple query by stream
```typescript title="Simple query by stream to get data" linenums="1"
let response = await g.sys.db.queryByStream({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    --8<-- "docs/v1/examples/sys/db/query.md:queryFindObj"
}, (obj) => {
    response.push(obj);
});
```

## query by stream [headers]
```typescript title="query by stream headers" linenums="1"
let response = [];
await g.sys.db.queryByStream({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    --8<-- "docs/v1/examples/sys/db/query.md:queryFindObj"
    --8<-- "docs/v1/common/commonText.md:headerShort"
}, (obj) => {
    response.push(obj);
});
```

## query by stream [select]
```typescript title="query by stream select" linenums="1"
let response = [];
await g.sys.db.queryByStream({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    --8<-- "docs/v1/examples/sys/db/query.md:queryFindObj"
    select: "first_name"
}, (obj) => {
    response.push(obj);
});
```

## query by stream [limit]
```typescript title="query by stream limit" linenums="1"
let response = [];
await g.sys.db.queryByStream({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    --8<-- "docs/v1/examples/sys/db/query.md:queryFindObj"
    limit: 2
}, (obj) => {
    response.push(obj);
});
```

## query by stream[skip]
```typescript title="query by stream skip" linenums="1"
let response = [];
await g.sys.db.queryByStream({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    --8<-- "docs/v1/examples/sys/db/query.md:queryFindObj"
    skip: 1
}, (obj) => {
    response.push(obj);
});
```

## query by stream [sort]
```typescript title="query by stream sort" linenums="1"
let response = [];
await g.sys.db.queryByStream({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    --8<-- "docs/v1/examples/sys/db/query.md:queryFindObj"
    sort: "first_name"
}, (obj) => {
    response.push(obj);
});
```

## query by stream [deep]
```typescript title="query by stream deep" linenums="1"
let response = [];
await g.sys.db.queryByStream({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    --8<-- "docs/v1/examples/sys/db/query.md:queryFindObj"
    --8<-- "docs/v1/common/commonText.md:deepShort"
}, (obj) => {
    response.push(obj);
});
```

## $lt [less than] query
```typescript title="less than query" linenums="1"
let response = [];
await g.sys.db.queryByStream({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        customer_id: {
            "$lt": 2
        }
    }
}, (obj) => {
    response.push(obj);
});
```

## $lte [less than equal] query
```typescript title="less than equal query" linenums="1"
let response = [];
await g.sys.db.queryByStream({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        customer_id: {
            "$lte": 2
        }
    }
}, (obj) => {
    response.push(obj);
});
```

## $gt [greater than] query
```typescript title="greater than query" linenums="1"
let response = [];
await g.sys.db.queryByStream({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        customer_id: {
            "$gt": 2
        }
    }
}, (obj) => {
    response.push(obj);
});
```

## $gte [greater than equal] query
```typescript title="greater than equal query" linenums="1"
let response = [];
await g.sys.db.queryByStream({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        customer_id: {
            "$gte": 2
        }
    }
}, (obj) => {
    response.push(obj);
});
```

## $eq [equal to] query
```typescript title="$eq query" linenums="1"
let response = [];
await g.sys.db.queryByStream({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        customer_id: {
            "$eq": 2
        }
    }
}, (obj) => {
    response.push(obj);
});
```

## $ne [not equal to] query
```typescript title="$ne query" linenums="1"
let response = [];
await g.sys.db.queryByStream({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        customer_id: {
            "$ne": 2
        }
    }
}, (obj) => {
    response.push(obj);
});
```

## $not [not] query
```typescript title="$not query" linenums="1"
let response = [];
await g.sys.db.queryByStream({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        customer_id: {
            "$not": {
                "$in": [1, 2, 3, 4]
            }
        }
    }
}, (obj) => {
    response.push(obj);
});
```

## $and [and] query
```typescript title="$and query" linenums="1"
let response = [];
await g.sys.db.queryByStream({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "$and": [
            {
                "customer_id": 2
            },
            {
                "zipcode": 7171
            }
        ]
    }
}, (obj) => {
    response.push(obj);
});
```

## $or [or] query
```typescript title="$or query" linenums="1"
let response = [];
await g.sys.db.queryByStream({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "$or": [
            {
                "customer_id": 2
            },
            {
                "zipcode": 7171
            }
        ]
    }
}, (obj) => {
    response.push(obj);
});
```

## $in [in] query
```typescript title="$in query" linenums="1"
let response = [];
await g.sys.db.queryByStream({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "customer_id": {
            "$in": [1, 2]
        }
    }
}, (obj) => {
    response.push(obj);
});
```

## $nin [not in] query
```typescript title="$nin query" linenums="1"
let response = [];
await g.sys.db.queryByStream({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "customer_id": {
            "$nin": [1, 2]
        }
    }
}, (obj) => {
    response.push(obj);
});
```

## $like [like] query
```typescript title="$like query" linenums="1"
let response = [];
await g.sys.db.queryByStream({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "first_name": {
            "$like": "Bob%"
        }
    }
}, (obj) => {
    response.push(obj);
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
let response = [];
await g.sys.db.queryByStream({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "eventListeners.versions.name": {
            "$in": [
                "Original",
                "1"
            ]
        }
    }
}, (obj) => {
    response.push(obj);
});
```

## MongoDB $nin operator in nested find
```typescript title="$nin operator in nested find" linenums="1"
let response = [];
await g.sys.db.queryByStream({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "eventListeners.versions.name": {
            "$nin": [
                "Original",
                "1"
            ]
        }
    }
}, (obj) => {
    response.push(obj);
});
```

## MongoDB $and operator in nested find
```typescript title="$and operator in nested find" linenums="1"
let response = [];
await g.sys.db.queryByStream({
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
}, (obj) => {
    response.push(obj);
});
```

## MongoDB $or operator in nested find
```typescript title="$or operator in nested find" linenums="1"
let response = [];
await g.sys.db.queryByStream({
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
}, (obj) => {
    response.push(obj);
});
```

## Structure
```typescript title="query by stream with all params " linenums="1"
let response = [];
await g.sys.db.queryByStream({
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
    updateData: {
        "COLUMN_NAME": "VALUE"
    },
    --8<-- "docs/v1/common/commonText.md:headerAll"
}, (obj) => {
    response.push(obj);
});
```

## Multi-tenant
--8<-- "docs/v1/common/commonText.md:multiTenantExample"

```typescript title="Query the customers of the tenant acme by stream" linenums="1"
let response = [];
await g.sys.db.queryByStream({
    --8<-- "docs/v1/common/commonText.md:insColDbMultiTenant"
    find: {
        "first_name": "Bob"
    }
}, (obj) => {
    response.push(obj);
});
```
