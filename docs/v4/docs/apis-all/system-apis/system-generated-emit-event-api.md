---
title: "Emit Event API: Trigger Your Events"
description: Emit one or several events of API Maker over HTTP with the emit event system API - the event data reaches the listeners, and their outputs come back.
keywords: emit event, trigger event, event listeners, emitEvent, API Maker system API
---

# Emit event

Emits an [event](/v4/docs/apis-all/events/user-created-events-api.html) of the account : its listeners run with the data, and the call answers what they returned.

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--post">POST</span> |
| URL | `/api/system-api/admin/emit-event` : `admin` is the user path of your account |
| Body | `{ name, eventData?, executeListeners? }` or an array of them |
| Answer | `data` : the event with `outputArr`, one entry per listener |
| From code | [`g.sys.system.emitEvent`](#from-code) |

</div>

## The call

```json title="Body"
{ "name": "order-placed", "eventData": { "order_no": 1001 }, "executeListeners": [ "send-invoice" ] }
```

```json title="Answer"
{
    "success": true,
    "statusCode": 200,
    "data": { "name": "order-placed", "eventData": { "order_no": 1001 }, "executeListeners": [ "send-invoice" ], "outputArr": [ { "listenerName": "send-invoice", "output": { "notified": true } } ] }
}
```

```json title="Body : several events"
[
    { "name": "order-placed", "eventData": { "order_no": 1001 } },
    { "name": "stock-changed", "executeListeners": [ "sync-warehouse", "alert-low-stock" ] }
]
```

- `executeListeners` names the listeners to run ; absent, every listener of the event runs.
- A chain which comes back to an event already running is stopped : no infinite loop.

## From code

=== "TypeScript"

    ```typescript
    const result = await g.sys.system.emitEvent('order-placed', { order_no: 1001 }, [ 'send-invoice' ]);
    g.logger.log(result.outputArr);
    ```

=== "Python"

    ```python
    result = await g.sys.system.emit_event('order-placed', {'order_no': 1001}, ['send-invoice'])
    g.logger.log(result.output_arr)
    ```

=== "PHP"

    ```php
    $result = $g->sys->system->emitEvent('order-placed', ['order_no' => 1001], ['send-invoice']);
    $g->logger->log($result->outputArr);
    ```

=== "C#"

    ```csharp
    var result = await g.Sys.System.EmitEvent("order-placed", new { order_no = 1001 }, ["send-invoice"]);
    g.Logger.Log(result.OutputArr);
    ```

=== "Go"

    ```go
    result, err := g.Sys.System.EmitEvent("order-placed", am.M{"order_no": 1001}, "send-invoice")
    if err != nil {
    	return nil, err
    }
    g.Logger.Log(result.OutputArr)
    ```

=== "Rust"

    ```rust
    let result = g.sys.system.emit_event("order-placed", json!({ "order_no": 1001 }), &["send-invoice"])?;
    g.logger.log(json!(result.output_arr));
    ```

=== "Java"

    ```java
    EmittedEvent result = g.sys.system.emitEvent("order-placed", Map.of("order_no", 1001), List.of("send-invoice"));
    g.logger.log(result.getOutputArr());
    ```

=== "Kotlin"

    ```kotlin
    val result = g.sys.system.emitEvent("order-placed", mapOf("order_no" to 1001), listOf("send-invoice"))
    g.logger.log(result.outputArr)
    ```

--8<-- "docs/v4/common/commonText.md:sysFooter"
