# Encrypted payloads

```text
POST /api/schema/admin/mongodb/shop/orders/save-single-or-multiple
x-am-authorization: <API user token>
x-am-encrypted-payload: true

{ "dataEncFE": "U2FsdGVkX1+q3n..." }
```

- Send `x-am-encrypted-payload: true` and the body as `dataEncFE` : `{ data, createdAt }` encrypted with
  `encryptionAlgorithmFETransfer` and `secretFETransfer` of the secret of the account (the CryptoJS format).
- A payload older than `feTransferDataValidityInSeconds` is refused : a captured request can not be replayed later.
- `x-am-get-encrypted-data` gets the answer encrypted in `encryptedData`, with the same key.
- An API with `acceptOnlyEncryptedData` refuses plain bodies and query strings.

## What it protects

Anyone who opens the app or reads its JavaScript can find the key : it is no secret from the users. Use it as an extra
layer when TLS ends at a proxy or a CDN you do not control, never in place of HTTPS, tokens and groups.

Docs : https://docs.apimaker.dev/v4/docs/features/security-features.html
