---
title: Database Settings
description: Settings which apply to every table of a database in API Maker - access type, auth providers, caching, encrypted payloads - inherited by the tables and the APIs which do not override them.
keywords: database settings, apiAccessType, authProviders, enableCaching, acceptOnlyEncryptedData, IInstanceApiSettingsTypes, API Maker
---

# Database settings

The settings of a database apply to every table of it, and to every API of those tables, unless a table or an API sets the same key itself.

<div class="am-facts" markdown>

| | |
|---|---|
| Page | `API Info → DB API` → select the database → **Add Database Settings**. |
| Type | `T.IInstanceApiSettingsTypes` |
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
| `authProviders` | names of [auth providers](/v1/docs/authorization/AMDB.html) | The person tokens the call must carry. Absent : `common.authProviders` of the secret. `[]` : the API user token alone. |
| `acceptOnlyEncryptedData` | `true` / `false` | Refuse plain bodies and query strings : see [encrypted payloads](/v1/docs/features/security-features.html#encrypted-request-payloads). |
| `enableCaching` | `true` / `false` | Cache the answers of the reads in Redis until a write of the table : see [automatic caching](/v1/docs/features/automatic-caching.html). Table and database level only. |

- A setting is used when it is present : leave a key out to inherit it. The order is **API settings → table settings → database settings → secret → default**.

## Related

- [Collection settings](/v1/docs/settings/collectionSettings.html) · [API settings](/v1/docs/settings/apiSettings.html) · [Auth of a database user](/v1/docs/authorization/AMDB.html)
