---
title: Get Redis Key Example
description: Example of accessing and managing Redis keys for caching with API Maker.
keywords: get, redis, key, example, g.sys.cache.getKey, get redis key from code, code example, API Maker
---

<!-- --8<-- [start:body] -->

`g.sys.cache.getKey` calls the [get redis key system API](/v1/docs/apis-all/system-apis/system-generated-get-redis-key-api.html) from your code.


### Get redis keys

Get redis key using global object 'g'.

- Get single redis key value.

```ts linenums="1"
await g.sys.cache.getKey("REDIS_KEY_NAME");
```

- Get multiple redis keys values.

```ts linenums="1"
await g.sys.cache.getKey(["REDIS_KEY_NAME", "ANOTHER_REDIS_KEY_NAME"]);
```

<!-- --8<-- [end:body] -->

## Related

- [Get redis key system API](/v1/docs/apis-all/system-apis/system-generated-get-redis-key-api.html) · [Automatic caching](/v1/docs/features/automatic-caching.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
