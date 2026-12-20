---
title: Record Count API
description: Get accurate counts of records matching specific criteria—supporting reporting and analytics.
keywords: record, count, api, g.sys.db.gen.countGen, count from code, code example, API Maker
---

<!-- --8<-- [start:body] -->

`g.sys.db.gen.countGen` calls the [count generated API](/v1/docs/apis-all/generated-apis/auto-generated-count-api.html) from your code : no schema, the data as it is in the table.


## Structure
```typescript title="Count method" linenums="1"
let count = await g.sys.db.gen.countGen({
    instance: "INSTANCE_NAME", database: 'DB_NAME', collection: "COLLECTION_NAME",
    find: {
        "pincode": 100050
    }
});
```

## Simple get count
```typescript title="Simple get count" linenums="1"
let count = await g.sys.db.gen.countGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers"
});
```

## Simple headers
```typescript title="Simple headers" linenums="1"
let count = await g.sys.db.gen.countGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    headers: {
        "x-am-response-case": "capitalCase"
    }
});
```

## Simple find
```typescript title="Simple find" linenums="1"
let count = await g.sys.db.gen.countGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    find:{
        "first_name": "Bob"
    }
});
```

## $gt
```typescript title="$gt" linenums="1"
let count = await g.sys.db.gen.countGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    find: {
        "isActive": {
            "$gt": 4
        }
    }
});
```

## $gte
```typescript title="$gte" linenums="1"
let count = await g.sys.db.gen.countGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    find: {
        "isActive": {
            "$gte": 4
        }
    }
});
```

## $lt
```typescript title="$lt" linenums="1"
let count = await g.sys.db.gen.countGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    find: {
        "isActive": {
            "$lt": 4
        }
    }
});
```

## $lte
```typescript title="$lte" linenums="1"
let count = await g.sys.db.gen.countGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    find: {
        "isActive": {
            "$lte": 4
        }
    }
});
```

## $eq
```typescript title="$eq" linenums="1"
let count = await g.sys.db.gen.countGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    find: {
        "first_name": {
            "$eq": "Bob"
        }
    }
});
```

## $ne
```typescript title="$ne" linenums="1"
let count = await g.sys.db.gen.countGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    find: {
        "first_name": {
            "$ne": "Bob"
        }
    }
});
```

## $in
```typescript title="$in" linenums="1"
let count = await g.sys.db.gen.countGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    find: {
        "isActive": {
            "$in": [1, 2]
        }
    }
});
```

## $nin
```typescript title="$nin" linenums="1"
let count = await g.sys.db.gen.countGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    find: {
        "isActive": {
            "$nin": [1, 2]
        }
    }
});
```

## $and
```typescript title="$and" linenums="1"
let count = await g.sys.db.gen.countGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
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
let count = await g.sys.db.gen.countGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    find: {
        "$or": [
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

## $like
```typescript title="$like" linenums="1"
let count = await g.sys.db.gen.countGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    find: {
        "first_name": {
            "$like": "%Mall%"
        }
    }
});
```

## % after text
```typescript title="% after text" linenums="1"
let count = await g.sys.db.gen.countGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    find: {
        "first_name": {
            "$like": "Mall%"
        }
    }
});
```

## count with multiple column
```typescript title="count with multiple column" linenums="1"
let count = await g.sys.db.gen.countGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    find: {
        "first_name": "Mallory",
        "last_name": "Brown"
    }
});
```

## count with multiple column
```typescript title="count with multiple column" linenums="1"
let count = await g.sys.db.gen.countGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    find: {
        "first_name": "Mallory",
        "last_name": "Brown"
    }
});
```

## floating value support
```typescript title="floating value support" linenums="1"
let count = await g.sys.db.gen.countGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    find: {
        "isActive":{
            "$gt": 2.2
        }
    }
});
```

## Multi-tenant
--8<-- "docs/v1/common/commonText.md:multiTenantExample"

```typescript title="Count the customers of the tenant acme" linenums="1"
let count = await g.sys.db.gen.countGen({
    --8<-- "docs/v1/common/commonText.md:insColDbMultiTenant"
    find: {
        "first_name": "Bob"
    }
});
```

<!-- --8<-- [end:body] -->

## Related

- [Count generated API](/v1/docs/apis-all/generated-apis/auto-generated-count-api.html) · [Schema API from code](/v1/examples/sys/db/count.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
