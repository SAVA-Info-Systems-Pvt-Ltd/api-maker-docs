---
title: Supabase Realtime on Your Own Server
description: "/realtime/v1 of API Maker answers Supabase Realtime: database changes with row level security, broadcast, presence, private channels and database webhooks."
keywords: supabase realtime self hosted, supabase realtime alternative, realtime v1, postgres_changes, broadcast, presence, private channels, phoenix, database webhooks, api maker
---

# Realtime

`/realtime/v1` answers the channels of Supabase Realtime on your own server (Phoenix channels, the protocols `1.0.0` and `2.0.0`). supabase-js's `channel()` works unchanged, and no plan counts your connections or messages.

!!! abstract "In short"
    - `postgres_changes` : the inserts, updates and deletes of the tables of the `supabase_realtime` publication, each row checked against the policies for each subscriber.
    - Broadcast from clients (with `self` and `ack`), from `POST /realtime/v1/api/broadcast`, and from the database (`realtime.send`).
    - Presence, and private channels decided by the policies of `realtime.messages`.

## Database changes

The engine reads the changes of the database by logical replication, with the SQL of Supabase Realtime itself : each change goes to the subscriptions whose role sees the row (`realtime.apply_rls`), with their filters (`eq`, `neq`, `lt`, `lte`, `gt`, `gte`, `in`). It needs `wal_level = logical`, as Supabase does : `npx api-maker doctor` checks it.

The engine reads the changes only while something needs them : a client joined to a channel, an API Maker WebSocket client which waits for one of the [events of the tables](#websocket-events-of-the-account), or the [database webhooks](#database-webhooks). A project at rest reads nothing. The replication slots are temporary : they live while the engine reads, and go with it.

## Broadcast and presence

| Part | Done |
|---|---|
| Broadcast from a client, JSON or binary, `self`, `ack` | Yes |
| Broadcast by REST (`POST /realtime/v1/api/broadcast`) | Yes |
| Broadcast from the database (`realtime.send`, `realtime.messages`) | Yes |
| Presence : `track`, `untrack`, `presence_state`, `presence_diff`, a leave when a client goes | Yes |
| Private channels : a join, a broadcast and a track allowed by the policies of `realtime.messages` | Yes |
| One project served by several engine processes : what one process's clients and feed make reaches the clients of every process, through Redis | Yes |

## WebSocket events of the account

Each change of a table of the publication is told as the WebSocket event `supabase/realtime/<schema>/<table>` of the project's account too, with Supabase's payload (`schema`, `table`, `commit_timestamp`, `eventType`, `new`, `old`, `errors`). API Maker's own WebSocket clients hear the table, with the conditions of their subscriptions. The importer writes one event per table : its code (who may hear it) lets in the secret key only, until you open it. A client is told that it is registered once the engine reads the changes : what is written from then on reaches it.

The [database webhooks](#database-webhooks) are told the same way, as `supabase/webhooks/<name>`.

The code of your server tells API Maker's WebSocket clients too, with [`g`](g.md) : `await g.sys.system.emitEventWS('order-paid', { orderId: 42 })`.

## Database webhooks { #database-webhooks }

The webhooks of Supabase's Dashboard (`supabase_functions.http_request`) are delivered by the engine, from the change feed of the database (`[webhooks] mode = "events"`, the default of an import which finds them) : every change of their table counts, whoever wrote it, and each is sent once in the cluster, with Supabase's payload (`type`, `table`, `record`, `schema`, `old_record`), its method, headers, parameters and time limit. A webhook gets the changes of its table in the order they were made. An Edge Function of the project is called inside the engine. The page **Webhooks** of the panel shows the deliveries. `[webhooks] mode = "database"` keeps the triggers : pg_net sends, as before.
