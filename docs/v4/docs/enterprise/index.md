---
title: API Maker Enterprise
description: What API Maker Enterprise adds to the open source API Maker, the page of each feature, and where to get it - AWS, Google Cloud and Azure Marketplace.
keywords: API Maker Enterprise, AWS Marketplace, Google Cloud Marketplace, Azure Marketplace, SQL Server, Oracle, AI Assistant, MCP server, automatic backup, rate limiting, multi-tenant, index maker, API Maker
---

# API Maker Enterprise

API Maker is free and open source, and these docs are about it. **API Maker Enterprise** is the same engine with more tools, for larger teams : more databases and languages, AI tools, and work which runs by itself. Your cloud sells it and bills it.

!!! abstract "In short"
    - You get it on **AWS Marketplace**, **Google Cloud Marketplace** and **Azure Marketplace** only.
    - It starts as a server in your own cloud account. Your data stays there.
    - There is no license key to paste : the server asks its cloud.
    - A page about an Enterprise feature says so at its top.

## Where to get it { #marketplaces }

1. Open the marketplace of your cloud, and choose API Maker Enterprise.
2. Start a server from its image, in your own account.
3. Open the admin panel and choose your password.

[API Maker on cloud marketplaces](/v4/docs/getting-started/cloud-marketplaces.html) has every step : the ports, the first sign-in, what the license needs on each cloud. [The license](/v4/docs/getting-started/free-trial-and-license.html) says what happens when a cloud does not confirm it.

Questions before you start : [{{ am.contact }}](mailto:{{ am.contact }}).

## What it adds { #features }

| | With API Maker | Enterprise adds |
|---|---|---|
| Databases | PostgreSQL, MySQL, MariaDB, MongoDB ; TiDB and Percona as MySQL | [SQL Server](/v4/docs/Database-connection-string/sqlserver-connection-strings.html), [Oracle](/v4/docs/Database-connection-string/oracledb-connection-strings.html) |
| Your code | [TypeScript and JavaScript](/v4/docs/languages/typescript.html) | [Python](/v4/docs/languages/python.html), [PHP](/v4/docs/languages/php.html), [C#](/v4/docs/languages/csharp.html), [Go](/v4/docs/languages/go.html), [Rust](/v4/docs/languages/rust.html), [Java](/v4/docs/languages/java.html), [Kotlin](/v4/docs/languages/kotlin.html) |
| Writing code | The editors of the panel, your own editor, [Git](/v4/docs/Git/git.html) | An [IDE](/v4/docs/features/ide.html) in the panel, a [debugger](/v4/docs/features/debugging.html), several Git repositories, Swagger pages |
| AI | [These docs](/v4/docs/ai/llms.html), [skills](/v4/docs/ai/skills.html) to download and [items as files](/v4/docs/ai/items-as-files.html) for your own AI agent | Every skill written into your repository, [AI Assistant](/v4/docs/features/ai-assistant.html), [MCP server](/v4/docs/features/ai-mcp-server.html), [AI Integration](/v4/docs/features/ai-integration.html), [AI health reports](/v4/docs/features/ai-reporting.html) |
| Related data | [Deep populate](/v4/docs/apis-all/query-params/deep.html) and [find and join](/v4/docs/apis-all/query-params/find.html) between the databases of an instance | The same between two instances, even of two kinds |
| Databases, moved | [Database migration](/v4/docs/features/database-migration.html) | [Import & export](/v4/docs/features/import-export.html), [clones of a database](/v4/docs/features/clone-database.html), [automatic backup](/v4/docs/features/automatic-backups.html) |
| Many customers | Accounts, [groups](/v4/docs/apis-security/api-group-permission.html) and [hooks](/v4/docs/apis-all/hooks/preHook-api.html) | [Multi-tenant](/v4/docs/features/multi-tenant.html) : a database for each customer, one set of APIs. [Rate limiting](/v4/docs/features/rate-limiting.html), [translated messages](/v4/docs/i18/i18.html) |
| One server for many | An account for each person, its code in its own [sandboxes](/v4/docs/settings/sandboxSettings.html) | [Account Guardrails](/v4/docs/features/account-guardrails.html) : what every account may do and use, from languages and memory to calls and mails |
| Speed | [Automatic caching](/v4/docs/features/automatic-caching.html) | [Index Maker](/v4/extensions/index_maker/introduction.html), also [on its own](/v4/extensions/index_maker/automatic_indexes.html) |
| Watching | [Log profiles, the log explorer, the dashboards](/v4/docs/logs/logs-and-dashboards.html) | Analytics of every API |
| Shipping | [Git integration with deployment hooks](/v4/docs/Git/git.html) | [CI/CD Deployment](/v4/docs/features/cicd-deployment.html) : pipelines with stages, checks and approvals |
| Mails | The mails and SMS of Supabase Auth [with your own provider](/v4/docs/supabase/mail.html) | [Outgoing Email](/v4/docs/features/outgoing-email.html) by SMTP |
| HTTPS | Caddy, Nginx or another web server in front | A [built-in web server](/v4/docs/features/built-in-web-server.html) with Let's Encrypt, and a [reverse proxy](/v4/docs/features/reverse-proxy.html) |

Everything else in these docs is part of API Maker, free and open source, on one server or on many.

## Related

- [API Maker Enterprise](https://apimaker.dev/enterprise), on the website.
- [Install API Maker](/v4/docs/getting-started/local-run.html), the open source one.
