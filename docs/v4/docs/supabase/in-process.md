---
title: "The Engine Inside Your App: Supabase SDKs Without the Network"
description: "The client of every language runs the API Maker engine inside the app's own process : supabase-js, supabase-py, supabase-csharp, supabase-kt, Go, Rust and PHP reach it by calls of its library, never over HTTP."
keywords: api maker engine in process, embedded engine, ffi, library, supabase-js, supabase-py, supabase-csharp, supabase-kt, go cgo, rust, php ffi, php-fpm preload, no network, api maker
---

# The engine inside your app

The client of every language runs the engine of the app's `api_maker/` folder inside the app's own process. Your Supabase SDK keeps its calls ; each request reaches the engine as a call of a function of its library. No HTTP request is made, and no port is opened.

!!! info "Part of API Maker Enterprise"
    This page is about [API Maker Enterprise](/v4/docs/enterprise/index.html), which you get on AWS, Google Cloud and Azure Marketplace.

!!! abstract "In short"
    - A local URL (`127.0.0.1`, `localhost`) and an `api_maker/` folder : the engine runs inside the app's process, started by the first client.
    - REST, Storage, Auth, Realtime and [`g`](g.md) reach it by calls of its library : the network is not used.
    - One engine for a folder in a process : every client of the process uses it.
    - The ports of the project (its API, its admin panel) open only with `listen`.
    - A URL of another machine is reached over HTTP, as before.

## What the client gives your SDK { #sdks }

Each client gives the Supabase SDK of its language the way it sends its requests. The SDK itself is not changed.

| Language | What goes to the engine of the process |
|---|---|
| JavaScript (Node.js) | the `fetch` of supabase-js, and the socket of its Realtime |
| Python | the `httpx` client of supabase-py (`create_client` and `acreate_client`), and the socket of its Realtime |
| C# and .NET | the `HttpClient` of the Supabase client, and its web sockets |
| Kotlin and Java | the engine of Ktor of supabase-kt : its requests and its web sockets |
| Go | an `*http.Client` : any client of Go which takes one |
| Rust | the requests and the sockets of `Engine` |
| PHP | the requests and the sockets of `\ApiMaker\Engine`, and a handler of Guzzle 7 for the clients built on it |

The code of the app does not change :

```ts
import { createClient } from '{{ am.client_js }}'

const supabase = createClient(process.env.SUPABASE_URL!, process.env.SUPABASE_ANON_KEY!)
const { data } = await supabase.from('tasks').select('id, title')
```

```python
from api_maker_client import create_client

supabase = create_client(os.environ["SUPABASE_URL"], os.environ["SUPABASE_ANON_KEY"])
rows = supabase.table("tasks").select("id, title").execute()
```

```go
import apimaker "{{ am.client_go }}"

client, err := apimaker.HTTPClient(os.Getenv("SUPABASE_URL"), apimaker.Options{})
defer apimaker.CloseAll(5 * time.Second)
```

```rust
let engine = api_maker_client::engine(&url, &api_maker_client::Options::default())?.expect("a local URL");
let answer = engine.fetch("GET", "/rest/v1/tasks?select=id,title", &[("apikey", key.as_str())], b"");
```

```csharp
var supabase = ApiMakerClient.Create(Environment.GetEnvironmentVariable("SUPABASE_URL")!, Environment.GetEnvironmentVariable("SUPABASE_ANON_KEY")!);
await supabase.InitializeAsync();
```

```kotlin
val supabase = createApiMakerClient(System.getenv("SUPABASE_URL"), System.getenv("SUPABASE_ANON_KEY")) { install(Postgrest) }
```

```php
$engine = \ApiMaker\Engine::open(\ApiMaker\Engine::localFolder(getenv('SUPABASE_URL')));
$tasks = $engine->request('GET', '/rest/v1/tasks?select=id,title', ['apikey' => getenv('SUPABASE_ANON_KEY')])->json();
```

`Engine::localFolder` gives `null` for a URL of another machine : send its requests with your own client of HTTP. A client of PHP built on Guzzle 7 sends its requests to the engine with its handler :

```php
$http = new \GuzzleHttp\Client(['handler' => \GuzzleHttp\HandlerStack::create($engine->guzzleHandler())]);
$made = $http->post('/rest/v1/tasks', ['json' => ['title' => 'Call the bank'], 'headers' => ['apikey' => getenv('SUPABASE_ANON_KEY')]]);
```

## Options { #options }

The options of every client stay : `engine` (`auto`, `local`, `remote`, `off`) and `project`. One more :

| Option | What it does |
|---|---|
| `listen` | The engine of the process opens the ports of the project too : its API, its admin panel. Default : no port. |

```ts
createClient(url, key, { apiMaker: { listen: true } })
```

Each process of a machine may run its own engine : a cluster of Node.js, the workers of PHP-FPM, several copies of an app. They share the project's database and its Redis, as several servers do. Only one of them may open the ports : give `listen` to that one.

## The library of the engine { #library }

The engine is one library, for every language. It comes in the engine package of each system, next to the program `api_maker_be` :

| System | File |
|---|---|
| Linux (x64, arm64) | `libam_engine.so` |
| macOS (Apple silicon) | `libam_engine.dylib` |
| Windows (x64) | `am_engine.dll` |

**JavaScript** : `npm install {{ am.client_js }}` installs the engine package of the machine with the client. Nothing else to do. Node.js loads the library through `am_engine.node`, the file next to it.

**Python, Go, Rust, C#, Kotlin, Java and PHP** : install the engine package once in the app's folder,

```sh
npm install {{ am.client_engine }}
```

or run the app on a machine where `api_maker_be` is on the `PATH`. The client looks for the library in this order :

1. `AM_ENGINE_LIBRARY`, the path of the file.
2. Next to the program `AM_ENGINE_PATH` names.
3. Next to `api_maker_be` on the `PATH`.
4. In the engine package of the machine, in `node_modules` of the app's folder or of a folder above it.

Without it, the client says how to add it.

## Good to know { #limits }

- The engine writes its log in `api_maker/.run/app.log`. The output of the app stays the app's.
- The engine stops when the process ends.
- A process made by `fork` does not inherit the engine : open it after the fork, in each worker.
- Go needs cgo (`CGO_ENABLED=1` and a C compiler). Without cgo, the client says so.
- PHP needs the extension `ffi`. Where `ffi.enable=preload` (PHP-FPM), call `\ApiMaker\Engine::preload()` in the file of `opcache.preload`, or set `ffi.enable=true`.
- A browser, a worker or an edge runtime has no engine inside : the client sends its requests to the URL it is given.
