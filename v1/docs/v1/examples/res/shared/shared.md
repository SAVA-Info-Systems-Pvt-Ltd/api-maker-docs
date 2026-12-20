---
title: Shared Response Example
description: See how to use shared response structures (g.res.shared) to reuse common response formats across APIs in API Maker.
keywords: shared, response, example, g.res, code example, API Maker
---

<!-- --8<-- [start:body] -->


### Share data

`g.res.shared` is used to share data between post-hooks, pre-hooks, and code within that API.

```ts linenums="1"
g.res.shared = {'name': 'Joe'};
return g.res.shared.name;
```

Response
```json
{
    "success": true,
    "statusCode": 200,
    "data": "Joe"
}
```

<!-- --8<-- [end:body] -->

## Related

- [The global object g](/v1/docs/pre-defined-terms/global-object-g.html) · [Custom APIs](/v1/docs/apis-all/custom-apis/user-created-custom-api.html)
