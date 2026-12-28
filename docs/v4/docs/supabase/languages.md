---
title: Supabase SDKs for Python, Go, C#, Kotlin and PHP
description: "Use the Supabase SDK of your language against API Maker on your own server: Python, Go, Rust, C# and .NET, Kotlin, Java and PHP, with a small client for each."
keywords: supabase python, supabase-py, supabase go, supabase rust, supabase csharp, supabase .net, supabase dotnet, nuget, supabase kotlin, supabase java, maven central, supabase php, packagist, pypi, crates.io, api-maker-client, api maker, supabase sdk
---

# From other languages

The engine answers Supabase's APIs over HTTP, so the Supabase SDK of every language talks to it unchanged : point it at the engine's URL. The client of a language, `{{ am.client_name }}`, does one thing more : it runs the engine of the app's `api_maker/` folder inside the app's own process ([The engine inside your app](in-process.md)).

!!! abstract "In short"
    - Any Supabase SDK works against the engine's URL, with the project's keys.
    - `{{ am.client_name }}` for Python, Go, Rust, C# and .NET, Kotlin and Java, PHP : each from the registry of its language, with the same rules.
    - `API_MAKER=off` makes a client its plain Supabase SDK.

## Where to install them from { #install }

| Language | Registry | Install |
|---|---|---|
| [Python](#python) | [PyPI](https://pypi.org) | `pip install {{ am.client_python }}` |
| [Go](#go) | [Go modules](https://pkg.go.dev) | `go get {{ am.client_go }}` |
| [Rust](#rust) | [crates.io](https://crates.io) | `cargo add {{ am.client_rust }}` |
| [C# and .NET](#dotnet) | [NuGet](https://www.nuget.org) | `dotnet add package {{ am.client_dotnet }}` |
| [Kotlin and Java](#kotlin-and-java) | [Maven Central](https://central.sonatype.com) | `implementation("{{ am.client_maven_group }}:{{ am.client_maven_artifact }}:{{ am.client_version }}")` |
| [PHP](#php) | [Packagist](https://packagist.org) | `composer require {{ am.client_php }}` |

Each client runs the engine of the machine : install it once next to the app with `npm install {{ am.client_engine }}`, or name a program with `AM_ENGINE_PATH` (see [The engine of the machine](client.md#the-engine-of-the-machine)). JavaScript has a whole client of its own : [The client package](client.md). It may also [keep supabase-js](keep-supabase-js.md).

Every client also gives your app `g.sys` of the code of API Maker, with the library of its language : [`g` in your app](g.md#languages).

The engine can also run inside the app's own process, without the network : [The engine inside your app](in-process.md).

## Python

From PyPI, with pip, uv or poetry :

```sh
pip install {{ am.client_python }}
```

```python
from api_maker_client import create_client

supabase = create_client(os.environ["SUPABASE_URL"], os.environ["SUPABASE_ANON_KEY"])
rows = supabase.table("tasks").select("id, title").eq("status", "todo").execute()
```

`create_client` takes supabase-py's arguments and gives supabase-py's client ; `acreate_client` gives the async one, with Realtime. For a local URL, the first client runs the engine of `./api_maker` inside the app's process. `api_maker={"engine": "remote"}` uses the URL only ; `{"project": "./other/api_maker"}` names another folder.

Checked with supabase-py 2.34 : a select, an insert, a sign-in, an upload and a download, a function, a Realtime broadcast.

## Go

From Go modules :

```sh
go get {{ am.client_go }}
```

```go
import apimaker "{{ am.client_go }}"

url, err := apimaker.EngineURL(os.Getenv("SUPABASE_URL"), apimaker.Options{})
client, err := supabase.NewClient(url, os.Getenv("SUPABASE_ANON_KEY"), nil)
```

Go's own library only : it goes with `supabase-go`, `postgrest-go` or any client.

## Rust

From crates.io :

```sh
cargo add {{ am.client_rust }}
```

```rust
let url = api_maker_client::engine_url(&std::env::var("SUPABASE_URL")?, &api_maker_client::Options::default())?;
let rest = postgrest::Postgrest::new(format!("{url}/rest/v1")).insert_header("apikey", std::env::var("SUPABASE_ANON_KEY")?);
```

The crate needs only `serde_json` : it goes with `postgrest`, `supabase-rs` or any client.

## C# and .NET { #dotnet }

From NuGet, for .NET 8 and later :

```sh
dotnet add package {{ am.client_dotnet }}
```

Or in the project file :

```xml
<PackageReference Include="{{ am.client_dotnet }}" Version="{{ am.client_version }}" />
```

```csharp
using ApiMaker;

var supabase = ApiMakerClient.Create(Environment.GetEnvironmentVariable("SUPABASE_URL")!, Environment.GetEnvironmentVariable("SUPABASE_ANON_KEY")!);
await supabase.InitializeAsync();
var tasks = await supabase.From<TaskRow>().Get();
```

The package gives the client of `Supabase` on NuGet (supabase-csharp), and installs it with it. `new ApiMakerOptions(Engine: "remote")` uses the URL only ; `ApiMakerEngine.EngineUrl(url)` gives the address alone, for any other client of .NET.

## Kotlin and Java

From Maven Central. With Gradle (`build.gradle.kts`) :

```kotlin
implementation("{{ am.client_maven_group }}:{{ am.client_maven_artifact }}:{{ am.client_version }}")
```

With Maven (`pom.xml`) :

```xml
<dependency>
    <groupId>{{ am.client_maven_group }}</groupId>
    <artifactId>{{ am.client_maven_artifact }}</artifactId>
    <version>{{ am.client_version }}</version>
</dependency>
```

```kotlin
val supabase = createApiMakerClient(System.getenv("SUPABASE_URL"), System.getenv("SUPABASE_ANON_KEY")) { install(Postgrest) }
```

The library gives the client of supabase-kt ; from Java, `ApiMakerEngine.engineUrl(url)` gives the address for any client. It runs on Java 17 and later. Add a Ktor HTTP engine, as supabase-kt asks (for example `io.ktor:ktor-client-cio`).

## PHP

From Packagist, with Composer :

```sh
composer require {{ am.client_php }}
```

```php
$url = \ApiMaker\Engine::engineUrl(getenv('SUPABASE_URL'));
```

The package gives the address ; any PHP client of PostgREST, Storage or Auth takes it, with the project's keys. It runs on PHP 8.1 and later.

## The rules of every client

For a local URL (`127.0.0.1`, `localhost`), the engine of `./api_maker` runs inside the app's process ; another URL is used as it is. The options are the same everywhere : `engine` (`auto`, `local`, `remote`, `off`) and `project`. The library of the engine is found by `AM_ENGINE_LIBRARY`, else next to `AM_ENGINE_PATH` or to `api_maker_be` on the `PATH`, else in the engine package of the app's `node_modules` : [The library of the engine](in-process.md#library). The cases every client is tested with are one file (`clients/spec/cases.json` of API Maker's sources). Any other language : its Supabase SDK against the engine's URL, which `npx api-maker supabase status -o env` prints.
