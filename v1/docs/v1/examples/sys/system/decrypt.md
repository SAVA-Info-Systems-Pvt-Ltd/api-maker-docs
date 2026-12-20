---
title: Decrypt Data Example
description: Example demonstrating how to decrypt data securely using API Maker’s system API.
keywords: decrypt, data, example, g.sys.system.decrypt, decrypt data from code, code example, API Maker
---

<!-- --8<-- [start:body] -->

`g.sys.system.decrypt` calls the [decrypt data system API](/v1/docs/apis-all/system-apis/system-generated-decrypt-data-api.html) from your code, whatever the settings of that API say about HTTP callers.


### Decrypt System API

Get decrypted data using global object 'g'.
```ts
let decryptedData = await g.sys.system.decrypt("U2FsdGVkX191c+lmyM80ctf4QV18dZ/x17yDh/fRxs4=");
```

<!-- --8<-- [end:body] -->

## Related

- [Decrypt data system API](/v1/docs/apis-all/system-apis/system-generated-decrypt-data-api.html) · [All system APIs from code](/v1/examples/sys/system/system.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
