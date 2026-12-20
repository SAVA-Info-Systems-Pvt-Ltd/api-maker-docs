---
title: Reset Custom API Cache Example
description: Example showing how to clear cache for custom APIs using API Maker.
keywords: reset, custom, api, cache, example, g.sys.cache.resetCacheCustomApis, reset custom API cache from code, code example, API Maker
---

<!-- --8<-- [start:body] -->

`g.sys.cache.resetCacheCustomApis` calls the [reset custom API cache system API](/v1/docs/apis-all/system-apis/system-generated-reset-redis-cache-custom-api.html) from your code.


### Reset cache custom API

Reset cache of the custom API using global object 'g'.
```ts linenums="1"
await g.sys.cache.resetCacheCustomApis("CUSTOM_API_NAME");
```

### Multi-tenant
- The cache of a custom API called for one tenant of a [multi-tenant](/v1/docs/features/multi-tenant.html) instance, with the [x-am-tenant-username](/v1/docs/apis-all/header/requestHeader.html#x-am-tenant-username) header. Without a tenant, the cache of every tenant is reset too.

```ts linenums="1"
await g.sys.cache.resetCacheCustomApis({ name: "CUSTOM_API_NAME", tenantUsername: "acme" });
```

<!-- --8<-- [end:body] -->

## Related

- [Reset custom api cache system API](/v1/docs/apis-all/system-apis/system-generated-reset-redis-cache-custom-api.html) · [Automatic caching](/v1/docs/features/automatic-caching.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
