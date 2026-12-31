---
title: Account Guardrails
description: "What every account of your API Maker server may do and use: code only in sandboxes, languages, memory, builds, database sizes, calls and mails."
keywords: account guardrails, shared server, multi user server, sandbox limits, memory limit, disable native code, allowed languages, limit developers, quota per account, root user, API Maker
---

# Account Guardrails

One page of the root user decides what every admin account of a server may do and use. It is for a server that people share who do not know each other, or teams of one company.

!!! info "Part of API Maker Enterprise"
    This page is about [API Maker Enterprise](/v4/docs/enterprise/index.html), which you get on AWS, Google Cloud and Azure Marketplace. It came with **API Maker 4.8.2**.

!!! abstract "In short"
    - **Settings → Account Guardrails**, root user only. Pick a preset, change what you want, save. Every server applies it at once.
    - A switch turns a feature off for the accounts. A number is the most an account gets, whatever its own settings ask for.
    - You never lock yourself out : the root user still uses everything.
    - Nothing is set until you set it. A server without guardrails works as before.

<div class="am-facts" markdown>

| | |
|---|---|
| Where | `Settings → Account Guardrails`. |
| Who sets them | The root user, on the page. The `.env` of a server can pin a value : then nobody changes it from the page. |
| Who they hold for | Every admin account and its developers. One account can have limits of its own. |
| When they apply | At once, on every server of the installation, without a restart. |
| What an admin sees | A lock where something is off, with your words. The most a number can be, next to its field. |
| What a refused call gets | `403` with `SWITCHED_OFF_BY_ROOT` for what is off, `429` with `Retry-After` for a limit. |

</div>

## Your first guardrails { #first }

**1. Open the page.** Log in as the root user, open **Settings**, then the tile **Account Guardrails**.

**2. Pick a preset** from the three dots at the top right :

| Preset | For | What it does |
|---|---|---|
| **Shared server** | People who do not know each other | Code runs in sandboxes only. TypeScript and JavaScript on Node.js and Bun. Limits for memory, disk, builds, databases, calls and mails. |
| **Team server** | People who belong together | Nothing is held. It is the way back too. |

A preset fills the page. Nothing changes before you save.

**3. Say why.** Your words stand next to every lock and after every refusal, so write what fits after both. A link leads to a page with more :

```text
Many people share this server.
```

**4. Save.** API Maker keeps who changed what, for the last 50 changes.

## What you can set { #values }

The last column is the preset **Shared server**. A number of 0 has no limit, and an empty list allows everything.

### Code only in sandboxes { #code }

A sandbox is a container. It keeps the code of an account apart from the server and from the other accounts. These four ways around it are open on a normal server :

| Setting | Off means | Shared server |
|---|---|---|
| Native code | Nobody runs code on the server itself ([`runOnNativeProcess`](/v4/docs/settings/customApiSettings.html)), and nobody installs a language there. | off |
| Code in the server | No code runs inside the process of API Maker. | off |
| Edge Functions as processes | Edge Functions of a Supabase project run in a sandbox. | off |
| Sandboxes without Docker | A server without Docker runs no code of the accounts : nothing would keep it apart. | off |
| The agent in sandboxes | API Maker itself answers `g.sys`. With the agent it is faster, but the agent holds the password of Redis and the key of the sign-ins inside of the sandbox. | off |

Code that has the native switch on from before does not run. Its admin sees why, and can turn the switch off.

### Languages { #languages }

| Setting | What it does | Shared server |
|---|---|---|
| Languages | The languages accounts may write in : TypeScript, JavaScript, Python, PHP, C#, Go, Rust, Java, Kotlin. | TypeScript, JavaScript |
| Runtimes of TypeScript and JavaScript | Node.js, Bun, Deno. The Edge Functions of Supabase need Deno. | Node.js, Bun |

Code in another language stays where it is. It runs again when you allow the language again.

### Team of an account { #team }

| Setting | What it does | Shared server |
|---|---|---|
| Developers | Off : only you add developers to an account. Those who are there already stay. | off |
| Developers of an account at most | A number for each account. | no limit |

### Sandboxes of an account { #sandboxes }

| Setting | What it does | Shared server |
|---|---|---|
| Memory of a sandbox | | 256 MB |
| Processors of a sandbox | A part of one is fine : `0.5`. | 0.5 |
| Sandboxes at one time | All languages and separate sandboxes of an account together. | 1 |
| Programs in a sandbox | Each runs the code of one call after the other. | 2 |
| Memory of a program | | what its sandbox has |
| Shared memory | What `/dev/shm` holds. A browser needs a lot of it. | 64 MB |
| Processes | | 256 |
| Disk | What a sandbox writes, with the files its calls uploaded. A sandbox that wrote more starts anew. | 500 MB |
| An unused one stops after | | 15 minutes |
| Own Dockerfiles | Whether an account changes how its sandboxes are built. | on |
| Base images | What own Dockerfiles may begin with, such as `node:24-slim`. None : any image. | any |

### SSR websites { #websites }

Pages of an [SSR website](/v4/docs/ssr/index.html) render inside API Maker, each website in an engine of its own.

| Setting | What it does | Shared server |
|---|---|---|
| SSR websites | Off : no account has one. | on |
| Memory of a website on one thread | | 32 MB |
| Processor time of a page | The waits for databases do not count. | 1 second |
| Time of a page | With the waits. | 15 seconds |
| Calls a page makes | | 1,000 |

### A busy server { #busy }

A thousand accounts do not call at the same time. So a server can have many more sandboxes than its memory holds : when memory gets short, sandboxes that nobody uses go to sleep. The next call wakes its sandbox in about a second. A sandbox that works on something never sleeps.

| Setting | What it does | Shared server |
|---|---|---|
| Sandboxes sleep when memory gets short | Turns it on. | on |
| Memory of all sandboxes together | 0 : what their control group may have, else what is free. | 0 |
| Memory a start needs | | 80 MB |
| Starts at one time | A start takes a processor for most of a second. | 2 |
| A call waits for memory at most | After that it gets `503` and is told to come again. | 8 seconds |
| Goes to sleep after | Unused for so long, while memory is short. | 60 seconds |
| Goes to sleep after, when none is left | | 5 seconds |
| Looked at every | | 5 seconds |
| Short from so many times the memory | What a waiting sandbox has lies in the swap, and is back in a moment. So with swap, all sandboxes together may be larger than their memory. | 8 |
| None left from so many times the memory | | 10 |
| Left for the server | | 7 % |

Give the server swap, four times its memory for example. Then sandboxes wait there instead of going to sleep, and the next call takes a part of a second. Measured on the smallest server (1 processor, 1 GB) with 84 accounts : 65 calls a second to any of them, half of them answered within 60 ms. Without room in the swap each call starts a sandbox, and the same server answered 1.

**Now** at the bottom of the page shows it live, for every server : sandboxes awake and at work, calls that wait, builds, memory and swap.

### Builds of images { #builds }

A change of [packages](/v4/docs/settings/sandboxSettings.html) builds a new image. The commands of a build are written by the account, so a build has limits of its own.

| Setting | Shared server |
|---|---|
| Memory | 1,024 MB |
| Processors | 1 |
| Time | 10 minutes |
| At one time | 2 |
| Waiting at most | 20 |
| Disk a build may take | 4,096 MB |
| Largest image | 1,500 MB |

Two accounts that ask for the same packages share the image : it is built once.

### Databases of accounts { #databases }

For a PostgreSQL on this server where each account owns one database.

| Setting | What it does | Shared server |
|---|---|---|
| Size | A larger database can only be read, until it is smaller. | 500 MB |
| Closed for its owner at | A database that goes on growing takes the disk of everybody. | 200 % of its size |

API Maker looks every minute. It needs a role of PostgreSQL 16 or newer that may do this and nothing else. Never give it a superuser :

```sql
CREATE ROLE am_guard LOGIN CREATEROLE NOSUPERUSER;
-- For the owner of each database it looks after :
GRANT shop_owner TO am_guard WITH ADMIN TRUE, INHERIT TRUE, SET FALSE;
```

Give the role a password with `\password am_guard` in `psql`, and name the connection as `AM_GUARD_DATABASE` in the `.env` of the server. A database whose owner you did not grant is left alone.

### Files of forms { #forms }

| Setting | What it does | Shared server |
|---|---|---|
| They stay for | Files that came with a call wait so long for the code of the account. | 15 minutes |

### Server pages { #pages }

Some pages are about the whole server. An admin of an account sees them locked, and their APIs refuse. You still use them.

| Page | Shared server |
|---|---|
| CI/CD Deployment | off |
| Database Installer | off |
| Restarts and deployments of API Maker | off |
| Engine updates and engine hooks | off |
| Keys of the shared cache | off |
| Docker panel | off |
| Automatic Backup | off |
| Import & Export | on |
| Rate Limits of an account | on |
| Logs of the server process | on |

### Debugger { #debugger }

A run that waits at a breakpoint holds its sandbox. These numbers say how long, and how many.

| Setting | What it does | Shared server |
|---|---|---|
| Debugger | Off : all [debugging](/v4/docs/features/debugging.html) ends at once. | on |
| Only admins start debug runs | From the panel, or with the debug key of the account. The header `x-am-run-in-debugger` of anybody else does nothing. | on |
| Longest pause at a breakpoint | | 10 minutes |
| An unused debug sandbox stops after | | 10 minutes |
| Debug sandboxes of one account | | 1 |
| Debug sandboxes on this server | | 5 |

### Limits of every account { #limits }

They stand before the [rate limits](/v4/docs/features/rate-limiting.html) an account sets for its own callers. Those can only be stricter.

| Setting | Counted | Shared server |
|---|---|---|
| Calls in a month | | no limit |
| Calls in a second | | 50 |
| Requests at one time | A web socket does not count as one. | 200 |
| Sent to its APIs on a day | The bodies of its requests. | 2,048 MB |
| Sent to the panel by a person on a day | | 256 MB |
| Answered in a month | Everything its APIs and web sockets send. | no limit |
| Mails on a day | The mails that go through your mail server. | 100 |

Days and months are those of UTC. All servers of an installation count together : they add their counts in the Redis of the installation every few seconds.

A call too many gets this answer, with `Retry-After` :

```json
{
  "success": false,
  "statusCode": 429,
  "data": null,
  "errors": [
    {
      "message": "More than 50 calls came in one second. Please try it again in a moment. Many people share this server.",
      "code": 429
    }
  ],
  "stackTraceErrors": []
}
```

## One account with more, or less { #own }

Open **Accounts with own limits**, find the account by its name, email or path, and enter what is different. An empty field is what everybody gets. **Why** is a note for you.

An account can have its own memory, processors, sandboxes, programs, disk and idle time of a sandbox, its own size of the database, number of developers, calls, requests at one time, megabytes and mails.

## Pin a value on a server { #env }

A value in the `.env` of a server wins over the page. The page shows it with a lock, and the root user can not change it there. The name is `am__guardrails__` and the path of the value, with `__` for each dot :

```bash title=".env"
am__guardrails__nativeCode=false
am__guardrails__languages=typescript,python
am__guardrails__sandbox__memoryMB=256
am__guardrails__limits__callsPerSecond=50
```

A value API Maker does not understand holds nothing. The page says so at its top, and the log at the start.

??? note "The names of all values"
    `words`, `link`, `nativeCode`, `codeInServer`, `edgeFunctionsAsProcesses`, `sandboxesWithoutDocker`, `agentInSandboxes`, `languages`, `runtimes`, `developers`, `mostDevelopers`, `sandbox.memoryMB`, `sandbox.processors`, `sandbox.count`, `sandbox.runners`, `sandbox.runnerMemoryMB`, `sandbox.sharedMemoryMB`, `sandbox.processes`, `sandbox.diskMB`, `sandbox.idleMinutes`, `sandbox.ownDockerfiles`, `sandbox.baseImages`, `ssr`, `websites.memoryMB`, `websites.cpuMs`, `websites.seconds`, `websites.calls`, `busy.isOn`, `busy.memoryMB`, `busy.startMB`, `busy.startsAtOnce`, `busy.waitSeconds`, `busy.unusedSeconds`, `busy.quietSeconds`, `busy.lookSeconds`, `busy.shortTimes`, `busy.fullTimes`, `busy.leftPercent`, `builds.memoryMB`, `builds.processors`, `builds.minutes`, `builds.atOnce`, `builds.waiting`, `builds.diskMB`, `builds.imageMB`, `databases.sizeMB`, `databases.closeAtPercent`, `forms.minutes`, `pagesOff`, `debugger.isOn`, `debugger.onlyAdmins`, `debugger.pauseMinutes`, `debugger.idleMinutes`, `debugger.ofAccount`, `debugger.onServer`, `limits.callsPerMonth`, `limits.callsPerSecond`, `limits.atOnce`, `limits.comingMBPerDay`, `limits.panelMBPerDay`, `limits.answersMBPerMonth`, `limits.mailsPerDay`.

    `pagesOff` takes `cicd`, `databaseInstaller`, `restarts`, `engineUpdates`, `cacheKeys`, `dockerPanel`, `importExport`, `automaticBackup`, `rateLimits`, `logs`.

## What an admin sees { #admin }

- **A lock** in the menu, next to a button or a language that is off. It says what is off, then your words. The page behind it says the same, with your link.
- **The most a number can be** next to the field, such as "At most 256 MB on this server (set by root)." A save that asks for more is refused with these words.
- **Settings from before** stay as they are. The sandbox gets what is allowed.

A refused call says it in one form :

```json
{
  "success": false,
  "statusCode": 403,
  "data": null,
  "errors": [
    {
      "code": 403,
      "reason": "SWITCHED_OFF_BY_ROOT",
      "message": "Native code is switched off on this server. Many people share this server."
    }
  ],
  "stackTraceErrors": []
}
```

## What protects a server whatever you set { #always }

- A container of an account is never privileged. It never sees the disk, the network or the programs of the server.
- It sees only the files of its own account.
- Its code can not gain rights, and has none it does not need.
- Pages of SSR websites render in engines of their own, with limits of memory and time.
- What you set is checked in API Maker itself, not in the panel.

!!! warning "A shared server needs more than this page"
    A sandbox reaches the internet, and through it whatever the server can reach. On a server that strangers share, close
    your private network and the address of the cloud's metadata (`169.254.169.254`) to the containers with the firewall,
    and run Docker without root. The kernel is shared too : keep the server updated.
