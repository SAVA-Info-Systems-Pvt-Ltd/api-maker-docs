---
title: "How API Maker Works: APIs, Permissions and Where Your Code Runs"
description: The big picture of API Maker in simple words - what happens when an app calls an API, the kinds of APIs, who may call what, and where your own code runs.
keywords: how API Maker works, API Maker architecture, request lifecycle, API families, API user, groups, tokens, sandbox, hooks, schema
---

# How API Maker works

API Maker is a program that runs on a server. Your apps call it over the internet. It talks to your databases and runs your own code. This page shows each part once, in simple words, so the rest of the docs make sense.

!!! abstract "In short"
    - Your app calls a **URL**. API Maker checks **who** calls, runs the API, and answers in JSON.
    - Every table gets **ready-made APIs**. Your own logic goes in **custom APIs** and **hooks**.
    - Each app has a login : an **API user**. Its **groups** list what it may call.
    - Your code runs in **sandboxes** : small containers, apart from API Maker.

<!-- am-video: how-api-maker-works -->

## API Maker in one picture

--8<-- "docs/v4/common/diagrams/big-picture.html"

You do three things, in this order :

1. **Install it.** [API Maker Launchpad](/v4/docs/getting-started/local-run.html) does it in a few clicks.
2. **Build in the admin panel.** Connect a database, and its tables have APIs. Add your code where you need it.
3. **Call it from your apps.** Each app gets a login and a list of what it may call.

## What happens when your app calls an API

--8<-- "docs/v4/common/diagrams/request-lifecycle.html"

1. **Your app calls a URL**, for example `GET /api/schema/admin/mongodb/shop/products?limit=10`. It sends its token in the header `x-am-authorization`.
2. **API Maker checks the token.** No valid token : `401`. A token whose groups do not allow this API : `403`.
3. **Your pre hooks run**, if you wrote some. A hook can change the request : for example, keep a person to their own rows.
4. **The API runs.** It reads or writes the database, or runs your function. With caching on, a read can come from the cache.
5. **Your post hooks run**, if you wrote some. They can change the answer.
6. **API Maker answers** : `{ "success": true, "statusCode": 200, "data": … }`. When something is wrong, `errors` takes the place of `data`.

More : [the answer](/v4/docs/apis-all/response-format.html) · [the headers](/v4/docs/apis-all/header/requestHeader.html) · [error messages](/v4/docs/apis-all/error-codes.html).

## The kinds of APIs

--8<-- "docs/v4/common/diagrams/api-families.html"

| Kind | Its URL starts with | What it is |
|---|---|---|
| Schema APIs | `/api/schema/` | The ready-made APIs of a table. They check every write against the [schema](/v4/docs/schema/schema.html) of the table : types, rules, default values. |
| Generated APIs | `/api/gen/` | The same APIs, without the checks of a schema. |
| Custom APIs | `/api/custom-api/` | [Your own function](/v4/docs/apis-all/custom-apis/user-created-custom-api.html), behind a path you choose. |
| System APIs | `/api/system-api/` | Ready-made tools : [tokens](/v4/docs/apis-all/system-apis/system-generated-token-api.html), encryption, the cache, indexes. |

Your code can also run without a URL : [hooks](/v4/docs/apis-all/hooks/preHook-api.html) (before or after an API), [events](/v4/docs/apis-all/events/user-created-events-api.html) (after something happened), [schedulers](/v4/docs/apis-all/schedulers/user-created-schedulers-api.html) (on a timer) and [WebSocket events](/v4/docs/pages/web-socket-event-page.html) (live messages to your apps).

In a URL, `admin` is the **user path** of the account which owns the APIs. The first account of a new installation has `admin`. Each [developer account](/v4/docs/features/team-work.html#developer-accounts) has a path of its own. [All APIs at a glance](/v4/docs/apis-all/overview.html) lists every API with its URL.

## Who may call what { #the-two-gates }

--8<-- "docs/v4/common/diagrams/token-flow.html"

There are two gates.

- **The API gate : which app.** Each app gets an **API user** : a username and a password. The app trades them for a token at the [token API](/v4/docs/apis-all/system-apis/system-generated-token-api.html), then sends the token on every call. The **groups** of the API user list the APIs, tables and fields it may use. See [API users](/v4/docs/apis-security/api-user-permission.html) and [groups](/v4/docs/apis-security/api-group-permission.html).
- **The row gate : which person.** When people sign in to your app, a second token says who the person is, in `x-am-user-authorization`. A pre hook then keeps each person to their own rows. See [sign-in of your users](/v4/docs/authorization/AMDB.html).

A new account starts with an API user `default` and a group `Default`, which allows everything. The password of `default` is kept in the default secret, at `common.apiUserPasswords.default`. It is empty on a new account, unless your installation sets one : type one there before you ask for a token. Before you go live, replace both : one small group per screen of your app, as [Handle role based permissions](/v4/docs/authorization/handle-role-based-permissions.html) shows.

Some APIs need no token at all : set their access to public (`IS_PUBLIC`) in their [settings](/v4/docs/settings/apiSettings.html).

## Where your code runs { #where-your-code-runs }

--8<-- "docs/v4/common/diagrams/sandboxes.html"

- **In a sandbox, by default.** A sandbox is a Docker container, apart from API Maker. API Maker starts more of them when many calls come. A call has a time limit : 13 seconds unless you set another. See [Sandbox settings](/v4/docs/settings/sandboxSettings.html).
- **On the machine, when you ask.** Code marked **Run on native process** runs next to API Maker, without Docker. It is faster and less isolated : use it for a browser with [Playwright](/v4/docs/guides/browser-automation.html), or the lowest delay. See [native process](/v4/docs/apis-all/custom-apis/user-created-custom-api.html#native-process).
- **In TypeScript or JavaScript**, on Node.js, Bun or Deno. [API Maker Enterprise](/v4/docs/enterprise/index.html) adds Python, PHP, C#, Go, Rust, Java and Kotlin. See [Languages](/v4/docs/languages/index.html).
- **With one object, `g`.** Your code gets the request (`g.req`), the answer (`g.res`) and every API of API Maker (`g.sys.db`, `g.sys.system`, `g.sys.cache`). See [the global object g](/v4/docs/pre-defined-terms/global-object-g.html).

You write the code in the admin panel, with completion of your tables and fields. Or in your own editor : the [local client](/v4/docs/features/developer-tools.html#your-own-editor) keeps a folder in sync, both ways.

## What runs on a server

--8<-- "docs/v4/common/diagrams/install-topology.html"

- **API Maker** : one program, kept running by systemd. It uses every core of the server.
- **A reverse proxy** (Caddy, Ferron or Pingap) in front of it, for HTTPS.
- **Redis**, in Docker : it keeps the cache. The settings and the code of API Maker are in SQLite, inside API Maker, or in MongoDB : [which one to choose](/v4/docs/features/where-api-maker-keeps-its-data.html). Your own data stays in your databases.
- **The sandboxes** of your code.
- **The admin panel**, served by API Maker itself.

You do not set this up by hand : [Launchpad does it](/v4/docs/getting-started/install-on-server.html). For more servers, see the [architectures](/v4/docs/getting-started/install-on-server.html#architectures).

## What happens when you save a row

--8<-- "docs/v4/common/diagrams/schema-pipeline.html"

A schema API checks a row before it reaches the database. It trims spaces, fixes types and fills default values, then runs the rules of the schema and your own checks. When something is wrong, you get `400` with every problem at once, and nothing is saved. See [Table schema](/v4/docs/schema/schema.html).

## Everything is in Git

Your schemas, APIs, code and settings are files. The admin panel commits them to a Git repository, and another server pulls them : that is how a change ships. Secrets never go to Git. See [Git integration](/v4/docs/Git/git.html).

<!-- am-videos: trailer, admin-panel-tour -->
