---
title: Reset Third Party API Cache Example
description: See how to reset caches for integrated third-party APIs with API Maker examples.
keywords: reset, third, party, api, cache, example, g.sys.cache.resetCacheThirdPartyApis, reset third party API cache from code, code example, API Maker
---

<!-- --8<-- [start:body] -->

`g.sys.cache.resetCacheThirdPartyApis` calls the [reset third party API cache system API](/v1/docs/apis-all/system-apis/system-generated-reset-redis-cache-third-party-api.html) from your code.


### Reset cache of Third party APIs 

Reset Third party API cache using global object 'g'.

```ts linenums="1"
await g.sys.cache.resetCacheThirdPartyApis({
    "apiBundleName": "bundle_name",
    "apiVersionName": "api_version_name"
});
```

### Multi-tenant
- The cache of the third party APIs called for one tenant of a [multi-tenant](/v1/docs/features/multi-tenant.html) instance, with the [x-am-tenant-username](/v1/docs/apis-all/header/requestHeader.html#x-am-tenant-username) header. Without a tenant, the cache of every tenant is reset too.

```ts linenums="1"
await g.sys.cache.resetCacheThirdPartyApis({
    "apiBundleName": "bundle_name",
    "apiVersionName": "api_version_name",
    "tenantUsername": "acme"
});
```

<!-- --8<-- [end:body] -->

## Related

- [Reset third party api cache system API](/v1/docs/apis-all/system-apis/system-generated-reset-redis-cache-third-party-api.html) · [Automatic caching](/v1/docs/features/automatic-caching.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
