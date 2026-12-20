---
title: Reset System APIs Cache Example
description: Demonstrates resetting cache for system APIs with API Maker system examples.
keywords: reset, system, apis, cache, example, g.sys.cache.resetCacheSystemApis, reset system API cache from code, code example, API Maker
---

<!-- --8<-- [start:body] -->

`g.sys.cache.resetCacheSystemApis` calls the [reset system API cache system API](/v1/docs/apis-all/system-apis/system-generated-reset-redis-cache-system-api.html) from your code.


### Reset cache of system API

Reset cache of system API using global object 'g'.
```ts linenums="1"
await g.sys.cache.resetCacheSystemApis("SYSTEM_API_NAME");
```

### Multi-tenant
- The cache of a system API called for one tenant of a [multi-tenant](/v1/docs/features/multi-tenant.html) instance, with the [x-am-tenant-username](/v1/docs/apis-all/header/requestHeader.html#x-am-tenant-username) header. Without a tenant, the cache of every tenant is reset too.

```ts linenums="1"
await g.sys.cache.resetCacheSystemApis({ name: "SYSTEM_API_NAME", tenantUsername: "acme" });
```

<!-- --8<-- [end:body] -->

## Related

- [Reset system api cache system API](/v1/docs/apis-all/system-apis/system-generated-reset-redis-cache-system-api.html) · [Automatic caching](/v1/docs/features/automatic-caching.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
