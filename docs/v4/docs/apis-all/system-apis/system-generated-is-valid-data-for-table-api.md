---
title: Is Valid Data for Table API
description: Check data against a table's schema without saving it with the is valid data for table system API of API Maker - the same checks as a save or an update.
keywords: validate data, dry run, schema validation, isValidDataForTable, API Maker system API
---

# Is valid data for table

Runs the [schema](/v4/docs/schema/schema.html) of a table on some data without writing anything, and answers the list of errors a save (or an update) would have refused it with. Empty list : the data is fine.

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--post">POST</span> |
| URL | `/api/system-api/admin/is-valid-data-for-table` : `admin` is the user path of your account |
| Body | `{ instance, database, collection | table, data, sendingTo? }` or an array of them |
| Answer | `data` : an array of errors (empty when valid), or an array of arrays |
| From code | [`g.sys.system.isValidDataForTable`](#from-code) |

</div>

## The call

```json title="Body"
{
    "instance": "mongodb", "database": "shop", "collection": "products",
    "data": { "name": "M", "currency": "EUR", "price_cents": -5, "contact_email": "x@example.com" }
}
```

```json title="Answer"
{
    "success": true,
    "statusCode": 200,
    "data": [
        { "type": "schemaKeyNotFound", "field": "contact_email", "message": "Property not found in schema for key 'contact_email'.", "code": 400 },
        { "type": "minLength", "field": "name", "message": "Property 'name' should have minimum length of '2'.", "code": 400 },
        { "type": "enumValidation", "field": "currency", "message": "Property 'currency' should have any value from [IN, US, GB].", "code": 400 },
        { "type": "min", "field": "price_cents", "message": "Please provide minimum '0' for 'price_cents' field.", "code": 400 }
    ]
}
```

| Key | Meaning |
|---|---|
| `instance`, `database`, `collection` or `table` | The table whose schema is used. A table without a schema is refused. |
| `data` | One object, or an array of objects : then the answer is an array of error lists, one per object. |
| `sendingTo` | `SAVE` (default) : `required` fields must be there. `UPDATE` : only the fields present are checked, the way update by id checks them. |

- The call is `success: true` even when the data is not : the errors are the answer, not a failure of the call.
- An array of bodies checks several tables in one call.

## From code

=== "TypeScript"

    ```typescript
    const errors = await g.sys.system.isValidDataForTable({ instance: 'mongodb', database: 'shop', collection: 'products', data: g.req.body, sendingTo: 'SAVE' });
    if (errors.length) { g.res.statusCode = T.EStatusCode.BAD_REQUEST; return errors; }
    ```

=== "Python"

    ```python
    errors = await g.sys.system.is_valid_data_for_table('mongodb', 'shop', 'products', data=g.req.body, sending_to='SAVE')
    if errors:
        g.res.status_code = 400
        return errors
    ```

=== "PHP"

    ```php
    $errors = $g->sys->system->isValidDataForTable('mongodb', 'shop', 'products', data: $g->req->body, sendingTo: 'SAVE');
    if ($errors) {
        $g->res->statusCode = 400;
        return $errors;
    }
    ```

=== "C#"

    ```csharp
    var errors = await g.Sys.System.IsValidDataForTable(new IsValidDataForTable("mongodb", "shop", "products") { Data = g.Req.Body.DeepClone(), SendingTo = "SAVE" });
    if (errors.Count > 0)
    {
        g.Res.StatusCode = 400;
        return errors;
    }
    ```

=== "Go"

    ```go
    errors, err := g.Sys.System.IsValidDataForTable(am.IsValidDataForTable{Instance: "mongodb", Database: "shop", Collection: "products", Data: g.Req.Body(), SendingTo: "SAVE"})
    if err != nil {
    	return nil, err
    }
    if len(errors) > 0 {
    	g.Res.SetStatusCode(400)
    	return errors, nil
    }
    ```

=== "Rust"

    ```rust
    let errors = g.sys.system.is_valid_data_for_table(IsValidDataForTable::new("mongodb", "shop", "products").data(g.req.body().clone()).sending_to("SAVE"))?;
    if !errors.is_empty() {
        g.res.set_status_code(400);
        return Ok(json!(errors));
    }
    ```

=== "Java"

    ```java
    List<ResponseError> errors = g.sys.system.isValidDataForTable(new IsValidDataForTable("mongodb", "shop", "products").data(g.req.getBody()).sendingTo("SAVE"));
    if (!errors.isEmpty()) {
        g.res.setStatusCode(400);
        return errors;
    }
    ```

=== "Kotlin"

    ```kotlin
    val errors = g.sys.system.isValidDataForTable(IsValidDataForTable("mongodb", "shop", "products").data(g.req.body).sendingTo("SAVE"))
    if (errors.isNotEmpty()) {
        g.res.statusCode = 400
        return errors
    }
    ```

- Useful for a wizard which validates each step before the final save, or for an import which reports every bad row before writing any.

A table without a schema answers `400` : `Unable to find schema for …`.

--8<-- "docs/v4/common/commonText.md:sysFooter"
