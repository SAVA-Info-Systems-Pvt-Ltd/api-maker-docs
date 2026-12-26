---
title: Database Settings
description: Settings for every table of a database in API Maker - access type, auth providers, caching, encrypted payloads - unless a table or API overrides them.
keywords: database settings, apiAccessType, authProviders, enableCaching, acceptOnlyEncryptedData, IInstanceApiSettingsTypes, API Maker
---

# Database settings

The settings of a database apply to every table of it, and to every API of those tables, unless a table or an API sets the same key itself.

<div class="am-facts" markdown>

| | |
|---|---|
| Page | `Development → Instance API (DB API)` → select the database → **Add Database Settings**. |
| Type | `T.IInstanceApiSettingsTypes` |
| Written in | TypeScript, as all settings are, whatever [language](/v4/docs/languages/index.html#basic-info) your code is written in. API Maker [runs it itself](/v4/docs/languages/index.html#settings-run) when you save : no sandbox, no packages. |
| Applies to | The APIs of every table of the database. |

</div>

```typescript title="Database settings" linenums="1"
import * as T from 'types';

// Remove properties which you want to apply from parent level
let instanceColSetting: T.IInstanceApiSettingsTypes = {
    enableCaching: false,
    acceptOnlyEncryptedData: false,
    apiAccessType: T.EAPIAccessType.TOKEN_ACCESS,
    // authProviders: ['users_tg'],   // absent : common.authProviders of the secret ; [] : API user token only
};
module.exports = instanceColSetting;
```

<a id="api-access-type"></a><a id="auth-token-info"></a><a id="accept-only-encrypted-data"></a><a id="enable-caching"></a>

## The keys

| Key | Values | Meaning |
|---|---|---|
| `apiAccessType` | `TOKEN_ACCESS` (default), `IS_PUBLIC`, `NO_ACCESS` | Who may call : with the token of an API user, anybody, or only your own code and the admin panel. |
| `authProviders` | names of [auth providers](/v4/docs/authorization/AMDB.html) | The person tokens the call must carry. Absent : `common.authProviders` of the secret. `[]` : the API user token alone. |
| `acceptOnlyEncryptedData` | `true` / `false` | Refuse plain bodies and query strings : see [encrypted payloads](/v4/docs/features/security-features.html#encrypted-request-payloads). |
| `enableCaching` | `true` / `false` | Cache the answers of the reads in Redis until a write changes what they show : see [automatic caching](/v4/docs/features/automatic-caching.html). Table and database level only. |
| `rateLimit` | `{ skip, cost, rules }` | Rate limits of these APIs : `skip: true` (no limit at all), `cost` (what one call counts for in every plan limit), `rules` (limits of these APIs alone, besides the plans). The closest level which has it wins. See [rate limiting](/v4/docs/features/rate-limiting.html#the-settings-of-an-api). |

| `databasePurpose` | `'production'`, `'test'`, `'unused'` | What the database is for (since 4.8.1). The [security report](/v4/docs/apis-security/api-security-report.html) puts the findings of the production databases first, and says one line only of an unused one. |

- A setting is used when it is present : leave a key out to inherit it. The order is **API settings → table settings → database settings → secret → default**.

## Related

- [Collection settings](/v4/docs/settings/collectionSettings.html) · [API settings](/v4/docs/settings/apiSettings.html) · [Auth of a database user](/v4/docs/authorization/AMDB.html)
