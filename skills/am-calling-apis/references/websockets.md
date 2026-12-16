# WebSockets

```javascript
const ws = new WebSocket('wss://host/?x-am-authorization=' + token);
// once CONNECTED came :
ws.send(JSON.stringify({
  objType: 'REGISTER',
  onEvents: [{
    eventType: 'INSTANCES',
    apiName: 'SCHEMA_GET_ALL',
    instance: 'mongodb', database: 'shop',
    collection: 'orders',
    getEventData: true,
  }],
}));
```

| Message | |
|---|---|
| `CONNECTED` | the first one : send `REGISTER` |
| `REGISTER` | `validOnEvents` with their `eventId`, `invalidOnEvents` with why |
| `NOTIFICATION` | `{ eventId, eventData }` after each successful call |
| `UNREGISTER` | send `{ objType: 'UNREGISTER', onEvents: [eventId] }` |
| `TOKEN_VALIDATION` | a token is wrong or ran out : then close `1000` |

| Key of a subscription | |
|---|---|
| `eventType` | `INSTANCES`, `CUSTOM_APIS`, `SYSTEM_APIS`, `CUSTOM_WS_EVENTS` |
| `apiName` | an API id, a custom API, a system API id, or an event name |
| `condition` | `{ conditionType: 'RESPONSE', criteria: { recipientId: 42 } }` |
| `select` | the fields to send |
| `getEventData` | `false` : only the fact that it happened |

- Close `1000` : the tokens no longer let it in. Close `1001` : the server stops ; connect and `REGISTER` again.
- Groups grant the events ; subscriptions end with the connection.

Docs : https://docs.apimaker.dev/v4/docs/pages/web-socket-event-page.html
