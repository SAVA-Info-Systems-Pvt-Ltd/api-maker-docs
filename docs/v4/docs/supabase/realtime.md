---
title: Supabase Realtime on Your Own Server
description: "/realtime/v1 of API Maker answers Supabase Realtime: database changes with row level security, broadcast, presence, private channels and database webhooks."
keywords: supabase realtime not working, supabase realtime example, supabase realtime delete event, replica identity full, supabase realtime self hosted, supabase realtime alternative, realtime v1, postgres_changes, broadcast, presence, private channels, phoenix, database webhooks, api maker
---

# Realtime

`/realtime/v1` answers the channels of Supabase Realtime on your own server (Phoenix channels, the protocols `1.0.0` and `2.0.0`). supabase-js's `channel()` works unchanged, and no plan counts your connections or messages.

!!! abstract "In short"
    - `postgres_changes` : the inserts, updates and deletes of the tables of the `supabase_realtime` publication, each row checked against the policies for each subscriber.
    - Broadcast from clients (with `self` and `ack`), from `POST /realtime/v1/api/broadcast`, and from the database (`realtime.send`).
    - Presence, and private channels decided by the policies of `realtime.messages`.

--8<-- "docs/v4/common/screens/sb-live-film.html"

## Step by step { #steps }

A board of tasks which moves for everyone who has it open. No message is sent by hand : the app saves a row, PostgreSQL tells the rest.

**1. Say which tables tell**, in a migration. Without the first line a table is silent :

```sql
alter publication supabase_realtime add table public.tasks;
alter table public.tasks replica identity full;   -- for deletes, when you listen with a filter
```

**2. Listen, and say you are there.** One channel carries both : the changes of the table, and who has the board open.

```ts
const room = supabase.channel('team-1', { config: { presence: { key: me.name } } })

room
  .on('postgres_changes', { event: '*', schema: 'public', table: 'tasks', filter: 'team_id=eq.1' },
    ({ eventType, new: task, old }) => {
      if (eventType === 'DELETE') tasks.delete(old.id)
      else tasks.set(task.id, task)
      draw()
    })
  .on('presence', { event: 'sync' }, () => drawPeople(Object.keys(room.presenceState())))
  .subscribe(async status => { if (status === 'SUBSCRIBED') await room.track({ at: Date.now() }) })
```

**3. Load the rows once `status` is `SUBSCRIBED`**, not before. So no change is lost between the two.

**4. See who listens**, on the page **Supabase → Realtime** of the panel :

--8<-- "docs/v4/common/screens/sb-realtime.html"

## Nothing arrives ? { #nothing-arrives }

Look at these in this order :

<div class="am-says" markdown>

| What you see | Why | What to do |
|---|---|---|
| No change at all | The table is not in the publication | `alter publication supabase_realtime add table public.tasks;`. This query lists the ones which are : `select tablename from pg_publication_tables where pubname = 'supabase_realtime';` |
| Nothing, and the page **Realtime** shows the client | The caller may not read the row : a `select` policy hides it | Read the same row with `supabase.from('tasks').select()` as this user. What `select` does not show, Realtime does not tell |
| Changes come, deletes never | You listen with a `filter`. Of a deleted row PostgreSQL tells the primary key alone, so `team_id=eq.1` finds nothing in it | `alter table public.tasks replica identity full;` |
| `old` holds only the `id` | The same reason. With `replica identity full`, an update brings the whole old row. A delete still brings the `id` alone, when the table has Row Level Security | Keep the rows you show in a map by `id` |
| `Token has expired … seconds ago` | A client of your own joins with an old token | supabase-js sends each new token by itself. Without its sign-in, call `supabase.realtime.setAuth(token)` before you join |
| Nothing with a database of your own | `wal_level` is not `logical` | `npx api-maker doctor` says so, and what to run |

</div>

A delete goes to everybody whose filter fits : the row is gone, so no policy can be asked about it. It carries the `id`, and nothing else of the row.

## How fast, how many { #measured }

We let clients listen to the table of tasks, then changed one task. Engine, database and clients ran on one Mac, so no network is in these numbers.

| What | Result |
|---|---|
| From the save to the other browser | 53 ms, the median of 40 changes |
| 1,000 clients listen | A change reached the last of them after 0.12 to 0.13 seconds, five times in a row |
| Memory of the engine | 42 MB before they came, 71 MB with all 1,000 |

API Maker 4.8.1, 29 December 2026.

## Database changes

The engine reads the changes of the database by logical replication, with the SQL of Supabase Realtime itself : each change goes to the subscriptions whose role sees the row (`realtime.apply_rls`), with their filters (`eq`, `neq`, `lt`, `lte`, `gt`, `gte`, `in`, `like`, `ilike`, `match`, `imatch`, `is`, `isdistinct`, each with `not.` too). It needs `wal_level = logical`, as Supabase does : `npx api-maker doctor` checks it.

The engine reads the changes only while something needs them : a client joined to a channel, an API Maker WebSocket client which waits for one of the [events of the tables](#websocket-events-of-the-account), or the [database webhooks](#database-webhooks). A project at rest reads nothing. The replication slots are temporary : they live while the engine reads, and go with it.

## Broadcast and presence

| Part | Done |
|---|---|
| Broadcast from a client, JSON or binary, `self`, `ack` | Yes |
| Broadcast by REST (`POST /realtime/v1/api/broadcast`) | Yes |
| Broadcast from the database (`realtime.send`, `realtime.broadcast_changes`, `realtime.messages`) | Yes |
| The broadcasts of the last days for who joins a private channel later (`broadcast: { replay: { since, limit } }`) | Yes |
| Presence : `track`, `untrack`, `presence_state`, `presence_diff`, a leave when a client goes | Yes |
| Private channels : a join, a broadcast and a track allowed by the policies of `realtime.messages` | Yes |
| A channel ends when its token ends, and when a new token may no longer read it | Yes |
| One project served by several engine processes : what one process's clients and feed make reaches the clients of every process, through Redis | Yes |

## WebSocket events of the account

Each change of a table of the publication is told as the WebSocket event `supabase/realtime/<schema>/<table>` of the project's account too, with Supabase's payload (`schema`, `table`, `commit_timestamp`, `eventType`, `new`, `old`, `errors`). API Maker's own WebSocket clients hear the table, with the conditions of their subscriptions. The importer writes one event per table : its code (who may hear it) lets in the secret key only, until you open it. A client is told that it is registered once the engine reads the changes : what is written from then on reaches it.

The [database webhooks](#database-webhooks) are told the same way, as `supabase/webhooks/<name>`.

The code of your server tells API Maker's WebSocket clients too, with [`g`](g.md) : `await g.sys.system.emitEventWS('order-paid', { orderId: 42 })`.

## Database webhooks { #database-webhooks }

The webhooks of Supabase's Dashboard (`supabase_functions.http_request`) are delivered by the engine, from the change feed of the database (`[webhooks] mode = "events"`, the default of an import which finds them) : every change of their table counts, whoever wrote it, and each is sent once in the cluster, with Supabase's payload (`type`, `table`, `record`, `schema`, `old_record`), its method, headers, parameters and time limit. A webhook gets the changes of its table in the order they were made. An Edge Function of the project is called inside the engine. The page **Webhooks** of the panel shows the deliveries. `[webhooks] mode = "database"` keeps the triggers : pg_net sends, as before.
