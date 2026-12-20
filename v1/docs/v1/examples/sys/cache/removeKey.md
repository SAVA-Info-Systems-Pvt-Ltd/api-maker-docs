---
title: Remove Redis Key Example
description: Example showing how to remove Redis keys to manage cache effectively.
keywords: remove, redis, key, example, g.sys.cache.removeKey, remove redis key from code, code example, API Maker
---

<!-- --8<-- [start:body] -->

`g.sys.cache.removeKey` calls the [remove redis key system API](/v1/docs/apis-all/system-apis/system-generated-remove-redis-key-api.html) from your code.


### Remove redis keys

Remove redis key and its value using global object 'g'.
```ts linenums="1"
await g.sys.cache.removeKey("REDIS_KEY_NAME");
```

Remove multiple redis keys.
```ts linenums="1"
await g.sys.cache.removeKey(["REDIS_KEY_NAME", "ANOTHER_REDIS_KEY_NAME"]);
```

<!-- --8<-- [end:body] -->

## Related

- [Remove redis key system API](/v1/docs/apis-all/system-apis/system-generated-remove-redis-key-api.html) · [Automatic caching](/v1/docs/features/automatic-caching.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
