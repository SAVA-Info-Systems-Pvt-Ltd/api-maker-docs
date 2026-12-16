---
title: Is Valid Data for Custom API
description: Check a body or query params against the request schema of a custom API without calling it, with the is valid data for custom API system API of API Maker.
keywords: validate request, reqBodySchema, reqQueryParametersSchema, custom API validation, API Maker system API
---

# Is valid data for custom API

Runs the `reqBodySchema` or `reqQueryParametersSchema` of a [custom API](/v4/docs/apis-all/custom-apis/user-created-custom-api.html) on some data and answers the errors the API would refuse it with, without running the API.

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--post">POST</span> |
| URL | `/api/system-api/admin/is-valid-data-for-custom-api` : `admin` is the user path of your account |
| Body | `{ name, type, data }` or an array of them |
| Answer | `data` : an array of errors (empty when valid), or an array of arrays |
| From code | [`g.sys.system.isValidDataForCustomAPI`](#from-code) |

</div>

## The custom API settings

```typescript title="Basic info of the custom API" linenums="1"
let customApi: T.ICustomApiSettingsTypes = {
    name: 'Create Customer', path: '/customers', requestMethod: T.ERequestMethod.POST, errorList: [],
    reqBodySchema: {
        first_name: { __type: T.EType.string, validations: { required: true } },
        phone: { __type: T.EType.number, validations: { required: true, min: 5, max: 999 } },
    },
};
```

## The call

```json title="Body"
{ "name": "Create Customer", "type": "BODY", "data": { "phone": 3 } }
```

```json title="Answer"
{
    "success": true,
    "statusCode": 200,
    "data": [
        { "type": "required", "field": "first_name", "message": "Please provide valid 'first_name' field with type 'string'.", "code": 400 },
        { "type": "min", "field": "phone", "message": "Please provide minimum '5' for 'phone' field.", "code": 400 }
    ]
}
```

| Key | Meaning |
|---|---|
| `name` | The name of the custom API. |
| `type` | `BODY` for `reqBodySchema`, `QUERY_PARAMS` for `reqQueryParametersSchema`. |
| `data` | The body or the query params to check. |

## From code

=== "TypeScript"

    ```typescript
    const draft = g.req.body;
    const errors = await g.sys.system.isValidDataForCustomAPI({ name: 'Create Customer', type: T.ECustomAPIDataValidationType.BODY, data: draft });
    ```

=== "Python"

    ```python
    draft = g.req.body
    errors = await g.sys.system.is_valid_data_for_custom_api('Create Customer', type='BODY', data=draft)
    ```

=== "PHP"

    ```php
    $draft = $g->req->body;
    $errors = $g->sys->system->isValidDataForCustomAPI('Create Customer', type: 'BODY', data: $draft);
    ```

=== "C#"

    ```csharp
    var draft = g.Req.Body;
    var errors = await g.Sys.System.IsValidDataForCustomAPI(new IsValidDataForCustomAPI("Create Customer") { Type = "BODY", Data = draft.DeepClone() });
    ```

=== "Go"

    ```go
    draft := g.Req.Body()
    errors, err := g.Sys.System.IsValidDataForCustomAPI(am.IsValidDataForCustomAPI{Name: "Create Customer", Type: "BODY", Data: draft})
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust
    let draft = g.req.body().clone();
    let errors = g.sys.system.is_valid_data_for_custom_api(IsValidDataForCustomAPI::new("Create Customer").type_("BODY").data(draft))?;
    ```

=== "Java"

    ```java
    JsonObject draft = g.req.getBody();
    List<ResponseError> errors = g.sys.system.isValidDataForCustomAPI(new IsValidDataForCustomAPI("Create Customer").type("BODY").data(draft));
    ```

=== "Kotlin"

    ```kotlin
    val draft = g.req.body
    val errors = g.sys.system.isValidDataForCustomAPI(IsValidDataForCustomAPI("Create Customer").type("BODY").data(draft))
    ```

An unknown custom API answers `400` : `Unable to find custom API with name …`.

--8<-- "docs/v4/common/commonText.md:sysFooter"
