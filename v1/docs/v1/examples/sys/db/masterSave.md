---
title: Master Save/Update
description: Perform save or update operations on single or multiple records with master-level control using API Maker.
keywords: master, save, update, g.sys.db.masterSave, master save from code, code example, API Maker
canonical: https://docs.apimaker.dev/v4/examples/sys/db/masterSave.html
---

<!-- --8<-- [start:body] -->

`g.sys.db.masterSave` calls the [master save schema API](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-master-save-api.html) of any table from your code, with the same headers and query parameters as over HTTP. It returns the data, or the whole envelope when `true` is passed as the second argument.


## master save single data
```typescript title="Master save" linenums="1"
let masterSave = await g.sys.db.masterSave({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    saveData: {
        "first_name": "Bob",
        "last_name": "Lin"
    }
});
```

## master save multiple data
```typescript title="Master save" linenums="1"
let masterSave = await g.sys.db.masterSave({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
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
let masterSave = await g.sys.db.masterSave({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    saveData: {
        "first_name": "Bob",
        "last_name": "Lin"
    },
    --8<-- "docs/v1/common/commonText.md:headerShort"
});
```

## multiple database entry
```typescript title="Master save with multy data[with help of schema configuration]" linenums="1"
let masterSave = await g.sys.db.masterSave({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    saveData: {
        "city_name": "Wembley", //city_name save in mysql database
        "state_id": {
            "state_name": "London", //state_name save in maria database
            "country_id": {
                "country_name":"UK" //country_name save in postGreSql database
            }
        }
    },
    --8<-- "docs/v1/common/commonText.md:headerShort"
});
```

## multiple database multiple entry
```typescript title="Master save with multy data[with help of schema configuration]" linenums="1"
let masterSave = await g.sys.db.masterSave({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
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
    --8<-- "docs/v1/common/commonText.md:headerShort"
});
```

## Structure
```typescript title="Master save" linenums="1"
let masterSave = await g.sys.db.masterSave({
    --8<-- "docs/v1/common/commonText.md:insColDbStructure"
    saveData: {
        "COLUMN_NAME": "VALUE",
        "COLUMN_NAME2": "VALUE",
    },
    --8<-- "docs/v1/common/commonText.md:headerAll"
});
```

## Multi-tenant
--8<-- "docs/v1/common/commonText.md:multiTenantExample"

```typescript title="Master save a customer of the tenant acme" linenums="1"
let masterSave = await g.sys.db.masterSave({
    --8<-- "docs/v1/common/commonText.md:insColDbMultiTenant"
    saveData: {
        "first_name": "Bob",
        "last_name": "Lin"
    }
});
```

<!-- --8<-- [end:body] -->

## Related

- [Master save API](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-master-save-api.html) · [Generated API from code](/v1/examples/sys/db/gen/masterSaveGen.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
