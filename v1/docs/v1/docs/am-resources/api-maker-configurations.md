---
title: API Maker Configuration
description: Every setting of an API Maker server - ports, databases and Redis of API Maker itself, JWT and token validity, sandbox, logs, limits - in the am section of package.json, overridable from a .env file with the am__ prefix.
keywords: API Maker configuration, package.json am, .env, am__port, jwtOptions, redisInternal, redisExternal, sandboxCountForAdmin, bodyLimit, cpuCount, API Maker
---

# API Maker configuration

The server reads its settings from the `am` section of its `package.json`, and a `.env` file overrides any of them.

<div class="am-facts" markdown>

| | |
|---|---|
| Override | `am__<key>` in `.env` : `am__port=38246`. A nested key joins with `__` : `am__jwtOptions__issuer=AM_JWT`. |
| Where is `.env` | Next to the install, or `node main.js --envPath=/root/config/.env`. The [installer](/v1/docs/getting-started/install-on-server.html) writes the file for you. |
| See them | `Dashboard → Server Node Configurations` shows the values every server runs with. |

</div>

## The keys

--8<-- "docs/v1/common/commonText.md:packageJSONExplain"

<table>
    <tr><th colspan="2">other keys</th></tr>
    <tr><td>BE_HOST_PORT, BE_WS_HOST_PORT</td><td>The public URL of the API and of the WebSocket server, used in the URLs API Maker prints and in the links of the admin panel. The installer sets them.</td></tr>
    <tr><td>envPath, logFilePath, oracleClientPath</td><td>Where the .env file is, where the process log is written, where the Oracle Instant Client is installed.</td></tr>
    <tr><td>docker</td><td>How to reach the Docker daemon which runs the sandboxes : <code>socketPath</code>, or <code>protocol</code>, <code>host</code> and <code>port</code>.</td></tr>
    <tr><td>debugging.portStart, debugging.portEnd</td><td>The ports the <a href="/v1/docs/features/developer-tools.html#debugger">debugger</a> of the sandboxes may use.</td></tr>
    <tr><td>db.common.cleanPoolInMinutes</td><td>Idle database connection pools are closed after this many minutes.</td></tr>
    <tr><td>db.mongo.max_rows_return</td><td>The number of rows a get all or a query returns when the request gives no <code>limit</code>.</td></tr>
</table>

## Related

- [Install API Maker](/v1/docs/getting-started/install-on-server.html) · [Node dashboard](/v1/docs/dashboard/node-dashboard.html) · [Deploy API Maker](/v1/docs/features/deploy-api-maker.html)
