---
title: Global Shared Example
description: See how to use g.shared to share data across APIs, pre/post-hooks, and custom code in API Maker—enable seamless data flow.
keywords: global, shared, example, g.shared, code example, API Maker
---

<!-- --8<-- [start:body] -->


### Shared data globally

`g.shared` is used to share data between post-hooks, pre-hooks, code, and APIs.

- If the user set a shared variable from the one API response.
```ts linenums="1"
g.shared.outPreApi = g.res.output;
```

- User can get that shared variables value in another API.
```ts linenums="1"
g.req.body = g.shared.outPreApi;
```

<!-- --8<-- [end:body] -->

## Related

- [The global object g](/v1/docs/pre-defined-terms/global-object-g.html) · [Custom APIs](/v1/docs/apis-all/custom-apis/user-created-custom-api.html)
