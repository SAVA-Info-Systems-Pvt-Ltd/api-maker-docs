---
title: Hash Data Example
description: Learn how to hash data for secure storage and verification with API Maker examples.
keywords: hash, data, example, g.sys.system.hash, hash data from code, code example, API Maker
---

<!-- --8<-- [start:body] -->

`g.sys.system.hash` calls the [hash data system API](/v1/docs/apis-all/system-apis/system-generated-hash-data-api.html) from your code, whatever the settings of that API say about HTTP callers.


### Hash System API

Get hash of the given data using the global object 'g'.
```ts
let hashData = await g.sys.system.hash({ "Name": "Alice" });
```

<!-- --8<-- [end:body] -->

## Related

- [Hash data system API](/v1/docs/apis-all/system-apis/system-generated-hash-data-api.html) · [All system APIs from code](/v1/examples/sys/system/system.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
