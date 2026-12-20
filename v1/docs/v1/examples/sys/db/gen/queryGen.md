---
title: Advanced Query for Get Data API
description: Run complex filtered and paginated queries to retrieve precise datasets—perfect for dynamic app needs.
keywords: advanced, query, for, get, data, api, g.sys.db.gen.queryGen, query for get data from code, code example, API Maker
---

<!-- --8<-- [start:body] -->

`g.sys.db.gen.queryGen` calls the [query for get data generated API](/v1/docs/apis-all/generated-apis/auto-generated-query-for-get-data-api.html) from your code : no schema, the data as it is in the table.


## Structure
```typescript title="Query method" linenums="1"
let query = await g.sys.db.gen.queryGen({
    instance: "INSTANCE_NAME", database: 'DB_NAME', collection: "COLLECTION_NAME",
    find: {
        "pincode": 100050
    },
    limit: 1,
    select: "COLUMN_NAMES",
    deep: [{
        s_key: "SOURCE_COLLECTION_COLUMN_NAME",
        t_key: "TARGET_COLLECTION_COLUMN_NAME",
        t_col: "TARGET_COLLECTION_NAME",
        select: "COLUMN_NAMES"
    }],
    skip: 1,
    sort: "COLUMN_NAME",
    groupBy: "COLUMN_NAME"
});
```

## Simple query
```typescript title="Simple query" linenums="1"
let query = await g.sys.db.gen.queryGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    find:{
        "first_name": "Bob"
    }
});
```

## Simple [headers]
```typescript title="headers" linenums="1"
let query = await g.sys.db.gen.queryGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    find:{
        "first_name": "Bob"
    },
    headers: {
        "x-am-response-case": "capitalCase"
    }
});
```

## Simple [select]
```typescript title="select" linenums="1"
let query = await g.sys.db.gen.queryGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    find:{
        "first_name": "Bob"
    },
    select: "first_name"
});
```

## Simple [limit]
```typescript title="limit" linenums="1"
let query = await g.sys.db.gen.queryGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    find:{
        "first_name": "Bob"
    },
    limit: 2
});
```

## Simple [skip]
```typescript title="skip" linenums="1"
let query = await g.sys.db.gen.queryGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    find:{
        "first_name": "Bob"
    },
    skip: 1
});
```

## Simple [sort]
```typescript title="sort" linenums="1"
let query = await g.sys.db.gen.queryGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    find:{
        "first_name": "Bob"
    },
    sort: "first_name"
});
```

## Simple [deep]
```typescript title="deep" linenums="1"
let query = await g.sys.db.gen.queryGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    find:{
        "first_name": "Bob"
    },
    deep: [
        {
            s_key: "customer_id",
            t_col: "products",
            t_key: "owner_id",
            select: "customer_id,first_name"
        }
    ]
});
```

## $lt query
```typescript title="$lt query" linenums="1"
let query = await g.sys.db.gen.queryGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    find: {
        customer_id: {
            "$lt": 2
        }
    }
});
```

## $lte query
```typescript title="$lte query" linenums="1"
let query = await g.sys.db.gen.queryGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    find: {
        customer_id: {
            "$lte": 2
        }
    }
});
```

## $gt query
```typescript title="$gt query" linenums="1"
let query = await g.sys.db.gen.queryGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    find: {
        customer_id: {
            "$gt": 2
        }
    }
});
```

## $gte query
```typescript title="$gte query" linenums="1"
let query = await g.sys.db.gen.queryGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    find: {
        customer_id: {
            "$gte": 2
        }
    }
});
```

## $eq query
```typescript title="$eq query" linenums="1"
let query = await g.sys.db.gen.queryGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    find: {
        customer_id: {
            "$eq": 2
        }
    }
});
```

## $ne query
```typescript title="$ne query" linenums="1"
let query = await g.sys.db.gen.queryGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    find: {
        customer_id: {
            "$ne": 2
        }
    }
});
```

## $not query
```typescript title="$not query" linenums="1"
let query = await g.sys.db.gen.queryGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    find: {
        customer_id: {
            "$not": {
                "$in": [1, 2, 3, 4]
            }
        }
    }
});
```

## $and query
```typescript title="$and query" linenums="1"
let query = await g.sys.db.gen.queryGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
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

## $or query
```typescript title="$or query" linenums="1"
let query = await g.sys.db.gen.queryGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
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

## $in query
```typescript title="$in query" linenums="1"
let query = await g.sys.db.gen.queryGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    find: {
        "customer_id": {
            "$in": [1, 2]
        }
    }
});
```

## $nin query
```typescript title="$nin query" linenums="1"
let query = await g.sys.db.gen.queryGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    find: {
        "customer_id": {
            "$nin": [1, 2]
        }
    }
});
```

## $like query
```typescript title="$like query" linenums="1"
let query = await g.sys.db.gen.queryGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    find: {
        "first_name": {
            "$like": "Bob%"
        }
    }
});
```

## MongoDB $in operator in nested find
```typescript title="$in operator in nested find" linenums="1"
let query = await g.sys.db.gen.queryGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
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
let query = await g.sys.db.gen.queryGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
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
let query = await g.sys.db.gen.queryGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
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
let query = await g.sys.db.gen.queryGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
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

## Multi-tenant
--8<-- "docs/v1/common/commonText.md:multiTenantExample"

```typescript title="Query the customers of the tenant acme" linenums="1"
let query = await g.sys.db.gen.queryGen({
    --8<-- "docs/v1/common/commonText.md:insColDbMultiTenant"
    find: {
        "first_name": "Bob"
    },
    sort: "customer_id",
    limit: 10
});
```

<!-- --8<-- [end:body] -->

## Related

- [Query for get data generated API](/v1/docs/apis-all/generated-apis/auto-generated-query-for-get-data-api.html) · [Schema API from code](/v1/examples/sys/db/query.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
