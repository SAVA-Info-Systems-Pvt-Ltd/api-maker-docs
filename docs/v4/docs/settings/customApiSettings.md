---
title: Custom API Settings
description: The Basic Info of a custom API in API Maker - path and method, access, auth providers, caching, request schemas, timeout, native process, uploads and Swagger.
keywords: custom API settings, ICustomApiSettingsTypes, path, requestMethod, enableCaching, resetCacheOnModificationOf, reqBodySchema, customApiTimeoutInSeconds, runOnNativeProcess, errorList, fileUpload, swaggerDocs, API Maker
---

# Custom API settings

The **Basic Info** tab of a custom API is a TypeScript object. It says where the API answers, who may call it, and how it behaves. It is always TypeScript, whatever [language](/v4/docs/languages/index.html#basic-info) the code is written in : API Maker [runs it itself](/v4/docs/languages/index.html#settings-run) when you save. So the tab shows TypeScript with a lock.

!!! abstract "In short"
    - `path` and `requestMethod` say where the API answers. Together they are unique in the account.
    - `apiAccessType` and `authProviders` say who may call it.
    - The other keys are optional : cache, request schemas, timeout, files, a sandbox of its own.

<div class="am-facts" markdown>

| | |
|---|---|
| Page | `Development → Custom API` → the API → **Basic Info**. |
| Type | `T.ICustomApiSettingsTypes` |
| URL | `/api/custom-api/<user path><path>` with `requestMethod`. Path and method together are unique. |

</div>

```typescript title="Basic Info" linenums="1"
import * as T from 'types';
import { EType } from 'types';

let customApi: T.ICustomApiSettingsTypes = {
    name: 'Create Customer',                 // unique ; the folder in Git
    requestMethod: T.ERequestMethod.POST,
    path: '/customers',
    enableCaching: false,
    resetCacheOnModificationOf: [
        // 'DB:mongodb:shop:customers',        // a write to this table resets the cache of this API
        // 'CA:other_custom_api',              // a call of that custom API resets it
    ],
    acceptOnlyEncryptedData: false,
    // customApiTimeoutInSeconds: 10,
    errorList: [ 'Unable to process this request' ],   // translatable in i18n
    apiAccessType: T.EAPIAccessType.TOKEN_ACCESS,
    // authProviders: ['users_tg'],
    reqBodySchema: {
        first_name: { __type: EType.string, validations: { required: true } },
        phone: { __type: EType.number, validations: { min: 5 } },
    },
    fileUpload: { enable: false, allowFileUploadFields: [ T.EFilesVariables.files ], validations: {} },
};
module.exports = customApi;
```

<a id="api-access-type"></a><a id="auth-token-info"></a><a id="accept-only-encrypted-data"></a><a id="enable-caching"></a><a id="reset-cache-on-modification-of"></a><a id="error-list"></a>

## The keys

| Key | Meaning |
|---|---|
| `name` | Unique name, also the folder of the API in Git. |
| `path`, `requestMethod` | Where it answers : `GET`, `POST`, `PUT`, `PATCH` or `DELETE`. A part `:name` of the path takes a value (`/users/:id`, read as `g.req.params.id`) ; a path written in full is found first. See [Paths with values](/v4/docs/apis-all/custom-apis/user-created-custom-api.html#paths-with-values). |
| `apiAccessType` | `TOKEN_ACCESS` (default), `IS_PUBLIC`, or `NO_ACCESS` for an API only your code calls. |
| `authProviders` | The person tokens the call must carry. Absent : `common.authProviders` of the secret ; `[]` : the API user token alone. |
| `enableCaching` | Cache the answer in Redis per body, query and person : see [automatic caching](/v4/docs/features/automatic-caching.html#custom-apis). |
| `resetCacheOnModificationOf` | `DB:instance:database:table`, `CA:custom API name` : what drops the cached answers. Otherwise [reset custom API cache](/v4/docs/apis-all/system-apis/system-generated-reset-redis-cache-custom-api.html). |
| `acceptOnlyEncryptedData` | Refuse plain payloads : [encrypted payloads](/v4/docs/features/security-features.html#encrypted-request-payloads). |
| `rateLimit` | Rate limits of this API : `skip: true` (no limit at all : a health check, the webhook of a partner), `cost` (what one call counts for in every plan limit), `rules` (limits of this API alone, besides the plans). See [rate limiting](/v4/docs/features/rate-limiting.html#the-settings-of-an-api). |
| `reqBodySchema`, `reqQueryParametersSchema` | A [schema](/v4/docs/schema/schema.html) for the body and the query : validated and converted before the code runs, checkable with [is valid data for custom API](/v4/docs/apis-all/system-apis/system-generated-is-valid-data-for-custom-api.html). |
| `customApiTimeoutInSeconds` | How long the code of the API and the hooks of its versions may run, in seconds, in the sandbox and with `runOnNativeProcess` alike. Empty : `sandboxReqTimeout` (13 seconds). A request which sends [`x-am-sandbox-timeout`](/v4/docs/apis-all/header/requestHeader.html#x-am-sandbox-timeout) is given that time instead : [time of a run](/v4/docs/settings/sandboxSettings.html#time-of-a-run). |
| `runOnNativeProcess` | Run on the machine of the server instead of the sandbox : faster, less isolated ; `console.log` is not captured, use `g.logger`. The code finds the packages of the [Sandbox Settings](/v4/docs/settings/sandboxSettings.html#packages) of its language (of its [group](#separate-sandbox), when it names one) : they are installed on the machine the first time it runs. |
| `errorList` | The messages this API throws, listed for [internationalization](/v4/docs/i18/i18.html). |
| `fileUpload` | `enable`, `allowFileUploadFields` (`files`…), and per field `validations` : `minFileSizeBytes`, `maxFileSizeBytes`, `allowedExtensionsArr`. See [files](/v4/docs/apis-all/custom-apis/user-created-custom-api.html#files). |
| `swaggerDocs` | `tag` and `parameters` for the Swagger docs of the API users. `parameters` are written as in OpenAPI 3, or the way of Swagger 2 : `{ in: 'formData', name: 'files', type: 'file' }` becomes a field of a form. |
| `separateSandboxSettings` | Sandboxes of their own for this API : see [below](#separate-sandbox). |
| `ownAuthorizationHeader` | The `Authorization` header is the caller's own : a value which is no token of the admin panel goes to the code (`g.req.headers.authorization`) instead of `401`. For APIs which check tokens of their own. Up to 4.8.0, leave `enableCaching` off for such an API : its callers would share cached answers. |
| `publicAccess` | For an API without a token (`IS_PUBLIC`) : how it knows who calls it, and why they send no token. See [below](#public-access). |
| `label` | A name for people, next to `name`. It is kept in this object only. |
| `keepRawBody` | The body as it came, byte for byte, in Base64 : `g.req.rawBody`. For webhooks which sign their body. See [the body of a webhook](/v4/docs/apis-all/custom-apis/user-created-custom-api.html#the-body-of-a-webhook). |

The language of the code of the API is chosen in the title bar of its editor, not here : see [languages](/v4/docs/languages/index.html).

## An API without a token { #public-access }

!!! note "Since 4.8.1"
    `publicAccess`, `label` and `g.sys.system.verifySignature` need API Maker 4.8.1 or newer.

A webhook, a link in a mail, a health check : some APIs can not ask for a token. Say who calls them, and how the code knows it :

```typescript title="Basic Info of a webhook" linenums="1"
let customApi: T.ICustomApiSettingsTypes = {
    name: 'Payment webhook',
    requestMethod: T.ERequestMethod.POST,
    path: '/payments/webhook',
    apiAccessType: T.EAPIAccessType.IS_PUBLIC,
    keepRawBody: true,
    publicAccess: { check: 'SIGNATURE', reason: 'Called by the payment provider' },
};
```

```typescript title="Its code" linenums="1"
async function main(g: T.IAMGlobal) {
    const signed = await g.sys.system.verifySignature({
        secret: await g.sys.system.getSecret('payments.webhookSecret'),
        payload: g.req.rawBody, payloadEncoding: 'base64',
        signature: g.req.headers['x-signature'],
    });
    if (!signed) { g.res.statusCode = T.EStatusCode.UNAUTHORIZED; throw new Error('Wrong signature.'); }
    // ... from here on the caller is known
}
module.exports = main;
```

| `check` | The caller | The code |
|---|---|---|
| `SIGNATURE` | signs what it sends with a secret you share | calls `verifySignature` with the body as it came |
| `SHARED_KEY` | sends a key only you two know | calls `verifySignature` without a `payload`, or compares it with a secret |
| `STORED_KEY` | sends a key of its own, which stands in a table | finds the row by the key first, and refuses when there is none |
| `NONE` | anybody | nothing it gives or changes matters |

The [security report](/v4/docs/apis-security/api-security-report.html) reads the code for the check you name. A webhook which names one and does not make it is a finding.

### Callers with a key of their own { #stored-key }

!!! note "Since 4.8.2"
    `STORED_KEY` needs API Maker 4.8.2 or newer.

Programs of your customers call an API each with their own key. Say where the keys stand :

```typescript title="Basic Info" linenums="1"
publicAccess: { check: 'STORED_KEY', table: 'users', column: 'api_token_hash', reason: 'Called by programs of our customers' },
rateLimit: { rules: [{ name: 'public', countBy: 'ip', maxCalls: 60, windowSeconds: 60 }] },
```

```typescript title="Its code" linenums="1"
import * as crypto from 'crypto';

async function main(g: T.IAMGlobal) {
    const key = String(g.req.headers['x-api-key'] || '');
    const hash = crypto.createHash('sha256').update(key).digest('hex');
    const [user] = await g.sys.db.query({ instance: 'sql', database: 'shop', collection: 'users', find: { api_token_hash: hash }, limit: 1 });
    if (!user) { g.res.statusCode = T.EStatusCode.UNAUTHORIZED; throw new Error('Wrong key.'); }
    // ... from here on `user` is who calls
}
module.exports = main;
```

- Keep the hash of a key in the table, never the key.
- `String(…)` matters : a value of the body can be an object, and `{ "$ne": null }` finds any row.
- Give the API a rate limit by address : every wrong key costs a query.
- The secret of a webhook can stand in a table as well (each shop has one) : read it, then check the signature. That is still `SIGNATURE`.

### An API for everybody

A price list with `check: 'NONE'` is only told by the report, not asked about any more, when its settings give a reason and a `rateLimit` with rules, and its code changes nothing with what a caller sends and reads no rows which belong to persons.

## Separate sandbox { #separate-sandbox }

By default the code of a custom API runs in the sandboxes of its language, with the packages of the [Sandbox Settings](/v4/docs/settings/sandboxSettings.html). An API which needs other packages, another runtime or version, or which must not share its sandboxes with the rest, names a group : every API of the account which names the same group shares its sandboxes, and no other code runs there.

<!-- am-video: separate-sandboxes -->

{% raw %}
```typescript title="Reports in a sandbox of their own, on Bun" linenums="1"
let customApi: T.ICustomApiSettingsTypes = {
    name: 'Monthly report',
    requestMethod: T.ERequestMethod.GET,
    path: '/reports/monthly',
    apiAccessType: T.EAPIAccessType.TOKEN_ACCESS,
    separateSandboxSettings: {
        enableSeparateSandboxForThis: 'reports',     // the group
        runtime: 'bun',                              // another runtime of the language of the code
        version: '1.4',
        sandboxCount: 1,
        autoRestart: { afterTheseMuchSeconds: 3600 }, // a new sandbox every hour, no request dropped
        resources: { memoryMb: 2048, processors: 2 }, // the most one sandbox of the group may take
        packages: {
            allowAllPackagesOfAdmin: true,           // the packages of the Sandbox Settings, and :
            sandboxPackages: [{ name: 'pdfkit', version: '0.15.0' }],
        },
        // dockerFileOfSandbox: 'FROM {{AM_BASE_IMAGE}}\nRUN apt-get … \n{{AM_PACKAGES}}\n{{AM_RUNNER}}',
    },
};
```
{% endraw %}

| Key | Meaning |
|---|---|
| `enableSeparateSandboxForThis` | The name of the group. Empty : the sandboxes of the language, and the keys below say nothing. |
| `runtime`, `version` | A runtime of the language of the code (`node`, `bun` or `deno` for TypeScript) and a tag of its image. The runtime wins over the one the code names. Absent : the ones of the Sandbox Settings, with the version and Dockerfile they keep for that very runtime (a group on Bun never takes the version of Node.js). |
| `permissions` | For a group on Deno : [what its code may do](/v4/docs/settings/sandboxSettings.html#permissions). Each is `true` (all of it), `false` (nothing) or a list : `{ net: ['api.stripe.com'], run: false }`. One which is left out is the one of the Sandbox Settings. |
| `sandboxCount` | The most sandboxes of the group at a time, on each server : 1 to 50. |
| `resources` | [What one sandbox of the group may take](/v4/docs/settings/sandboxSettings.html#resources) of its server : `memoryMb`, `processors`, `runners`, `runnerMemoryMb`, `sharedMemoryMb`. One which is left out is the one of the Sandbox Settings, `0` is no limit. |
| `packages.sandboxPackages` | The packages of the group, from the registry of its language. |
| `packages.allowAllPackagesOfAdmin` | `true` : the packages of the Sandbox Settings too. A package named in both is installed once, in the version of the group. |
| `dockerFileOfSandbox` | A [Dockerfile](/v4/docs/settings/sandboxSettings.html#dockerfile) of the group, with the same markers. |
| `autoRestart.afterTheseMuchSeconds` | A sandbox of the group gives its place to a new one after this many seconds (60 at least) : the new one starts while the old one still takes the requests, then the old one finishes what it runs. No request fails for it. Empty or `0` : never. The [restart](/v4/docs/settings/sandboxSettings.html#restart-every) of the Sandbox Settings is not the group's. |

- **The custom APIs of a group share it.** Every API of the account which names the same group runs in the same sandboxes : all their packages are there, and what one leaves in `g.shared` the others find. So the group is what they say together : its runtime, version, Dockerfile, sandbox count, restart and resources are said once, in any of them, and an API which names another value than another API of the group is refused when it is saved : `The custom API 'monthly' of the group 'reports' names the version '1.3' : …`. Name it in one of them only, or the same in each.
- **The hooks of the versions of the API** run in the sandboxes of its group too, in the same request.
- The group gets an image of its own (shared with any account which has the same settings), built when the API is saved.
- Changing the settings of a group starts its sandboxes anew on every server. Other `resources` alone build no image, and no request fails for them.
- Settings which can not be made are refused when the API is saved, in words : a runtime of another language, a version too old for its runtime, a package its registry does not take, a Dockerfile with `CMD`, a sandbox count out of range, less memory than its runtime needs. So is a `runtime`, `version`, `sandboxCount` or `resources` without a group : it would change nothing.
- With [`runOnNativeProcess`](/v4/docs/apis-all/custom-apis/user-created-custom-api.html#native-process) the code runs on the machine of the server : on the runtime of its group, with the packages of its group. The version, Dockerfile, sandbox count, restart and resources are the ones of sandboxes : it has none.
- [API Testing](/v4/docs/features/developer-tools.html#api-testing-page) of the admin panel, sending [`x-am-meta: true`](/v4/docs/apis-all/header/requestHeader.html#x-am-meta), is told the group in `runBy` (`enableSeparateSandboxForThis`, `runtime`, `port`) ; [`x-am-run-in-sandbox`](/v4/docs/apis-all/header/requestHeader.html#x-am-run-in-sandbox) picks among the oldest sandboxes of the group.

## Related

- [Custom APIs](/v4/docs/apis-all/custom-apis/user-created-custom-api.html) · [Automatic caching](/v4/docs/features/automatic-caching.html) · [Auth of a database user](/v4/docs/authorization/AMDB.html)
