---
title: Supabase Queues (pgmq) on Your Own Server
description: "Supabase Queues on API Maker: send, read, pop, archive and delete messages with supabase-js, the rights of each queue, and a Queues page in the panel."
keywords: supabase queues, pgmq, pgmq_public, postgres message queue, background jobs, self-hosted, api maker
---

# Queues

Supabase Queues are pgmq : queues of messages kept in PostgreSQL. API Maker answers them as Supabase does. Your app calls the same functions with supabase-js.

!!! abstract "In short"
    - pgmq runs in your database : a function or a trigger can send a message in the same transaction as its writes.
    - Apps call `send`, `send_batch`, `read`, `pop`, `archive` and `delete` of the schema `pgmq_public`.
    - Grants and row level security decide who sends and who reads.
    - The panel's Queues page makes queues and shows their messages.

## Turn them on

In the panel, open **Supabase → Queues** :

1. **Turn it on** : pgmq is turned on in the database.
2. **Expose to the API** : the six functions of `pgmq_public` are made, with their grants, the same SQL as Supabase's dashboard runs. `pgmq_public` is added to `[api] schemas` of `config.toml`.
3. **New queue** : give it a name, then **Make the queue**.

A project moved from Supabase already has its queues and the functions of `pgmq_public` in its database. Only the list of schemas has to name it :

```toml
[api]
schemas = ["public", "graphql_public", "pgmq_public"]
```

With a migration, a queue is made like this :

```sql
create extension if not exists pgmq;
select pgmq.create('emails');
```

## Use them from your app

```ts
const queues = supabase.schema('pgmq_public')

// Send : the id of the message.
const { data: ids } = await queues.rpc('send', {
  queue_name: 'emails',
  message: { to: 'ann@example.com' },
  sleep_seconds: 0,
})

// Read : the messages stay in the queue, hidden for 30 seconds.
const { data: messages } = await queues.rpc('read', { queue_name: 'emails', sleep_seconds: 30, n: 5 })

// Done with one : archive it (it is kept in the archive), or delete it.
await queues.rpc('archive', { queue_name: 'emails', message_id: messages[0].msg_id })

// Pop : read and delete at once.
const { data: popped } = await queues.rpc('pop', { queue_name: 'emails' })
```

| Function | Arguments | Answer |
|---|---|---|
| `send` | `queue_name`, `message`, `sleep_seconds` (0 by default) | The id of the message. |
| `send_batch` | `queue_name`, `messages` (a list), `sleep_seconds` | The ids. |
| `read` | `queue_name`, `sleep_seconds` (how long a message read stays hidden), `n` (how many) | The messages. |
| `pop` | `queue_name` | The next message, now removed. |
| `archive` | `queue_name`, `message_id` | `true` when the message was there. |
| `delete` | `queue_name`, `message_id` | `true` when the message was there. |

A message is `{ msg_id, read_ct, enqueued_at, vt, message, headers }` : `read_ct` counts its reads, `vt` is when a read sees it again.

## Who may use a queue

The functions run as the caller. The caller needs rights on the tables of the queue : `pgmq.q_<name>`, and `pgmq.a_<name>` for its archive.

- The secret key (the service role) uses every queue.
- The anon key gets nothing, unless you grant it.
- To let signed-in users use a queue, tick **Signed-in users may use it** when you make it. Or grant it yourself :

```sql
grant select, insert, update, delete on pgmq.q_emails to authenticated;
grant select, insert on pgmq.a_emails to authenticated;
```

- With row level security on, add policies, as for any table :

```sql
alter table pgmq.q_emails enable row level security;
create policy "Signed-in users use the queue" on pgmq.q_emails
  for all to authenticated using (true) with check (true);
```

Without a right, the answer is PostgreSQL's `42501` (permission denied), as on Supabase.

A dump of `pg_dump` leaves the queues out. The copy of [Back up, and restore](production.md#backups) has them, with the messages which wait.

## In the panel

| Part | What you do there |
|---|---|
| pgmq | See its version. Turn it on. |
| Apps | See whether apps reach the queues. Expose them to the API. |
| Queues | Each queue : messages waiting, messages sent in all, the age of the oldest one. Empty a queue. Drop it. |
| New queue | A name, row level security, signed-in users, unlogged (faster, but lost if the database crashes). |
| Messages | The newest 100 messages waiting, or archived. Send a message. Archive or delete one. |

## Related

- [Database REST](rest.md) : `rpc()` calls, the same keys and errors.
- [Authorization and policies](policies.md) : grants and row level security.
- [GraphQL](graphql.md) : the other database extension of Supabase.
