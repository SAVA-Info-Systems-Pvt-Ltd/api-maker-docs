---
title: Remove Redis Key API
description: Delete one or several of your keys from the Redis of API Maker with the remove redis key system API - sessions, captchas, temporary data.
keywords: remove redis key, delete redis key, removeKey, invalidate, API Maker system API
---

# Remove redis key

Deletes keys stored with [set redis key](/v4/docs/apis-all/system-apis/system-generated-set-redis-key-api.html). A key which is not there is skipped without an error, so the call can run again.

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--post">POST</span> |
| URL | `/api/system-api/admin/remove-redis-key` : `admin` is the user path of your account |
| Body | `{ keys }` |
| Answer | `data` : `true` |
| From code | [`g.sys.cache.removeKey`](#from-code) |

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

=== "TypeScript"

    ```typescript
    await g.sys.cache.removeKey('session:user123');
    await g.sys.cache.removeKey([ 'session:user123', 'captcha:abc' ]);
    ```

=== "Python"

    ```python
    await g.sys.cache.remove_key('session:user123')
    await g.sys.cache.remove_keys(['session:user123', 'captcha:abc'])
    ```

=== "PHP"

    ```php
    $g->sys->cache->removeKey('session:user123');
    $g->sys->cache->removeKeys(['session:user123', 'captcha:abc']);
    ```

=== "C#"

    ```csharp
    await g.Sys.Cache.RemoveKey("session:user123");
    await g.Sys.Cache.RemoveKeys(["session:user123", "captcha:abc"]);
    ```

=== "Go"

    ```go
    if _, err := g.Sys.Cache.RemoveKey("session:user123"); err != nil {
    	return nil, err
    }
    if _, err := g.Sys.Cache.RemoveKeys([]string{"session:user123", "captcha:abc"}); err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust
    g.sys.cache.remove_key("session:user123")?;
    g.sys.cache.remove_keys(&["session:user123", "captcha:abc"])?;
    ```

=== "Java"

    ```java
    g.sys.cache.removeKey("session:user123");
    g.sys.cache.removeKeys(List.of("session:user123", "captcha:abc"));
    ```

=== "Kotlin"

    ```kotlin
    g.sys.cache.removeKey("session:user123")
    g.sys.cache.removeKeys(listOf("session:user123", "captcha:abc"))
    ```

- To clear the cached answers of an API rather than your own keys, use the reset cache APIs : [database](/v4/docs/apis-all/system-apis/system-generated-reset-redis-cache-db-api.html), [custom](/v4/docs/apis-all/system-apis/system-generated-reset-redis-cache-custom-api.html), [system](/v4/docs/apis-all/system-apis/system-generated-reset-redis-cache-system-api.html).

--8<-- "docs/v4/common/commonText.md:sysFooter"
