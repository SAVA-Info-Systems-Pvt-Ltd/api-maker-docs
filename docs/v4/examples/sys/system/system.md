---
title: System APIs from Code
description: Every system API of API Maker called from your code with g.sys.system and g.sys.cache - encryption, tokens, secrets, queries, indexes, events and Redis.
keywords: g.sys.system, g.sys.cache, system APIs from code, encrypt, hash, getToken, getSecret, executeQuery, callExternalApi, createIndexes, emitEvent, Redis, API Maker
---

# System APIs from code

Your code calls every [system API](/v4/docs/apis-all/overview.html#system-apis) through `g.sys.system` and `g.sys.cache`, whatever the settings of the API say about HTTP callers. Each API has one page : the HTTP call first, then **From code** with the code in eight languages.

<!-- am-video: system-apis -->

## g.sys.system

| Method | What it does | Page |
|---|---|---|
| `encrypt`, `decrypt` | Encrypt and decrypt a value with the transfer key of the secret, or your own | [Encrypt](/v4/docs/apis-all/system-apis/system-generated-encrypt-data-api.html#from-code) · [Decrypt](/v4/docs/apis-all/system-apis/system-generated-decrypt-data-api.html#from-code) |
| `hash` | The hash a hashed column stores, to look a row up | [Hash data](/v4/docs/apis-all/system-apis/system-generated-hash-data-api.html#look-up-a-hashed-column) |
| `getToken` | The token of an API user, or of a person | [Get token](/v4/docs/apis-all/system-apis/system-generated-token-api.html#from-code) |
| `getSecret` | A key of a secret, or several | [Get secret](/v4/docs/apis-all/system-apis/system-generated-get-secret-by-name-api.html#from-code) |
| `executeQuery` | A plain query of the database : SQL, or a command of MongoDB | [Examples](/v4/examples/sys/system/executeQuery.html) · [Execute plain query](/v4/docs/apis-all/system-apis/system-generated-execute-plain-query-api.html) |
| `callExternalApi` | Call another API over HTTP : one call, several in parallel or in sequence, files | [Examples](/v4/examples/sys/system/callExternalApi.html) · [Call external API](/v4/docs/apis-all/system-apis/system-generated-call-external-api.html#from-code) |
| `getTableMeta` | The columns of a table, as its database has them | [Get table meta](/v4/docs/apis-all/system-apis/system-generated-get-table-meta-api.html#from-code) |
| `createIndexes`, `dropIndexes`, `getIndexes` | Indexes in the same words on every database | [Create](/v4/docs/apis-all/system-apis/system-generated-create-indexes-api.html#from-code) · [Drop](/v4/docs/apis-all/system-apis/system-generated-drop-indexes-api.html#from-code) · [Get](/v4/docs/apis-all/system-apis/system-generated-get-indexes-api.html#from-code) |
| `emitEvent`, `emitEventWS` | Run the listeners of an event, or tell WebSocket clients | [Emit event](/v4/docs/apis-all/system-apis/system-generated-emit-event-api.html#from-code) · [Emit WebSocket event](/v4/docs/apis-all/system-apis/system-generated-emit-event-ws-api.html#from-code) |
| `isValidDataForTable`, `isValidDataForCustomAPI` | Check data against a schema, or the body of a custom API, before you use it | [For a table](/v4/docs/apis-all/system-apis/system-generated-is-valid-data-for-table-api.html#from-code) · [For a custom API](/v4/docs/apis-all/system-apis/system-generated-is-valid-data-for-custom-api.html#from-code) |
| `isValidConnectionString` | Try a connection string before you save it | [Is valid connection string](/v4/docs/apis-all/system-apis/system-generated-is-valid-connection-string-api.html#from-code) |
| `multiTenantInstanceUpdated` | Tell every server that the connection of a tenant changed | [Multi tenant instance updated](/v4/docs/apis-all/system-apis/system-generated-multi-tenant-instance-updated-api.html#from-code) |

## g.sys.cache

| Method | What it does | Page |
|---|---|---|
| `getKey`, `setKey`, `removeKey` | Keys of your own in Redis, with a time to live | [Get](/v4/docs/apis-all/system-apis/system-generated-get-redis-key-api.html#from-code) · [Set](/v4/docs/apis-all/system-apis/system-generated-set-redis-key-api.html#from-code) · [Remove](/v4/docs/apis-all/system-apis/system-generated-remove-redis-key-api.html#from-code) |
| `resetCacheDB`, `resetCacheCustomApis`, `resetCacheSystemApis` | Drop the cached answers of a table, a custom API or a system API | [Database](/v4/docs/apis-all/system-apis/system-generated-reset-redis-cache-db-api.html#from-code) · [Custom API](/v4/docs/apis-all/system-apis/system-generated-reset-redis-cache-custom-api.html#from-code) · [System API](/v4/docs/apis-all/system-apis/system-generated-reset-redis-cache-system-api.html#from-code) |

## Good to know

- A call answers `data`, and throws the errors : the caller of your API gets them. In the languages other than TypeScript, `full` gives the whole response envelope (`g.sys.system.full` in Python…) : see the page of your [language](/v4/docs/languages/index.html).
- Every call takes the [request headers](/v4/docs/apis-all/header/requestHeader.html) of its HTTP form, such as `x-am-tenant-username`.
