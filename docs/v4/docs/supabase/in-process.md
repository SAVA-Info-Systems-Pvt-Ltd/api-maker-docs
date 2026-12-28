---
title: "API Maker Inside Your App: Supabase SDKs Without the Network"
description: "The API Maker client runs the engine inside your app's process: supabase-js, supabase-py, supabase-csharp, supabase-kt, Go, Rust and PHP call its library."
keywords: api maker engine in process, embedded engine, ffi, library, supabase-js, supabase-py, supabase-csharp, supabase-kt, go cgo, rust, php ffi, php-fpm preload, no network, api maker
---

# The engine inside your app

The client of every language runs the engine of the app's `api_maker/` folder inside the app's own process. Your Supabase SDK keeps its calls ; each request reaches the engine as a call of a function of its library. No HTTP request is made, and no port is opened.

!!! abstract "In short"
    - A local URL (`127.0.0.1`, `localhost`) and an `api_maker/` folder : the engine runs inside the app's process, started by the first client.
    - REST, Storage, Auth, Realtime and [`g`](g.md) reach it by calls of its library : the network is not used.
    - One engine for a folder in a process : every client of the process uses it.
    - The ports of the project (its API, its admin panel) open only with `listen`.
    - A URL of another machine is reached over HTTP, as before. An app of Node.js which runs next to its engine under a public name keeps it inside with [`API_MAKER=local`](client.md#ssr).
    - Eight languages : TypeScript (and JavaScript), Python, PHP, C#, Go, Rust, Java and Kotlin.

## Before you start { #start }

- Your app has an `api_maker/` folder ([The api_maker folder](project-mode.md)).
- `SUPABASE_URL` is the local URL of the project, and `SUPABASE_ANON_KEY` its public key. `npx api-maker supabase status -o env` prints both.

Pick your language in the tabs : every example of the page follows.

An app of Next.js, SvelteKit or Nuxt, with its session in cookies, takes `{{ am.client_js }}/ssr` in the place of `@supabase/ssr` : [the client package](client.md#ssr).

## 1. Install the client { #install }

=== "TypeScript"

    ```sh
    npm install {{ am.client_js }}
    ```

    The engine comes with it.

=== "Python"

    ```sh
    pip install {{ am.client_python }}
    npm install {{ am.client_engine }}
    ```

=== "PHP"

    ```sh
    composer require {{ am.client_php }}
    npm install {{ am.client_engine }}
    ```

    PHP needs its extension `ffi`.

=== "C#"

    ```sh
    dotnet add package {{ am.client_dotnet }}
    npm install {{ am.client_engine }}
    ```

=== "Go"

    ```sh
    go get {{ am.client_go }}
    npm install {{ am.client_engine }}
    ```

    Go needs cgo : `CGO_ENABLED=1` and a C compiler.

=== "Rust"

    ```sh
    cargo add {{ am.client_rust }}
    npm install {{ am.client_engine }}
    ```

=== "Java"

    In `build.gradle.kts` :

    ```kotlin
    implementation("{{ am.client_maven_group }}:{{ am.client_maven_artifact }}:{{ am.client_version }}")
    ```

    ```sh
    npm install {{ am.client_engine }}
    ```

=== "Kotlin"

    In `build.gradle.kts` :

    ```kotlin
    implementation("{{ am.client_maven_group }}:{{ am.client_maven_artifact }}:{{ am.client_version }}")
    implementation("io.github.jan-tennert.supabase:postgrest-kt:3.9.0")   // the module of supabase-kt for tables
    ```

    ```sh
    npm install {{ am.client_engine }}
    ```

The npm package `{{ am.client_engine }}` holds the engine, for every language. Install it in the folder of your app.

## 2. Read your first rows { #first-rows }

A whole program for each language. It starts the engine inside itself, reads the table `tasks`, and prints each row :

=== "TypeScript"

    ```typescript title="app.ts" linenums="1"
    import { createClient } from '{{ am.client_js }}'

    const supabase = createClient(process.env.SUPABASE_URL!, process.env.SUPABASE_ANON_KEY!)

    const { data, error } = await supabase.from('tasks').select('id, title')
    if (error) throw error

    for (const task of data) console.log(task.id, task.title)
    ```

    `supabase` is the client of supabase-js : every call you know works. In JavaScript, leave out the two `!`.

=== "Python"

    ```python title="app.py" linenums="1"
    import os

    from api_maker_client import create_client

    supabase = create_client(os.environ["SUPABASE_URL"], os.environ["SUPABASE_ANON_KEY"])

    tasks = supabase.table("tasks").select("id, title").execute()

    for task in tasks.data:
        print(task["id"], task["title"])
    ```

    `supabase` is the client of supabase-py : every call you know works. In a coroutine, use `await acreate_client(…)`.

=== "PHP"

    ```php title="app.php" linenums="1"
    <?php
    require __DIR__ . '/vendor/autoload.php';

    use ApiMaker\Engine;

    $folder = Engine::localFolder(getenv('SUPABASE_URL'));   // the api_maker folder of the app
    $engine = Engine::open($folder);

    $answer = $engine->request('GET', '/rest/v1/tasks?select=id,title', [
        'apikey' => getenv('SUPABASE_ANON_KEY'),
    ]);

    foreach ($answer->json() as $task) {
        echo $task['id'], ' ', $task['title'], PHP_EOL;
    }
    ```

    `$engine->request()` takes the method, the path, the headers and the body of any API of Supabase. With Guzzle, see [below](#guzzle).

=== "C#"

    ```csharp title="Program.cs" linenums="1"
    using ApiMaker;
    using Supabase.Postgrest.Attributes;
    using Supabase.Postgrest.Models;

    var supabase = ApiMakerClient.Create(
        Environment.GetEnvironmentVariable("SUPABASE_URL")!,
        Environment.GetEnvironmentVariable("SUPABASE_ANON_KEY")!);
    await supabase.InitializeAsync();

    var tasks = await supabase.From<TaskRow>().Get();

    foreach (var task in tasks.Models) Console.WriteLine($"{task.Id} {task.Title}");

    [Table("tasks")]
    class TaskRow : BaseModel
    {
        [PrimaryKey("id")] public long Id { get; set; }
        [Column("title")] public string Title { get; set; } = "";
    }
    ```

    `supabase` is the client of supabase-csharp : every call you know works.

=== "Go"

    ```go title="main.go" linenums="1"
    package main

    import (
        "encoding/json"
        "fmt"
        "log"
        "net/http"
        "os"
        "time"

        apimaker "{{ am.client_go }}"
    )

    type Task struct {
        ID    int64  `json:"id"`
        Title string `json:"title"`
    }

    func main() {
        url := os.Getenv("SUPABASE_URL")

        client, err := apimaker.HTTPClient(url, apimaker.Options{})
        if err != nil {
            log.Fatal(err)
        }
        defer apimaker.CloseAll(5 * time.Second)

        request, _ := http.NewRequest("GET", url+"/rest/v1/tasks?select=id,title", nil)
        request.Header.Set("apikey", os.Getenv("SUPABASE_ANON_KEY"))

        answer, err := client.Do(request)
        if err != nil {
            log.Fatal(err)
        }
        defer answer.Body.Close()

        var tasks []Task
        if err := json.NewDecoder(answer.Body).Decode(&tasks); err != nil {
            log.Fatal(err)
        }
        for _, task := range tasks {
            fmt.Println(task.ID, task.Title)
        }
    }
    ```

    `client` is an `*http.Client` : give it to any library of Go which takes one.

=== "Rust"

    ```rust title="src/main.rs" linenums="1"
    use std::time::Duration;

    use api_maker_client::{close_all, engine, Options};

    fn main() -> Result<(), Box<dyn std::error::Error>> {
        let url = std::env::var("SUPABASE_URL")?;
        let key = std::env::var("SUPABASE_ANON_KEY")?;

        let engine = engine(&url, &Options::default())?.ok_or("SUPABASE_URL is not a local URL")?;

        let answer = engine.fetch("GET", "/rest/v1/tasks?select=id,title", &[("apikey", key.as_str())], b"");

        for task in answer.json()?.as_array().into_iter().flatten() {
            println!("{} {}", task["id"], task["title"].as_str().unwrap_or(""));
        }

        close_all(Duration::from_secs(5));
        Ok(())
    }
    ```

    `fetch` takes the method, the path, the headers and the body of any API of Supabase. It blocks its thread : in async code, call it in `tokio::task::spawn_blocking`.

=== "Java"

    ```java title="App.java" linenums="1"
    import dev.apimaker.ApiMakerAnswer;
    import dev.apimaker.ApiMakerEngine;
    import java.io.File;
    import java.util.List;
    import kotlin.Pair;

    public class App {
        public static void main(String[] args) {
            File folder = ApiMakerEngine.localFolder(System.getenv("SUPABASE_URL"));   // the api_maker folder of the app
            ApiMakerEngine engine = ApiMakerEngine.open(folder);

            ApiMakerAnswer answer = engine.fetch(
                "GET",
                "/rest/v1/tasks?select=id,title",
                List.of(new Pair<>("apikey", System.getenv("SUPABASE_ANON_KEY"))),
                null);

            System.out.println(answer.text());   // [{"id":1,"title":"Call the bank"}, …]
        }
    }
    ```

    `fetch` takes the method, the path, the headers and the body of any API of Supabase. Read the JSON of `answer.text()` with the library of your app.

=== "Kotlin"

    ```kotlin title="Main.kt" linenums="1"
    import dev.apimaker.createApiMakerClient
    import io.github.jan.supabase.postgrest.Postgrest
    import io.github.jan.supabase.postgrest.from
    import kotlinx.serialization.Serializable

    @Serializable
    data class Task(val id: Long, val title: String)

    suspend fun main() {
        val supabase = createApiMakerClient(
            System.getenv("SUPABASE_URL"),
            System.getenv("SUPABASE_ANON_KEY"),
        ) {
            install(Postgrest)
        }

        val tasks = supabase.from("tasks").select().decodeList<Task>()

        tasks.forEach { println("${it.id} ${it.title}") }
    }
    ```

    `supabase` is the client of supabase-kt : every call you know works. `@Serializable` needs the Gradle plugin `kotlin("plugin.serialization")`.

There is no engine to start first, and no port to wait for : only the database and the Redis of the project have to run.

!!! tip "The calls of a custom API"
    `g.sys.db.getAll(…)`, the cache, the locks… work in your app too, in the same languages : [`g` in your app](g.md).

## What the client gives your SDK { #sdks }

Each client gives the Supabase SDK of its language the way it sends its requests. The SDK itself is not changed.

| Language | What goes to the engine of the process |
|---|---|
| JavaScript (Node.js, Bun, Deno) | the `fetch` of supabase-js, and the socket of its Realtime |
| Python | the `httpx` client of supabase-py (`create_client` and `acreate_client`), and the socket of its Realtime |
| C# and .NET | the `HttpClient` of the Supabase client, and its web sockets |
| Kotlin and Java | the engine of Ktor of supabase-kt : its requests and its web sockets |
| Go | an `*http.Client` : any client of Go which takes one |
| Rust | the requests and the sockets of `Engine` |
| PHP | the requests and the sockets of `\ApiMaker\Engine`, and a handler of Guzzle 7 for the clients built on it |

### PHP : a client built on Guzzle 7 { #guzzle }

A client of PHP built on Guzzle 7 sends its requests to the engine with its handler :

```php title="PHP"
$http = new \GuzzleHttp\Client(['handler' => \GuzzleHttp\HandlerStack::create($engine->guzzleHandler())]);

$made = $http->post('/rest/v1/tasks', [
    'json' => ['title' => 'Call the bank'],
    'headers' => ['apikey' => getenv('SUPABASE_ANON_KEY')],
]);
```

### PHP, Rust and Java : a URL of another machine { #another-machine }

There, no engine runs in your app : `Engine::localFolder` of PHP and `ApiMakerEngine.localFolder` of Java give `null`, and `engine` of Rust gives `None`. Send those requests with your own client of HTTP. The clients of the other languages do it by themselves.

## Options { #options }

The options of every client stay : `engine` (`auto`, `local`, `remote`, `off`) and `project`. One more :

| Option | What it does |
|---|---|
| `listen` | The engine of the process opens the ports of the project too : its API, its admin panel. Default : no port. |

=== "TypeScript"

    ```typescript
    const supabase = createClient(url, key, { apiMaker: { listen: true } })
    ```

=== "Python"

    ```python
    supabase = create_client(url, key, api_maker={"listen": True})
    ```

=== "PHP"

    ```php
    $engine = \ApiMaker\Engine::open($folder, ['listen' => true]);
    ```

=== "C#"

    ```csharp
    var supabase = ApiMakerClient.Create(url, key, apiMaker: new ApiMakerOptions(Listen: true));
    ```

=== "Go"

    ```go
    client, err := apimaker.HTTPClient(url, apimaker.Options{Listen: true})
    ```

=== "Rust"

    ```rust
    let engine = api_maker_client::engine(&url, &api_maker_client::Options { listen: true, ..Default::default() })?;
    ```

=== "Java"

    ```java
    ApiMakerEngine engine = ApiMakerEngine.open(folder, new ApiMakerEngineOptions(true));
    ```

=== "Kotlin"

    ```kotlin
    val supabase = createApiMakerClient(url, key, ApiMakerOptions(listen = true)) { install(Postgrest) }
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
