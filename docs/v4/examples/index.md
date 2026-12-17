---
title: Code Examples
description: A working example in 8 languages of every method your code can call in API Maker - g.sys.db, g.sys.system, g.sys.cache, g.req, g.res and the logger.
keywords: API Maker code examples, g.sys.db, g.sys.system, g.sys.cache, custom API examples, TypeScript, Python, PHP, C#, Go, Rust, Java, Kotlin
---

# Code examples

Custom APIs, hooks, events, schedulers, migrations, process initializers and test cases all receive the same [global object `g`](/v4/docs/pre-defined-terms/global-object-g.html). Every page of this section is one method of it, with examples you can paste into the editor of the admin panel, in every [language](/v4/docs/languages/index.html) : pick yours in the tabs, and every page shows it from then on.

!!! tip "The same calls in your app"
    The client of your language gives your app the same `g.sys` : [`g` in your app](/v4/docs/supabase/g.html), and [recipes](/v4/examples/app/g.html).

!!! tip "New to your own code ?"
    Start with [Your own code](/v4/docs/getting-started/first-custom-api.html) : one custom API, step by step, on the real screens.

Every piece of code is the function `main` of its language ; the examples are the inside of it :

=== "TypeScript"

    ```typescript linenums="1"
    import * as T from 'types';          // the types of API Maker
    import * as db from 'db-interfaces'; // the interfaces generated from your schemas

    async function main(g: T.IAMGlobal) {
        // your code, with await on every call of g.sys
        return { hello: 'world' };       // what the caller receives in data
    }
    module.exports = main;
    ```

=== "Python"

    ```python linenums="1"
    from am import G


    async def main(g: G):
        # your code, with await on every call of g.sys (a coroutine ; `def main` works too, without await)
        return {'hello': 'world'}  # what the caller receives in data
    ```

=== "PHP"

    ```php linenums="1"
    <?php
    function main(AmG $g)
    {
        // your code : every call of $g->sys answers at once
        return ['hello' => 'world']; // what the caller receives in data
    }
    ```

=== "C#"

    ```csharp linenums="1"
    file static class Api
    {
        public static async Task<object?> Main(G g)
        {
            // your code, with await on every call of g.Sys
            return new { hello = "world" }; // what the caller receives in data
        }
    }
    ```

=== "Go"

    ```go linenums="1"
    package code

    import "apimaker/am"

    func Main(g *am.G) (any, error) {
    	// your code : every call of g.Sys answers with its error
    	return am.M{"hello": "world"}, nil // what the caller receives in data
    }
    ```

=== "Rust"

    ```rust linenums="1"
    use am::{Errors, G, Value, json};

    pub fn main(g: &mut G) -> Result<Value, Errors> {
        // your code : ? after every call of g.sys
        Ok(json!({ "hello": "world" })) // what the caller receives in data
    }
    ```

=== "Java"

    ```java linenums="1"
    import am.G;
    import java.util.Map;

    class Api {
        static Object main(G g) {
            // your code : every call of g.sys answers at once
            return Map.of("hello", "world"); // what the caller receives in data
        }
    }
    ```

=== "Kotlin"

    ```kotlin linenums="1"
    import am.G

    fun main(g: G): Any? {
        // your code : every call of g.sys answers at once
        return mapOf("hello" to "world") // what the caller receives in data
    }
    ```

Every language gets the same `g`, written the way the language writes things (`g.sys.db.get_all` in Python, `g.Sys.Db.GetAll` in C# and Go) : see [Languages and runtimes](/v4/docs/languages/index.html).

<div class="am-cards">
    <a class="am-card am-card--green" href="/v4/examples/sys/db/getAll.html"><span class="am-card__icon">db</span><span class="am-card__title">g.sys.db</span><span class="am-card__text">The 17 schema APIs of a table, from get all to distinct with query.</span></a>
    <a class="am-card" href="/v4/examples/sys/db/getAll.html#without-a-schema"><span class="am-card__icon">gen</span><span class="am-card__title">g.sys.db.gen</span><span class="am-card__text">The same operations without the schema.</span></a>
    <a class="am-card am-card--purple" href="/v4/examples/sys/system/system.html"><span class="am-card__icon">sys</span><span class="am-card__title">g.sys.system</span><span class="am-card__text">Encrypt, hash, tokens, secrets, queries, indexes, events, validation, external calls.</span></a>
    <a class="am-card am-card--amber" href="/v4/docs/apis-all/system-apis/system-generated-set-redis-key-api.html#from-code"><span class="am-card__icon">⚡</span><span class="am-card__title">g.sys.cache</span><span class="am-card__text">Redis keys and cache resets.</span></a>
    <a class="am-card" href="/v4/examples/req/req.html#body"><span class="am-card__icon">req</span><span class="am-card__title">g.req</span><span class="am-card__text">Body, headers, params, query params, event data and the tokens of the caller.</span></a>
    <a class="am-card" href="/v4/examples/res/res.html#output"><span class="am-card__icon">res</span><span class="am-card__title">g.res</span><span class="am-card__text">Output, status code, errors, warnings, content type.</span></a>
    <a class="am-card am-card--purple" href="/v4/examples/custom-apis/custom-api.html"><span class="am-card__icon">&lt;/&gt;</span><span class="am-card__title">Custom API</span><span class="am-card__text">A complete custom API, from the settings to the code.</span></a>
    <a class="am-card am-card--green" href="/v4/examples/custom-apis/custom-api.html#samples"><span class="am-card__icon">★</span><span class="am-card__title">The samples of a new account</span><span class="am-card__text">Login, data isolation, deep populate, find join, caching, a captcha, WebSocket, streams, S3.</span></a>
    <a class="am-card" href="/v4/docs/pre-defined-terms/global-object-g.html#glogger-and-gshared"><span class="am-card__icon">≡</span><span class="am-card__title">g.logger and g.shared</span><span class="am-card__text">Logs which reach the caller and the log table, and values shared between hooks.</span></a>
</div>

!!! tip "The whole envelope"
    A `g.sys` call returns `data` and throws the errors, so the caller of your API gets them. The whole [response envelope](/v4/docs/apis-all/response-format.html), which never throws, comes with `true` as the second argument in TypeScript (`const res = await g.sys.db.count({ ... }, true); if (!res.success) ...`), and through `full` in the other languages (`res = await g.sys.db.full.count(...)` in Python, `g.Sys.Db.Full.Count(...)` in C# and Go).
