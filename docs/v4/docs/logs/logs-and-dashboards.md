---
title: Logs and Dashboards
description: Watch API Maker run - log profiles that choose the calls to log, a log explorer to search them, the servers, the Redis dashboard and the ER diagram.
keywords: logs, log profile, log explorer, server dashboard, Redis dashboard, ER diagram, monitoring, API Maker
---

# Logs and dashboards

What the admin panel shows of API Maker at work : the calls it logged, the servers it runs on, its cache, and the tables it knows.

!!! abstract "In short"
    - **Log profiles** choose which calls are written to the log. Nothing is logged until a profile selects it.
    - **Log Explorer** finds a call : search, filter, then open it to see everything about it.
    - The dashboards show the servers, the cache and a diagram of your tables.

--8<-- "docs/v4/common/screens/ref-logs.html"

## Log profiles { #log-profiles }

A log profile says which calls are written to the log database. Several profiles can be active ; a call is logged when any active profile selects its API.

<div class="am-facts" markdown>

| | |
|---|---|
| Page | `Maintenance → Log Profile` : the profiles on the left, the tree of the account on the right. |
| Selects | Tables and their APIs, custom APIs, system APIs, events, schedulers, WebSocket events. |
| Per API | **Save this API's response in the log** keeps the answer next to the request. |
| Active | Only active profiles log. **Clone** copies a profile ; a **default** profile can be marked. |
| Read | [Log Explorer](/v4/docs/logs/logs-and-dashboards.html#log-explorer). |

</div>

1. **Add New**, give a name, check the APIs, decide per API whether the response is kept, **Save Log Profile**.
2. Make it active. From now on every call of those APIs, on every server, writes an entry : who called, from where, how long it took, the payload and the console output of your code.
3. Open the Log Explorer to search them.

!!! warning "An entry holds what the call held"
    The headers and the payload are kept as they came : the token of the caller, and every field of the form. So leave the sign-in API (`token`, in the system APIs) out of your profiles, because its payload is a password. Select only the APIs you want to look at, and turn a profile off when you are done.

- Logs live in the log database of the [configuration](/v4/docs/am-resources/api-maker-configurations.html) (`logs.mongo_db_connection_logs`) and are trimmed to `maxLogsCount` by a daily job.
- Log profiles go to Git.

## Log explorer { #log-explorer }

<!-- am-video: logging -->

`Maintenance → Log Explorer` is where the entries written by the [log profiles](/v4/docs/logs/logs-and-dashboards.html#log-profiles) are searched.

<div class="am-facts" markdown>

| | |
|---|---|
| Columns | Time, method, status, duration, category, API and table, API user, tenant, server, client IP, user agent, request id, rows returned, payload size, size, cached response, log id. Pick the columns and the density ; save a search. |
| Filters | A time window (relative or absolute), the duration between two values, a category, a status, a text ; **Exclude** removes what matches. |
| One entry | The request (headers, query, path variables, payload), the response when the profile kept it, the console output of your code, the errors. **Copy this call as a cURL command**, **Copy the whole log as JSON**. |
| Export | Every matching event as CSV or JSON. |
| Delete | Every stored log of the account. |

</div>

- The **request id** links every log of one request : copy it and search it to see the custom API and the calls it made.
- **Has console output** filters the entries with `g.logger` lines.
- **Log storage is not configured** means the server has no log database : set `logs.mongo_db_connection_logs`.

## Analytics and its AI Report { #analytics }

!!! info "Part of API Maker Enterprise"
    Analytics comes with [API Maker Enterprise](/v4/docs/enterprise/index.html), which you get on AWS, Google Cloud and Azure Marketplace.

**Analytics** counts every call of every API, with nothing to install : calls, errors, latency, the busiest and slowest APIs, the servers and, for the root user, every admin.

- **One admin, or all** : the root user picks an admin in the list next to **Refresh**. With **All admins**, each block says which admin its numbers come from.
- **WebSocket** : who is connected, what they wait for, the events told in the last 30 minutes, and the memory the clients take.
- **Memory & Disk** opens with a memory map of each server : what API Maker, its sandboxes, the databases and every other program hold, and what is free.
- **Live**, for the root user : **Restart server** on the row of a server restarts its process, once you say yes. It finishes the requests it is answering, stops and starts again. The other servers keep serving the traffic, and take its schedulers meanwhile.

Its **AI Report** button asks an AI model to read the numbers of the time range the page shows (and of the admin the root user picked). The model says what needs attention and how to fix it. Nothing is sent : mail it from the window, or press **Schedule it** to make a report which runs on a schedule.

- The report uses a key of [AI Integration](/v4/docs/features/ai-integration.html) : your own, or one the root user shares.
- Every report, with its tokens and its cost, is kept in [Health Check AI Reporting](/v4/docs/features/ai-reporting.html).

## Servers { #servers }

The **Servers** card of the dashboard of the root user lists every server of the cluster, one pill each : a server runs one process of API Maker, and the number on its pill is the threads of that process : as many as its machine has cores. Select a server to see what it runs with. It is the place to check that all servers run the same version and the same configuration after a change of `.env`.

<!-- am-video: analytics-and-monitoring -->

<div class="am-facts" markdown>

| | |
|---|---|
| Server information | Version of API Maker, the id of the server, the id of its process, its threads, the address it is reached at (`BE_HOST_PORT`), when it started and for how long it has run, its runtime, and the runtime its sandboxes use. |
| Platform information | Platform, machine name, home and temp folders, CPU count and model, how long the machine has been up. |
| Configuration | The values it read from `package.json`, `.env`, the environment and the command line : the heap of a sandbox of Node.js, the `.env` path, the log path, logs on or off and their cleanup, the Redis expiry and largest cached answer, JWT expiry and issuer, the validity of encrypted data and of refresh tokens, the compression threshold, the body limit, the cron time zone, the most test users, the cleanup of uploaded files, the console output kept. |
| DB connections | The connection pools the server has open, per instance : type, name, most connections, in use, free. |

</div>

- The page asks every server through Redis and lists the ones which answer within three seconds : a server is there while its process runs.
- [Schedulers](/v4/docs/apis-all/schedulers/user-created-schedulers-api.html) are spread over these servers : the Schedulers page shows the server running each one.
- Learn what each value does in [API Maker configuration](/v4/docs/am-resources/api-maker-configurations.html).

## Redis dashboard { #redis }

`Development → Redis Dashboard` shows the external Redis of the account : the answers cached by [automatic caching](/v4/docs/features/automatic-caching.html) and the keys your code stores with [set redis key](/v4/docs/apis-all/system-apis/system-generated-set-redis-key-api.html).

<div class="am-facts" markdown>

| | |
|---|---|
| Tree | The keys grouped by their parts (account, kind, instance, database, table…) : **Expand All**, **Collapse All**, search. |
| Per key | Its value and its TTL in seconds. **UpdateTTL** and the value are editable. **Delete** removes a key. |
| New key | **Add New Key** : a name, a value and a TTL. Without a TTL the key lives until it is deleted. |
| Flush | **Flush redis database** empties it : every cached answer and every key of yours. |
| Refresh | Reloads the tree. |

</div>

- A cached answer of a table reads as `…:<instance>:<database>:<table>:…`. Deleting it is a manual cache reset for that one request.
- The internal Redis of API Maker (auto increment counters, cluster coordination) is not shown here : the [Auto Increments](/v4/docs/features/auto-increment.html) page manages the counters.

## ER diagram { #er-diagram }

<!-- am-video: relations-and-er-diagram -->

`Development → ER Diagram` draws the tables of your databases, and the relations their [schemas](/v4/docs/schema/schema.html#6-relations-and-virtual-fields) declare with `collection` and `column`.

1. Tick an instance, a database, or some of its tables in the list on the left.
2. Press **Apply Selection**.
3. Click a table : its relations light up. `Esc` ends it.

--8<-- "docs/v4/common/screens/er-diagram.html"

<div class="am-facts" markdown>

| | |
|---|---|
| Boxes | One per table, with its fields and their types, grouped by database and instance. **Auto-Arrange** puts them in order. |
| Lines | A relation from a field to the column of another table. |
| Marks | **Legend** explains them : primary key, foreign key, required field. |
| Move | `⌘` or `Ctrl` and the wheel zoom. Drag the ground to move the picture, a box to move a table. **Fit** shows everything. |
| Search | `⌘ K` or `Ctrl K` in the diagram finds a table, a column or a database. |
| Export | A PNG or an SVG, for your documentation. |

</div>

- **A table is missing ?** The list holds the tables which have a [schema](/v4/docs/schema/schema.html). API Maker writes it from the table : open the table on **Instance API (DB API)**, press its schema button, and save.
- **Step by step**, from the connection string to the picture : [How to draw an ER diagram of a database](https://apimaker.dev/guides/how-to-draw-an-er-diagram-of-a-database).

## Related

- [API Maker configuration](/v4/docs/am-resources/api-maker-configurations.html) · [Automatic caching](/v4/docs/features/automatic-caching.html) · [Table schema](/v4/docs/schema/schema.html) · [Health Check AI Reporting](/v4/docs/features/ai-reporting.html)
