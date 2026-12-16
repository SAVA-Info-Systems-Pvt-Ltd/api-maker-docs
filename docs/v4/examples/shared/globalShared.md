---
title: Global Shared Example
description: See how to use g.shared to share data across APIs, pre/post-hooks, and custom code in API Maker—enable seamless data flow.
keywords: global, shared, example, g.shared, code example, API Maker
---

<!-- --8<-- [start:body] -->


### Shared data globally

`g.shared` is used to share data between post-hooks, pre-hooks, code, and APIs.

- If the user set a shared variable from the one API response.

=== "TypeScript"

    ```typescript linenums="1"
    g.shared.lastOutput = g.res.output;
    ```

=== "Python"

    ```python linenums="1"
    g.shared['lastOutput'] = g.res.output
    ```

=== "PHP"

    ```php linenums="1"
    $g->shared->lastOutput = $g->res->output;
    ```

=== "C#"

    ```csharp linenums="1"
    g.Shared["lastOutput"] = g.Res.Output?.DeepClone();
    ```

=== "Go"

    ```go linenums="1"
    g.Shared.Set("lastOutput", g.Res.Output())
    ```

=== "Rust"

    ```rust linenums="1"
    g.shared.set("lastOutput", g.res.output().clone());
    ```

=== "Java"

    ```java linenums="1"
    g.shared.put("lastOutput", g.res.getOutput());
    ```

=== "Kotlin"

    ```kotlin linenums="1"
    g.shared["lastOutput"] = g.res.output
    ```

- User can get that shared variables value in another API.

=== "TypeScript"

    ```typescript linenums="1"
    const lastOutput = g.shared.lastOutput;
    ```

=== "Python"

    ```python linenums="1"
    last_output = g.shared.get('lastOutput')
    ```

=== "PHP"

    ```php linenums="1"
    $lastOutput = $g->shared->lastOutput;
    ```

=== "C#"

    ```csharp linenums="1"
    var lastOutput = g.Shared.GetValueOrDefault("lastOutput");
    ```

=== "Go"

    ```go linenums="1"
    lastOutput := g.Shared.Get("lastOutput")
    ```

=== "Rust"

    ```rust linenums="1"
    let last_output = g.shared.get("lastOutput");
    ```

=== "Java"

    ```java linenums="1"
    Object lastOutput = g.shared.get("lastOutput");
    ```

=== "Kotlin"

    ```kotlin linenums="1"
    val lastOutput = g.shared["lastOutput"]
    ```

<!-- --8<-- [end:body] -->

## Related

- [The global object g](/v4/docs/pre-defined-terms/global-object-g.html) · [Custom APIs](/v4/docs/apis-all/custom-apis/user-created-custom-api.html)
