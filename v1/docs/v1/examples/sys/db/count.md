---
title: Count
description: Get the total number of records in a collection or matching a specific query using API Maker's g.sys.db.count method.
keywords: count, g.sys.db.count, count from code, code example, API Maker
canonical: https://docs.apimaker.dev/v4/examples/sys/db/count.html
---

<!-- --8<-- [start:body] -->

`g.sys.db.count` calls the [count schema API](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-count-api.html) of any table from your code, with the same headers and query parameters as over HTTP. It returns the data, or the whole envelope when `true` is passed as the second argument.


## Simple get count
```typescript title="Simple get count" linenums="1"
let count = await g.sys.db.count({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
});
```

## get count [headers]
```typescript title="get count with headers" linenums="1"
let count = await g.sys.db.count({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    --8<-- "docs/v1/common/commonText.md:headerShort"
});
```

## get count [find]
```typescript title="Simple find" linenums="1"
let count = await g.sys.db.count({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find:{
        "first_name": "Bob"
    }
});
```

## $gt
```typescript title="$gt" linenums="1"
let count = await g.sys.db.count({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "customer_id": {
            "$gt": 4
        }
    }
});
```

## $gte
```typescript title="$gte" linenums="1"
let count = await g.sys.db.count({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "customer_id": {
            "$gte": 4
        }
    }
});
```

## $lt
```typescript title="$lt" linenums="1"
let count = await g.sys.db.count({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "customer_id": {
            "$lt": 4
        }
    }
});
```

## $lte
```typescript title="$lte" linenums="1"
let count = await g.sys.db.count({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "customer_id": {
            "$lte": 4
        }
    }
});
```

## $eq
```typescript title="$eq" linenums="1"
let count = await g.sys.db.count({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "first_name": {
            "$eq": "Bob"
        }
    }
});
```

## $ne
```typescript title="$ne" linenums="1"
let count = await g.sys.db.count({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "first_name": {
            "$ne": "Bob"
        }
    }
});
```

## $in
```typescript title="$in" linenums="1"
let count = await g.sys.db.count({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "customer_id": {
            "$in": [1, 2]
        }
    }
});
```

## $nin
```typescript title="$nin" linenums="1"
let count = await g.sys.db.count({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "customer_id": {
            "$nin": [1, 2]
        }
    }
});
```

## $and
```typescript title="$and" linenums="1"
let count = await g.sys.db.count({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "$and": [
            {
                "employee_Details.emp_Id": 1
            },
            {
                "city": "Baroda"
            }
        ]
    }
});
```

## $or
```typescript title="$or" linenums="1"
let count = await g.sys.db.count({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "$or": [
            {
                "state": "Gujarat"
            },
            {
                "city": "Baroda"
            }
        ]
    }
});
```

## $like
```typescript title="$like" linenums="1"
let count = await g.sys.db.count({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "first_name": {
            "$like": "%Mall%"
        }
    }
});
```

## floating value support
```typescript title="floating value support" linenums="1"
let count = await g.sys.db.count({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "customer_id":{
            "$gt": 2.2
        }
    }
});
```

## Structure
```typescript title="Count method" linenums="1"
let count = await g.sys.db.count({
    --8<-- "docs/v1/common/commonText.md:insColDbStructure"
    find: {
        "COLUMN_NAME": "VALUE",
    },
    --8<-- "docs/v1/common/commonText.md:headerAll"
});
```

## Multi-tenant
--8<-- "docs/v1/common/commonText.md:multiTenantExample"

```typescript title="Count the customers of the tenant acme" linenums="1"
let count = await g.sys.db.count({
    --8<-- "docs/v1/common/commonText.md:insColDbMultiTenant"
    find: {
        "first_name": "Bob"
    }
});
```

<!-- --8<-- [end:body] -->

## Related

- [Count API](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-count-api.html) · [Generated API from code](/v1/examples/sys/db/gen/countGen.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
