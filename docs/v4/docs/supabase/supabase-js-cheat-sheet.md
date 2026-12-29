---
title: "supabase-js Cheat Sheet: Queries, Auth, Storage and API Maker g"
description: "The most used supabase-js calls on one page: select, filters, joins, upsert, rpc, auth, storage, realtime. Then g, the calls of API Maker's code."
keywords: supabase-js cheat sheet, supabase js examples, supabase select, supabase filter, supabase join, supabase upsert, supabase rpc, supabase auth example, supabase storage upload, supabase realtime example, createClient, g.sys, createG, getAllGen, executeQuery, getLock, api maker
---

# supabase-js cheat sheet

The calls of supabase-js an app uses most, ready to copy. They work on Supabase, and on API Maker with the same code ([keep supabase-js](keep-supabase-js.md)) : the conformance tests of API Maker run most of them, and compare the answers with the ones Supabase gave. The last part, [`g`](#g), is API Maker's own : the calls of its code, for your server.

!!! abstract "In short"
    - Every call answers `{ data, error }` : look at `error` first.
    - `from()` reads and writes tables, `rpc()` calls SQL functions, `auth` signs people in, `storage` keeps files, `channel()` listens, `functions.invoke()` calls Edge Functions.
    - An error has a `code` : the [error codes](error-codes.md) page says what each one means.
    - On API Maker, your server also gets [`g`](#g) : the calls of API Maker's code, as a custom API makes them.

## Try it in a minute { #try }

Copy this into `try.mjs`, put your own table in, and run `node try.mjs`. The URL and the key of a project on your computer come from `npx api-maker supabase status -o env`, or from `supabase status -o env`.

```js title="try.mjs"
import { createClient } from '@supabase/supabase-js'

const supabase = createClient('http://127.0.0.1:54321', 'sb_publishable_…')

const { error: refused } = await supabase.auth.signInWithPassword({ email: 'maya@studio-north.example', password: '…' })
if (refused) throw refused

const { data, error } = await supabase
  .from('tasks')
  .select('id, title, status, project:projects(name)')
  .neq('status', 'done')
  .order('due_on')
  .limit(3)

console.log(error ?? data)
process.exit()
```

And what came back from our sample project, a board of tasks :

```js
[
  { id: 5, title: 'Send the invoice to the printer', status: 'todo', project: { name: 'Autumn sale' } },
  { id: 3, title: 'Check the site on a phone', status: 'todo', project: { name: 'New website' } },
  { id: 6, title: 'Plan the posts for social media', status: 'doing', project: { name: 'Autumn sale' } }
]
```

An empty list, and no error ? Then a [policy](policies.md) hides the rows from this user. An error ? [Paste it here](error-codes.md).

## The client

```ts
import { createClient } from '@supabase/supabase-js'      // on API Maker, or : '{{ am.client_js }}'
import type { Database } from './database.types'

const supabase = createClient<Database>(process.env.SUPABASE_URL!, process.env.SUPABASE_PUBLISHABLE_KEY!)
```

| Key | Who holds it | What it may do |
|---|---|---|
| Publishable (`sb_publishable_…`), or the legacy `anon` | Browsers, mobile apps | What your policies allow |
| Secret (`sb_secret_…`), or the legacy `service_role` | Servers only, never a browser | Everything : it passes every policy |

The types come from your database : `supabase gen types typescript`, or `npx api-maker supabase gen types typescript`. The two files are the same.

## Read rows { #select }

```ts
// Every column, then some columns
await supabase.from('tasks').select('*')
await supabase.from('tasks').select('id, title, status')

// One row : an error when there is none, or more than one. maybeSingle() gives null when there is none
await supabase.from('tasks').select().eq('id', 7).single()
await supabase.from('tasks').select().eq('id', 7).maybeSingle()

// Rename a column, cast it, read inside a JSON column
await supabase.from('tasks').select('id, name:title, priority::text, points:metadata->points, label:metadata->>label')

// Order, the first ten, a page
await supabase.from('tasks').select().order('due_on', { ascending: true, nullsFirst: true }).limit(10)
await supabase.from('tasks').select().order('id').range(20, 29)

// A page and the number of all rows ; the number alone
const { data, count } = await supabase.from('tasks').select('id', { count: 'exact' }).range(0, 9)
await supabase.from('tasks').select('*', { count: 'exact', head: true })

// Another schema (it must be in [api] schemas), CSV
await supabase.schema('reporting').from('team_stats').select('*')
await supabase.from('tasks').select('id, title').csv()
```

## Read related tables { #joins }

Foreign keys make the joins. No SQL to write.

```ts
// Each task with its project (many to one)
await supabase.from('tasks').select('title, project:projects(name)')

// Each project with its tasks, or with their number (one to many)
await supabase.from('projects').select('name, tasks(title)')
await supabase.from('projects').select('name, tasks(count)')

// Through a table in between (many to many)
await supabase.from('tasks').select('title, labels(name)')

// Two foreign keys to one table : name the one you mean
await supabase.from('tasks').select('title, assignee:profiles!tasks_assignee_id_fkey(username)')

// Only the tasks whose project is named Telescope
await supabase.from('tasks').select('title, projects!inner(name)').eq('projects.name', 'Telescope')

// The fields of the project beside the fields of the task
await supabase.from('tasks').select('title, ...projects(project_name:name)')

// Order and limit inside the related table
await supabase.from('projects').select('name, tasks(title)')
  .order('title', { referencedTable: 'tasks' })
  .limit(3, { referencedTable: 'tasks' })
```

## Sums, averages and groups { #aggregates }

Off until you turn them on, on Supabase and on API Maker. Run this once : `alter role authenticator set pgrst.db_aggregates_enabled = 'true'; notify pgrst, 'reload config';`

```ts
// The whole table : one answer
await supabase.from('tasks').select('count(), priority.sum(), average:priority.avg()')

// One row per status : the other columns are the groups
await supabase.from('tasks').select('status, count(), priority.max()')

// One sum per project
await supabase.from('projects').select('name, tasks(count(), priority.sum())')
```

Anything else in SQL : write a function, and call it with `rpc()` ([below](#rpc)).

## Filters { #filters }

Add them after `select()`, `update()` or `delete()`. Several filters all have to be true.

| Call | Finds the rows where |
|---|---|
| `.eq('status', 'todo')`, `.neq('status', 'done')` | the value is the same, is another |
| `.gt('n', 2)`, `.gte('n', 2)`, `.lt('n', 5)`, `.lte('n', 5)` | greater, greater or equal, less, less or equal |
| `.in('status', ['todo', 'doing'])` | the value is in the list |
| `.is('assignee_id', null)` | the value is null (`true` and `false` work too) |
| `.like('title', '%launch%')`, `.ilike('title', '%LAUNCH%')` | the text matches ; `ilike` ignores capitals |
| `.likeAnyOf('title', ['%pad%', '%mirror%'])` | one of the patterns matches |
| `.contains('tags', ['urgent'])` | the array, or the JSON, holds this |
| `.containedBy('tags', ['docs', 'infra'])` | the array holds nothing else |
| `.overlaps('tags', ['bug', 'docs'])` | the two share something |
| `.rangeLt('estimate', '[4,10)')`, `.rangeAdjacent(…)` | ranges : before, side by side |
| `.textSearch('search', 'launch pad', { type: 'websearch', config: 'english' })` | full-text search finds it |
| `.match({ status: 'todo', priority: 2 })` | every key has its value |
| `.not('status', 'eq', 'done')` | the filter is false |
| `.or('status.eq.done,priority.eq.1')` | one of them is true |
| `.filter('metadata->>label', 'eq', 'hot')` | any column and any operator, a path of JSON too |

```ts
// (todo and priority 3 or more) or a title with "mirror"
await supabase.from('tasks').select().or('and(status.eq.todo,priority.gte.3),title.ilike.*mirror*')
```

## Write rows { #write }

```ts
// Insert one or many. Add select() to get the rows back
await supabase.from('labels').insert({ name: 'design', color: '#ff00ff' }).select().single()
await supabase.from('labels').insert([{ name: 'research' }, { name: 'ops' }])

// Insert, or update the row which has this name
await supabase.from('labels').upsert({ name: 'design', color: '#000000' }, { onConflict: 'name' }).select()

// Insert, or leave the row as it is
await supabase.from('labels').upsert({ name: 'design' }, { onConflict: 'name', ignoreDuplicates: true })

// Update and delete : always with a filter
await supabase.from('tasks').update({ status: 'done' }).eq('id', 7).select()
await supabase.from('tasks').delete().eq('id', 7)
```

An `update()` or a `delete()` the policies hide answers no error and no row : `data` is an empty list. Add `.select()` to see what changed.

## Call SQL functions { #rpc }

```ts
await supabase.rpc('add_numbers', { a: 2, b: 3 })

// A function which returns rows takes filters, order and select, as a table does
await supabase.rpc('search_tasks', { query: 'write' }, { count: 'exact' }).select('title').order('title')

// By GET, for a function which only reads
await supabase.rpc('add_numbers', { a: 40, b: 2 }, { get: true })
```

## Sign people in { #auth }

```ts
// With a password
await supabase.auth.signUp({ email, password, options: { data: { username: 'frank' } } })
await supabase.auth.signInWithPassword({ email, password })

// With a code or a link by mail
await supabase.auth.signInWithOtp({ email, options: { shouldCreateUser: false } })
await supabase.auth.verifyOtp({ email, token: '123456', type: 'email' })

// With a code by SMS
await supabase.auth.signInWithOtp({ phone: '+15550001111' })
await supabase.auth.verifyOtp({ phone: '+15550001111', token: '123456', type: 'sms' })

// With Google, GitHub… : the browser goes there and comes back
await supabase.auth.signInWithOAuth({ provider: 'github', options: { redirectTo: 'https://app.example.com/welcome' } })

// Without an account
await supabase.auth.signInAnonymously()

// A forgotten password
await supabase.auth.resetPasswordForEmail(email, { redirectTo: 'https://app.example.com/new-password' })
await supabase.auth.updateUser({ password: 'a new one' })

// Who is it ?
const { data: { user } } = await supabase.auth.getUser()      // asks the server
const { data: claims } = await supabase.auth.getClaims()      // reads the token
supabase.auth.onAuthStateChange((event, session) => { /* SIGNED_IN, SIGNED_OUT, TOKEN_REFRESHED… */ })

await supabase.auth.updateUser({ data: { theme: 'dark' } })
await supabase.auth.signOut()
```

### A second factor (TOTP)

```ts
const { data: factor } = await supabase.auth.mfa.enroll({ factorType: 'totp', friendlyName: 'Phone app' })
// show factor.totp.qr_code, then ask for the code
await supabase.auth.mfa.challengeAndVerify({ factorId: factor!.id, code: '123456' })
await supabase.auth.mfa.getAuthenticatorAssuranceLevel()      // aal1, aal2
await supabase.auth.mfa.unenroll({ factorId: factor!.id })
```

### From your server, with the secret key

```ts
const admin = createClient(process.env.SUPABASE_URL!, process.env.SUPABASE_SECRET_KEY!)

await admin.auth.admin.listUsers({ page: 1, perPage: 50 })
await admin.auth.admin.createUser({ email, password, email_confirm: true, app_metadata: { plan: 'free' } })
await admin.auth.admin.updateUserById(id, { app_metadata: { plan: 'pro' } })
await admin.auth.admin.generateLink({ type: 'magiclink', email })        // a link you send yourself
await admin.auth.admin.inviteUserByEmail(email)
await admin.auth.admin.deleteUser(id)
```

On API Maker, the code of your server has [`g`](#g) too : rows, SQL, locks and the cache, without the policies.

## Files { #storage }

```ts
const files = supabase.storage.from('attachments')

await files.upload('team-1/plan.pdf', file, { contentType: 'application/pdf', upsert: false })
const { data: blob } = await files.download('team-1/plan.pdf')
await files.list('team-1', { limit: 100, sortBy: { column: 'name', order: 'asc' } })
await files.move('team-1/plan.pdf', 'team-1/docs/plan.pdf')
await files.copy('team-1/docs/plan.pdf', 'team-1/docs/copy.pdf')
await files.info('team-1/docs/plan.pdf')
await files.exists('team-1/docs/plan.pdf')
await files.remove(['team-1/docs/copy.pdf'])

// A link which works for an hour ; a link to upload with
await files.createSignedUrl('team-1/docs/plan.pdf', 3600)
const { data: up } = await files.createSignedUploadUrl('team-1/new.pdf')
await files.uploadToSignedUrl('team-1/new.pdf', up!.token, file)

// A public bucket : the address, and a small version of a picture
supabase.storage.from('avatars').getPublicUrl('ann.png')
supabase.storage.from('avatars').getPublicUrl('ann.png', { transform: { width: 64, height: 64 } })

// Buckets, with the secret key (admin is the client of the server, above)
await admin.storage.createBucket('avatars', { public: true, fileSizeLimit: '1MB', allowedMimeTypes: ['image/png'] })
```

## Live updates { #realtime }

```ts
// Changes of a table, the policies applied. The table must be in the publication supabase_realtime
supabase.channel('tasks')
  .on('postgres_changes', { event: 'INSERT', schema: 'public', table: 'tasks', filter: 'team_id=eq.1' },
    payload => console.log(payload.new))
  .subscribe()

// Messages between clients
const room = supabase.channel('room:lobby', { config: { broadcast: { self: false, ack: true } } })
room.on('broadcast', { event: 'cursor' }, message => console.log(message.payload)).subscribe(async status => {
  if (status === 'SUBSCRIBED') await room.send({ type: 'broadcast', event: 'cursor', payload: { x: 10, y: 20 } })
})

// Who is here
const here = supabase.channel('presence:lobby', { config: { presence: { key: user.id } } })
here.on('presence', { event: 'sync' }, () => console.log(here.presenceState()))
  .subscribe(async status => { if (status === 'SUBSCRIBED') await here.track({ status: 'online' }) })

// A channel only some may join : the policies of realtime.messages decide
supabase.channel('team:1', { config: { private: true } })

await supabase.removeChannel(room)
```

## Edge Functions { #functions }

```ts
const { data, error } = await supabase.functions.invoke('hello', { body: { name: 'Ann' } })
```

The token of the signed-in user goes with the call. `error` is set when the function answers a status of 400 or more.

## Queues { #queues }

```ts
const queues = supabase.schema('pgmq_public')
await queues.rpc('send', { queue_name: 'emails', message: { to: 'ann@example.com' }, sleep_seconds: 0 })
await queues.rpc('read', { queue_name: 'emails', sleep_seconds: 30, n: 5 })
await queues.rpc('archive', { queue_name: 'emails', message_id: 1 })
```

## `g` : API Maker's code on your server { #g }

supabase-js does what a Supabase app does. On API Maker, the code of your server also gets `g` : the calls a custom API of API Maker makes. Big tables read row by row, SQL of your own, locks across your servers, events to the browsers, secrets, the cache.

The engine makes each call for the project's account, without the policies. So `g` runs on a server, never in a browser.

```ts
import { createG } from '{{ am.client_js }}/g'

const g = createG()   // next to ./api_maker : the engine of the folder. Elsewhere : createG({ url, key }), with the secret key
const notes = { instance: 'supabase', database: 'postgres', collection: 'public.notes' }

// Rows, one row, a count. A table which a migration made has no schema of API Maker : use g.sys.db.gen
await g.sys.db.gen.getAllGen({ ...notes, queryParams: { find: { done: false }, sort: '-created_at', limit: 10 } })
await g.sys.db.gen.getByIdGen({ ...notes, primaryKey: 'id', id: 7 })      // null when there is none
await g.sys.db.gen.countGen({ ...notes, find: { done: false } })

// Write, change, remove
await g.sys.db.gen.saveSingleOrMultipleGen({ ...notes, saveData: { text: 'Call the bank' } })
await g.sys.db.gen.updateByIdGen({ ...notes, primaryKey: 'id', id: 7, updateData: { done: true } })
await g.sys.db.gen.removeByQueryGen({ ...notes, find: { done: true } })

// A million rows, without holding them in memory : each row is awaited before the next one is read
await g.sys.db.gen.queryByStreamGen({ ...notes, sort: 'id' }, async note => { /* one row */ })

// SQL of your own, the values kept apart
await g.sys.system.executeQuery({
  instance: 'supabase', database: 'postgres',
  query: { text: 'select done, count(*)::int as count from public.notes where created_at > $1 group by done', values: ['2026-12-01'] },
})

// A job which runs once across your servers
const lock = await g.sys.system.getLock({ name: 'nightly-report', ttlSeconds: 600 })
if (lock.acquired) {
  try { /* the job */ } finally { await g.sys.system.releaseLock(lock) }
}

// Tell the browsers, read a secret, keep an answer five minutes
await g.sys.system.emitEventWS('order-paid', { orderId: 42 })
await g.sys.system.getSecret('STRIPE_KEY')
await g.sys.cache.setKey('fx-rates', JSON.stringify(rates), 300)
await g.sys.cache.getKey('fx-rates')

// Another API, with retries
await g.sys.system.callExternalApi({ url: 'https://api.example.com/v1/invoices', method: 'POST', body: { amount: 120 }, retry: 3 })
```

A call answers its data. When it fails, it throws the list of its errors : `errors[0].code`, `errors[0].message`.

- [`g` in your app](g.md) : how `g` finds the engine, the types of your tables, every call.
- [Recipes for your app](/v4/examples/app/g.html) : the same calls in Python, PHP, C#, Go, Rust, Java and Kotlin too.

## Read the error { #errors }

```ts
const { data, error } = await supabase.from('labels').insert({ name: 'bug' })
if (error?.code === '23505') {
  // this name is taken
}
```

The page [Supabase error codes](error-codes.md) lists them, with what to do.

## Run this on your own server

These calls need no account at supabase.com. [Run a Supabase app on API Maker](index.md) : free, open source, on your own computer or server.
