---
title: Security Overview
description: How API Maker keeps your data safe - every API locked by default, the API gate and the row gate, the trust model of the sandboxes, and the go-live checklist.
keywords: API Maker security, locked by default, API gate, row gate, row level security, sandbox trust model, telemetry, open source, go live checklist
---

# Security overview

Every API of API Maker is locked until you open it, and two gates decide who reaches what : groups decide **which APIs**, the settings of a table (or a pre hook) decide **which rows**. The [security report](/v4/docs/apis-security/api-security-report.html) reads your settings and your code, and says where the second gate is missing.

!!! abstract "In short"
    - Every API is locked until you open it.
    - **Groups** decide which APIs an app may call. A **pre hook** decides which rows a person may see.
    - Secrets stay encrypted, out of Git.
    - The **security report** checks all of it, and says what is missing.

## Locked by default

| Part | How it is locked |
|---|---|
| Database and custom APIs | A call needs the token of an [API user](/v4/docs/apis-security/api-user-permission.html) whose groups grant that API. Only the APIs you mark `IS_PUBLIC` in their [settings](/v4/docs/settings/apiSettings.html) skip it. |
| System APIs | Closed over HTTP : your code calls them, an HTTP call answers `401` until a [system API setting](/v4/docs/settings/systemApiSettings.html) opens it. The token API is the exception. |
| Fields | A group grants read and write per field : a field it does not grant is absent from the answer. |
| Secrets | Keys and connection strings live in the [secret](/v4/docs/secrets/secrets.html), encrypted on the server and never in Git. Each account gets keys of its own. |

A new account starts open for its first steps : an API user `default`, whose password waits in the secret (`common.apiUserPasswords.default`, empty until you type one), and a group `Default` which grants everything. Replace both before real data arrives : see [Before you go live](/v4/docs/security/go-live.html).

## Two gates

![The API gate and the row gate](../../../assets/images/role-based-permissions/rbac-two-gates.svg)

- **The API gate : who may call which API.** The application sends the token of its API user (`x-am-authorization`) ; its [groups](/v4/docs/apis-security/api-group-permission.html) grant APIs, tables and fields. A person sends a token of their own (`x-am-user-authorization`), made by an [auth provider](/v4/docs/authorization/AMDB.html) ; their groups must grant the API too.
- **The row gate : which rows that person reaches.** Groups can not know that order 1042 belongs to Ada : that is a fact of the data. The [settings of the table](/v4/docs/settings/collectionSettings.html#row-access) say whose the rows are, or a [pre hook](/v4/docs/apis-all/hooks/preHook-api.html#narrow-a-request-to-the-rows-of-the-caller) does : the owner goes into every filter, and onto every write. The security report writes either in one click.

--8<-- "docs/v4/common/diagrams/row-scope.html"

[Handle role based permissions](/v4/docs/authorization/handle-role-based-permissions.html) builds both gates step by step, and tries to break them.

## What is checked where

| Question | Answered by | Page |
|---|---|---|
| Is the caller an application we know ? | The token of an API user | [API users](/v4/docs/apis-security/api-user-permission.html) |
| Which person is it ? | The token of an auth provider | [Auth providers](/v4/docs/authorization/AMDB.html) |
| May they call this API, read this field ? | Groups | [Groups](/v4/docs/apis-security/api-group-permission.html) |
| Is this row theirs ? | The settings of the table, or a pre hook | [Each person their own rows](/v4/docs/settings/collectionSettings.html#row-access) · [Pre hooks](/v4/docs/apis-all/hooks/preHook-api.html) |
| Is this data valid ? | The schema of the table | [Schema](/v4/docs/schema/schema.html) |
| Where is a leak ? | The security report | [Security report](/v4/docs/apis-security/api-security-report.html) |
| From which web sites ? | Allowed origins | [Security features](/v4/docs/features/security-features.html#allowed-origins) |

## The sandboxes : what they protect, and what they do not { #sandboxes }

The code of an account (custom APIs, hooks, schedulers, events) runs in Docker containers of that account, apart from the process of API Maker, with a [time limit](/v4/docs/settings/sandboxSettings.html#time-of-a-run). They keep API Maker running when code fails : an exception ends its request with an error, and code which runs too long is cut short while a new runner takes the next requests.

--8<-- "docs/v4/common/diagrams/sandboxes.html"

They are not a wall against hostile code :

- **The containers run without privileges, on one machine.** Docker drops the rights of Linux down to a short list, and a program can not gain new ones : an escape to the server is hard, not impossible. The code of every account runs on the same server.
- **They have no memory limit until you give them one.** Without it, a leak takes memory of the whole server. Set the most memory and processors of a sandbox on the tab [Resources](/v4/docs/settings/sandboxSettings.html#resources) of the Sandbox Settings.
- **The native process is not isolated at all.** Code with `runOnNativeProcess: true` runs on the machine of the server, beside API Maker.

So run on one server only code you trust : your team's, or an AI's that your team reviewed. **For clients who must not see each other's data, use separate servers**, not separate accounts of one server.

## What API Maker sends to us { #licence-check }

Nothing. API Maker has no analytics, no license to check and no account to make : your data, your code, your logs and your users stay on your machines. It asks the registry of npm for its newest version, and downloads the packages and the images you use.

A server of [API Maker Enterprise](/v4/docs/enterprise/index.html) confirms its license with the cloud it runs on. One which has a license key checks that key with our license server (`sava.be.apimaker.dev`) : it sends the key, the MAC addresses of the machine and its number of CPU cores, and nothing else.

<!-- am-videos: security-report, security-features, authorization-basics, roles-and-row-ownership -->

## Before you go live

The [checklist](/v4/docs/security/go-live.html) : default passwords, the default group, the row gate, public APIs, HTTPS, backups.

## Report a vulnerability

Write to [{{ am.contact }}](mailto:{{ am.contact }}) with the steps to reproduce it. Please give us time to fix it before you publish.
