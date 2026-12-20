---
title: Redis Dashboard
description: The keys of the external Redis of an API Maker account - cached answers and your own keys - as a tree, with their value and TTL, editable, plus a flush of the whole database.
keywords: Redis dashboard, redis keys, cache keys, TTL, flush redis, set redis key, API Maker
---

# Redis dashboard

`Dashboard → Redis Dashboard` shows the external Redis of the account : the answers cached by [automatic caching](/v1/docs/features/automatic-caching.html) and the keys your code stores with [set redis key](/v1/docs/apis-all/system-apis/system-generated-set-redis-key-api.html).

<div class="am-facts" markdown>

| | |
|---|---|
| Tree | The keys grouped by their parts (account, kind, instance, database, table…) : **Expand All**, **Collapse All**, search. |
| Per key | Its value and its TTL in seconds. **UpdateTTL** and the value are editable. **Delete** removes a key. |
| New key | **Add New Key** : a name, a value and a TTL. Without a TTL the key lives until it is deleted. |
| Flush | **Flush redis database** empties it : every cached answer and every key of yours. |
| Refresh | Reloads the tree. |

</div>

- A cached answer of a table reads as `…:<instance>:<database>:<table>:…`. Deleting it is a manual cache reset for that one request.
- The internal Redis of API Maker (auto increment counters, cluster coordination) is not shown here : the [Auto Increments](/v1/docs/features/auto-increment.html) page manages the counters.

## Related

- [Automatic caching](/v1/docs/features/automatic-caching.html) · [Get redis key](/v1/docs/apis-all/system-apis/system-generated-get-redis-key-api.html) · [Set redis key](/v1/docs/apis-all/system-apis/system-generated-set-redis-key-api.html)
