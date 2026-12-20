---
title: How API Maker Works
description: The moving parts of API Maker in one page - the life of a request, the API families on one base URL, the two tokens and the two gates, where your TypeScript code runs, and what the servers look like.
keywords: API Maker architecture, request lifecycle, API families, sandbox, hooks, tokens, groups, Caddy, systemd, Redis, MongoDB
---

# How API Maker works

API Maker is a server you install, not a library you embed. Your apps call it over HTTP, it talks to your databases, and your own TypeScript runs inside it in a sandbox. This page shows the pieces once, so every other page makes sense.

## The life of a request

--8<-- "docs/v1/common/diagrams/request-lifecycle.html"

1. **Your app** calls a URL such as `GET /api/schema/admin/shop/main/customers?limit=10` with the token of its API user in `x-am-authorization`.
2. **Caddy** (installed by the install script) ends HTTPS and forwards to API Maker on port `38246`. WebSockets go to `38245`.
3. **Token and groups** : API Maker checks the token, finds the API user and its [groups](/v1/docs/apis-security/api-group-permission.html), and refuses the call with `401` (no valid token) or `403` (no group grants this API of this table). When the table asks for a person token too, that token is checked the same way.
4. **Pre hooks** you wrote for the instance, the database, the table or this API run in order. They can change the request, add a filter such as "only the rows of this person", answer directly, or throw.
5. **The API** runs : a generated or schema API talks to the database, a custom API runs your function in the sandbox, a system API does its job. With caching on, the answer comes from Redis when it is there.
6. **Post hooks** run with the result and can reshape it, notify, or throw.
7. **The reply** goes back in the [envelope](/v1/docs/apis-all/response-format.html) `{ success, statusCode, data | errors }`, as JSON, XML, YAML or text, with the key case you asked for in the [headers](/v1/docs/apis-all/header/requestHeader.html). WebSocket subscribers of that API or table get their notification.

Every step is logged when a [log profile](/v1/docs/logs/log-profile.html) selects the API, and counted in the analytics dashboard.

## One base URL, several families

--8<-- "docs/v1/common/diagrams/api-families.html"

| Family | URL | What it is | Where it is described |
|---|---|---|---|
| Schema APIs | `/api/schema/<user-path>/<instance>/<database>/<table>/…` | 17 operations per table which apply the [schema](/v1/docs/schema/schema.html) of the table | [All APIs](/v1/docs/apis-all/overview.html) |
| Generated APIs | `/api/gen/<user-path>/<instance>/<database>/<table>/…` | The same 17 operations, schemaless | [All APIs](/v1/docs/apis-all/overview.html) |
| Custom APIs | `/api/custom-api/<user-path>/<your path>` | Your TypeScript function behind the path and method you choose | [Custom APIs](/v1/docs/apis-all/custom-apis/user-created-custom-api.html) |
| System APIs | `/api/system-api/<user-path>/<name>` | Ready made APIs : tokens, encryption, hashing, secrets, Redis keys, cache resets, events, indexes, validations | [System APIs](/v1/docs/apis-all/system-apis/system-generated-token-api.html) |
| Third party APIs | `/api/third-party/<user-path>/<bundle>/<version>/<path>` | Bundles installed from the API Maker store (deprecated, removed in v4) | [Third party APIs](/v1/docs/apis-all/thirdParty-apis/installed-third-party-api.html) |
| Not over HTTP | | [Events](/v1/docs/apis-all/events/user-created-events-api.html), [schedulers](/v1/docs/apis-all/schedulers/user-created-schedulers-api.html), [WebSocket events](/v1/docs/pages/web-socket-event-page.html), [process initializers](/v1/docs/features/process-initializers.html), [migration scripts](/v1/docs/features/database-migration.html), [hooks](/v1/docs/apis-all/hooks/preHook-api.html) and [test cases](/v1/docs/test-cases/test-cases.html) : code API Maker runs for you | |

`<user-path>` is the API path of the admin or developer account which owns the item : `admin` for the first admin account. Each [developer account](/v1/docs/dev-accounts/dev-accounts.html) has its own path, its own instances, secrets and code, on the same server.

## The two tokens and the two gates { #the-two-gates }

--8<-- "docs/v1/common/diagrams/token-flow.html"

- The **API user** is an application : your web app, your mobile app, a partner. It is created on the [API user permissions](/v1/docs/apis-security/api-user-permission.html) page, gets a token from the [token API](/v1/docs/apis-all/system-apis/system-generated-token-api.html) with its username and password, and sends it in `x-am-authorization`. Its [groups](/v1/docs/apis-security/api-group-permission.html) are the **API gate** : which APIs, tables and fields it may read and write.
- The **person** is a row of your own users table, or a Google, Azure AD, AWS Cognito or custom identity. An [auth provider](/v1/docs/authorization/AMDB.html) turns it into a token sent in `x-am-user-authorization` (or the header of the provider). Your code reads it in `g.req.auth`, and a pre hook is the **row gate** : it narrows every request to the rows of that person.
- A new account starts with an API user named `default` (password `12345`, kept in the default secret under `common.apiUserPasswords.default`) and a group `Default` which allows everything. Replace both before you go live : one small group per screen is the pattern described in [Handle role based permissions](/v1/docs/authorization/handle-role-based-permissions.html).
- Public APIs (`apiAccessType: IS_PUBLIC` in the [settings](/v1/docs/settings/apiSettings.html)) skip both tokens.

## Where your code runs

- **The sandbox.** Custom APIs, hooks, events, schedulers, migrations, utility classes and test cases run in Docker containers apart from the API Maker process, with a time limit (`13000` ms by default, the header `x-am-sandbox-timeout` changes it per call) and their own npm packages, installed from the [sandbox settings](/v1/docs/settings/sandboxSettings.html). Every admin account gets its own sandbox containers.
- **The native process.** A custom API with `runOnNativeProcess: true` runs inside API Maker itself, for the few cases that need it : native modules, a browser with [Playwright](/v1/docs/guides/browser-automation.html), or the lowest possible latency. It is faster and less isolated.
- **The global object `g`.** Your code gets one object with the request (`g.req`), the response (`g.res`), every API of API Maker (`g.sys.db`, `g.sys.system`, `g.sys.cache`), a logger and a shared space : [Global object g](/v1/docs/pre-defined-terms/global-object-g.html).
- **TypeScript in the browser.** You write the code in the admin panel, with the types of API Maker (`import * as T from 'types'`) and the interfaces generated from your schemas (`import * as db from 'db-interfaces'`). Or in your own editor, with the [local client](/v1/docs/features/developer-tools.html#your-own-editor) syncing the files both ways.

## The servers

--8<-- "docs/v1/common/diagrams/install-topology.html"

- **API Maker** is a Node.js 22 process run by systemd, as the service `api_maker_be` : systemd starts it when the server boots and again if it stops. `cpuCount` in its [configuration](/v1/docs/am-resources/api-maker-configurations.html) starts one worker per CPU core. Several servers behind Caddy form a cluster : schedulers run once per cluster, WebSocket notifications reach every server through Redis.
- **MongoDB** (a replica set) holds the data of API Maker itself : accounts, schemas, code, settings, logs. Your data stays in your databases.
- **Redis** holds the cache, the auto increment counters and what the servers of a cluster share.
- **The admin panel** is a static site : Caddy serves its files, on port `80` or on the domain you gave it (port `4626` on a server without Caddy, and on your computer with API Maker Local Run). It talks to the same API.
- **Sandboxes** are Docker containers on the same server.
- **Your databases** can be on the same server or anywhere the server can reach. The [connection strings](/v1/docs/Database-connection-string/mongodb-connection-strings.html) live in the default [secret](/v1/docs/secrets/secrets.html).

The [install page](/v1/docs/getting-started/install-on-server.html) shows what the install script sets up ; the [deployment architectures](https://apimaker.dev/architectures) on the website go from one server to a global fleet.

## What happens on a save

--8<-- "docs/v1/common/diagrams/schema-pipeline.html"

A write through a schema API is converted and checked before it reaches the database : keys not in the schema are refused, values get their types, strings are trimmed and cased, your `conversionFun` runs, fields are encrypted or hashed, ids and defaults are filled in, then the rules and your `validatorFun` decide. Everything wrong is answered at once, with `400` and one entry per problem, and nothing is saved. [Table schema](/v1/docs/schema/schema.html) describes every option.

## Everything is in Git

Schemas, settings, custom APIs, hooks, events, schedulers, utility classes, migrations, test cases and the security report are files in a Git repository. The admin panel commits and pushes them ; a Git pull on another server is the deployment. Secrets and notes never go to Git. See [Git integration](/v1/docs/Git/git.html) and [Deploy API Maker](/v1/docs/features/deploy-api-maker.html) for the upgrade of API Maker itself.

<div class="am-next">
    <a href="/v1/docs/getting-started/first-api.html">Next : your first API →</a>
    <a href="/v1/docs/apis-all/overview.html">All APIs at a glance</a>
    <a href="/v1/docs/getting-started/install-on-server.html">Install on a server</a>
</div>
