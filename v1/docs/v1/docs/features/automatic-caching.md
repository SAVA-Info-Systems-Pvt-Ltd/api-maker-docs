---
title: Automatic Caching
description: Turn caching on for a table, a database, a custom API or a system API and API Maker answers the reads from Redis, drops the cached answers on every write through it, and lets you reset them from code or per request.
keywords: automatic caching, Redis cache, enableCaching, resetCacheOnModificationOf, x-am-cache-control, reset cache, cache TTL, API Maker
---

# Automatic caching

Turn caching on and the reads of a table are answered from Redis, for every server of the cluster. API Maker knows when the table changes, because the writes go through it too, so it drops the cached answers itself : no stale reads, no code.

--8<-- "docs/v1/common/diagrams/cache-flow.html"

<div class="am-facts" markdown>

| | |
|---|---|
| Turn on | `enableCaching: true` in the [collection settings](/v1/docs/settings/collectionSettings.html) or the [database settings](/v1/docs/settings/databaseSettings.html) ; in the settings of a [custom API](/v1/docs/settings/customApiSettings.html) or a [system API](/v1/docs/settings/systemApiSettings.html). |
| Key | The URL, the query, the body and the tokens of the request : two callers with different rights never share an answer, tenants never share one. |
| Lifetime | Until a write of the table, or `redisValueExpireInSeconds` (7200 by default) of the [configuration](/v1/docs/am-resources/api-maker-configurations.html). Answers longer than `maxCharsResToCache` are not cached. |
| Reset | A write through any API of the table ; the [reset cache system APIs](/v1/docs/apis-all/system-apis/system-generated-reset-redis-cache-db-api.html) ; the header `x-am-cache-control: reset_cache` on one request. |
| See it | The [Redis dashboard](/v1/docs/dashboard/redis-dashboard.html) lists the keys ; the API testing page says whether an answer came from the cache. |

</div>

## Tables

- Set it on the table, or on the database for all its tables. The setting is not per API : every read of the table is cached, every write of the table resets.
- Data changed outside API Maker is not seen : reset the table with [reset database cache](/v1/docs/apis-all/system-apis/system-generated-reset-redis-cache-db-api.html) from the job which changed it, or send `x-am-cache-control: reset_cache` with the next read.
- Cached answers run no hook : a pre hook which scopes rows to the caller still holds, because the caller is part of the key.

## Custom APIs

```typescript title="Basic Info"
enableCaching: true,
resetCacheOnModificationOf: [ 'DB:mongodb:shop:products', 'DB:mongodb:shop:categories' ],
```

- The answer of the API is cached per body, query and caller. `resetCacheOnModificationOf` names the tables (`DB:instance:database:table`), custom APIs (`CA:name`) and bundle versions (`TP:bundle:version`) whose writes drop it.
- Without the list, reset it yourself with [reset custom API cache](/v1/docs/apis-all/system-apis/system-generated-reset-redis-cache-custom-api.html).

## System APIs

- `enableCaching: true` in the settings of the system API ; reset with [reset system API cache](/v1/docs/apis-all/system-apis/system-generated-reset-redis-cache-system-api.html).

## Per request

| Header | Effect |
|---|---|
| `x-am-cache-control: no_action` | Answer without reading or writing the cache. |
| `x-am-cache-control: reset_cache` | Drop the cached answers of the API, then answer from the database and cache that. |

## Related

- [Request headers](/v1/docs/apis-all/header/requestHeader.html#x-am-cache-control) · [Redis dashboard](/v1/docs/dashboard/redis-dashboard.html) · [Multi-tenant caching](/v1/docs/features/multi-tenant.html#caching)
