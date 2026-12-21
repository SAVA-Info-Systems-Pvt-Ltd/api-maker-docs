---
title: "Get Secret API: Read a Secret by Name"
description: Read keys of a secret by path with the get secret system API of API Maker - connection strings, API keys of other services and your own, from any secret.
keywords: get secret, secret keys, read secret value, getSecret, API Maker system API
---

# Get secret

Reads values of a [secret](/v4/docs/secrets/secrets.html) by their path : `common.encryptionAlgorithm`, `stripe.apiKey`… One key gives its value, several give an array in the same order.

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--post">POST</span> |
| URL | `/api/system-api/admin/get-secret-by-name` : `admin` is the user path of your account |
| Body | `{ keys }` ; from code also `fromSecretName` |
| Answer | `data` : the value, or an array of values |
| From code | [`g.sys.system.getSecret`](#from-code) |

</div>

## The call

```json title="Body : one key"
{ "keys": "stripe.apiKey" }
```

```json title="Answer"
{ "success": true, "statusCode": 200, "data": "sk_live_…" }
```

```json title="Body : several keys"
{ "keys": [ "stripe.apiKey", "common.connectionString.mysql_8" ] }
```

```json title="Answer"
{ "success": true, "statusCode": 200, "data": [ "sk_live_…", "mysql://…" ] }
```

- `keys` is the full path in the secret object, with dots. A path to an object gives the object.
- Over HTTP the default secret of the account answers. From code, `fromSecretName` reads another secret of the account by its name ; over HTTP that key is ignored.

## From code

=== "TypeScript"

    ```typescript
    const key = await g.sys.system.getSecret('stripe.apiKey');
    const [ key2, cs ] = await g.sys.system.getSecret([ 'stripe.apiKey', 'common.connectionString.mysql_8' ]);
    const staging = await g.sys.system.getSecret('stripe.apiKey', 'staging');   // from the secret named staging
    ```

=== "Python"

    ```python
    key = await g.sys.system.get_secret('stripe.apiKey')
    key2, cs = await g.sys.system.get_secrets(['stripe.apiKey', 'common.connectionString.mysql_8'])
    staging = await g.sys.system.get_secret('stripe.apiKey', 'staging')  # from the secret named staging
    ```

=== "PHP"

    ```php
    $key = $g->sys->system->getSecret('stripe.apiKey');
    [$key2, $cs] = $g->sys->system->getSecrets(['stripe.apiKey', 'common.connectionString.mysql_8']);
    $staging = $g->sys->system->getSecret('stripe.apiKey', 'staging');  // from the secret named staging
    ```

=== "C#"

    ```csharp
    var key = await g.Sys.System.GetSecret("stripe.apiKey");
    var both = await g.Sys.System.GetSecrets(["stripe.apiKey", "common.connectionString.mysql_8"]);
    var (key2, cs) = (both[0], both[1]);
    var staging = await g.Sys.System.GetSecret("stripe.apiKey", "staging");  // from the secret named staging
    ```

=== "Go"

    ```go
    key, err := g.Sys.System.GetSecret("stripe.apiKey")
    if err != nil {
    	return nil, err
    }
    both, err := g.Sys.System.GetSecrets([]string{"stripe.apiKey", "common.connectionString.mysql_8"})
    if err != nil {
    	return nil, err
    }
    key2, cs := both[0], both[1]
    staging, err := g.Sys.System.GetSecret("stripe.apiKey", "staging") // from the secret named staging
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust
    let key = g.sys.system.get_secret("stripe.apiKey", None)?;
    let both = g.sys.system.get_secrets(&["stripe.apiKey", "common.connectionString.mysql_8"], None)?;
    let (key2, cs) = (&both[0], &both[1]);
    let staging = g.sys.system.get_secret("stripe.apiKey", Some("staging"))?;  // from the secret named staging
    ```

=== "Java"

    ```java
    Object key = g.sys.system.getSecret("stripe.apiKey");
    List<Object> both = g.sys.system.getSecrets(List.of("stripe.apiKey", "common.connectionString.mysql_8"));
    Object key2 = both.get(0), cs = both.get(1);
    Object staging = g.sys.system.getSecret("stripe.apiKey", "staging");  // from the secret named staging
    ```

=== "Kotlin"

    ```kotlin
    val key = g.sys.system.getSecret("stripe.apiKey")
    val (key2, cs) = g.sys.system.getSecrets(listOf("stripe.apiKey", "common.connectionString.mysql_8"))
    val staging = g.sys.system.getSecret("stripe.apiKey", "staging")  // from the secret named staging
    ```

## Good to know

- Secrets are never in Git and never in the answer of another API : this API is the way to read them, and it is a sensitive one. Grant it to the groups which need it, or read the secret from your code only (`NO_ACCESS` custom APIs).

--8<-- "docs/v4/common/commonText.md:sysFooter"
