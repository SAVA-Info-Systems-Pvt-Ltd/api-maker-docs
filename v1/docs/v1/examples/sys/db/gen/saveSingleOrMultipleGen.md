---
title: Save Single/Multiple Records API
description: Easily insert one or multiple database records with API Maker’s flexible save API—ideal for fast data creation and updates.
keywords: save, single, multiple, records, api, g.sys.db.gen.saveSingleOrMultipleGen, save single or multiple from code, code example, API Maker
---

<!-- --8<-- [start:body] -->

`g.sys.db.gen.saveSingleOrMultipleGen` calls the [save single or multiple generated API](/v1/docs/apis-all/generated-apis/auto-generated-save-single-or-multiple-api.html) from your code : no schema, the data as it is in the table.


## Structure
```typescript title="Save single/multiple structure" linenums="1"
let saveSingleOrMultiple = await g.sys.db.gen.saveSingleOrMultipleGen({
    instance: "INSTANCE_NAME", database: 'DB_NAME', collection: "COLLECTION_NAME",
    saveData: {
        "field1": "fieldValue1",
        "field2": "fieldValue2"
    }
});
```

## Save single or multiple
```typescript title="Save single/multiple" linenums="1"
let saveSingleOrMultiple = await g.sys.db.gen.saveSingleOrMultipleGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    saveData: {
        "first_name": "Bob",
        "last_name": "Lin"
    }
});
```

## Save single or multiple with multiple data
```typescript title="Save single/multiple" linenums="1"
let saveSingleOrMultiple = await g.sys.db.gen.saveSingleOrMultipleGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    saveData: [{
        "first_name": "Bob",
        "last_name": "Lin"
    },
    {
        "first_name": "Alice",
        "last_name": "Page"
    }]
});
```

## with header
```typescript title="Save single/multiple with header" linenums="1"
let saveSingleOrMultiple = await g.sys.db.gen.saveSingleOrMultipleGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    saveData: {
        "first_name": "Bob",
        "last_name": "Lin"
    },
    headers: {
        "x-am-response-case": "capitalCase"
    }
});
```

## Multi-tenant
--8<-- "docs/v1/common/commonText.md:multiTenantExample"

```typescript title="Save a customer of the tenant acme" linenums="1"
let saveSingleOrMultiple = await g.sys.db.gen.saveSingleOrMultipleGen({
    --8<-- "docs/v1/common/commonText.md:insColDbMultiTenant"
    saveData: {
        "first_name": "Bob",
        "last_name": "Lin"
    }
});
```

<!-- --8<-- [end:body] -->

## Related

- [Save single or multiple generated API](/v1/docs/apis-all/generated-apis/auto-generated-save-single-or-multiple-api.html) · [Schema API from code](/v1/examples/sys/db/saveSingleOrMultiple.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
