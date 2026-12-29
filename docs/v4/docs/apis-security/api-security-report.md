---
title: APIs Security Report & Actions
description: Scan an API Maker account for data leaks - tables open to every person, wide groups, weak auth, public APIs, risky code - and fix each with one click.
keywords: API security report, security score, security actions, row scoping pre-hook, code scan, SQL injection, hardcoded secret, automatic scan, git security report, API Maker
---

# APIs Security Report & Actions

**Security › APIs Security Report & Actions** scans the account and tells you where a person could read or change data which is not theirs, then lets you fix it from the same page.

It reads your settings (groups, API users, auth providers, collection settings) and your code : the hooks, the custom APIs, the schedulers, the events and every other piece of code of the account, in every language API Maker runs.

!!! abstract "In short"
    - The report reads your whole account : settings, groups, hooks and code.
    - It gives a score out of 100. Each finding comes with the request that proves it.
    - Most findings have a fix : look at the change, then apply it in one click.

--8<-- "docs/v4/common/screens/sec-report.html"

--8<-- "docs/v4/common/diagrams/security-report-flow.html"

<!-- am-video: security-report -->

## Quick start

<ol class="am-steps">
<li><strong>Open the report</strong> <b>Security › APIs Security Report & Actions</b>, then <b>Scan</b>. The account gets a score out of 100 and a grade, and the overview shows where the risks are.</li>
<li><strong>Read the findings</strong> Click <b>Review</b>, a severity, a category or a finding : the list opens, the worst first. Each finding says what a person could reach, and shows the request which proves it.</li>
<li><strong>Fix or skip</strong> Most findings have an action : see the change, then apply it. A finding you accept is skipped, with a reason kept in the files of the report.</li>
<li><strong>Keep it fresh</strong> The account is scanned again after every action, and on its own while a local client is connected. The report is in the repository for your team and your AI assistant.</li>
</ol>

## Two gates, one report

Every request carries two identities, and the report checks both :

| Gate | Header | Question | What the report checks |
|---|---|---|---|
| API gate | `x-am-authorization` | May this application call this API ? | Groups with broad flags (`allInstances`, `allCollections`, `allSystemApis` ...), sensitive system APIs, bulk update / delete grants, unused groups |
| Row gate | `x-am-user-authorization`, `x-aws-authorization`, `x-google-authorization`, `x-azure-authorization`, `x-custom-authorization` | Of the rows this API reaches, which ones belong to *this person* ? | For every collection the groups reach : whether the [settings of the table](/v4/docs/settings/collectionSettings.html#row-access) say whose the rows are (`rowAccess: 'owner'`), or an **active pre-hook** reads the person (`g.req.auth.authAMDB` ...) and limits **every family of APIs** (`query.find` for get-all and the *-by-id APIs, `body.find` for query, count, update-many, remove-by-query ...) to their rows, merges with `$and`, stamps the owner on writes and refuses aggregate / distinct |

The row gate is the point of the feature. The generated APIs are powerful : with `find`, `deep`, `find-join`, `query`, `update-many` and `remove-by-query` a caller who is allowed on a collection reaches every row of it unless the settings of the table or a pre-hook narrow the request. The report reads those settings and the code of your pre-hooks (instance, database, collection and API level) and decides, per collection and per API, whether that narrowing happens.

It also reviews the **auth providers** (unhashed passwords, tokens of Google or Azure taken whatever application they were made for, no groups column, long lived tokens) and the **public APIs** (instance APIs, custom APIs and system APIs with `IS_PUBLIC`).

### A simple example

Diya and Kabir are customers of a shop. Its app calls `GET /api/schema/shop/mysql/sales/orders` with the token of the app (`x-am-authorization`) and the token of the person who signed in (`x-am-user-authorization`).

- **Without more**, Diya gets every order of the table : hers, Kabir's, everybody's. The groups say the app may call the API ; nothing says which rows are hers. The report finds this : *"orders" is not scoped to the rows of the caller* (critical).
- **With `rowAccess: 'owner'` in the settings of `orders`** (or a row scoping hook), API Maker adds her id to every filter before the query runs : `{ $and: [ <the filter she sent>, { customer_id: 2 } ] }`. Diya gets her two orders, and nothing she sends can widen that.

### Related tables : deep and virtual fields

- `deep` reads the rows of a related table through the query API of that table, as the caller : her token, her groups and the hooks of that table count.
- The rows of a virtual field, which save, update, replace and master save write with their parent, go through the get by id, insert and update APIs of their table, as the caller too.
- So Diya needs those APIs of `order_items` to read the items of her orders with `deep`, or to save them with an order. Granted, she can call them directly as well. The table needs its own scoping.
- Nothing of an item says whose it is : the order does. The report follows the relations of the schemas (`order_items.order_id` → `orders`, or the virtual field `orders.items`) to the table persons own, and reports *"order_items" is not scoped, and its rows belong to persons through "orders"* (`ROW_SCOPE_THROUGH_PARENT`).
- Its fix is one click. **Limit persons to their own rows** writes it into the settings of the table (`rowOwner.through`), without code. **Add a pre-hook which scopes through "orders"** writes a hook, in the language of your hooks. Both work like this :
    - It reads the ids of Diya's orders with `g.sys.db.query`, without the hooks of `orders`.
    - It adds `{ order_id: { $in: <those ids> } }` to every filter, with `$and`. Diya gets the items of her orders only.
    - A write which names an order must name one of hers. Its id is written as `orders` holds it. Another order is refused (403).
    - The hook refuses aggregate and distinct. The settings let them work on her rows.
- Two or three tables away works too : the notes of an item read Diya's orders, then the items of those orders.
- The hook reads the ids of the person's rows on every request. For a person with very many of them, a column of the table itself which names the person is faster : stamp it on every write, and scope the table like `orders`.
- A virtual field is no column of its table : it is never taken for the owner column.
- The evidence of a table names the fields of other tables which reach it this way : *Reached through deep and saves of*.

## What it checks

Each check, with what it looks for and how to fix it, is in the [reference](/v4/docs/apis-security/api-security-report-reference.html) : [how a hook is read](/v4/docs/apis-security/api-security-report-reference.html#how-a-hook-is-read), [what the report finds](/v4/docs/apis-security/api-security-report-reference.html#what-the-report-finds), [every language](/v4/docs/apis-security/api-security-report-reference.html#every-language) and [the code scan](/v4/docs/apis-security/api-security-report-reference.html#the-code-scan).

## The code scan { #the-code-scan }

Settings say who may call what. The code decides what an API then does, and it can leak data on its own : a custom API that returns the password column, a hook that takes the owner from the body, a query built from what the caller sends. So the report also reads every piece of code of the account, in every language, and lists what it finds in the category **Code**. Every rule of the scan, with its fix : [the code scan](/v4/docs/apis-security/api-security-report-reference.html#the-code-scan).

<!-- am-video: security-code-scan -->

## The page

The page has two views, **Overview** and **Findings**, side by side in its header.

- **Overview** is where the page opens, in one narrow column in the middle of the page. It shows the score and the grade with the open findings by severity, one line per question of the scan (row gate, public access, code, API gate, auth providers, hygiene) with its open findings, the five findings to fix first, then what was scanned and the automatic scans on one line each.
- **Findings** lists the findings on the left, grouped by category, the worst category first, with the selected finding on the right. The summary above the list is folded to one line : the score, the grade and the open findings by severity, which filter the list. Click it to see what was scanned and the automatic scans.

A severity, a question or a finding of the overview opens the findings on it. A link to a finding opens the findings view on that finding.

### What to fix first

One mistake often gives many findings : a group with one flag too many opens forty tables. The report puts them together.

- A finding which **closes** others names how many, on its line and in its detail. Fix that one, and they are gone.
- A finding which **goes with** another one is listed under it. Click the number to unfold them.
- The overview names the fewest fixes which bring the next grade, and what was done so far : *41 of 99 fixed · 26 → 9 critical*.

### Who sees all rows

A support team may read every order. The overview lists each table where some persons are let past the limit : the table, who they are, and what says so (a hook, or the settings). So a review does not read every hook.

### Databases, and what they are for

The overview lists the databases, with how many of their tables the groups open. Say what each one is for :

- **Production** : its findings come first and count in full.
- **Test** : its findings weigh one step less.
- **Unused** : one finding for the whole database, as long as a group still opens it.

A table which two databases have, `shop` and `shop_dev`, is one finding which names both. Its fix is made in each of them.

The scan reads the databases the login of the instance may open. One which its server lists and this login may not open (SQL Server) is counted under **not read** on the overview, with what the server says : of that one, the tables with a schema are scanned. For the ones without a schema, give the login the right to open the database.

## The score

Open findings take points off 100, the worse the more, and the first ones the most : each fix shows, from the first one on. Skipped and fixed findings take nothing. The grade (A to F) and the trend over the last scans are shown on the overview and printed in the report.

## Actions

Each finding offers what fixes it : an action when the fix can be automated, otherwise a link to the page where the change is made. Nothing is changed behind your back : an action runs when you click it, goes through the same routes as the admin panel (validation, TypeScript compile, git sync), and the account is scanned again right after so the report shows the result.

| Action | What it does |
|---|---|
| Limit persons to their own rows | Writes `rowAccess: 'owner'` into the [settings of the table](/v4/docs/settings/collectionSettings.html#row-access), with the owner column and the field of the token you pick. Every API of the table then keeps each person to their own rows. There is no code to keep, so it is recommended before a hook. |
| Everybody may read these rows | Writes `rowAccess: 'shared'`, for a list like countries or products. |
| The server writes them / Persons may write them / Only read these columns | Three answers to a column which looks like one the system decides (a balance, a role, the state of a ticket). The first writes [`serverWrites`](/v4/docs/settings/collectionSettings.html#server-writes) : every new row gets the value you give, whatever a person sends. The second notes in the settings that persons do decide it (`personsMayWrite`). The third lets the group read it and no more. |
| Say who calls it | Writes [`publicAccess`](/v4/docs/settings/customApiSettings.html#public-access) into the Basic Info of a public custom API : a signature, a shared key, a key of their own which stands in a table, or nobody has to be known, and why it sends no token. |
| Limit its calls | Writes a [rate limit](/v4/docs/features/rate-limiting.html#the-settings-of-an-api) into the Basic Info of a public custom API : so many calls a minute from one address. |
| Move it to a secret | Keeps a value written in the code once in the default secret, and changes every place which holds it to read it from there. Change the value itself afterwards : it has been in the code, and in git. |
| Delete the group | Deletes a group no API user and no person has. It is refused when somebody got it since the scan. |
| Add a row scoping pre-hook | Installs a collection (or database) level pre-hook which merges `{ ownerColumn: personId }` into `query.find` / `body.find` with `$and`, stamps the owner on every write and refuses aggregate / distinct. The dialog has two tabs. On **Settings** you pick the owner column and the field of the token, name the hook, choose its level and can limit it to some groups of API users (the groups which reach the collection are listed first, with their API users). On **Code** you pick the language (see [Every language](/v4/docs/apis-security/api-security-report-reference.html#every-language)) and can edit the code before it is saved : what the report reads in it is shown as you type, and on the tab itself. The help of each field is behind its help icon. |
| Rewrite the hook as a row scoping hook | Replaces the code of a hook of the collection which scopes only part of the APIs, lets the owner be overridden or bypasses the scoping, by the row scoping hook, in the language of the hook. The hook keeps its name, its groups and its place. The owner column, the field of the token and the three behaviours sit on one band above the code. You see its code now and after, side by side, and can change the new code before it is saved. |
| Let the internal calls through | Adds the guard of the internal calls (`if (!g.req.isApiRequestFromUser) return;` in TypeScript, the same in the language of the hook) at the top of its `main` : custom APIs, schedulers and events which call `g.sys.db` are not scoped to a person they do not have. Nothing else of the code changes. |
| Run the hook for these groups too / for every group | Adds the groups which reach the collection without being scoped to the `groupNames` of the hook, or clears them so the hook runs for every caller. |
| Require a token | Turns `apiAccessType` from `IS_PUBLIC` to `TOKEN_ACCESS` in the settings of a collection, in the Basic Info of a custom API, or in the settings of a system API. Only that word of the code changes. |
| Apply the fix (code scan) | Makes the change of code a finding of the code scan proposes (the checks of TLS turned back on, the password column left out of the rows read ...), where the code is kept : in the version in use of a custom API, a scheduler or a listener with versions, in the hook of a version of a custom API. |
| Add "column" to the token of a provider | Puts a column of the users table into the `select` of a DB token generator, so the token carries it and the hook can compare it. Persons log in again to get the new token. |
| Require a person token on this collection | Writes collection settings naming the auth providers, so every API of the collection needs a person token next to the API user token. Settings which keep the collection closed (`NO_ACCESS`) keep it closed. |
| Activate the hook | Switches an inactive row scoping hook back on. |
| Freeze to an explicit allow-list / turn the flag off | Narrows a broad group flag. Freeze writes what the group reaches today as explicit grants first, so nothing added later is reachable through it. **Freeze to an allow-list without aggregate** (or **without the generated APIs**) leaves those APIs out of these grants. The dialog shows the flag and the two ways side by side : a flag which can not be written as grants (fields, system APIs, custom APIs, WebSocket events) can only be turned off. |
| Revoke grants | Takes sensitive system APIs, bulk APIs, the aggregate APIs, generated APIs which give closed fields, or the APIs which write the users table, away from a group. The dialog lists them all checked : uncheck the ones the group keeps. |
| Skip | Marks a finding as acceptable, with a reason (type it, or pick a quick reason). It leaves the score. The reason is kept in `actions.yaml` of the report. |

A finding which suggests code shows it in a read only editor, in its language, and links such as "Open the collection", "Open the group" or "Open the code" open the page of the target in a new tab, so the report stays where it is.

### See the change first

An action which changes code shows the change before anything is saved : the new hook, or the code now and after the change side by side, with what the report reads in a hook after it (whether it scopes rows, which families of APIs it covers, whether internal calls go through). Code which would not parse is not saved.

The code is then saved through the route of its own page, as if you saved it there : it is compiled and checked the same way (one language per API included), it goes to git and to the local client, and the account is scanned again. A fix is made only on the code the scan read : when the code changed since, the action says so and asks for a new scan.

## Automatic scans

While a **local client** is connected to the account, API Maker scans it on its own and keeps the report fresh on the disk of the developer, so an AI assistant working in the folder of the project always reads the current report. It never commits anything to your repository : you do, when you want the report there.

- **The pace follows the account.** The next scan comes 100 times the duration of the last one later, never closer than 1 minute and never further than 30 minutes : a scan which takes 300 ms runs every minute, one which takes 20 s runs every 30 minutes.
- **Nothing runs when nothing changed.** Between two scans, only a fingerprint of the inputs is read (one count and one date per collection of API Maker : groups, API users, auth providers, hooks, settings of tables and of system APIs, schemas, instances, custom APIs, every other piece of code the code scan reads, the secrets and the admin user). When it is the one of the last scan, no scan runs. With the live catalog on, a scan still runs every 30 minutes, for the tables added to a live database.
- **Nothing is saved when the report did not change.** A scan which finds the same findings saves nothing, so the local client sees nothing. A scan which finds a different report saves it and sends the folder to the local client.
- **One at a time.** A scan runs in the process which holds the connection, one at a time per account.

The panel **Automatic scans** (on the overview, and in the summary above the findings) shows whether a local client is connected, what the last cycle did and when the next one is due at the earliest. A switch, saved with the report, turns the automatic scans off ; the play button runs one cycle right away.

## From the terminal { #from-the-terminal }

!!! note "Since 4.8.1"
    `npm run security`, the line of the local client and the folder `findings/` need API Maker 4.8.1 or newer.

In the folder of the local client, one command scans the account now and lists what is open :

```text
$ npm run security

HIGH     "orders" is not scoped to the rows of the caller  (closes 2 more)
         src/api_security_report/findings/ROW_SCOPE_MISSING/mongodb_shop_orders.md
LOW      The answer of "Profile" holds the tokens of the caller
         src/api_security_report/findings/CODE_TOKEN_ECHOED/Profile.md

Score 81 / 100, grade B : 4 open (1 high, 2 medium, 1 low), 0 skipped · scanned in 410 ms
```

| Command | Does |
|---|---|
| `npm run security` | Sends the changes of the folder, scans, writes `src/api_security_report/` again and lists the open findings. |
| `npm run security -- --fail-on medium` | Exit code `1` when a medium finding or a worse one is open. `high` when nothing is said, `none` never fails. |
| `npm run security -- --json scan.json` | Writes what was found as data. |
| `npm run security -- --no-sync` | Scans what the server has, without sending the folder. |
| `npm run security -- --push` | The folder wins where it differs from the server : for a CI job. |

- The exit code is `0` when nothing that bad is open, `1` when something is, `2` when the scan did not run.
- So a pipeline stops before a leak is deployed : run it next to `npm run test`.
- While `npm run start` runs, a scan which changed the report prints one line : `🔒 Security : [10:35:12] : scanned, 9 open (score 93, A)`.

## In the repository

The report goes to the repository with the rest of the project, when you commit from the Git page, as the folder `src/api_security_report/` :

| File | Content |
|---|---|
| `README.md` | What the folder is, for people and AI assistants : read only, work on the findings, rescan |
| `report.md` | The report in one small file : the score, what brings the next grade, and one line per finding with a link to it, what closes others first |
| `findings/<type>/` | One file per open finding : its evidence, the request which exploits it, what to do, and how to fix it : every fix of the page written as the change of the repository it makes |
| `templates/` | The code several findings share, once |
| `report.yaml` | The same, machine readable |
| `actions.yaml` | The skipped findings with their reasons, and the log of the actions taken from the page |

API Maker only ever **writes** these files. The one thing it reads back is the `skipped` section of `actions.yaml`, on a git pull, so the decisions of the team follow the project. A skip names a piece of code by its `guid` : it holds after every pull, on each server of the project, and when the item gets another name. An AI assistant working on the repository can read `report.md`, open the findings it works on, fix the settings, groups, hooks and providers in their own folders, and run `npm run security` to see them closed.

### How to fix it, in the files

Under **How to fix it**, every finding lists the fixes its page offers, and writes each one as the change of the repository it makes : the files to create (the YAML and the code of a new hook, new settings), the lines of a file which change, the keys of a YAML file to set, the values to add to the lists of a group or to take out of them. Made in these files (by you or by an assistant), committed, pushed and pulled from the Git page (or saved while the local client runs), the change fixes the finding exactly as the button does : the same code, in the language of the hooks of the table, the same names and folders, the same grants. `report.yaml` holds the same changes as data (`actions[].repository`).

```md
**Fix 1 : Revoke these system APIs** (recommended)

In `src/groups/app/app.yaml` :

- remove from `queryParams.systemApiNames` : `EXECUTE_PLAIN_QUERY`
```

A fix which needs a choice first (the column which says who owns a row, when the report can not tell) says so, and the change of the default secret (`common.authProviders`) is made on the Secrets page : the secrets are not in the repository. The [`AGENTS.md`](/v4/docs/ai/llms.html#agents-md) API Maker writes at the root of the repository tells assistants how : read the finding, change the file it names, let the next scan show it fixed, and leave skipping to your team.

## Printing

The download menu of the page prints the report (A4, with or without the skipped findings) through the print dialog of the browser, where "Save as PDF" makes the file, and downloads `report.md`, `report.yaml` or `report.json`.

## Related reading

- [Handle role based permissions](/v4/docs/authorization/handle-role-based-permissions.html)
- [API group permission](/v4/docs/apis-security/api-group-permission.html)
- [Authorization of AM database user](/v4/docs/authorization/AMDB.html)
- [Pre-hook](/v4/docs/apis-all/hooks/preHook-api.html)

