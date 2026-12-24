---
title: Update Many
description: Update multiple records in a collection based on specified criteria using API Maker's g.sys.db.updateMany method.
keywords: update, many, g.sys.db.updateMany, update many from code, code example, API Maker
canonical: https://docs.apimaker.dev/v4/examples/sys/db/updateMany.html
---

<!-- --8<-- [start:body] -->

`g.sys.db.updateMany` calls the [update many schema API](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-update-many-api.html) of any table from your code, with the same headers and query parameters as over HTTP. It returns the data, or the whole envelope when `true` is passed as the second argument.


## Simple update-many
```typescript title="Update many" linenums="1"
let updateMany = await g.sys.db.updateMany({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "first_name": "Alice"
    },
    updateData: {
        "first_name": "MALLORY"
    }
});
```

## update-many with header
```typescript title="Update many with header" linenums="1"
let updateMany = await g.sys.db.updateMany({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "first_name": "Alice"
    },
    updateData: {
        "first_name": "MALLORY"
    },
    --8<-- "docs/v1/common/commonText.md:headerShort"
});
```

## $in update-many
```typescript title="$in Update many" linenums="1"
let updateMany = await g.sys.db.updateMany({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "customer_id": {
            "$in": [2, 3]
        }
    },
    updateData: {
        "first_name": "MALLORY"
    }
});
```

## $nin update-many
```typescript title="$nin Update many" linenums="1"
let updateMany = await g.sys.db.updateMany({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "customer_id": {
            "$nin": [2, 3]
        }
    },
    updateData: {
        "first_name": "MALLORY"
    }
});
```

## $and update-many
```typescript title="$and Update many" linenums="1"
let updateMany = await g.sys.db.updateMany({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        $and: [
            {
                "first_name": "Alice"
            },
            {
                "isActive": 1
            }
        ]
    },
    updateData: {
        "first_name": "MALLORY"
    }
});
```

## $or update-many
```typescript title="$or Update many" linenums="1"
let updateMany = await g.sys.db.updateMany({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        $or: [
            {
                "first_name": "Alice"
            },
            {
                "isActive": 1
            }
        ]
    },
    updateData: {
        "first_name": "MALLORY"
    }
});
```

## $eq update-many
```typescript title="$eq Update many" linenums="1"
let updateMany = await g.sys.db.updateMany({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "customer_id": {
            "$eq": 2
        }
    },
    updateData: {
        "first_name": "MALLORY"
    }
});
```

## $gt update-many
```typescript title="$gt Update many" linenums="1"
let updateMany = await g.sys.db.updateMany({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "customer_id": {
            "$gt": 2
        }
    },
    updateData: {
        "first_name": "MALLORY"
    }
});
```

## $gte update-many
```typescript title="$gte Update many" linenums="1"
let updateMany = await g.sys.db.updateMany({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "customer_id": {
            "$gte": 2
        }
    },
    updateData: {
        "first_name": "MALLORY"
    }
});
```

## $lt update-many
```typescript title="$lt Update many" linenums="1"
let updateMany = await g.sys.db.updateMany({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "customer_id": {
            "$lt": 2
        }
    },
    updateData: {
        "first_name": "MALLORY"
    }
});
```

## $lte update-many
```typescript title="$lte Update many" linenums="1"
let updateMany = await g.sys.db.updateMany({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "customer_id": {
            "$lte": 2
        }
    },
    updateData: {
        "first_name": "MALLORY"
    }
});
```

## [mongoDB] update-many
```typescript title="$mongoDB Update many" linenums="1"
let updateMany = await g.sys.db.updateMany({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "customer_id": 2,
        "ages.birth_year": "1889"
    },
    updateData: {
        "ages.$.age": "35"
    }
});
```

## [MongoDB] $elemMatch, $gte, $lte update-many
```typescript title="$elemMatch, $gte, $lte Update many" linenums="1"
let updateMany = await g.sys.db.updateMany({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    find: {
        "customer_id": 2,
        "ages": {
            "$elemMatch": {
                "age": {
                    "$gte": 30
                },
                "birth_year": {
                    "$lte": 1900
                }
            }
        }
    },
    updateData: {
        "first_name": "MALLORY"
    }
});
```

## Structure
```typescript title="Update many" linenums="1"
let updateMany = await g.sys.db.updateMany({
    --8<-- "docs/v1/common/commonText.md:insColDbStructure"
    find: {
        "COLUMN_NAME": "VALUE",
    },
    updateData: {
        "COLUMN_NAME": "VALUE",
    },
    --8<-- "docs/v1/common/commonText.md:headerAll"
});
```

## Multi-tenant
--8<-- "docs/v1/common/commonText.md:multiTenantExample"

```typescript title="Update many customers of the tenant acme" linenums="1"
let updateMany = await g.sys.db.updateMany({
    --8<-- "docs/v1/common/commonText.md:insColDbMultiTenant"
    find: {
        "first_name": "Alice"
    },
    updateData: {
        "first_name": "MALLORY"
    }
});
```

<!-- --8<-- [end:body] -->

## Related

- [Update many API](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-update-many-api.html) · [Generated API from code](/v1/examples/sys/db/gen/updateManyGen.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
