---
title: Response Error Example
description: See how to return structured errors in API Maker using g.res.errors, including statusCode and error format.
keywords: response, error, example, g.res, code example, API Maker
---

<!-- --8<-- [start:body] -->


### Set errors in the response.


```ts linenums="1"
g.res.errors = [{ code: 400, message: "Error message here." }];
```

Response
```json
{
    "success": false,
    "statusCode": 400,
    "errors": [
        {
            "code": 400,
            "message": "Error message here."
        }
    ],
    "warnings": []
}
```

<!-- --8<-- [end:body] -->

## Related

- [The global object g](/v1/docs/pre-defined-terms/global-object-g.html) · [Custom APIs](/v1/docs/apis-all/custom-apis/user-created-custom-api.html)
