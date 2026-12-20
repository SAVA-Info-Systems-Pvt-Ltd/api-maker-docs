---
title: Encrypt Data Example
description: See how to securely encrypt data using API Maker’s system API with a working example.
keywords: encrypt, data, example, g.sys.system.encrypt, encrypt data from code, code example, API Maker
---

<!-- --8<-- [start:body] -->

`g.sys.system.encrypt` calls the [encrypt data system API](/v1/docs/apis-all/system-apis/system-generated-encrypt-data-api.html) from your code, whatever the settings of that API say about HTTP callers.


### Encrypt System API

Get encrypted data using global object 'g'.
```ts
let encryptedData = await g.sys.system.encrypt({
    "data": {
        "name": "Bob"
    }
});
```

<!-- --8<-- [end:body] -->

## Related

- [Encrypt data system API](/v1/docs/apis-all/system-apis/system-generated-encrypt-data-api.html) · [All system APIs from code](/v1/examples/sys/system/system.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
