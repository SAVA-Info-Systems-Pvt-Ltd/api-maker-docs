---
title: Remove Redis Key API
description: Delete one or several keys of your own from the Redis of API Maker with the remove redis key system API - sessions, captchas, temporary data - a missing key is not an error.
keywords: remove redis key, delete redis key, removeKey, invalidate, API Maker system API
---

# Remove redis key

Deletes keys stored with [set redis key](/v1/docs/apis-all/system-apis/system-generated-set-redis-key-api.html). A key which is not there is skipped without an error, so the call can run again.

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--post">POST</span> |
| URL | `/api/system-api/admin/remove-redis-key` : `admin` is the user path of your account |
| Body | `{ keys }` |
| Answer | `data` : `true` |
| From code | [`g.sys.cache.removeKey`](/v1/examples/sys/cache/removeKey.html) |

</div>

## The call

```json title="Body : one key"
{ "keys": [ "session:user123" ] }
```

```json title="Body : several keys"
{ "keys": [ "session:user123", "captcha:abc" ] }
```

```json title="Answer"
{ "success": true, "statusCode": 200, "data": true }
```

- No wildcards, on purpose : a pattern could delete the cache of the APIs. Name the keys.

## From code

```typescript
await g.sys.cache.removeKey('session:user123');
await g.sys.cache.removeKey([ 'session:user123', 'captcha:abc' ]);
```

- To clear the cached answers of an API rather than your own keys, use the reset cache APIs : [database](/v1/docs/apis-all/system-apis/system-generated-reset-redis-cache-db-api.html), [custom](/v1/docs/apis-all/system-apis/system-generated-reset-redis-cache-custom-api.html), [system](/v1/docs/apis-all/system-apis/system-generated-reset-redis-cache-system-api.html), [third party](/v1/docs/apis-all/system-apis/system-generated-reset-redis-cache-third-party-api.html).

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
