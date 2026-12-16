---
title: Reset System API Cache API
description: Drop the cached answers of one or several system APIs with the reset system API cache system API of API Maker, for one tenant or all of them.
keywords: reset cache, system API cache, invalidate, resetCacheSystemApis, API Maker system API
---

# Reset system API cache

Drops the cached answers of a system API whose [settings](/v4/docs/settings/systemApiSettings.html) have `enableCaching`, for example get table meta or get secret.

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--post">POST</span> |
| URL | `/api/system-api/admin/reset-redis-cache-system-apis` : `admin` is the user path of your account |
| Body | `{ name, tenantUsername? }` or an array of them |
| Answer | `data` : the number of cache entries removed |
| From code | [`g.sys.cache.resetCacheSystemApis`](#from-code) |

</div>

## The call

```json title="Body"
{ "name": "Get table meta data" }
```

```json title="Body : several, one for a tenant"
[ { "name": "Get table meta data" }, { "name": "Get secret key-keys", "tenantUsername": "acme" } ]
```

```json title="Answer"
{ "success": true, "statusCode": 200, "data": 1 }
```

- `name` is the name shown on the System API page : Encrypt data, Decrypt data, Hash data, Get token, Call external API, Execute plain query, Get secret key-keys, Get redis key-keys, Set redis key-keys, Remove redis key-keys, Reset database cache, Reset custom apis cache, Reset system apis cache, Get table meta data, Create indexes, Drop indexes, Get indexes, Emit event, Emit event WS, Is valid data for table, Is valid data for custom API, Multi tenant instance updated, Is valid connection string. An unknown name gives `-1` and a `404` in `errors`.

## From code

=== "TypeScript"

    ```typescript
    await g.sys.cache.resetCacheSystemApis('Get table meta data');
    ```

=== "Python"

    ```python
    await g.sys.cache.reset_cache_system_apis('Get table meta data')
    ```

=== "PHP"

    ```php
    $g->sys->cache->resetCacheSystemApis('Get table meta data');
    ```

=== "C#"

    ```csharp
    await g.Sys.Cache.ResetCacheSystemApis("Get table meta data");
    ```

=== "Go"

    ```go
    if _, err := g.Sys.Cache.ResetCacheSystemApis("Get table meta data"); err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust
    g.sys.cache.reset_cache_system_apis("Get table meta data")?;
    ```

=== "Java"

    ```java
    g.sys.cache.resetCacheSystemApis("Get table meta data");
    ```

=== "Kotlin"

    ```kotlin
    g.sys.cache.resetCacheSystemApis("Get table meta data")
    ```

### A tenant

- The cache of a system API called for one tenant of a [multi-tenant](/v4/docs/features/multi-tenant.html) instance, with the [x-am-tenant-username](/v4/docs/apis-all/header/requestHeader.html#x-am-tenant-username) header. Without a tenant, the cache of every tenant is reset too.

=== "TypeScript"

    ```typescript linenums="1"
    await g.sys.cache.resetCacheSystemApis({ name: "SYSTEM_API_NAME", tenantUsername: "acme" });
    ```

=== "Python"

    ```python linenums="1"
    await g.sys.cache.reset_cache_system_apis_of_tenant('SYSTEM_API_NAME', 'acme')
    ```

=== "PHP"

    ```php linenums="1"
    $g->sys->cache->resetCacheSystemApisOfTenant('SYSTEM_API_NAME', 'acme');
    ```

=== "C#"

    ```csharp linenums="1"
    await g.Sys.Cache.ResetCacheSystemApisOfTenant("SYSTEM_API_NAME", "acme");
    ```

=== "Go"

    ```go linenums="1"
    if _, err := g.Sys.Cache.ResetCacheSystemApisOfTenant("SYSTEM_API_NAME", "acme"); err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust linenums="1"
    g.sys.cache.reset_cache_system_apis_of_tenant("SYSTEM_API_NAME", "acme")?;
    ```

=== "Java"

    ```java linenums="1"
    g.sys.cache.resetCacheSystemApisOfTenant("SYSTEM_API_NAME", "acme");
    ```

=== "Kotlin"

    ```kotlin linenums="1"
    g.sys.cache.resetCacheSystemApisOfTenant("SYSTEM_API_NAME", "acme")
    ```

--8<-- "docs/v4/common/commonText.md:sysFooter"
