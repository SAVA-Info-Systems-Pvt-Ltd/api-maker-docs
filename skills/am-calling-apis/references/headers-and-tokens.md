# Tokens and headers

## Tokens

```text
POST /api/system-api/<user path>/token
{ "u": "<API user>", "p": "…" }               the application
{ "name": "<DB auth provider>", "u", "p" }   a person
{ "refresh_token": "…" }                     renew
→ { token, refresh_token, expires_in }
```

| Header | Token of |
|---|---|
| `x-am-authorization` | the application : an API user. Always. |
| `x-am-user-authorization` | a person of the users table of the account |
| `x-google-authorization`, `x-azure-authorization`, `x-aws-authorization`, `x-custom-authorization` | a person signed in with Google, Azure AD, AWS Cognito or the account's own provider |

- A token lives 259200 seconds (3 days) unless its provider says otherwise ; its refresh token works 900 seconds
  longer.
- A call passes when a group of the API user grants the API ; with a person token, a group of the person must grant it
  too.
- Keep tokens in memory or in the secure storage of the platform, never in a URL other than the WebSocket address.

## Other headers

| Header | Value |
|---|---|
| `x-am-tenant-username` | the tenant of a multi-tenant instance |
| `x-am-response-case` | `noChange`, `camelCase`, `snakeCase`, `pascalCase`… : the case of the keys of the answer |
| `x-am-content-type-response` | `application/json`, `text/xml`, `text/yaml`, `text/plain`, `text/html`, `application/octet-stream` |
| `x-am-cache-control` | `no_action`, `reset_cache` |
| `x-am-encrypted-payload` | `true` when the body is `{ dataEncFE }` |
| `x-am-get-encrypted-data` | `no_encryption`, `get_only_encryption`, `get_data_and_encryption` |
| `x-am-internationalization` | a language of i18N Management : the messages come in it |
| `x-no-compression` | `true` : never compressed |

Docs : https://docs.apimaker.dev/v4/docs/apis-all/header/requestHeader.html
