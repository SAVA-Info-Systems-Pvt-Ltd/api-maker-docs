---
title: Reset Third Party API Cache API
description: Drop the cached answers of the APIs of an installed third party bundle version with the reset third party API cache system API of API Maker.
keywords: reset cache, third party API cache, resetCacheThirdPartyApis, API Maker system API
---

# Reset third party API cache

Drops the cached answers of the APIs of a version of an installed [third party bundle](/v1/docs/apis-all/thirdParty-apis/installed-third-party-api.html) (deprecated feature).

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--post">POST</span> |
| URL | `/api/system-api/admin/reset-redis-cache-third-party-apis` : `admin` is the user path of your account |
| Body | `{ apiBundleName, apiVersionName?, tenantUsername? }` |
| Answer | `data` : the number of cache entries removed |
| From code | [`g.sys.cache.resetCacheThirdPartyApis`](/v1/examples/sys/cache/resetCacheThirdPartyApis.html) |

</div>

## The call

```json title="Body"
{ "apiBundleName": "bundle_name", "apiVersionName": "api_version_name" }
```

```json title="Body : one tenant"
{ "apiBundleName": "bundle_name", "apiVersionName": "api_version_name", "tenantUsername": "acme" }
```

```json title="Answer"
{ "success": true, "statusCode": 200, "data": 2 }
```

## From code

```typescript
await g.sys.cache.resetCacheThirdPartyApis({ apiBundleName: 'bundle_name', apiVersionName: 'api_version_name' });
```

## Access and settings

- Over HTTP, a system API answers once its [settings](/v1/docs/settings/systemApiSettings.html) give it `apiAccessType: TOKEN_ACCESS` (the token of an API user whose [group](/v1/docs/apis-security/api-group-permission.html) grants this system API, in `x-am-authorization`) or `IS_PUBLIC`. Without settings it is `NO_ACCESS` : your code calls it through `g.sys`, the admin panel tests it, and an HTTP call is refused. 
- The settings can also cache the answer or require person tokens (`authProviders`) ; [pre and post hooks](/v1/docs/apis-all/hooks/preHook-api.html) run around it like around any API.
- The [request headers](/v1/docs/apis-all/header/requestHeader.html) apply : `x-am-response-case`, `x-am-content-type-response`, `x-am-internationalization`, `x-am-tenant-username`…

## Errors

| Code | When |
|---|---|
| `400` | The body is wrong : the message names the missing or invalid key. |
| `401` | No valid API user token, or the API is `NO_ACCESS` : `You are not authorized to access this API.` |
| `403` | No group grants this system API. |

## Related

- [All APIs at a glance](/v1/docs/apis-all/overview.html) · [Response format](/v1/docs/apis-all/response-format.html) · [System API settings](/v1/docs/settings/systemApiSettings.html) · [System APIs from code](/v1/examples/sys/system/system.html)
