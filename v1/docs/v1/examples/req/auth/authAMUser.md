---
title: Authenticate API User Example
description: Learn how to validate an API user using the x-am-authorization header in API Maker with a clear, working example.
keywords: authenticate, api, user, example, g.req, code example, API Maker
---

<!-- --8<-- [start:body] -->


### Authorization of AM API user

To get the value of request header `x-am-authorization`, use `g.req.auth.authAMUser`.

```ts
const am_api_user_auth = g.req.auth.authAMUser;
```

### Get token of API user

- For more information [click here](/v1/docs/apis-all/system-apis/system-generated-token-api.html).

```json linenums="1"
{
    "authTokenType": "AM",
    "authTokenAM": {
        "u": "API_user_username",
        "p": "API_user_password"
    }
}
```

<!-- --8<-- [end:body] -->

## Related

- [The global object g](/v1/docs/pre-defined-terms/global-object-g.html) · [Custom APIs](/v1/docs/apis-all/custom-apis/user-created-custom-api.html)
