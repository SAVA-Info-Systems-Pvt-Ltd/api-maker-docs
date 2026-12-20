---
title: Response Output Example
description: Learn to customize API outputs using g.res.output in API Maker, including success messages and data wrapping.
keywords: response, output, example, g.res, code example, API Maker
---

<!-- --8<-- [start:body] -->


### Set response output.

```ts linenums="1"
g.res.output = {'hello':'world'};
```

Response
```json
{
    "success": true,
    "statusCode": 200,
    "data": {
        "hello": "world"
    }
}
```

<!-- --8<-- [end:body] -->

## Related

- [The global object g](/v1/docs/pre-defined-terms/global-object-g.html) · [Custom APIs](/v1/docs/apis-all/custom-apis/user-created-custom-api.html)
