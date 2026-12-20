---
title: Events and Listeners
description: Events in API Maker - named events with any number of TypeScript listeners, emitted from your code, from the emit-event system API or automatically after an API hit, with the outputs of the listeners returned and infinite chains stopped.
keywords: events, listeners, emit event, event driven, automatic trigger on API hit, g.sys.system.emitEvent, no infinite loop, API Maker
---

# Events and listeners

An event is a name with listeners : TypeScript functions which run when the event is emitted. Your code emits it, a client emits it through the system API, or API Maker emits it on its own after an API you attach it to. Events keep the side effects of an operation (mails, stock, notifications, exports) out of the API which triggers them.

--8<-- "docs/v1/common/diagrams/events-flow.html"

## Create an event

`API Info → Events`, then **+**.

| Field | Meaning |
|---|---|
| Name | The name used to emit it. Unique in the account. |
| Automatically trigger on API hit | On : the event is emitted after every successful call of the APIs listed under it. |
| Trigger on APIs | Instance APIs (an API of a table), custom APIs, system APIs, third party APIs. Several at once. |
| Listeners | One or more, each with a name, a code, a timeout in minutes, versions, and `runOnNativeProcess`. |
| Save response in log | Keep what the listeners returned in the log table. |

## A listener

```typescript linenums="1"
import * as T from 'types';
import * as db from 'db-interfaces';

async function main(g: T.IAMGlobal) {
    const data = g.req.eventData;   // what was emitted
    await g.sys.db.saveSingleOrMultiple({
        instance: 'mongodb', database: 'shop', collection: 'notifications',
        saveData: { order_no: data.order_no, text: `Order ${data.order_no} placed` },
    });
    return { notified: true };      // returned to the emitter
}
module.exports = main;
```

- Every listener gets the same `g` as a custom API : `g.req.eventData` holds the emitted data, `g.sys` reaches every API, `g.logger` writes to the log table.
- Listeners run one after the other, each within its timeout.
- For an **automatic trigger**, `g.req.eventData` is the whole answer of the API which triggered it (`{ success, statusCode, data, … }`), so a listener sees what was saved or read.

## Emit from your code

```typescript linenums="1"
const result = await g.sys.system.emitEvent('order-placed', { order_no: 1001, customer_id: 42 });
// result.outputArr : [ { listenerName: 'send-invoice', output: { notified: true } }, … ]

await g.sys.system.emitEvent('order-placed', order, [ 'send-invoice' ]);   // only these listeners
```

- The third argument names the listeners to run ; absent, every listener runs.
- The emitter gets the output of each listener back, so an event can also be a way to run several pieces of code and collect their results.

## Emit over HTTP

```text
POST /api/system-api/admin/emit-event
```

```json
{ "name": "order-placed", "eventData": { "order_no": 1001 }, "executeListeners": [ "send-invoice" ] }
```

- An array of such objects emits several events in one call. See [Emit event](/v1/docs/apis-all/system-apis/system-generated-emit-event-api.html).

## Chains without loops

A listener may emit another event, which may emit another. API Maker keeps the list of the events already running for the request : an emit which comes back to one of them is stopped, so a chain never becomes an infinite loop. Each level of depth is allowed ; only the cycle is refused.

## Where it fits

| Need | Use |
|---|---|
| Something must happen after an API, in code | An event with an automatic trigger, or a [post hook](/v1/docs/apis-all/hooks/postHook-api.html) when it must change the answer |
| A client must be told live | A [WebSocket event](/v1/docs/pages/web-socket-event-page.html), emitted with `emitEventWS` |
| Something must happen on a schedule | A [scheduler](/v1/docs/apis-all/schedulers/user-created-schedulers-api.html) |

## Good to know

- Events and their listeners are files in Git and deploy with a pull. Listeners have versions.
- Test a listener from the [API testing page](/v1/docs/features/developer-tools.html#api-testing-page) : pick the event, the listener, put the event data in the body and send.
- On the Events page, **Move up** and **Move down** order the listeners, **Grid View** lists every listener of every event, **Clone** copies an event with its listeners and **Copy full event name** gives the name to emit.
- On the native process, `console.log` is not captured : use `g.logger`.
- A [log profile](/v1/docs/logs/log-profile.html) records each listener run.
- Groups grant events : an API user needs a group with the event to emit it through the system API.
