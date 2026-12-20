---
title: YAML Response Example
description: Example of using g.res.contentType = YAML to respond in YAML format within API Maker.
keywords: yaml, response, example, g.res, code example, API Maker
---

<!-- --8<-- [start:body] -->


### YAML

```typescript title="Content type YAML" linenums="1"
g.res.contentType = T.EContentType.YAML;
return "Hello world from the API Maker.";
```

Response
```yaml
success: true
statusCode: 200
data: Hello world from the API Maker.
```

<!-- --8<-- [end:body] -->

## Related

- [The global object g](/v1/docs/pre-defined-terms/global-object-g.html) · [Custom APIs](/v1/docs/apis-all/custom-apis/user-created-custom-api.html)
