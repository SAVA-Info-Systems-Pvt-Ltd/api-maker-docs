---
title: Collection Settings
description: Settings of one table or collection in API Maker - access type, whose the rows are, auth providers, caching, encrypted payloads.
keywords: collection settings, table settings, apiAccessType, rowAccess, rowOwner, row level security, authProviders, enableCaching, acceptOnlyEncryptedData, API Maker
---

# Collection settings

The settings of a table apply to every API of the table. They override the settings of the database, and an API can override them in turn.

<div class="am-facts" markdown>

| | |
|---|---|
| Page | `Development → Instance API (DB API)` → select the table → **Add Collection Settings**. |
| Type | `T.IInstanceApiSettingsTypes` |
| Written in | TypeScript, as all settings are, whatever [language](/v4/docs/languages/index.html#basic-info) your code is written in. API Maker [runs it itself](/v4/docs/languages/index.html#settings-run) when you save : no sandbox, no packages. |
| Applies to | The APIs of this table. |

</div>

```typescript title="Collection settings" linenums="1"
import * as T from 'types';

// Remove properties which you want to apply from parent level
let instanceColSetting: T.IInstanceApiSettingsTypes = {
    enableCaching: true,                 // the reads of this table are cached until a write
    acceptOnlyEncryptedData: false,
    apiAccessType: T.EAPIAccessType.TOKEN_ACCESS,
    authProviders: ['users_tg'],         // every API of the table needs a person of users_tg
    rowAccess: 'owner',                  // each person reaches their own rows only
    rowOwner: { column: 'customer_id', identity: 'authAMDB._id' },
};
module.exports = instanceColSetting;
```

<a id="api-access-type"></a><a id="auth-token-info"></a><a id="accept-only-encrypted-data"></a><a id="enable-caching"></a>

## The keys

| Key | Values | Meaning |
|---|---|---|
| `apiAccessType` | `TOKEN_ACCESS` (default), `IS_PUBLIC`, `NO_ACCESS` | Who may call : with the token of an API user, anybody, or only your own code and the admin panel. |
| `authProviders` | names of [auth providers](/v4/docs/authorization/AMDB.html) | The person tokens the call must carry. Absent : `common.authProviders` of the secret. `[]` : the API user token alone. |
| `acceptOnlyEncryptedData` | `true` / `false` | Refuse plain bodies and query strings : see [encrypted payloads](/v4/docs/features/security-features.html#encrypted-request-payloads). |
| `enableCaching` | `true` / `false` | Cache the answers of the reads in Redis until a write changes what they show : see [automatic caching](/v4/docs/features/automatic-caching.html). Table and database level only. |
| `rateLimit` | `{ skip, cost, rules }` | Rate limits of these APIs : `skip: true` (no limit at all), `cost` (what one call counts for in every plan limit), `rules` (limits of these APIs alone, besides the plans). The closest level which has it wins. See [rate limiting](/v4/docs/features/rate-limiting.html#the-settings-of-an-api). |

| `rowAccess`, `rowOwner` | `'owner'`, `'shared'` | Whose the rows are : see [each person their own rows](#row-access). Table level only. |
| `personsMayWrite` | names of columns | Columns persons decide themselves, though their name looks like one the system decides (a harmless `status`). The [security report](/v4/docs/apis-security/api-security-report.html) asks about them no more. Table level only. |
| `serverWrites` | columns with their values | Columns the server writes, whatever a person sends for them : see [columns the server writes](#server-writes). Table level only. |

- A setting is used when it is present : leave a key out to inherit it. The order is **API settings → table settings → database settings → secret → default**.

## Each person their own rows { #row-access }

!!! note "Since 4.8.1"
    `rowAccess`, `rowOwner` and `personsMayWrite` need API Maker 4.8.1 or newer. Before, a [pre-hook](/v4/docs/apis-all/hooks/preHook-api.html) does the same in code.

The groups say which APIs an application calls. They do not say which rows are whose : without more, every person who may call *get all* of `orders` reads the orders of everybody. Two lines of the settings change that :

```typescript title="Orders belong to their customer" linenums="1"
let instanceColSetting: T.IInstanceApiSettingsTypes = {
    authProviders: ['users_tg'],
    rowAccess: 'owner',
    rowOwner: { column: 'customer_id', identity: 'authAMDB._id' },
};
```

- `column` is the column which holds the person. `identity` is the field of the token which is the person : `authAMDB._id`, `authGoogle.sub`.
- **Diya asks for all orders** and gets hers. Whatever filter she sends, `{ customer_id: <Diya> }` is added to it.
- **She saves an order for Kabir** : it is saved as hers. The owner comes from her token, never from the body.
- **She asks for an order of Kabir by its id** : for her it is not there.
- Every API of the table does it, its generated twin (`/api/gen/…`), `deep`, `find-join` and master save included. An aggregation starts from her rows, and one which reads another collection is refused.
- Your own code (`g.sys.db` in a custom API, a scheduler) sees every row : code decides itself.
- A name which is not right (a column which was renamed) closes the table : its APIs answer nobody, with a message which says why. The security report shows it too.

### Rows which hang on rows of another table

The items of an order do not say whose they are. The order does :

```typescript title="Settings of order_items" linenums="1"
rowAccess: 'owner',
rowOwner: {
    through: { column: 'order_id', table: 'orders', ownerColumn: 'customer_id' },
    identity: 'authAMDB._id',
},
```

- `through` can be a list of tables, the closest first. The last one has the `ownerColumn`.
- `key` names the column of the other table when it is not its primary key. `instance` and `database` name another place.
- `authorColumn` : a column which says who wrote a row (the messages of a ticket). The person is written into it on every save.

### Persons who see every row

```typescript linenums="1"
rowOwner: {
    column: 'customer_id',
    identity: 'authAMDB._id',
    everybody: { field: 'authAMDB.role', values: ['SUPPORT', 'ADMIN'] },
},
```

The token alone decides it. Take a field persons can not change themselves : the security report checks that, and lists who sees all rows.

### A list everybody may read

`rowAccess: 'shared'` says that the rows are for everybody : countries, products. Nothing is filtered. It tells the security report, and the next developer, that this is meant.

## Columns the server writes { #server-writes }

!!! note "Since 4.8.2"
    `serverWrites` needs API Maker 4.8.2 or newer.

A person may open a ticket, and must not decide that it is closed. The rows are theirs, and so is what they write into them : a [row owner](#row-access) does not help here. Say which columns the server writes, and with which value :

```typescript title="Settings of tickets" linenums="1"
let instanceColSetting: T.IInstanceApiSettingsTypes = {
    authProviders: ['users_tg'],
    rowAccess: 'owner',
    rowOwner: { column: 'user_id', identity: 'authAMDB._id' },
    serverWrites: { status: 'OPEN', active: true, created_at: 'NOW' },
};
```

- **Diya opens a ticket with `status: 'CLOSED'`**, or without a status : it is saved as `OPEN`. A required column has its value before the row is checked.
- **She changes the title of her ticket and sends a status with it** : the title changes, the status stays as it is. An update with nothing else in it is refused.
- `'NOW'` is the time of the save. Every other value is written as it stands there.
- Your own code (`g.sys.db` in a custom API, a scheduler) writes the columns as before : a custom API closes the ticket. So do the persons of `rowOwner.everybody`.
- What can not leave the columns alone is refused : replacing a whole row, an update by a pipeline, an update which inserts.
- It works the same on every database, for the APIs of the table and their generated twins, one row or a list, and master save.
- MySQL, MariaDB and SQL Server take `STATUS` for `status` : another spelling of the column is the column, here and for `rowOwner`. In the generated APIs a name which is not in plain letters has to be one the schema of the table knows.

!!! tip "Not the rules of a group"
    A group can make a column read only too (`allowWrite: false`). For a column a row has to have this stops every save : who sends it gets `403`, who leaves it out gets `400`.

## Related

- [Database settings](/v4/docs/settings/databaseSettings.html) · [API settings](/v4/docs/settings/apiSettings.html) · [Automatic caching](/v4/docs/features/automatic-caching.html)
