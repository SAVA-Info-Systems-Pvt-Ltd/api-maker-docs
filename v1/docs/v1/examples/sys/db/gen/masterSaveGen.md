---
title: Master Save and Update API
description: Master-level save/update for single or multiple records with full control—perfect for robust backend data management.
keywords: master, save, and, update, api, g.sys.db.gen.masterSaveGen, master save from code, code example, API Maker
---

<!-- --8<-- [start:body] -->

`g.sys.db.gen.masterSaveGen` calls the [master save generated API](/v1/docs/apis-all/generated-apis/auto-generated-master-save-api.html) from your code : no schema, the data as it is in the table.


## Structure
```typescript title="Master save" linenums="1"
let masterSave = await g.sys.db.gen.masterSaveGen({
    instance: "INSTANCE_NAME", database: 'DB_NAME', collection: "COLLECTION_NAME",
    saveData: {
        first_name: "James",
        last_name: "Bond"
    }
});
```

## master save single data
```typescript title="Master save" linenums="1"
let masterSave = await g.sys.db.gen.masterSaveGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    saveData: {
        "first_name": "Bob",
        "last_name": "Lin"
    }
});
```

## master save multiple data
```typescript title="Master save" linenums="1"
let masterSave = await g.sys.db.gen.masterSaveGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    saveData: [
        {
            "first_name": "Bob",
            "last_name": "Lin"
        },
        {
            "first_name": "Bob",
            "last_name": "Lin"
        }
    ]
});
```

## with header
```typescript title="Master save with header" linenums="1"
let masterSave = await g.sys.db.gen.masterSaveGen({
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

## multiple database entry
```typescript title="Master save with multy data[with help of schema configuration]" linenums="1"
let masterSave = await g.sys.db.gen.masterSaveGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    saveData: {
        "city_name": "Wembley", //city_name save in mysql database
        "state_id": {
            "state_name": "London", //state_name save in maria database
            "country_id": {
                "country_name":"UK" //country_name save in postGreSql database
            }
        }
    },
    headers: {
        "x-am-response-case": "capitalCase"
    }
});
```

## multiple database multiple entry entry
```typescript title="Master save with multy data[with help of schema configuration]" linenums="1"
let masterSave = await g.sys.db.gen.masterSaveGen({
    instance: "mysql_8",
    database: "inventory",
    collection: "customers",
    saveData: [{
        "city_name": "Wembley",
        "state_id": {
            "state_name": "London",
            "country_id": 302
        }
    },
    {
        "city_name": "Buffalo",
        "state_id": {
            "state_name": "Chicago",
            "country_id": 303
        }
    }],
    headers: {
        "x-am-response-case": "capitalCase"
    }
});
```

## Multi-tenant
--8<-- "docs/v1/common/commonText.md:multiTenantExample"

```typescript title="Master save a customer of the tenant acme" linenums="1"
let masterSave = await g.sys.db.gen.masterSaveGen({
    --8<-- "docs/v1/common/commonText.md:insColDbMultiTenant"
    saveData: {
        "first_name": "Bob",
        "last_name": "Lin"
    }
});
```

<!-- --8<-- [end:body] -->

## Related

- [Master save generated API](/v1/docs/apis-all/generated-apis/auto-generated-master-save-api.html) · [Schema API from code](/v1/examples/sys/db/masterSave.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
