---
title: Server Node Dashboard
description: What every API Maker server of the cluster runs with - its workers, platform, memory, database connections and the configuration values it read - on the Server Node Configurations dashboard of the root user.
keywords: node dashboard, server node configurations, workers, cluster, memory, DB connections, configuration values, API Maker
---

# Server node dashboard

`Dashboard → Server Node Configurations` shows every server of the cluster with the values it started with. It is the place to check that all servers run the same configuration after a change of `.env`.

<div class="am-facts" markdown>

| | |
|---|---|
| Worker Information | The processes of the server (`cpuCount`), the master worker marked. |
| Platform Information | Host name, CPU count and model, uptime, Node.js version, home and temp directories. |
| Memory | The memory of the machine and of each process : RSS, heap used and total, external. |
| DB Connections | The connection pools open on the server, per instance. |
| Configuration | The values read from `package.json` and `.env` : JWT expiry and issuer, refresh token validity, Redis value expiry, log retention, body size limit, compression threshold, sandbox count, cron time zone, store URL, uploaded files cleanup, Oracle client path, process logs path… and some important environment variables. |

</div>

- **Name**, **Type**, **Shared** and **Available** describe the sandboxes of the server.
- Learn what each value does in [API Maker configuration](/v1/docs/am-resources/api-maker-configurations.html).

## Related

- [API Maker configuration](/v1/docs/am-resources/api-maker-configurations.html) · [Deploy API Maker](/v1/docs/features/deploy-api-maker.html)
