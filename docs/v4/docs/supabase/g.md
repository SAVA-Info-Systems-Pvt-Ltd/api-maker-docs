---
title: "g in Your App: the Calls of API Maker's Code, from Node.js, Python, Go, Rust, C#, Java, PHP"
description: "The client gives your app g.sys, the object of API Maker's custom APIs : rows, streams, master save, SQL, events, locks, secrets, the cache. Same calls, same types, in every language, made by the engine inside your app's process."
keywords: api maker client, g.sys, g object, api maker library, custom api code in app, getAll, getAllByStream, masterSave, executeQuery, emitEventWS, getLock, getSecret, setKey, typescript types, node.js, python, go, rust, csharp, java, kotlin, php, api maker
---

# `g` in your app

A custom API of API Maker gets `g` : `g.sys.db.getAll(…)`, `g.sys.system.executeQuery(…)`, `g.sys.cache.setKey(…)`… The client gives your app the same `g.sys`. A call written in a custom API is written the same way in your app, with the same arguments, the same answers and the same types, in every language of the clients.

!!! abstract "In short"
    - `const g = createG()` : `g.sys.db`, `g.sys.system`, `g.sys.cache`, as in a custom API.
    - The engine makes each call for the project's account, as its code makes it. So `g` runs on a server, never in a browser.
    - Next to `./api_maker`, the engine of the folder runs inside your app's process : each call is a call of its library, with no key and no network ([The engine inside your app](in-process.md)). An engine of another machine takes `url` and the secret `key` (or `SUPABASE_URL` and `SUPABASE_SECRET_KEY`).
    - JavaScript, Python, Go, Rust, C#, Java, Kotlin and PHP : each language gets the same calls, with types of its own.
    - A table made by a migration has no schema of API Maker : call it through `g.sys.db.gen` (`getAllGen`…).

## Why `g` in the app

supabase-js reaches your tables as a browser does : through the policies, one table at a time. `g.sys` is what your own code of API Maker has :

- **Rows as they arrive** : `getAllByStream` reads a million rows without holding them in memory.
- **Related rows in one call** : `deep` populates rows of other tables, even of another database ; `masterSave` saves a tree of rows in one transaction.
- **SQL of your own** : `executeQuery`, with bound values.
- **The engine's tools** : WebSocket events to the browsers (`emitEventWS`), locks across your servers (`getLock`), [rate limits](../features/rate-limiting.md) (`rateLimit`), secrets (`getSecret`), encryption, your keys in Redis, calls of other APIs with retries (`callExternalApi`).

Code moves both ways : start a piece of logic in the app, move it into a custom API later (or back), and nothing changes but the place it runs. A custom API is written in TypeScript or JavaScript ; [API Maker Enterprise](/v4/docs/enterprise/index.html) also runs the other languages of the clients.

## The first call { #first-call }

```sh
npm install {{ am.client_js }}
```

```ts
import { createG } from '{{ am.client_js }}/g'

const g = createG()

const notes = await g.sys.db.gen.getAllGen({
    instance: 'supabase', database: 'postgres', collection: 'public.notes',
    queryParams: { find: { done: false }, sort: '-created_at', limit: 10 },
})
console.log(notes[0].text, notes[0].created_at)   // created_at is a Date, as in a custom API
```

`createG()` reaches nothing. The first call finds the engine : next to `./api_maker`, the engine of the folder, inside the app's process (started by that call, or by `createClient` before it).

The instance `supabase` is the project's database. `npx api-maker supabase import` writes it (`api_maker/src/instances/supabase/`), and `npx api-maker init` too. Its database is `postgres`, and a table is named with its schema : `public.notes`.

## Which engine { #engine }

Nothing is reached until the first call. Then, in this order :

| What is there | The engine | The key |
|---|---|---|
| `API_MAKER=off` | none : every call fails, the app runs on Supabase | |
| `url` of the options, or `SUPABASE_URL`, of another machine | that URL | `key`, else `SUPABASE_SECRET_KEY`, else `SUPABASE_SERVICE_ROLE_KEY` |
| a local URL, or none, and an `api_maker/` folder | the engine of the folder, inside the app's process | none : the calls are calls of its library |
| a local URL, and no folder | that URL | as above |

The options are the ones of `createClient`, plus the URL and the key :

```ts
createG({
    url: 'https://api.example.com',      // an engine elsewhere : a server of yours
    key: process.env.SUPABASE_SECRET_KEY, // sb_secret_… or the service_role key
    engine: 'auto',                      // 'local' : always the folder's ; 'remote' : the URL only
    project: './api_maker',              // another folder (or API_MAKER_PROJECT)
    listen: false,                       // true : the engine of the process opens the ports of the project too
})
```

- An engine of another machine is opened by its **secret key** : `sb_secret_…`, or the legacy `service_role` key. The publishable key and the token of a user are refused (`403`) : `g` is everything the project's account may do, without its policies.
- With a URL of another machine, `createG` reaches it over HTTPS from **any runtime with `fetch`** : Node.js, Bun, Deno, an Edge Function, a serverless function.
- `g.engine()` says which engine the calls go to : `{ api, attached, inProcess }`.

## The calls { #calls }

`g.sys` has the parts of the code of API Maker, the request and the answer excepted (your app has its own) :

| Part | Calls | Pages |
|---|---|---|
| `g.sys.db` | `getAll`, `getById`, `query`, `saveSingleOrMultiple`, `masterSave`, `updateById`, `updateMany`, `replaceById`, `arrayOperations`, `removeById`, `removeByQuery`, `aggregate`, `count`, `distinct`, `distinctQuery`, `getAllByStream`, `queryByStream` | [Database APIs](/v4/examples/sys/db/getAll.html) |
| `g.sys.db.gen` | the same, without schema : `getAllGen`, `saveSingleOrMultipleGen`, `queryByStreamGen`… | |
| `g.sys.system` | `executeQuery`, `emitEvent`, `emitEventWS`, `getLock`, `releaseLock`, `rateLimit`, `rateLimitStatus`, `resetRateLimit` ([rate limits](../features/rate-limiting.md)), `getSecret`, `encrypt`, `decrypt`, `hash`, `getToken`, `callExternalApi`, `getTableMeta`, `getIndexes`, `createIndexes`, `dropIndexes`, `isValidDataForTable`, `isValidDataForCustomAPI`, `applyRecordedChanges`… | [System APIs from code](/v4/examples/sys/system/system.html) |
| `g.sys.cache` | `getKey`, `setKey`, `removeKey`, `resetCacheDB`, `resetCacheCustomApis`, `resetCacheSystemApis` | |
| `g.logger` | `log`, `info`, `warn`, `error`, `debug` : the console of your app | |

Each page of [Code examples](/v4/examples/index.html) shows a call of `g.sys` in every language : write it the same way in your app. [Recipes for your app](/v4/examples/app/g.html) are examples made for `g`. The [supabase-js cheat sheet](supabase-js-cheat-sheet.md#g) has the calls an app uses most, on one page.

**Schema or no schema.** `g.sys.db.getAll` and the others read the [schema](/v4/docs/schema/schema.html) of the table : conversions, validations, encryption, relations for `deep`. A table a migration made has none : its calls are the ones of `g.sys.db.gen`, as `/rest/v1` makes them, and its columns come back as PostgreSQL gives them. Without a schema, a call by id names the primary key : `g.sys.db.gen.updateByIdGen({ …, primaryKey: 'id', id: 42, updateData: { done: true } })`, and the same for `getByIdGen`, `replaceByIdGen` and `removeByIdGen`. Save a schema of the table in the admin panel, and its `g.sys.db` calls work too.

**What a call answers.** The data of the API. Ask for the whole answer (`success`, `statusCode`, `data`, `errors`…) with `true` after the arguments, as in a custom API : `await g.sys.db.gen.getAllGen({ … }, true)`.

**When a call fails** it throws the list of its errors, as in a custom API :

```ts
try {
    await g.sys.db.getAll({ instance: 'supabase', database: 'postgres', collection: 'public.notes' })
} catch (errors) {
    console.log(errors[0].code, errors[0].message)   // 400 Schema is not defined for this collection 'public.notes'…
}
```

## Rows as they arrive { #stream }

```ts
let total = 0
await g.sys.db.gen.queryByStreamGen(
    { instance: 'supabase', database: 'postgres', collection: 'public.orders', find: { status: 'paid' } },
    async order => {
        total += order.amount     // each row is awaited before the next one is read
    },
)
```

The rows come in bunches of a thousand, read as your function takes them : memory stays flat, whatever the number of rows. What the function throws ends the call, and the engine stops reading.

## The types { #types }

In TypeScript, `g.sys` is `IAMGlobalSys` of the declarations of API Maker, the ones the editors of the admin panel use. They come with the client, at `{{ am.client_js }}/types` : every call, what it takes, what it answers, and the enums (`EEncryptionAlgorithm.AES`…).

The rows of your tables come from the `Database` of `npx api-maker supabase gen types typescript`, which supabase-js uses too. Write it once, in a file of your app :

```ts
// api_maker.d.ts
import type { SupabaseTables } from '{{ am.client_js }}/g'
import type { Database } from './api_maker/types/database.types'

declare module '{{ am.client_js }}/types' {
    interface IAMDatabaseTables extends SupabaseTables<Database> {}
}
```

Then a call names its table as text, and its rows have the columns of the table :

```ts
const notes = await g.sys.db.gen.getAllGen({ instance: 'supabase', database: 'postgres', collection: 'public.notes' })
notes[0].text        // string
notes[0].title       // error : public.notes has no column title
```

`SupabaseTables<Database, 'supabase', 'postgres'>` names the instance and the database when yours are others. A type of your own wins : `getAllGen<Note>({ … })`.

The other languages have the types of their custom APIs : classes or structs for what each call takes, typed answers, rows read by their columns (`row.text`, `row.String("text")`, `row["text"]`…).

## Every language { #languages }

Each client is `{{ am.client_name }}`, from the registry of its language ([where](client.md#packages)). Each gives the library of `g` the runner of that language gives custom APIs : the calls, their names and their types are the ones of [the page of the language](/v4/docs/languages/python.html).

### Python

```python
from api_maker_client.g import create_g

g = create_g()
notes = g.sys.db.gen.get_all_gen("supabase", "postgres", "public.notes", find={"done": False}, sort="-id", limit=10)
print(notes[0].text)
g.sys.db.gen.query_by_stream_gen({"instance": "supabase", "database": "postgres", "collection": "public.orders"}, lambda order: print(order.id))
```

In a coroutine (FastAPI, aiohttp…), `acreate_g` gives the same `g`, each call awaited ; the function of a stream may be a coroutine :

```python
from api_maker_client.g import acreate_g

g = await acreate_g()
notes = await g.sys.db.gen.get_all_gen("supabase", "postgres", "public.notes", limit=10)
```

A call which fails raises `Errors` (`refused.code`, `refused.errors[0].message`). `api_maker_client.am` holds the classes of the calls (`GetAll`, `Save`…) and `to(Note, rows)`, which makes rows dataclasses of yours. `create_g(url, key)` names an engine elsewhere ; `g.close()` closes its connections.

### Go

```go
import (
    apimaker "{{ am.client_go }}"
    "{{ am.client_go }}/am"
)

g := apimaker.NewG(apimaker.GOptions{})
notes, err := g.Sys.Db.Gen.GetAllGen(am.GetAll{Instance: "supabase", Database: "postgres", Collection: "public.notes", Limit: 10})
err = g.Sys.Db.Gen.QueryByStreamGen(am.Query{Instance: "supabase", Database: "postgres", Collection: "public.orders"}, func(order am.M) error {
    return nil
})
```

A call which fails gives an `*am.Errors`. `apimaker.GOptions{URL: …, Key: …}` names an engine elsewhere. `g` is safe for goroutines. The engine of the folder runs in the program through cgo : build it with `CGO_ENABLED=1` and a C compiler.

### Rust

```rust
use api_maker_client::am::{GetAll, Query};
use api_maker_client::{G, GOptions};

let g = G::new(GOptions::default());
let notes = g.sys.db.get_all_gen(GetAll::new("supabase", "postgres", "public.notes").limit(10))?;
g.sys.db.query_by_stream_gen(Query::new("supabase", "postgres", "public.orders"), |order| Ok(()))?;
```

A call blocks its thread until it is answered : in async code, call it in `tokio::task::spawn_blocking`. `G` is `Send` and `Sync` : one for the app, in an `Arc`. A call which fails gives `am::Errors`.

### C# and .NET

```csharp
using ApiMaker;
using ApiMaker.Am;

var g = ApiMakerG.Create();
var notes = await g.Sys.Db.Gen.GetAllGen(new GetAll("supabase", "postgres", "public.notes") { Limit = 10 });
await g.Sys.Db.Gen.QueryByStreamGen(new Query("supabase", "postgres", "public.orders"), async order => { });
```

A call which fails throws `AmErrors`. `ApiMakerG.Create(new ApiMakerGOptions(Url: …, Key: …))` names an engine elsewhere.

### Kotlin and Java

```kotlin
import dev.apimaker.ApiMakerG
import dev.apimaker.am.GetAll

val g = ApiMakerG.create()
val notes = g.sys.db.gen.getAllGen(GetAll("supabase", "postgres", "public.notes").limit(10))
g.sys.db.gen.getAllByStreamGen(GetAll("supabase", "postgres", "public.orders")) { order -> println(order.getLong("id")) }
```

```java
ApiMakerG g = ApiMakerG.create();
List<JsonObject> notes = g.sys.db.gen.getAllGen(new GetAll("supabase", "postgres", "public.notes").limit(10));
```

A call blocks its thread until it is answered, and throws `AmErrors` when it fails. `ApiMakerG.create(ApiMakerGOptions(url = …, key = …))` names an engine elsewhere.

### PHP

```php
$g = \ApiMaker\G::create();
$notes = $g->sys->db->gen->getAllGen('supabase', 'postgres', 'public.notes', sort: '-id', limit: 10);
echo $notes[0]->text;
$g->sys->db->gen->queryByStreamGen(['instance' => 'supabase', 'database' => 'postgres', 'collection' => 'public.orders'], function ($order) {
    echo $order->id, PHP_EOL;
});
```

A call which fails throws `\ApiMaker\Am\AmErrors`. The classes of the library are in the namespace `ApiMaker\Am` : the classes of your app (`Cache`, `Request`…) stay yours. It needs the extension `ffi` of PHP for the engine of the folder, and `curl` for an engine of another machine. `G::create(['url' => …, 'key' => …])` names an engine elsewhere.

## Next to supabase-js { #with-supabase-js }

One app uses both : `createClient` for what a Supabase app does (Auth, the rows of a user through the policies, Storage, Realtime), `g` for the work of the server :

```ts
import { createClient } from '{{ am.client_js }}'
import { createG } from '{{ am.client_js }}/g'

const supabase = createClient(process.env.SUPABASE_URL!, process.env.SUPABASE_ANON_KEY!)
const g = createG()

// A route of the app : the user's own rows, then the work only the server may do.
const { data: { user } } = await supabase.auth.getUser(token)
await g.sys.system.emitEventWS('order-paid', { user: user!.id })
```

Both reach the same engine : one engine runs for the folder in the process.

## On a server, and serverless { #remote }

Next to the folder, on a server of yours, `createG()` runs the engine of `api_maker/` inside the app. An app which uses an engine running as a service of its own ([On your own server](production.md)), or a serverless function, which has no folder : give the address of the engine and its secret key, from the secrets of your host :

```ts
const g = createG({ url: process.env.SUPABASE_URL, key: process.env.SUPABASE_SECRET_KEY })
```

To an engine of another machine, `g` holds no connection of its own in JavaScript : each call is a request of `fetch`, so a function which stops loses nothing.

## Over HTTP { #http }

To an engine of another machine, the clients send each call as one request. Any program of a server can do the same :

```sh
curl -X POST "$SUPABASE_URL/am/v1/sys/db.gen.getAllGen" \
  -H "apikey: $SUPABASE_SECRET_KEY" -H 'content-type: application/json' \
  -d '[{ "instance": "supabase", "database": "postgres", "collection": "public.notes", "queryParams": { "limit": 2 } }]'
```

```json
{"ok":true,"value":[{"id":1,"text":"one","done":false,"created_at":"2026-12-17T10:30:00.000Z"}]}
```

- The path names the call as the code names it : `db.getAll`, `db.gen.countGen`, `system.emitEventWS`, `cache.getKey`.
- The body is the list of its arguments.
- A call which fails is `{"ok":false,"errors":[…]}`, with the status of its first error.
- A call of rows as they arrive (`…ByStream`) answers a line of JSON for each bunch of rows (`{"rows":[…]}`), then `{"done":{"ok":true}}`.

## Good to know { #limits }

- `g` is for code which runs on a server : neither it nor the secret key may reach a browser. In a browser, supabase-js and the APIs of your tables keep the user's rights.
- The helpers of test cases (`g.sys.test`) are for test cases : they are not in the app.
- A save of several rows with `saveSingleOrMultipleGen` writes them in one statement : give every row the same columns (`null` where a row has none).
- The calls of `g` are made by the engine for the project's account, as calls of its custom APIs : the logs and the settings of those calls apply to them.
