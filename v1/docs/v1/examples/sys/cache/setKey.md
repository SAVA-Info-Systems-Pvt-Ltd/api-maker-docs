---
title: Set Redis Key Example
description: Demonstrates setting Redis keys for caching or session management in API Maker.
keywords: set, redis, key, example, g.sys.cache.setKey, set redis key from code, code example, API Maker
---

<!-- --8<-- [start:body] -->

`g.sys.cache.setKey` calls the [set redis key system API](/v1/docs/apis-all/system-apis/system-generated-set-redis-key-api.html) from your code.


### Set redis keys 

Set redis key using global object 'g'.


```ts linenums="1"
await g.sys.cache.setKey([
    {
        key: "redis_key_name",
        value: "redis_key_value",
        ttl: 1500  // This key will be available till next 1500 seconds.
    },
    {
        key: "redis_key_name",
        value: "redis_key_value"
    }
]);
```

<!-- --8<-- [end:body] -->

## Related

- [Set redis key system API](/v1/docs/apis-all/system-apis/system-generated-set-redis-key-api.html) · [Automatic caching](/v1/docs/features/automatic-caching.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
