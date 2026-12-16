---
title: Get Redis Key API
description: Read one or several of your keys from the Redis of API Maker with the get redis key system API - values set with set redis key, in your account's namespace.
keywords: get redis key, Redis cache, getKey, key value store, API Maker system API
---

# Get redis key

Reads values you stored with [set redis key](/v4/docs/apis-all/system-apis/system-generated-set-redis-key-api.html) from the external Redis of API Maker (the one which also holds the cache of the APIs). Keys are kept in a namespace of the account, so two accounts never see each other's keys.

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--post">POST</span> |
| URL | `/api/system-api/admin/get-redis-key` : `admin` is the user path of your account |
| Body | `{ keys }` |
| Answer | `data` : the value (a string, `null` when the key is not there), or an array of values |
| From code | [`g.sys.cache.getKey`](#from-code) |

</div>

## The call

```json title="Body : one key"
{ "keys": "session:user123" }
```

```json title="Answer"
{ "success": true, "statusCode": 200, "data": "{\"cart\":3}" }
```

```json title="Body : several keys"
{ "keys": [ "session:user123", "captcha:abc" ] }
```

```json title="Answer"
{ "success": true, "statusCode": 200, "data": [ "{\"cart\":3}", null ] }
```

- Values are strings : `JSON.parse` what you stored as JSON.

## From code

=== "TypeScript"

    ```typescript
    const raw = await g.sys.cache.getKey('session:user123');
    const session = raw ? JSON.parse(raw) : null;
    ```

=== "Python"

    ```python
    import json

    raw = await g.sys.cache.get_key('session:user123')
    session = json.loads(raw) if raw else None
    ```

=== "PHP"

    ```php
    $raw = $g->sys->cache->getKey('session:user123');
    $session = $raw !== null ? json_decode($raw) : null;
    ```

=== "C#"

    ```csharp
    var raw = await g.Sys.Cache.GetKey("session:user123");
    var session = raw is null ? null : JsonNode.Parse(raw);
    ```

=== "Go"

    ```go
    import "encoding/json"

    raw, err := g.Sys.Cache.GetKey("session:user123") // nil when the key is not there
    if err != nil {
    	return nil, err
    }
    var session any
    if raw != nil {
    	if err := json.Unmarshal([]byte(*raw), &session); err != nil {
    		return nil, err
    	}
    }
    ```

=== "Rust"

    ```rust
    let raw = g.sys.cache.get_key("session:user123")?;
    let session: Option<Value> = raw.map(|text| serde_json::from_str(&text)).transpose()?;
    ```

=== "Java"

    ```java
    String raw = g.sys.cache.getKey("session:user123");
    Object session = raw == null ? null : Json.parse(raw);
    ```

=== "Kotlin"

    ```kotlin
    val raw = g.sys.cache.getKey("session:user123")
    val session = raw?.let { Json.parse(it) }
    ```

### Several keys at once

- Get multiple redis keys values.

=== "TypeScript"

    ```typescript linenums="1"
    await g.sys.cache.getKey(["REDIS_KEY_NAME", "ANOTHER_REDIS_KEY_NAME"]);
    ```

=== "Python"

    ```python linenums="1"
    await g.sys.cache.get_keys(['REDIS_KEY_NAME', 'ANOTHER_REDIS_KEY_NAME'])
    ```

=== "PHP"

    ```php linenums="1"
    $g->sys->cache->getKeys(['REDIS_KEY_NAME', 'ANOTHER_REDIS_KEY_NAME']);
    ```

=== "C#"

    ```csharp linenums="1"
    await g.Sys.Cache.GetKeys(["REDIS_KEY_NAME", "ANOTHER_REDIS_KEY_NAME"]);
    ```

=== "Go"

    ```go linenums="1"
    if _, err := g.Sys.Cache.GetKeys([]string{"REDIS_KEY_NAME", "ANOTHER_REDIS_KEY_NAME"}); err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust linenums="1"
    g.sys.cache.get_keys(&["REDIS_KEY_NAME", "ANOTHER_REDIS_KEY_NAME"])?;
    ```

=== "Java"

    ```java linenums="1"
    g.sys.cache.getKeys(List.of("REDIS_KEY_NAME", "ANOTHER_REDIS_KEY_NAME"));
    ```

=== "Kotlin"

    ```kotlin linenums="1"
    g.sys.cache.getKeys(listOf("REDIS_KEY_NAME", "ANOTHER_REDIS_KEY_NAME"))
    ```

--8<-- "docs/v4/common/commonText.md:sysFooter"
