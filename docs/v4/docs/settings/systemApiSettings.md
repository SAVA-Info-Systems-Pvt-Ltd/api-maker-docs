---
title: System API Settings
description: Settings of one system API of API Maker - open it over HTTP with TOKEN_ACCESS or IS_PUBLIC, require person tokens, cache answers, refuse plain payloads.
keywords: system API settings, ISystemApiSettingsTypes, apiAccessType, NO_ACCESS, authProviders, enableCaching, API Maker
---

# System API settings

Each [system API](/v4/docs/apis-all/overview.html#system-apis) has its own settings. Without settings, a system API is `NO_ACCESS` : your code calls it through `g.sys`, the admin panel tests it, and an HTTP call is refused with `401`. The token API is the exception : it is public, and its settings change that only when they name `authProviders`.

<div class="am-facts" markdown>

| | |
|---|---|
| Page | `Development → System API` → the plus button of the API. |
| Type | `T.ISystemApiSettingsTypes` |
| Written in | TypeScript, as all settings are, whatever [language](/v4/docs/languages/index.html#basic-info) your code is written in. API Maker [runs it itself](/v4/docs/languages/index.html#settings-run) when you save : no sandbox, no packages. |
| Default | `NO_ACCESS` for every system API but the token API, which is public. |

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
| `authProviders` | names of [auth providers](/v4/docs/authorization/AMDB.html) | The person tokens the call must carry. Absent : `common.authProviders` of the secret. `[]` : the API user token alone. |
| `enableCaching` | `true` / `false` | Cache the answers in Redis : see [which APIs](/v4/docs/features/automatic-caching.html#system-apis). Reset them with [reset system API cache](/v4/docs/apis-all/system-apis/system-generated-reset-redis-cache-system-api.html). |
| `acceptOnlyEncryptedData` | `true` / `false` | Refuse plain bodies : [encrypted payloads](/v4/docs/features/security-features.html#encrypted-request-payloads). |
| `rateLimit` | `{ skip, cost, rules }` | Rate limits of this system API : `skip: true` (no limit at all), `cost` (what one call counts for in every plan limit), `rules` (limits of this API alone, besides the plans). See [rate limiting](/v4/docs/features/rate-limiting.html#the-settings-of-an-api). |

- Open only what applications really need : execute plain query, get secret, create indexes and the cache resets change or reveal a lot. The [APIs Security Report](/v4/docs/apis-security/api-security-report.html) lists the sensitive ones which are open.

## Related

- [All system APIs](/v4/docs/apis-all/overview.html#system-apis) · [System APIs from code](/v4/examples/sys/system/system.html)
