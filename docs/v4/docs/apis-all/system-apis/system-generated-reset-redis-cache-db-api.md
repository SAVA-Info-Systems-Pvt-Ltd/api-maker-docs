---
title: Reset Database Cache API
description: Drop the cached answers of the APIs of a table, a database or an instance with the reset database cache system API of API Maker, for one tenant or all of them.
keywords: reset cache, database cache, invalidate cache, automatic caching, resetCacheDB, API Maker system API
---

# Reset database cache

Drops the cached answers of the generated and schema APIs of a table, of every table of a database, or of every database of an instance. Writes through API Maker do it on their own ; this API is for data changed outside API Maker, or a cache you want gone now.

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--post">POST</span> |
| URL | `/api/system-api/admin/reset-redis-cache-db` : `admin` is the user path of your account |
| Body | `{ instance, database?, collection? }` or an array of them |
| Answer | `data` : the number of cache entries removed, or an array of numbers |
| From code | [`g.sys.cache.resetCacheDB`](#from-code) |

</div>

## The call

```json title="Body : one table"
{ "instance": "mysql8", "database": "inventory", "collection": "customers" }
```

```json title="Body : every table of a database"
{ "instance": "mysql8", "database": "inventory" }
```

```json title="Body : several at once"
[
    { "instance": "mysql8", "database": "inventory", "collection": "customers" },
    { "instance": "mongodb", "database": "shop", "collection": "orders" }
]
```

```json title="Answer"
{ "success": true, "statusCode": 200, "data": 1 }
```

- `table` works in place of `collection`.
- An array body answers an array of counts in the same order ; an unknown instance gives `-1` there and a `404` in `errors`.

## One tenant

```json
{ "instance": "crm::acme", "database": "crm", "collection": "customers" }
```

- Names the tenant after the instance : only the cached answers of `acme` go. Without a tenant, the cache of the table is reset for the structure database and every tenant. See [Multi-tenant](/v4/docs/features/multi-tenant.html#caching).

## From code

=== "TypeScript"

    ```typescript
    await g.sys.cache.resetCacheDB({ instance: 'mysql8', database: 'inventory', collection: 'customers' });
    ```

=== "Python"

    ```python
    await g.sys.cache.reset_cache_db('mysql8', 'inventory', 'customers')
    ```

=== "PHP"

    ```php
    $g->sys->cache->resetCacheDB('mysql8', 'inventory', 'customers');
    ```

=== "C#"

    ```csharp
    await g.Sys.Cache.ResetCacheDB(new ResetCacheDB("mysql8", "inventory", "customers"));
    ```

=== "Go"

    ```go
    if _, err := g.Sys.Cache.ResetCacheDB(am.ResetCacheDB{Instance: "mysql8", Database: "inventory", Collection: "customers"}); err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust
    g.sys.cache.reset_cache_db(ResetCacheDB::new("mysql8", "inventory", "customers"))?;
    ```

=== "Java"

    ```java
    g.sys.cache.resetCacheDB(new ResetCacheDB("mysql8", "inventory", "customers"));
    ```

=== "Kotlin"

    ```kotlin
    g.sys.cache.resetCacheDB(ResetCacheDB("mysql8", "inventory", "customers"))
    ```

- One call for one answer : the header [`x-am-cache-control: reset_cache`](/v4/docs/apis-all/header/requestHeader.html#x-am-cache-control) on the read itself.

### A tenant, or every tenant

- Name the tenant after the instance to reset the cache of that tenant of a [multi-tenant](/v4/docs/features/multi-tenant.html) instance only. Without a tenant, the cache of the table is reset for its structure database and every tenant.

=== "TypeScript"

    ```typescript linenums="1"
    await g.sys.cache.resetCacheDB({ instance: "crm::acme", database: "crm", collection: "customers" }); // the tenant acme
    await g.sys.cache.resetCacheDB({ instance: "crm", database: "crm", collection: "customers" });       // the structure database and every tenant
    ```

=== "Python"

    ```python linenums="1"
    await g.sys.cache.reset_cache_db('crm::acme', 'crm', 'customers')  # the tenant acme
    await g.sys.cache.reset_cache_db('crm', 'crm', 'customers')  # the structure database and every tenant
    ```

=== "PHP"

    ```php linenums="1"
    $g->sys->cache->resetCacheDB('crm::acme', 'crm', 'customers'); // the tenant acme
    $g->sys->cache->resetCacheDB('crm', 'crm', 'customers'); // the structure database and every tenant
    ```

=== "C#"

    ```csharp linenums="1"
    await g.Sys.Cache.ResetCacheDB(new ResetCacheDB("crm::acme", "crm", "customers")); // the tenant acme
    await g.Sys.Cache.ResetCacheDB(new ResetCacheDB("crm", "crm", "customers")); // the structure database and every tenant
    ```

=== "Go"

    ```go linenums="1"
    if _, err := g.Sys.Cache.ResetCacheDB(am.ResetCacheDB{Instance: "crm::acme", Database: "crm", Collection: "customers"}); err != nil { // the tenant acme
    	return nil, err
    }
    if _, err := g.Sys.Cache.ResetCacheDB(am.ResetCacheDB{Instance: "crm", Database: "crm", Collection: "customers"}); err != nil { // the structure database and every tenant
    	return nil, err
    }
    ```

=== "Rust"

    ```rust linenums="1"
    g.sys.cache.reset_cache_db(ResetCacheDB::new("crm::acme", "crm", "customers"))?; // the tenant acme
    g.sys.cache.reset_cache_db(ResetCacheDB::new("crm", "crm", "customers"))?; // the structure database and every tenant
    ```

=== "Java"

    ```java linenums="1"
    g.sys.cache.resetCacheDB(new ResetCacheDB("crm::acme", "crm", "customers")); // the tenant acme
    g.sys.cache.resetCacheDB(new ResetCacheDB("crm", "crm", "customers")); // the structure database and every tenant
    ```

=== "Kotlin"

    ```kotlin linenums="1"
    g.sys.cache.resetCacheDB(ResetCacheDB("crm::acme", "crm", "customers")) // the tenant acme
    g.sys.cache.resetCacheDB(ResetCacheDB("crm", "crm", "customers")) // the structure database and every tenant
    ```

--8<-- "docs/v4/common/commonText.md:sysFooter"
