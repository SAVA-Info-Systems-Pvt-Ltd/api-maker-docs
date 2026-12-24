---
title: Save Single/Multiple
description: Insert one or more records into a collection using API Maker's g.sys.db.save method.
keywords: save, single, multiple, g.sys.db.saveSingleOrMultiple, save single or multiple from code, code example, API Maker
canonical: https://docs.apimaker.dev/v4/examples/sys/db/saveSingleOrMultiple.html
---

<!-- --8<-- [start:body] -->

`g.sys.db.saveSingleOrMultiple` calls the [save single or multiple schema API](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-save-single-or-multiple-api.html) of any table from your code, with the same headers and query parameters as over HTTP. It returns the data, or the whole envelope when `true` is passed as the second argument.


## Save single or multiple

```typescript title="Save single/multiple" linenums="1"
let saveSingleOrMultiple = await g.sys.db.saveSingleOrMultiple({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    saveData: {
        "first_name": "Bob",
        "last_name": "Lin"
    }
});
```

## Save single or multiple with multiple data

```typescript title="Save single/multiple" linenums="1"
let saveSingleOrMultiple = await g.sys.db.saveSingleOrMultiple({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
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
let saveSingleOrMultiple = await g.sys.db.saveSingleOrMultiple({
    --8<-- "docs/v1/common/commonText.md:insColDbReal"
    saveData: {
        "first_name": "Bob",
        "last_name": "Lin"
    },
    --8<-- "docs/v1/common/commonText.md:headerShort"
});
```

## Structure

```typescript title="Save single/multiple structure" linenums="1"
let saveSingleOrMultiple = await g.sys.db.saveSingleOrMultiple({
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

```typescript title="Save a customer of the tenant acme" linenums="1"
let saveSingleOrMultiple = await g.sys.db.saveSingleOrMultiple({
    --8<-- "docs/v1/common/commonText.md:insColDbMultiTenant"
    saveData: {
        "first_name": "Bob",
        "last_name": "Lin"
    }
});
```

<!-- --8<-- [end:body] -->

## Related

- [Save single or multiple API](/v1/docs/apis-all/schema-apis/auto-generated-schema-based-save-single-or-multiple-api.html) · [Generated API from code](/v1/examples/sys/db/gen/saveSingleOrMultipleGen.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
