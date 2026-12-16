---
name: am-calling-apis
description: "Calls the APIs of an API Maker backend from web, mobile or server apps: base address, tokens and headers, the answer envelope, errors, query parameters, WebSockets and encrypted payloads. Use in client code that talks to API Maker."
metadata:
  written-by: docs
  note: "From docs.apimaker.dev. To change it, copy the folder under another name."
---

# Calling the APIs of an API Maker backend

API Maker gives every table of the connected databases ready APIs, and runs the custom APIs of the account. A client
(a web app, a mobile app, another server) calls them over HTTPS with tokens in headers.

## Addresses

| Family | Address |
|---|---|
| Schema APIs of a table | `/api/schema/<user path>/<instance>/<database>/<table>` |
| Generated APIs, no schema | `/api/gen/<user path>/<instance>/<database>/<table>` |
| Custom APIs | `/api/custom-api/<user path><path>` |
| System APIs, all `POST` | `/api/system-api/<user path>/<name>` |
| WebSocket | `wss://<api host>/?x-am-authorization=<token>` |

`<user path>` is the API path of the account (`admin` for the first one). Keep the base address in one setting of the
client : it differs between environments.

## Rules

1. Every call carries the application token : `x-am-authorization`. A call for a person also carries the person token
   in its header (`x-am-user-authorization` for a users table).
2. Get tokens from `POST /api/system-api/<user path>/token` ; renew them with the `refresh_token` before they run out.
3. Read `success` and `data` of the answer ; on `success: false` show `errors[].message`.
4. Filter, sort, page and pick columns with query parameters : the server does the work, the client gets less.
5. Never put a secret of the server in a client : an application token belongs to an API user whose groups grant only
   what that client needs.
6. Use HTTPS (and `wss://`) only.

## Parts

| Part | What |
|---|---|
| [headers-and-tokens](references/headers-and-tokens.md) | the tokens, how to get and renew them, every header |
| [answers-and-errors](references/answers-and-errors.md) | the envelope, status codes, messages to know |
| [table-api-calls](references/table-api-calls.md) | the calls of a table and their query parameters |
| [websockets](references/websockets.md) | events pushed to the client |
| [encrypted-payloads](references/encrypted-payloads.md) | encrypted bodies and answers, and what they protect |
| [swagger-and-clients](references/swagger-and-clients.md) | the OpenAPI document of an API user, generated clients |

Docs : https://docs.apimaker.dev/v4/docs/cheat-sheet.html
