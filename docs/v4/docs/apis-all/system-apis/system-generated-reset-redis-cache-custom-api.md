---
title: Reset Custom API Cache API
description: Drop the cached answers of one or several custom APIs with the reset custom API cache system API of API Maker, for one tenant or all of them.
keywords: reset cache, custom API cache, invalidate, resetCacheCustomApis, API Maker system API
---

# Reset custom API cache

Drops the cached answers of a custom API with `enableCaching`. `resetCacheOnModificationOf` in its settings does it on its own when a table it names is written ; this API is for the other cases.

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--post">POST</span> |
| URL | `/api/system-api/admin/reset-redis-cache-custom-apis` : `admin` is the user path of your account |
| Body | `{ name, tenantUsername? }` or an array of them |
| Answer | `data` : the number of cache entries removed |
| From code | [`g.sys.cache.resetCacheCustomApis`](#from-code) |

</div>

## The call

```json title="Body : one custom API"
{ "name": "customers-report" }
```

```json title="Body : several"
[ { "name": "customers-report" }, { "name": "top-products" } ]
```

```json title="Body : one tenant"
{ "name": "customers-report", "tenantUsername": "acme" }
```

```json title="Answer"
{ "success": true, "statusCode": 200, "data": 1 }
```

- `name` is the name of the custom API (its settings), not its path. An unknown name gives `-1` and a `404` in `errors`.
- Without `tenantUsername`, the cached answers of every tenant and of the calls without a tenant are reset.

## From code

=== "TypeScript"

    ```typescript
    await g.sys.cache.resetCacheCustomApis('customers-report');
    await g.sys.cache.resetCacheCustomApis({ name: 'customers-report', tenantUsername: 'acme' });
    ```

=== "Python"

    ```python
    await g.sys.cache.reset_cache_custom_apis('customers-report')
    await g.sys.cache.reset_cache_custom_apis_of_tenant('customers-report', 'acme')
    ```

=== "PHP"

    ```php
    $g->sys->cache->resetCacheCustomApis('customers-report');
    $g->sys->cache->resetCacheCustomApisOfTenant('customers-report', 'acme');
    ```

=== "C#"

    ```csharp
    await g.Sys.Cache.ResetCacheCustomApis("customers-report");
    await g.Sys.Cache.ResetCacheCustomApisOfTenant("customers-report", "acme");
    ```

=== "Go"

    ```go
    if _, err := g.Sys.Cache.ResetCacheCustomApis("customers-report"); err != nil {
    	return nil, err
    }
    if _, err := g.Sys.Cache.ResetCacheCustomApisOfTenant("customers-report", "acme"); err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust
    g.sys.cache.reset_cache_custom_apis("customers-report")?;
    g.sys.cache.reset_cache_custom_apis_of_tenant("customers-report", "acme")?;
    ```

=== "Java"

    ```java
    g.sys.cache.resetCacheCustomApis("customers-report");
    g.sys.cache.resetCacheCustomApisOfTenant("customers-report", "acme");
    ```

=== "Kotlin"

    ```kotlin
    g.sys.cache.resetCacheCustomApis("customers-report")
    g.sys.cache.resetCacheCustomApisOfTenant("customers-report", "acme")
    ```

--8<-- "docs/v4/common/commonText.md:sysFooter"
