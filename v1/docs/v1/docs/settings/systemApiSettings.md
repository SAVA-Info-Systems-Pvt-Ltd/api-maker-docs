---
title: System API Settings
description: Settings of one system API of API Maker - open it over HTTP with TOKEN_ACCESS or IS_PUBLIC, require person tokens with authProviders, cache its answers, refuse plain payloads.
keywords: system API settings, ISystemApiSettingsTypes, apiAccessType, NO_ACCESS, authProviders, enableCaching, API Maker
---

# System API settings

Each [system API](/v1/docs/apis-all/overview.html#system-apis) has its own settings. Without settings, a system API is `NO_ACCESS` : your code calls it through `g.sys`, the admin panel tests it, and an HTTP call is refused with `401`. The token API is the exception : public unless its settings say otherwise.

<div class="am-facts" markdown>

| | |
|---|---|
| Page | `API Info → System API` → the plus button of the API. |
| Type | `T.ISystemApiSettingsTypes` |
| Default | `NO_ACCESS` for every system API but the token API. |

</div>

```typescript title="Open the hash data API to the applications" linenums="1"
import * as T from 'types';

let systemApi: T.ISystemApiSettingsTypes = {
    enableCaching: false,
    acceptOnlyEncryptedData: false,
    apiAccessType: T.EAPIAccessType.TOKEN_ACCESS,
    // authProviders: ['users_tg'],
};
module.exports = systemApi;
```

<a id="api-access-type"></a><a id="auth-token-info"></a><a id="accept-only-encrypted-data"></a><a id="enable-caching"></a>

## The keys

| Key | Values | Meaning |
|---|---|---|
| `apiAccessType` | `NO_ACCESS` (default), `TOKEN_ACCESS`, `IS_PUBLIC` | Who may call it over HTTP : nobody, an API user whose group grants the system API, anybody. |
| `authProviders` | names of [auth providers](/v1/docs/authorization/AMDB.html) | The person tokens the call must carry. Absent : `common.authProviders` of the secret. `[]` : the API user token alone. |
| `enableCaching` | `true` / `false` | Cache the answers in Redis. Reset them with [reset system API cache](/v1/docs/apis-all/system-apis/system-generated-reset-redis-cache-system-api.html). |
| `acceptOnlyEncryptedData` | `true` / `false` | Refuse plain bodies : [encrypted payloads](/v1/docs/features/security-features.html#encrypted-request-payloads). |

- Open only what applications really need : execute plain query, get secret, create indexes and the cache resets change or reveal a lot. The [APIs Security Report](/v1/docs/apis-security/api-security-report.html) lists the sensitive ones which are open.

## Related

- [All system APIs](/v1/docs/apis-all/overview.html#system-apis) · [System APIs from code](/v1/examples/sys/system/system.html)
