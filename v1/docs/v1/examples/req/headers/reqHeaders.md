---
title: Request Headers Example
description: Discover how to access request headers using g.req.headers in API Maker with a clear example.
keywords: request, headers, example, g.req, code example, API Maker
---

<!-- --8<-- [start:body] -->


To get the value of requested headers, use `g.req.headers`. 

```ts
const req_headers = g.req.headers;
```

The [tenant header](/v1/docs/apis-all/header/requestHeader.html#x-am-tenant-username) of a request of a tenant of a [multi-tenant](/v1/docs/features/multi-tenant.html) instance. `g.req.params.tenantUsername` holds the tenant too, also when the request named it in the path (`crm::acme`).

```ts
const tenantUsername = g.req.headers['x-am-tenant-username']; // 'acme'
```

<!-- --8<-- [end:body] -->

## Related

- [The global object g](/v1/docs/pre-defined-terms/global-object-g.html) · [Custom APIs](/v1/docs/apis-all/custom-apis/user-created-custom-api.html)
