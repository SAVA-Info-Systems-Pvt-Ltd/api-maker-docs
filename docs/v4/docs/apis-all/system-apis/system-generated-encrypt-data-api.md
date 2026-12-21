---
title: "Encrypt Data API: Encrypt on the Server"
description: Encrypt any value with the encrypt data system API of API Maker, with the transfer key of your secret or your own key, into a string a client can decrypt.
keywords: encrypt data, encryption API, AES, RC4, TripleDES, secretFETransfer, API Maker system API
---

# Encrypt data

Encrypts a string, a number, an object or an array and answers the encrypted text. By default it uses `encryptionAlgorithmFETransfer` and `secretFETransfer` of the default [secret](/v4/docs/secrets/secrets.html) : the key you share with your frontend or mobile app, so the two sides can exchange encrypted data.

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--post">POST</span> |
| URL | `/api/system-api/admin/encrypt-data` : `admin` is the user path of your account |
| Body | `{ data, algorithm?, pass? }` |
| Answer | `data` : the encrypted string |
| From code | [`g.sys.system.encrypt`](#from-code) |

</div>

## The call

```json title="Body"
{ "data": { "name": "Joseph", "card": "4111 1111 1111 1111" } }
```

```json title="Answer"
{ "success": true, "statusCode": 200, "data": "U2FsdGVkX19iIBA3FQy3OgFXeE4B2cC8lAfaJjCbMmUllceqb58YwvQqU33PkQEQ" }
```

| Key | Meaning |
|---|---|
| `data` | Required. Any JSON value. It is serialised before encryption, so [decrypt](/v4/docs/apis-all/system-apis/system-generated-decrypt-data-api.html) gives the same type back. |
| `algorithm` | `AES` (default from the secret). `RC4` and `TRIPLEDES` are legacy ciphers, kept for the data of API Maker 3. |
| `pass` | Your own key, instead of `secretFETransfer` of the secret. |

- The keys come from the default secret of the account, unless the body gives its own `algorithm` and `pass`.

## From code

=== "TypeScript"

    ```typescript
    const text = await g.sys.system.encrypt({ name: 'Joseph' });                                  // with the transfer key of the secret
    const mine = await g.sys.system.encrypt('hello', T.EEncryptionAlgorithm.AES, 'my-own-key');  // with the algorithm and the key given
    ```

=== "Python"

    ```python
    text = await g.sys.system.encrypt({'name': 'Joseph'})                    # with the transfer key of the secret
    mine = await g.sys.system.encrypt_with('hello', 'AES', 'my-own-key')  # with the algorithm and the key given
    ```

=== "PHP"

    ```php
    $text = $g->sys->system->encrypt(['name' => 'Joseph']);                    // with the transfer key of the secret
    $mine = $g->sys->system->encryptWith('hello', 'AES', 'my-own-key');  // with the algorithm and the key given
    ```

=== "C#"

    ```csharp
    var text = await g.Sys.System.Encrypt(new { name = "Joseph" });                     // with the transfer key of the secret
    var mine = await g.Sys.System.EncryptWith("hello", "AES", "my-own-key");  // with the algorithm and the key given
    ```

=== "Go"

    ```go
    text, err := g.Sys.System.Encrypt(am.M{"name": "Joseph"}) // with the transfer key of the secret
    if err != nil {
    	return nil, err
    }
    mine, err := g.Sys.System.EncryptWith("hello", "AES", "my-own-key") // with the algorithm and the key given
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust
    let text = g.sys.system.encrypt(json!({ "name": "Joseph" }))?;                     // with the transfer key of the secret
    let mine = g.sys.system.encrypt_with("hello", "AES", Some("my-own-key"))?;  // with the algorithm and the key given
    ```

=== "Java"

    ```java
    String text = g.sys.system.encrypt(Map.of("name", "Joseph"));                     // with the transfer key of the secret
    String mine = g.sys.system.encryptWith("hello", "AES", "my-own-key");  // with the algorithm and the key given
    ```

=== "Kotlin"

    ```kotlin
    val text = g.sys.system.encrypt(mapOf("name" to "Joseph"))                     // with the transfer key of the secret
    val mine = g.sys.system.encryptWith("hello", "AES", "my-own-key")  // with the algorithm and the key given
    ```

## Good to know

- Fields of a table are encrypted at rest with `conversions: { encryption: true }` in the [schema](/v4/docs/schema/schema.html), with the `secret` key of the secret, not this API.
- To send an encrypted request body, see [encrypted payloads](/v4/docs/features/security-features.html#encrypted-request-payloads) ; to get an encrypted answer, the header [`x-am-get-encrypted-data`](/v4/docs/apis-all/header/requestHeader.html#x-am-get-encrypted-data).

An unknown `algorithm` answers `400`, and the message names it.

--8<-- "docs/v4/common/commonText.md:sysFooter"
