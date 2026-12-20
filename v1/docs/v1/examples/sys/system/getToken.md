---
title: Get Token Example
description: Example showing how to generate authentication tokens using API Maker system APIs.
keywords: get, token, example, g.sys.system.getToken, get token from code, code example, API Maker
---

<!-- --8<-- [start:body] -->

`g.sys.system.getToken` calls the [get token system API](/v1/docs/apis-all/system-apis/system-generated-token-api.html) from your code, whatever the settings of that API say about HTTP callers.


### Get token using global object 'g'.

- Token of an API Maker API user: no `name`.

```ts linenums="1"
await g.sys.system.getToken({
    "u": "USER_NAME",
    "p": "USER_PASSWORD"
});
```

- Token of a database user (application user): the `name` of its token generator.

```ts linenums="1"
await g.sys.system.getToken({
    "name": "TOKEN_GENERATOR_NAME",
    "u": "USER_NAME",
    "p": "PASSWORD"
});
```

- Both at once: an array in, an array of tokens out.

```ts linenums="1"
const [apiUser, databaseUser] = await g.sys.system.getToken([
    { "u": "USER_NAME", "p": "USER_PASSWORD" },
    { "name": "TOKEN_GENERATOR_NAME", "u": "USER_NAME", "p": "PASSWORD" }
]);
// apiUser.token goes in x-am-authorization, databaseUser.token in x-am-user-authorization
```

<!-- --8<-- [end:body] -->

## Related

- [Get token system API](/v1/docs/apis-all/system-apis/system-generated-token-api.html) · [All system APIs from code](/v1/examples/sys/system/system.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
