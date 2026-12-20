---
title: Response Warnings Example
description: See how to set warning messages in API responses using g.res.warnings—displaying codes and alerts in your output.
keywords: response, warnings, example, g.res, code example, API Maker
---

<!-- --8<-- [start:body] -->


### Set warnings in the response.


```ts linenums="1"
g.res.warnings = [{ code: 401, message: "This is warning!" }];
return { hello: 'v2' };
```

Response
```json
{
    "success": true,
    "statusCode": 200,
    "data": {
        "hello": "v2"
    },
    "warnings": [
        {
            "code": 401,
            "message": "This is warning!"
        }
    ]
}
```

<!-- --8<-- [end:body] -->

## Related

- [The global object g](/v1/docs/pre-defined-terms/global-object-g.html) · [Custom APIs](/v1/docs/apis-all/custom-apis/user-created-custom-api.html)
