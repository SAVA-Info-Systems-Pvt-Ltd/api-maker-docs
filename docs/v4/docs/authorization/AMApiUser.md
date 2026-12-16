---
title: Auth of an API User
description: The first gate of every call - the token of an API user in x-am-authorization, how to get and refresh it, and what g.req.auth.authAMUser gives your code.
keywords: x-am-authorization, API user token, authAMUser, refresh token, expiresInSeconds, API Maker
---

# Auth of an API user

Every non-public API needs the token of an [API user](/v4/docs/apis-security/api-user-permission.html) : the application calling. It is the first of the [two gates](/v4/docs/getting-started/how-it-works.html#the-two-gates).

<div class="am-facts" markdown>

| | |
|---|---|
| Header | `x-am-authorization: <token>` |
| Get it | `POST /api/system-api/<user path>/token` with `{ "u", "p", "expiresInSeconds"? }` |
| Answer | `{ "token", "refresh_token", "expires_in" }` |
| In code | `g.req.auth.authAMUser` : the API user, with its name and groups. |

</div>

```json title="Get the token"
{ "u": "default", "p": "12345", "expiresInSeconds": 259200 }
```

=== "TypeScript"

    ```typescript title="Who is calling"
    const apiUser = g.req.auth.authAMUser;
    g.logger.log(apiUser.name, apiUser.groups);
    ```

=== "Python"

    ```python title="Who is calling"
    api_user = g.req.auth.authAMUser
    g.logger.log(api_user.name, api_user.groups)
    ```

=== "PHP"

    ```php title="Who is calling"
    $apiUser = $g->req->auth->authAMUser;
    $g->logger->log($apiUser->name, $apiUser->groups);
    ```

=== "C#"

    ```csharp title="Who is calling"
    var apiUser = g.Req.Auth.GetObject("authAMUser");
    g.Logger.Log(apiUser.GetString("name"), apiUser["groups"]);
    ```

=== "Go"

    ```go title="Who is calling"
    apiUser := g.Req.Auth().Map("authAMUser")
    g.Logger.Log(apiUser.String("name"), apiUser.List("groups"))
    ```

=== "Rust"

    ```rust title="Who is calling"
    let api_user = &g.req.auth()["authAMUser"];
    g.logger.log(format!("{} {}", api_user["name"], api_user["groups"]));
    ```

=== "Java"

    ```java title="Who is calling"
    JsonObject apiUser = g.req.getAuth().getObject("authAMUser");
    g.logger.log(apiUser.getString("name"), apiUser.getList("groups"));
    ```

=== "Kotlin"

    ```kotlin title="Who is calling"
    val apiUser = g.req.auth.getObject("authAMUser")
    g.logger.log(apiUser.getString("name"), apiUser.getList("groups"))
    ```

- `expiresInSeconds` is optional : **Tokens Expire After** of the [Deployment Settings](/v4/docs/am-resources/api-maker-configurations.html#security-apis) otherwise, 72 hours by default. Refresh with `{ "refresh_token" }` while the refresh token is valid (`refreshTokenValidForS` after the token expired, 900 seconds by default).
- The groups of the API user decide which APIs, tables and fields the application reaches. A person token, when the API asks for one, narrows it further.

## Related

- [Get token API](/v4/docs/apis-all/system-apis/system-generated-token-api.html) · [Auth of a database user](/v4/docs/authorization/AMDB.html) · [Handle role based permissions](/v4/docs/authorization/handle-role-based-permissions.html)
