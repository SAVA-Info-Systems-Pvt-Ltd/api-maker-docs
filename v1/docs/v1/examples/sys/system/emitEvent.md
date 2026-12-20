---
title: Emit Event Example
description: emonstrates triggering application events to initiate workflows with API Maker.
keywords: emit, event, example, g.sys.system.emitEvent, emit event from code, code example, API Maker
---

<!-- --8<-- [start:body] -->

`g.sys.system.emitEvent` calls the [emit event system API](/v1/docs/apis-all/system-apis/system-generated-emit-event-api.html) from your code, whatever the settings of that API say about HTTP callers.


### Emit event System API

Emit event using global object 'g'.

```ts linenums="1"
await g.sys.system.emitEvent("EVENT_NAME", "EVENT_DATA", ["LISTENERS_NAME"]);
```

<!-- --8<-- [end:body] -->

## Related

- [Emit event system API](/v1/docs/apis-all/system-apis/system-generated-emit-event-api.html) · [All system APIs from code](/v1/examples/sys/system/system.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html)
