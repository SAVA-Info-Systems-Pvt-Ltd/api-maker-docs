---
title: Emit WebSocket Event API
description: Push a notification to the WebSocket clients subscribed to a custom event of API Maker with the emit event WS system API, from any server or any code.
keywords: emit event ws, WebSocket notification, push, real-time, emitEventWS, API Maker system API
---

# Emit WebSocket event

Sends the data to every client subscribed to a custom [WebSocket event](/v4/docs/pages/web-socket-event-page.html) whose subscription condition matches, whatever server the client is connected to.

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--post">POST</span> |
| URL | `/api/system-api/admin/emit-event-ws` : `admin` is the user path of your account |
| Body | `{ name, eventData? }` or an array of them |
| Answer | `data` : `true` |
| From code | [`g.sys.system.emitEventWS`](#from-code) |

</div>

## The call

```json title="Body"
{ "name": "default/orders-updated", "eventData": { "recipientId": "42", "order_no": 1001, "status": "SHIPPED" } }
```

```json title="Body : several events"
[
    { "name": "default/orders-updated", "eventData": { "recipientId": "42", "order_no": 1001 } },
    { "name": "stock-alerts", "eventData": { "sku": "WM-1", "qty": 2 } }
]
```

- The event must exist on the WebSocket Events page. A client receives the data when its subscription has no condition, or when the emitted data has the values of its `criteria`.
- To notify one person, put their id in the data and let their client subscribe with that id in `criteria`.

## From code

=== "TypeScript"

    ```typescript
    await g.sys.system.emitEventWS('default/orders-updated', { recipientId: '42', order_no: 1001 });
    ```

=== "Python"

    ```python
    await g.sys.system.emit_event_ws('default/orders-updated', {'recipientId': '42', 'order_no': 1001})
    ```

=== "PHP"

    ```php
    $g->sys->system->emitEventWS('default/orders-updated', ['recipientId' => '42', 'order_no' => 1001]);
    ```

=== "C#"

    ```csharp
    await g.Sys.System.EmitEventWS("default/orders-updated", new JsonObject { ["recipientId"] = "42", ["order_no"] = 1001 });
    ```

=== "Go"

    ```go
    if _, err := g.Sys.System.EmitEventWS("default/orders-updated", am.M{"recipientId": "42", "order_no": 1001}); err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust
    g.sys.system.emit_event_ws("default/orders-updated", json!({ "recipientId": "42", "order_no": 1001 }))?;
    ```

=== "Java"

    ```java
    g.sys.system.emitEventWS("default/orders-updated", Map.of("recipientId", "42", "order_no", 1001));
    ```

=== "Kotlin"

    ```kotlin
    g.sys.system.emitEventWS("default/orders-updated", mapOf("recipientId" to "42", "order_no" to 1001))
    ```

An unknown event answers `400` : `WebSocket event not found with name …`.

--8<-- "docs/v4/common/commonText.md:sysFooter"
