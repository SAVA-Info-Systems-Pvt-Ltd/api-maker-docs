---
title: "Hash Data API: Hash Passwords and Values"
description: Hash a value with the hash data system API of API Maker - HMAC SHA-256, the same hash a schema's hashing conversion stores, to look up a hashed column.
keywords: hash data, SHA256, HMAC, hashing conversion, look up hashed field, API Maker system API
---

# Hash data

Answers the hash of the body : an HMAC-SHA256, keyed with the `nonce` of the default secret (or its `secret` when there is no nonce). A text is hashed as it is, exactly like the `hashing` conversion of a [schema](/v4/docs/schema/schema.html) hashes a column. So the hash of a tax id made here equals the one stored in the table, and finds the row.

!!! abstract "In short"
    - Send a value, get its hash as a hex text.
    - The same value and the same secret always give the same hash.
    - Use it to look up a column that the schema stores hashed.

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--post">POST</span> |
| URL | `/api/system-api/admin/hash-data` : `admin` is the user path of your account |
| Body | the value to hash : a string, or any JSON |
| Answer | `data` : the hash, a hex string |
| From code | [`g.sys.system.hash`](#look-up-a-hashed-column) |

</div>

## The call

```json title="Body : a string"
"Joseph"
```

```json title="Body : an object (hashed as its JSON text)"
{ "name": "Joseph" }
```

```json title="Answer"
{ "success": true, "statusCode": 200, "data": "be2a6a457cc36a48e4e231411d8d6498213f7ffb6d1e03066dd7fbaa6ec9402e" }
```

- The algorithm is `hashingAlgorithm` of the secret : `SHA256` is the one supported.
- The same value always gives the same hash for the same secret, which is the point : hash a value on the way in and compare hashes on the way out.

## Look up a hashed column

=== "TypeScript"

    ```typescript title="Find the customer whose tax id (hashed in the table) is known"
    const taxId = g.req.body.taxId;
    const digest = await g.sys.system.hash(taxId);
    const suppliers = await g.sys.db.query({ instance: 'mongodb', database: 'shop', collection: 'suppliers', find: { tax_id_hash: digest } });
    ```

=== "Python"

    ```python title="Find the customer whose tax id (hashed in the table) is known"
    tax_id = g.req.body.taxId
    digest = await g.sys.system.hash(tax_id)
    suppliers = await g.sys.db.query('mongodb', 'shop', 'suppliers', find={'tax_id_hash': digest})
    ```

=== "PHP"

    ```php title="Find the customer whose tax id (hashed in the table) is known"
    $taxId = $g->req->body->taxId;
    $digest = $g->sys->system->hash($taxId);
    $suppliers = $g->sys->db->query('mongodb', 'shop', 'suppliers', find: ['tax_id_hash' => $digest]);
    ```

=== "C#"

    ```csharp title="Find the customer whose tax id (hashed in the table) is known"
    var taxId = g.Req.Body.GetString("taxId");
    var digest = await g.Sys.System.Hash(taxId);
    var suppliers = await g.Sys.Db.Query(new Query("mongodb", "shop", "suppliers") { Find = new JsonObject { ["tax_id_hash"] = digest } });
    ```

=== "Go"

    ```go title="Find the customer whose tax id (hashed in the table) is known"
    taxId := g.Req.Body().String("taxId")
    digest, err := g.Sys.System.Hash(taxId)
    if err != nil {
    	return nil, err
    }
    suppliers, err := g.Sys.Db.Query(am.Query{Instance: "mongodb", Database: "shop", Collection: "suppliers", Find: am.M{"tax_id_hash": digest}})
    if err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust title="Find the customer whose tax id (hashed in the table) is known"
    let tax_id = g.req.body()["taxId"].clone();
    let digest = g.sys.system.hash(tax_id)?;
    let suppliers = g.sys.db.query(Query::new("mongodb", "shop", "suppliers").find(json!({ "tax_id_hash": digest })))?;
    ```

=== "Java"

    ```java title="Find the customer whose tax id (hashed in the table) is known"
    String taxId = g.req.getBody().getString("taxId");
    String digest = g.sys.system.hash(taxId);
    List<JsonObject> suppliers = g.sys.db.query(new Query("mongodb", "shop", "suppliers").find(Map.of("tax_id_hash", digest)));
    ```

=== "Kotlin"

    ```kotlin title="Find the customer whose tax id (hashed in the table) is known"
    val taxId = g.req.body.getString("taxId")
    val digest = g.sys.system.hash(taxId)
    val suppliers = g.sys.db.query(Query("mongodb", "shop", "suppliers").find(mapOf("tax_id_hash" to digest)))
    ```

- Keep an encrypted copy of the value in another field when you also need to read it back : encryption is reversible, hashing is not.

--8<-- "docs/v4/common/commonText.md:sysFooter"
