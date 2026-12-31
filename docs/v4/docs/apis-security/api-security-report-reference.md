---
title: Security Report Reference
description: Every check of the APIs Security Report of API Maker - pre hooks in every language, groups, auth providers, public APIs, and each code scan rule with its fix.
keywords: API security report, findings, code scan rules, row scoping hook, CODE_HARDCODED_SECRET, SQL injection, severity, API Maker
---

# Security report : reference

Every check of the [APIs Security Report](/v4/docs/apis-security/api-security-report.html), with what it looks for and how to fix it.

## Settings before hooks

The settings of a table can say whose its rows are : [`rowAccess` and `rowOwner`](/v4/docs/settings/collectionSettings.html#row-access). They cover every API of the table, so the report has nothing to read. It checks that the column and the field of the token are there. A hook is for what the settings can not say : the rows of a team, of a period, of a state.

## How a hook is read

The report reads the code of a hook, it never runs it, and it judges what the code does, not its name or its comments. A hook scopes rows when the **person behind the request reaches the filter** :

```typescript
// Scopes : the id of the person goes into the filter.
const me = g.req.auth.authAMDB.customer_id;
g.req.query.find = { $and: [g.req.query.find || {}, { customer_id: me }] };

// Does not scope : it reads the person to decide something, then writes a filter of its own.
// Every person still reads the orders of every other person (the active ones).
if (g.req.auth.authAMDB.role !== 'admin') {
    g.req.query.find = { $and: [g.req.query.find || {}, { status: 'active' }] };
}
```

The report follows the id of the person through variables (`me`, `scope`), objects and helper functions, in every language. A few more things decide what counts :

- A hook runs when it is active (`isActive` true) ; one which does not say so does not run, and does not count.
- A hook of an API (API level) runs before that API only : a hook of *get all* does not scope *get by id*, and the report lists the APIs it leaves open.
- A hook which picks APIs by their id scopes the ones it picks : `if (apiId === 'SCHEMA_GET_ALL') { … }` leaves *get by id*, *update by id* … with the filter their caller sends, and the report lists them. A `switch` with a `default: throw`, or a refusal after the branches, refuses the APIs it does not handle : nothing is open there. TypeScript is read with its `if`s, `switch`es and early `return`s ; the other languages with their `if`s.
- The person has to keep the rows to their own : a filter which gives the person as one choice of an `$or` beside the filter of the caller (`{ $or: [find, { customer_id: me }] }`, any caller sends a filter every row matches), or puts the person under `$ne`, `$nin`, `$not`, `$gt` ..., lets the rows of everybody else through. The report reads it as no scoping and says why.
- An API whose settings say `NO_ACCESS` answers nobody outside the admin panel : it is not looked at. A public one (`IS_PUBLIC`) asks for no token at all : its own finding says so. The access of an API is the one its settings say, else its collection's, else its database's.
- A group whose `active` is false still grants : a request reads the groups of its API user by their names alone. The report counts its grants, and says it is switched off.

`deep`, `find-join` and master save reach nothing more : for a request of a person or an application, the rows of the related collection are read (and, for master save, changed) through its own APIs as that caller : with the group check of the caller, the pre and post hooks of that collection (its row scoping), and never in a collection whose settings say `NO_ACCESS`. Code which calls `g.sys.db` runs under its own rules : the hooks run when it passes `skipHookRunning: false`. A `find` carries no SQL of its own either : on the SQL instances every value of a query is a parameter of the statement.

## What the report finds

Besides the code (see [The code scan](#the-code-scan)), these are the findings of the settings, by category :

| Finding | Severity | What it means |
|---|---|---|
| **Row gate** | | |
| A collection not scoped to the caller (`ROW_SCOPE_MISSING`) | critical when its owner column is sure, high or medium otherwise | Neither the settings nor an active pre-hook limit a person to their rows : every person reads every row |
| Persons write what the system decides (`ROW_WRITE_TRUSTED_COLUMN`) | high for money and rights, medium for a state or a date | The rows are the person's own, and so is the column `balance` or `role` in them : a person gives themselves credit, or a right. Fix : let the server write the column into every new row ([`serverWrites`](/v4/docs/settings/collectionSettings.html#server-writes)), let the group read it and not write it (for a column a row can go without), or note in the settings that persons do decide it (`personsMayWrite`) |
| A list for everybody which persons change (`SHARED_TABLE_WRITABLE`) | high | The settings say everybody may read the table (`rowAccess: 'shared'`), and the groups may write it too |
| Settings which name nobody (`ROW_OWNER_NOT_READY`) | medium | `rowOwner` names a column or a field of the token which is not there : the table answers nobody |
| Persons can let themselves see all rows (`ROW_SCOPE_EXCEPTION_WRITABLE`) | critical | Some persons see every row by a column of theirs (`role`), and persons can write that column |
| Rows owned through another collection, not scoped (`ROW_SCOPE_THROUGH_PARENT`) | critical when persons may write it, high otherwise | No column of its own names the person, but each row hangs on a row a person owns (`order_items.order_id` → `orders`, or the virtual field `orders.items`). No pre-hook keeps a person to those rows : every person reads, or changes, the rows of every other person. `deep` into it and the rows of virtual fields which the writes save go through its APIs too, so granting them to persons for that opens them to direct calls. Fix : **Add a pre-hook which scopes through** the parent. It reads the keys of the person's rows of the parent (`g.sys.db.query`, without the hooks of the parent), adds `{ <link column>: { $in: <keys> } }` to every filter with `$and`, refuses a write which names a row of another person, and refuses aggregate and distinct. Up to three tables away |
| The users table reachable (`USERS_TABLE_EXPOSED`) | critical | The users table of an auth provider is reachable by the groups and not limited to the row of each person : every account can be listed |
| A person can change their own account (`USERS_TABLE_WRITABLE`) | high, medium without a groups column | The users table is limited to the row of each person, but the groups may write it : a person changes their own groups (`"*"` is every group) or password |
| Rows of persons without a person token (`ROW_SCOPE_NO_PERSON_TOKEN`) | high or medium | The rows have an owner, but the APIs ask for no person token : nothing can scope them |
| No person token anywhere (`NO_PERSON_TOKEN_ANYWHERE`) | high | No API of the account asks for the token of a person |
| The scoping hook is off (`ROW_SCOPE_HOOK_INACTIVE`) | high | The hook which would scope the rows is switched off |
| Some APIs not scoped (`ROW_SCOPE_PARTIAL`) | high | The hook scopes some families of APIs, or some APIs (a hook of one API), and not the others |
| Aggregate / distinct bypass the scoping (`ROW_SCOPE_BYPASS_APIS`) | high | They have no place for the filter of the owner, and nothing refuses them |
| Some groups not scoped (`ROW_SCOPE_GROUP_GATED`) | high | The hook runs for some groups only (`groupNames`), other groups reach the collection too |
| A later hook undoes the scoping (`ROW_SCOPE_UNDONE_BY_LATER_HOOK`) | high | A hook which runs after the scoping one gives the filter a new value |
| Writes trust the owner sent (`ROW_SCOPE_OWNER_NOT_STAMPED`) | medium | Saves keep the owner the caller sent : a person creates rows for someone else |
| A weak merge (`ROW_SCOPE_WEAK_MERGE`) | medium | The owner is put next to the filter of the caller with a spread, or in its place, not with `$and` |
| Internal calls scoped too (`ROW_SCOPE_NO_INTERNAL_GUARD`) | info | Custom APIs, schedulers and events which carry no person are scoped too |
| **Public access** | | |
| A public collection or API (`INSTANCE_API_PUBLIC`) | critical | `IS_PUBLIC` : anyone on the internet reads, writes and deletes the rows. The finding says so when the aggregate API of MongoDB is open with it |
| A public system API (`SYSTEM_API_PUBLIC`) | critical for the sensitive ones, lower for the others | `IS_PUBLIC` in the settings of a system API : anyone runs a query, reads the secrets, makes the server call an address ... (the API which gives tokens is public by design and not reported) |
| A public custom API (`CUSTOM_API_PUBLIC`) | medium when it uses the databases, itself or through a utility class, low otherwise ; info once its settings and its code agree | The custom API answers without a token, and nothing says how it knows its callers ([`publicAccess`](/v4/docs/settings/customApiSettings.html#public-access)), or it is open on purpose and does more than what is for everybody |
| A check which is not made (`PUBLIC_CHECK_MISSING`) | high | The settings say that callers sign what they send, share a key, or have a key of their own in a table, and the code does not check it |
| **API gate** | | |
| Broad flags (`GROUP_ALL_INSTANCES`, `GROUP_ALL_DATABASES`, `GROUP_ALL_COLLECTIONS`, `GROUP_ALL_INSTANCE_APIS`, `GROUP_ALL_SYSTEM_APIS`, `GROUP_ALL_CUSTOM_APIS`, `GROUP_ALL_WEB_SOCKET_EVENTS`, `GROUP_ALL_FIELDS`) | critical to low | A group reaches everything of a kind, including what is added later |
| Sensitive system APIs granted (`GROUP_DANGEROUS_SYSTEM_API`) | high | Execute plain query, Get secret keys, the cache APIs, the indexes, Call external API, Is valid connection string |
| Bulk update / delete granted (`GROUP_BULK_WRITE_APIS`) | medium | update-many and remove-by-query, which change every row a filter matches |
| The aggregate API granted (`GROUP_AGGREGATE_APIS`) | high | A group opens the aggregate API of a MongoDB table, by name or through a flag : its callers send whole pipelines, and decide what is computed, under which name it comes back, which tables are joined and how long the database works for it. Fix : **Take the aggregate APIs out of the group**, or **Freeze to an allow-list without aggregate** where a flag opens them, and [run the pipeline in a custom API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-aggregate-api.html#from-a-custom-api) (the finding shows one for the table). A table whose settings or hook refuse aggregate is not reported |
| Closed fields given by the generated APIs (`GROUP_CLOSED_FIELDS_OPEN`) | high, medium when the fields are only read | A group closes fields of a table, and opens generated APIs of it. The fields of a group hold on the schema APIs (`/api/schema`) ; the generated ones (`/api/gen`) follow no schema and give every field. Fix : **Take these generated APIs out of the group**, and call the schema APIs with the same requests |
| Tables of the rate limits writable (`RATE_LIMIT_TABLE_WRITABLE`) | high | A group writes a table the plans of the [rate limits](/v4/docs/features/rate-limiting.html) are read from : a caller gives itself a bigger plan |
| An unused database still open (`DATABASE_UNUSED_REACHABLE`) | medium | Its settings say that nobody needs it (`databasePurpose: 'unused'`), and groups still open its tables |
| **Auth providers** | | |
| Passwords stored in clear (`PROVIDER_PASSWORD_NOT_HASHED`) | critical | The schema of the users table neither hashes nor encrypts the password column |
| Tokens of any application taken (`SSO_AUDIENCE_NOT_CHECKED`) | high | Google without `clientId`, Azure with an empty `audience` : a token made for another application (which any site can get from its own users) is taken as a login |
| Long lived tokens (`PROVIDER_LONG_EXPIRY`) | medium | A token lives more than 30 days |
| No groups column, no groups source, no condition (`PROVIDER_NO_GROUPS_COLUMN`, `SSO_NO_GROUPS_SOURCE`, `PROVIDER_NO_CONDITION`) | low | Every person gets the groups of the API user, or a disabled account still logs in |
| **Hygiene** | | |
| Unused groups and providers, API users without groups, Swagger docs on (`GROUP_UNUSED`, `PROVIDER_UNUSED`, `API_USER_NO_GROUPS`, `API_USER_SWAGGER_ENABLED`) | info | Loose ends which hide the real problems |

A token of a DB token generator never carries the password of its person : it carries a fingerprint of it (made with the secret of the tokens, which never leaves the server), or nothing when the provider names a `passwordChangedAtColumn`, and a password which changes ends the tokens made before. There is nothing to find there.

## Every language

A hook can be written in any language API Maker runs, and the report reads all of them the same way : a Python hook which sets `g.req.query["find"]`, a Go hook which calls `g.Req.Query.Set("find", ...)` and a TypeScript hook which assigns `g.req.query.find` are the same scoping to it. The checks of the row gate (which identity is read, which families of APIs are filtered, whether the owner is merged with `$and`, stamped on writes, whether aggregate and distinct are refused, whether internal calls are let through) work in every language.

The fixes write code in the right language too. An API runs the code of one language on one runtime, its hooks included, so :

- a new row scoping hook is written in the language of the hooks which already run for the collection, and the language can not be changed in the dialog (another one would be refused when it is saved) ;
- when no hook runs for the collection yet, the language most of the code of the account is written in is proposed, and any of the eight can be chosen ;
- a hook which is rewritten, or given the guard of the internal calls, stays in its own language.

## Columns a person may not read

A group can hide columns of a table from its users. A question about a hidden column would tell its value all the same, one letter at a time : `{ "secret_note": { "$regex": "^a" } }` gives rows, or none. So a filter, a sort or a group by a column the group hides is refused with `403`, and the error names the column when the caller may know it. The versions up to 4.8.0 left hidden columns out of the rows, and answered such questions.

A condition asks for the right to read a column, nothing more. What a request writes asks for the right to write it : each column of a save, of an update by id or of many rows, and what an array operation sets or adds to a list.

## The code scan

Settings tell who may call what. The code decides what an API then does, and it can leak data on its own : a custom API which returns the password column, a hook which takes the owner from the body, a query put together from what the caller sends. The scan of the code reads every piece of code of the account, in every language :

- the custom APIs, and the hooks of the version in use of each,
- the hooks of the instances, databases, collections and APIs, before and after,
- the hooks of the system APIs,
- the schedulers, the listeners of the events, the WebSocket events, the utility classes, the process initializers and the database migrations,
- the functions of the auth providers.

Code calls code : a custom API hands the body to `AccessUtils.save(...)`, and the class writes it. The scan follows the value into the methods of the utility classes, through imports and base classes, and tells the finding where the request comes in. A call it can not follow is listed in the scope of the report.

The rules about SQL, commands, files and addresses ask whether the text the caller writes gets there. So a finding closes when the code keeps that text out :

| Instead of | Write |
|---|---|
| `LIMIT ${g.req.query.limit}` | `LIMIT ${Number(g.req.query.limit)}` : a number holds no text |
| `ORDER BY ${sort}` | `if (!SORTS.includes(sort)) throw …` before it : one of the values of the code |
| `path.join('uploads', name)` | `path.join('uploads', path.basename(name))` : no way out of the folder |
| `fetch(g.req.body.url)` | ``fetch(`https://api.partner.com/orders/${id}`)`` : the host stands in the code |

Its findings are in the category **Code**. Each one names the piece of code, the line and the language, shows the lines, says why it matters and what to do, and links to the page where the code is edited. A custom API which answers without a token makes most findings one level more severe : anyone on the internet can call it.

| Finding | Severity | What it means | One click fix |
|---|---|---|---|
| A secret in the code (`CODE_HARDCODED_SECRET`) | high ; critical for a private key, an AWS access key, a live key of Stripe ; medium for a test key | A key, a password or a token is written in the code, so in git and every copy of it (the report shows it masked) | moves the value to the default secret, and every place which holds it reads it from there |
| A secret returned (`CODE_SECRET_RETURNED`) | critical | What `getSecret` gave is part of the answer | |
| Tokens returned (`CODE_TOKEN_ECHOED`) | low | `g.req.auth` or the headers are part of the answer | |
| Sensitive values in the logs (`CODE_SENSITIVE_LOGGED`) | medium | A token, a password or a secret is printed to the logs | |
| The users table read with its passwords (`CODE_USERS_TABLE_UNSELECTED`) | high in a custom API, medium elsewhere | A call reads the table of an auth provider without leaving its password column out | adds a `select` which leaves the column out |
| The caller writes the filter or the pipeline (`CODE_CALLER_CONTROLS_FILTER`) | high ; critical for a pipeline | The filter (or the whole query) of a call of `g.sys.db` comes from the request as it is, or stages of its aggregate do : a caller reads any table of the database with `$lookup` | |
| Rows of persons read unscoped (`CODE_OWNED_ROWS_UNSCOPED`) | high, medium when the code decides something by the person | A table whose rows belong to persons is read or changed with no filter on its owner column, or with one the caller can take out again (`body.userId \|\| me`), and the code neither asks for a right first nor whose the row is | |
| A row by an id the caller sends (`CODE_ID_FROM_REQUEST`) | high for writes, medium for reads | The id comes from the request, or the row was found by something of it (an e-mail address), and the code neither reads who the caller is nor asks for a secret of the row | |
| The body written as it is (`CODE_MASS_ASSIGNMENT`) | medium | Every column the caller sends is written : the owner, a role, a price | |
| The owner the caller names (`CODE_OWNER_FROM_REQUEST`) | high for writes, medium for reads | The code takes whose rows it reads or writes from the request (`user_id: g.req.body.user_id`), not from the token : a caller sends the id of somebody else | |
| Error stacks returned (`CODE_ERROR_DETAILS_RETURNED`) | low | A stack trace is part of the answer | |
| SQL put together from the request (`CODE_SQL_INJECTION`) | critical | A value of the request is pasted into the text of a statement | |
| Commands run (`CODE_COMMAND_EXECUTION`) | critical with a value of the request, medium otherwise | `exec`, `system`, `subprocess`, `Runtime.exec` ... | |
| Code made at run time (`CODE_DYNAMIC_EVAL`) | critical with a value of the request, medium otherwise | `eval`, `new Function` ... | |
| An address the caller chooses (`CODE_SSRF`) | high | An outgoing call goes where the request says, or where a row says which persons write : the metadata of the cloud, the databases, the other services. A column only the system or an admin writes is none. The finding names the table, the column and who writes it. For an address somebody has to give : [`onlyPublicAddresses`](/v4/docs/apis-all/system-apis/system-generated-call-external-api.html#only-public) | yes, for `callExternalApi` |
| A file the caller names (`CODE_PATH_TRAVERSAL`) | high | A path of the request reaches a file of the machine | |
| TLS checks off (`CODE_TLS_VERIFY_DISABLED`) | high | `rejectUnauthorized: false`, `verify=False`, `InsecureSkipVerify: true` ... | turns the checks back on |
| Weak password hashes (`CODE_WEAK_PASSWORD_HASH`) | medium | A password is hashed with MD5 or SHA-1 | |
| Guessable random tokens (`CODE_INSECURE_RANDOM`) | medium | A token or a code is made with `Math.random`, `random.random`, `rand` ... | |
| A hook which changes who the caller is (`CODE_HOOK_FORGES_IDENTITY`) | critical | `g.req.auth` or `g.req.isApiRequestFromUser` is written by a hook | |
| A caller who turns the scoping off (`CODE_HOOK_CALLER_BYPASS`) | high | A hook returns before it scopes the rows when the request holds a header, a parameter or a field | |

The key of a finding names the rule, the piece of code and what was found, not the line : a finding stays the same finding (and a skip stays a skip) when lines are added above it.

### What counts as a check { #checks-in-code }

The scan follows the calls of a custom API into your utility classes, in every language, and reads what stands before a row is read or changed. These end a finding about rows of persons :

| The code | What it proves |
|---|---|
| `find: { user_id: g.req.auth.authAMDB._id }`, also through a helper (`Orders.find(g, { user_id: personId(g) })`) | only rows of the person |
| `if (!order || order.user_id !== me) throw …`, a helper which does it (`assertOwner(g, order)`), each row of a list | this row is the person's |
| `await assertShop(g, order.shop_id)` with a helper which refuses whoever does not own that shop | the order belongs to a shop of theirs |
| `if ((await Shops.find(g, { name })).length) throw …` | no row leaves : the code only asks whether there is one |
| `if (me.role !== 'admin') throw …`, `assertAdmin(g)` | only persons with a right come here |
| `find: { api_token_hash: hash(key) }` and a refusal without a row, a code of a mail which is compared, a password for `getToken` | who calls is the owner of that row |
| a signature which is checked in constant time | the partner speaks for its customers |

- **A check counts from where it stands.** A change before it, or in the branch for a wrong code, is told.
- **It has to run in any case.** `if (body.check) assertAdmin(g)`, `body.check && assertOwner(g, order)` and one in a `try` whose `catch` goes on are none.
- **One row says nothing of the others** : `orders[0].user_id === me` does not open `orders[1]`.
- **What was sent is no row** : comparing `body.order.user_id` with the person says nothing of the rest of `body.order`.
- **What the caller can take out again is no check** : `body.user_id || me`, `if (body.mine) find.user_id = me`, `{ user_id: me, ...body.find }`.
- **An object is asked by the key which is read** : `{ user_id: me, shop_id: body.shop_id }` is the person under `user_id` alone. A filter with its `shop_id` reads the rows of any shop.
- **Each call is read for what it hands over** : a helper which leaves without an id (`if (!shop.id) return;`) does nothing for an object without one, and is told for one with an id of the request.
- Columns which hold secrets are known by the schema (hashing), by their names (`api_token`, `reset_code`), or by [`publicAccess`](/v4/docs/settings/customApiSettings.html#public-access).

## As data { #data }

Every finding of this page, one row for each rule : [JSON](/data/api_security_checks.json) or [CSV](/data/api_security_checks.csv). Use it freely, with a link to this page ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). [All our datasets](https://apimaker.dev/datasets).

## Related

- [APIs Security Report & Actions](/v4/docs/apis-security/api-security-report.html) · [Pre hooks](/v4/docs/apis-all/hooks/preHook-api.html) · [Handle role based permissions](/v4/docs/authorization/handle-role-based-permissions.html)
