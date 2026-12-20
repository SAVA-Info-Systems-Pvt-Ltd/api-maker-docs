---
title: Log Explorer
description: Search the logged calls of an API Maker account - by time, method, status, duration, category, API user, tenant, server, client - open one with its payload, response and console output, copy it as cURL, export as CSV or JSON.
keywords: log explorer, log table, API logs search, request log, response log, export logs CSV, cURL, API Maker
---

# Log explorer

`Utility → Log Explorer` is where the entries written by the [log profiles](/v1/docs/logs/log-profile.html) are searched.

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

## Related

- [Log profiles](/v1/docs/logs/log-profile.html) · [The global object g](/v1/docs/pre-defined-terms/global-object-g.html#glogger-and-gshared)
