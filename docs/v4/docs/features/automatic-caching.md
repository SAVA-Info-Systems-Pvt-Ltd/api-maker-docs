---
title: Automatic Caching
description: Turn caching on for a table, a database, a custom API or a system API and API Maker answers reads from Redis and drops cached answers on every write.
keywords: automatic caching, Redis cache, enableCaching, resetCacheOnModificationOf, x-am-cache-control, reset cache, cache TTL, API Maker
---

# Automatic caching

Turn caching on and the reads of a table are answered from Redis, for every server of the cluster. API Maker knows when the data changes, because the writes go through it too, and which other tables, views and answers change with it. So it drops the cached answers itself : no stale reads, no code.

!!! abstract "In short"
    - Turn caching on for a table : the same read is answered from Redis, fast.
    - A write through API Maker drops every cached answer which shows what it changed : no stale data, no code.
    - Turn it on in the settings of the table : `enableCaching: true`.

--8<-- "docs/v4/common/screens/ref-cache.html"

--8<-- "docs/v4/common/diagrams/cache-flow.html"

<div class="am-facts" markdown>

| | |
|---|---|
| Turn on | `enableCaching: true` in the [collection settings](/v4/docs/settings/collectionSettings.html) or the [database settings](/v4/docs/settings/databaseSettings.html) ; in the settings of a [custom API](/v4/docs/settings/customApiSettings.html) or a [system API](/v4/docs/settings/systemApiSettings.html). |
| Key | The URL, the query, the body and who asks (the API user and the tokens of the request) : two callers with different rights never share an answer, tenants never share one. |
| Lifetime | Until a write changes something the answer shows ([what a write drops](#what-a-write-drops)), or `redisValueExpireInSeconds` (7200 by default) of the [configuration](/v4/docs/am-resources/api-maker-configurations.html). Answers longer than `maxCharsResToCache` are not cached. |
| Reset | A write through API Maker ; the [reset cache system APIs](/v4/docs/apis-all/system-apis/system-generated-reset-redis-cache-db-api.html) ; the header `x-am-cache-control: reset_cache` on one request. |
| Without Redis | Nobody waits : the reads go to the database, and nothing old is given once Redis is back. |
| See it | The [Redis dashboard](/v4/docs/logs/logs-and-dashboards.html#redis) lists the keys ; the API testing page says whether an answer came from the cache. |

</div>

<!-- am-video: automatic-caching -->

## Tables

- Set it on the table, or on the database for all its tables. The setting is not per API : every read of the table is cached, every write of the table resets.
- A read which runs while the table is written gets its answer, but that answer is not kept : what comes from the cache is never older than the last write of the table through API Maker.
- Cached answers run no hook : a pre hook which scopes rows to the caller still holds, because the caller is part of the key.
- A failure of the moment is not kept : an error of the server or of the database (500 and above), a call which took too long (408) or came too often (429).
- In a project which came from Supabase, the calls of Supabase's client (`/rest/v1`) are never cached : they always read PostgreSQL. Their writes drop the cached answers of API Maker's own APIs like any other write. A sign-up and an upload do the same. This needs an API Maker newer than 4.8.0 : up to 4.8.0, leave caching off in such a project.

## What a write drops

API Maker reads from your database which tables hang together : its views, foreign keys, triggers and functions. You set nothing for it. These answers go with a write :

| You write | Cached answers which are dropped |
|---|---|
| A table | Its answers, whichever API and whichever name it is asked by (`orders`, `public.orders`, `Orders`). |
| A table a view reads | The answers of the view, and of the views which read that view. |
| A table with a trigger | The answers of the tables the trigger writes, by itself or in a function it calls. |
| A row other rows refer to | The answers of the tables whose rows the database changes or removes with it (`ON DELETE CASCADE`, `ON UPDATE CASCADE`, `SET NULL`), however many tables lie between. |
| A table whose rows another answer shows | That answer : with [`deep`](/v4/docs/apis-all/query-params/deep.html), a search by a column of another table (`customer_id.name`), or `$lookup`, `$graphLookup` and `$unionWith` in an [aggregate](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-aggregate-api.html). |
| A table the code of a hook reads | The answers this hook is part of. |
| A table a policy of row level security reads | The answers of the tables with this policy. |

- A write is a write, whoever sends it : the generated APIs, the schema APIs, `g.sys.db`, a statement of [execute plain query](/v4/docs/apis-all/system-apis/system-generated-execute-plain-query-api.html), a script on the pages of the admin panel. API Maker reads from the text of a statement which tables it writes. When it can not tell, every cached answer of the database is dropped.
- An aggregate which writes (`$out`, `$merge`) is never answered from the cache : it runs at each call. The cached answers of the collection it writes are dropped.
- A materialized view shows what it held at its last refresh. Its cached answers stay as long : `REFRESH MATERIALIZED VIEW`, sent through API Maker, drops them.
- A saved setting, schema, hook, utility class or secret, and a changed right of a group, drop the answers which were made with it : the next read is answered the new way.

## What API Maker can not see

Reset these answers yourself : with [reset database cache](/v4/docs/apis-all/system-apis/system-generated-reset-redis-cache-db-api.html) from the job which changed the data, or with `x-am-cache-control: reset_cache` on the next read.

- **Data changed outside API Maker** : with `psql`, by a migration, by a scheduled job of the database, by a TTL index of MongoDB, by another account of API Maker, or by an instance which reaches the same server under another address.
- **Answers which depend on the time** : a view or a query with `now()` changes without a write.
- **What your code reads elsewhere** : a file, a key of Redis, an API it calls.
- **A trigger the user of the connection may not see.** MySQL and MariaDB show triggers only with the `TRIGGER` privilege.
- **A view, a trigger or a foreign key you make with another tool.** It counts about a minute later, once something was written through API Maker. One you make through API Maker counts at once.

## Custom APIs

```typescript title="Basic Info"
enableCaching: true,
resetCacheOnModificationOf: [ 'DB:mongodb:shop:products', 'DB:mongodb:shop:categories' ],
```

- The answer of the API is cached per body, query and caller. `resetCacheOnModificationOf` names what drops it : a table (`DB:instance:database:table`) written through API Maker, or a custom API (`CA:name`) that is called. A view in the list counts with every table behind it.
- On PostgreSQL and SQL Server the name of the table has its schema : `DB:pg:shop:sales.orders`. A name without one is a table of `public` (PostgreSQL) or `dbo` (SQL Server).
- Code which writes such a table with `g.sys` keeps its own answer. A write it sends over HTTP counts as the write of another caller : its answer is not kept then.
- A call of `CA:name` drops the answers which are kept at that moment. An answer which is being made at that moment is still kept : name the tables too when that matters.
- The tokens of the caller are part of the key, also in an `Authorization` header the API checks itself (`ownAuthorizationHeader`). Other headers are not : leave caching off for an API whose answer depends on a cookie or on another header.
- The headers your code sets (`g.res.headers`) are kept with the answer, cookies are not.
- Code you try on the testing page before you save it always runs, and its answer is not kept.
- Without the list, reset it yourself with [reset custom API cache](/v4/docs/apis-all/system-apis/system-generated-reset-redis-cache-custom-api.html).

## System APIs

- `enableCaching: true` in the settings of the system API ; reset with [reset system API cache](/v4/docs/apis-all/system-apis/system-generated-reset-redis-cache-system-api.html).
- Kept : encrypt, decrypt and hash data, call external API, get secret, get table meta data, get indexes, the three checks of data and of a connection string, and execute plain query when its statement only reads. An answer made of tables goes with a write of these tables.
- Code which changes the database, the role or the settings of its statements ([`USE`, `SET search_path`](/v4/docs/apis-all/system-apis/system-generated-execute-plain-query-api.html#where-a-statement-runs)) reads what others do not. What it reads there is neither answered from the cache nor kept.
- Never kept : whatever does something (an event, an index, a statement which writes, a reset), tokens, and the values of your keys in Redis.

!!! note "Up to 4.8.0"
    These are different, and fixed in the versions after 4.8.0.

    Leave caching off for :

    - A custom API which checks its own `Authorization` header (`ownAuthorizationHeader`) : its callers share cached answers.
    - A project which came from Supabase : its users share cached answers, and the writes of Supabase's client drop none.

    Reset the cache yourself :

    - After a write of a table behind a view, of a table a hook reads, of a table with a trigger, or by a statement of execute plain query : only the answers of the written table are dropped, and none after a statement.
    - After a write of a table whose rows `deep`, a search by a column of another table, or a `$lookup` brings. The answer is dropped only when the schema APIs of that table update or remove a row, and only when a column of the table you read refers to it.
    - After a removal which takes rows of other tables with it, and after `$out` and `$merge`.
    - After you change a schema, the settings of a whole database, a utility class which hooks use, or the rights of a group.

    And :

    - A read which runs while its table is written can leave its old answer in the cache, until the next write or the end of its lifetime.
    - Two requests which differ only in the order of a list, or of the columns of `sort`, share one cached answer.
    - A failure, such as a database which was away for a moment, is cached like any other answer.
    - A table which is named without its schema is not found : write `public.products`, `dbo.products`.
    - An aggregate with `$out` or `$merge`, and a statement of execute plain query which writes, can be answered from the cache : it does not run then. Send `x-am-cache-control: reset_cache` with each call.
    - While Redis does not answer, each request of a cached table waits up to 5 seconds, and what is written meanwhile drops nothing.

## Per request

| Header | Effect |
|---|---|
| `x-am-cache-control: no_action` | The default : the answer comes from the cache when it is there, else it is kept there. |
| `x-am-cache-control: reset_cache` | Drop the cached answer of this request, then answer from the database and cache that. |

## Related

- [Request headers](/v4/docs/apis-all/header/requestHeader.html#x-am-cache-control) · [Redis dashboard](/v4/docs/logs/logs-and-dashboards.html#redis) · [Multi-tenant caching](/v4/docs/features/multi-tenant.html#caching)
