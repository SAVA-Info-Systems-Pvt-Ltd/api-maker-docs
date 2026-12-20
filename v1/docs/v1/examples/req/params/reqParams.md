---
title: Request Params Example
description: Learn how to access URL parameters using g.req.params in API Maker with a clear example.
keywords: request, params, example, g.req, code example, API Maker
---

<!-- --8<-- [start:body] -->


To get the value of requested params, use `g.req.params`. 

```ts
const req_params = g.req.params;
```

The tenant of the request, for a [multi-tenant](/v1/docs/features/multi-tenant.html) instance: named with the [x-am-tenant-username](/v1/docs/apis-all/header/requestHeader.html#x-am-tenant-username) header, or in the path of an API of the instance (`crm::acme`).

```ts
const tenantUsername = g.req.params.tenantUsername; // 'acme', undefined without a tenant
```

<!-- --8<-- [end:body] -->

## Related

- [The global object g](/v1/docs/pre-defined-terms/global-object-g.html) · [Custom APIs](/v1/docs/apis-all/custom-apis/user-created-custom-api.html)
