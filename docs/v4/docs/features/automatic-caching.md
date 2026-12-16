---
title: Automatic Caching
description: Turn caching on for a table, a database, a custom API or a system API and API Maker answers reads from Redis and drops cached answers on every write.
keywords: automatic caching, Redis cache, enableCaching, resetCacheOnModificationOf, x-am-cache-control, reset cache, cache TTL, API Maker
---

# Automatic caching

Turn caching on and the reads of a table are answered from Redis, for every server of the cluster. API Maker knows when the table changes, because the writes go through it too, so it drops the cached answers itself : no stale reads, no code.

!!! abstract "In short"
    - Turn caching on for a table : the same read is answered from Redis, fast.
    - A write through API Maker drops the cached answers of the table : no stale data, no code.
    - Turn it on in the settings of the table : `enableCaching: true`.

--8<-- "docs/v4/common/screens/ref-cache.html"

--8<-- "docs/v4/common/diagrams/cache-flow.html"

<div class="am-facts" markdown>

| | |
|---|---|
| Turn on | `enableCaching: true` in the [collection settings](/v4/docs/settings/collectionSettings.html) or the [database settings](/v4/docs/settings/databaseSettings.html) ; in the settings of a [custom API](/v4/docs/settings/customApiSettings.html) or a [system API](/v4/docs/settings/systemApiSettings.html). |
| Key | The URL, the query, the body and the tokens of the request : two callers with different rights never share an answer, tenants never share one. |
| Lifetime | Until a write of the table, or `redisValueExpireInSeconds` (7200 by default) of the [configuration](/v4/docs/am-resources/api-maker-configurations.html). Answers longer than `maxCharsResToCache` are not cached. |
| Reset | A write through any API of the table ; the [reset cache system APIs](/v4/docs/apis-all/system-apis/system-generated-reset-redis-cache-db-api.html) ; the header `x-am-cache-control: reset_cache` on one request. |
| See it | The [Redis dashboard](/v4/docs/logs/logs-and-dashboards.html#redis) lists the keys ; the API testing page says whether an answer came from the cache. |

</div>

<!-- am-video: automatic-caching -->

## Tables

- Set it on the table, or on the database for all its tables. The setting is not per API : every read of the table is cached, every write of the table resets.
- Data changed outside API Maker is not seen : reset the table with [reset database cache](/v4/docs/apis-all/system-apis/system-generated-reset-redis-cache-db-api.html) from the job which changed it, or send `x-am-cache-control: reset_cache` with the next read.
- Cached answers run no hook : a pre hook which scopes rows to the caller still holds, because the caller is part of the key.

## Custom APIs

```typescript title="Basic Info"
enableCaching: true,
resetCacheOnModificationOf: [ 'DB:mongodb:shop:products', 'DB:mongodb:shop:categories' ],
```

- The answer of the API is cached per body, query and caller. `resetCacheOnModificationOf` names what drops it : a table (`DB:instance:database:table`) written through API Maker, or a custom API (`CA:name`) that is called.
- Without the list, reset it yourself with [reset custom API cache](/v4/docs/apis-all/system-apis/system-generated-reset-redis-cache-custom-api.html).

## System APIs

- `enableCaching: true` in the settings of the system API ; reset with [reset system API cache](/v4/docs/apis-all/system-apis/system-generated-reset-redis-cache-system-api.html).

## Per request

| Header | Effect |
|---|---|
| `x-am-cache-control: no_action` | The default : the answer comes from the cache when it is there, else it is kept there. |
| `x-am-cache-control: reset_cache` | Drop the cached answers of the API, then answer from the database and cache that. |

## Related

- [Request headers](/v4/docs/apis-all/header/requestHeader.html#x-am-cache-control) · [Redis dashboard](/v4/docs/logs/logs-and-dashboards.html#redis) · [Multi-tenant caching](/v4/docs/features/multi-tenant.html#caching)
