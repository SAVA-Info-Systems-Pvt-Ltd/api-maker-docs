---
title: Get Secret Key Example
description: Example showing how to retrieve secret keys securely in API Maker applications.
keywords: get, secret, key, example, g.sys.system.getSecret, get secret from code, code example, API Maker
---

<!-- --8<-- [start:body] -->

`g.sys.system.getSecret` calls the [get secret system API](/v1/docs/apis-all/system-apis/system-generated-get-secret-by-name-api.html) from your code, whatever the settings of that API say about HTTP callers.


### Get secret System API

Get secret using global object 'g'.

- Get only one secret key value.

```typescript linenums="1"
await g.sys.system.getSecret("common.secret");
```

- Get multiple secret keys values.

```typescript linenums="1"
await g.sys.system.getSecret(["common.secret","common.secret"]);
```

<!-- --8<-- [end:body] -->

## Related

- [Get secret system API](/v1/docs/apis-all/system-apis/system-generated-get-secret-by-name-api.html) · [All system APIs from code](/v1/examples/sys/system/system.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
