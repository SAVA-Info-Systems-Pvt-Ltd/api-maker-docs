---
title: HTML Response Example
description: See a working example of returning HTML content using g.res.contentType = HTML in API Maker APIs.
keywords: html, response, example, g.res, code example, API Maker
---

<!-- --8<-- [start:body] -->


## HTML 

```typescript title="Content type HTML" linenums="1"
g.res.contentType = T.EContentType.HTML;
return "<!DOCTYPE html><html><body><h1>My First Heading </h1><p> My first paragraph.</p></body></html>";
```

Response
```html
<!DOCTYPE html><html><body><h1>My First Heading </h1><p> My first paragraph.</p></body></html>
```

<!-- --8<-- [end:body] -->

## Related

- [The global object g](/v1/docs/pre-defined-terms/global-object-g.html) · [Custom APIs](/v1/docs/apis-all/custom-apis/user-created-custom-api.html)
