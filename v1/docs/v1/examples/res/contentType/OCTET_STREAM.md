---
title: Octet Stream Response Example
description: See how to stream binary data (like file downloads) using g.res.contentType = OCTET_STREAM in API Maker.
keywords: octet, stream, response, example, g.res, code example, API Maker
---

<!-- --8<-- [start:body] -->


### OCTET_STREAM

```typescript title="Content type OCTET_STREAM" linenums="1"
g.res.contentType = T.EContentType.OCTET_STREAM;
```

- It will download the image.
```typescript title="base64" linenums="1"
g.res.contentType = <any>'image/gif';
return `data:image/gif;base64,R0lGODlhAQABAIAAAP///////yH5BAEKAAEALAAAAAABAAEAAAICTAEAOwA=`
```

<!-- --8<-- [end:body] -->

## Related

- [The global object g](/v1/docs/pre-defined-terms/global-object-g.html) · [Custom APIs](/v1/docs/apis-all/custom-apis/user-created-custom-api.html)
