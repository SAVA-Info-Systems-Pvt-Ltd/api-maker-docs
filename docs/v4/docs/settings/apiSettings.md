---
title: API Settings
description: Settings of one generated or schema API of a table in API Maker - access type, auth providers, encrypted payloads - over the table and database settings.
keywords: API settings, instance API settings, apiAccessType, authProviders, acceptOnlyEncryptedData, public API, NO_ACCESS, API Maker
---

# API settings

The settings of one API of a table, for example the get all of `products` : the most specific level. A key set here wins over the table and the database.

<div class="am-facts" markdown>

| | |
|---|---|
| Page | `Development → Instance API (DB API)` → select the table → the API → **Add API Settings**. |
| Type | `T.IInstanceApiSettingsTypesForAPI` |
| Written in | TypeScript, as all settings are, whatever [language](/v4/docs/languages/index.html#basic-info) your code is written in. API Maker [runs it itself](/v4/docs/languages/index.html#settings-run) when you save : no sandbox, no packages. |
| Applies to | This API only. Caching is not set here : it belongs to the table or the database. |

</div>

```typescript title="Make one read public, keep the writes behind tokens" linenums="1"
import * as T from 'types';

// Remove properties which you want to apply from parent level
let instanceColSetting: T.IInstanceApiSettingsTypesForAPI = {
    acceptOnlyEncryptedData: false,
    apiAccessType: T.EAPIAccessType.IS_PUBLIC,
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
| `rateLimit` | `{ skip, cost, rules }` | Rate limits of these APIs : `skip: true` (no limit at all), `cost` (what one call counts for in every plan limit), `rules` (limits of these APIs alone, besides the plans). The closest level which has it wins. See [rate limiting](/v4/docs/features/rate-limiting.html#the-settings-of-an-api). |

- A setting is used when it is present : leave a key out to inherit it. The order is **API settings → table settings → database settings → secret → default**.

- `NO_ACCESS` hides an API from HTTP while your custom APIs keep using it through `g.sys.db` : a way to expose a narrow custom API instead of the raw table.

## Related

- [Collection settings](/v4/docs/settings/collectionSettings.html) · [Database settings](/v4/docs/settings/databaseSettings.html) · [Security features](/v4/docs/features/security-features.html)
