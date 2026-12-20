---
title: JSON Response Example
description: View how g.res.contentType = JSON structures your APIs’ JSON response in API Maker with status codes, data, errors, and warnings.
keywords: json, response, example, g.res, code example, API Maker
---

<!-- --8<-- [start:body] -->


## JSON 

```typescript title="Content type JSON" linenums="1"
g.res.contentType = T.EContentType.JSON;
g.res.errors = [{ code: 401, message: "This is error" }];
g.res.statusCode = 555;
return "World";
```

Response
```json
{
    "success": false,
    "statusCode": 555,
    "data": "World",
    "errors": [
        {
            "code": 401,
            "message": "This is error"
        }
    ],
    "warnings": []
}
```

<!-- --8<-- [end:body] -->

## Related

- [The global object g](/v1/docs/pre-defined-terms/global-object-g.html) · [Custom APIs](/v1/docs/apis-all/custom-apis/user-created-custom-api.html)
