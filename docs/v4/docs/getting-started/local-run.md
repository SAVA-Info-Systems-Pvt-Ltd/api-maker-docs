---
title: "Install API Maker on Your Computer with Launchpad"
description: "Install the free, open source API Maker on your computer with Launchpad, a desktop app for macOS, Windows and Linux: press Install & start."
keywords: install API Maker, open source backend, API Maker Launchpad, desktop app, local development, Docker, macOS, Windows, Linux, local client
---

# Install API Maker

API Maker is free and open source. **API Maker Launchpad** installs it for you : a free desktop app for macOS, Windows and Linux. You pick a folder and press a button : Launchpad downloads API Maker, starts the databases it needs, and opens the admin panel.

!!! abstract "In short"
    1. Start **Docker**, then install **Launchpad**.
    2. In Launchpad, press **New project**, then **Install & start**.
    3. Press **Open admin panel**, and sign in with the email and password Launchpad shows.

--8<-- "docs/v4/common/diagrams/local-run.html"

<!-- am-video: launchpad-local-mode -->

## What you need

| | |
|---|---|
| Docker | Docker Desktop, OrbStack, Rancher Desktop, Colima or Docker Engine. Start it before Launchpad. |
| Your computer | macOS 13 or later · Windows 10 or 11 · Linux : Ubuntu 22.04+, Debian 12+, Fedora 39+ |
| Memory | about 4 GB free |

## 1. Download Launchpad

--8<-- "docs/v4/common/commonText.md:localRunDownloads"

On a Mac, open the `.dmg` and drag the app to **Applications**. If macOS blocks the first start, open **System Settings → Privacy & Security** and press **Open Anyway**.

## 2. Make a project

Open Launchpad. On the welcome screen, check that **System check** shows Docker with a green tick, then press **New project**.

--8<-- "docs/v4/common/screens/lp-welcome.html"

Give the folder a name and choose where it goes, then press **Create**. Everything of the project stays in this folder : API Maker, its settings, its logs and the data of its databases.

--8<-- "docs/v4/common/screens/lp-new-project.html"

## 3. Choose how it runs

--8<-- "docs/v4/common/screens/lp-architecture.html"

Keep **Native**, the default : API Maker runs as one program on your computer, and its databases run in Docker. It starts fastest and uses the least memory. **Full Docker** puts everything in Docker, if you prefer nothing outside Docker. You can switch later. Press **Next**.

## 4. Pick the version

--8<-- "docs/v4/common/screens/lp-version.html"

Name the project. The newest version of API Maker is chosen for you. Under **Where API Maker keeps its data**, keep **SQLite** : it runs inside API Maker, so there is no MongoDB to start. [Which one to choose](/v4/docs/features/where-api-maker-keeps-its-data.html). The versions of Redis, and of MongoDB if you choose it, are chosen for you too. Press **Next**.

The next screen shows the ports. The defaults are free ports : keep them, and press **Next**.

## 5. Install and start

--8<-- "docs/v4/common/screens/lp-review.html"

Check the summary, then press **Install & start**. The first start downloads about 230 MB on a Mac (120 MB on Linux), then starts Redis (and MongoDB, if you chose it) and API Maker. The progress shows each step. It takes a minute or two.

## 6. Open the admin panel

--8<-- "docs/v4/common/screens/lp-dashboard.html"

Press **Open admin panel**. Sign in with the **Admin** user of the card on the right : `admin@admin.com` and its password (the eye shows it). The **Root** user manages the installation itself : you rarely need it.

That's it : API Maker runs on your computer. The next step shows [the admin panel](/v4/docs/getting-started/admin-panel.html).

## Add a database { #add-a-database }

API Maker gives APIs to the tables of your databases. Launchpad can run a database for you, in Docker. Open the **Databases** page of the project and pick an engine : PostgreSQL, MySQL, MariaDB, MongoDB, TiDB or Percona.

**Sample data** fills the new database with rows to try right away : the sample shop of these docs, or a well-known sample of that engine, such as Sakila, Pagila, Northwind or the sample data of MongoDB. Keep **None** for an empty database.

--8<-- "docs/v4/common/screens/lp-databases.html"

Keep **Add to API Maker** on. Once the database runs, it is an **instance** of API Maker : a database server that API Maker reads and writes, its tables with their APIs.

--8<-- "docs/v4/common/screens/lp-create-instance.html"

A database you already have works too : add its instance in **Instance API (DB API)**, with its connection string in the default secret. See [MongoDB connection strings](/v4/docs/Database-connection-string/mongodb-connection-strings.html) : every engine has its page.

<!-- am-video: launchpad-databases -->

## Your code in your editor { #your-code-in-your-editor-the-local-client }

The **Local Client** page keeps a folder of your computer in sync with API Maker, both ways. Edit your custom APIs, schemas, hooks and test cases in VS Code, WebStorm, Zed or any editor. What you save in the admin panel lands in the folder too.

--8<-- "docs/v4/common/screens/lp-local-client.html"

- **Where the code is kept** : a Git repository on this computer (recommended), GitHub or GitLab, or a plain folder.
- **Nothing is committed for you.** You commit when you want : from the page, from the Git page of the admin panel, or with git.
- `npm run test` in the folder runs your [test cases](/v4/docs/test-cases/test-cases.html).
- More : [Developer tools](/v4/docs/features/developer-tools.html#your-own-editor).

<!-- am-video: vs-code-local-client -->

## Languages for native APIs { #languages-for-native-apis }

Your code runs in sandboxes, which bring their own language. Code marked **Run on native process** runs on your computer instead, with a language installed there ([native process](/v4/docs/apis-all/custom-apis/user-created-custom-api.html#native-process)). A new project uses no native language until you choose some on its **Languages** page :

- **Use them** takes the Node.js, the Bun and the Deno your computer has already : Launchpad looks on the PATH, in Homebrew, nvm and the like.
- **Or pick a version**, and Launchpad downloads it from its publisher, checks it, and keeps it in `~/.api-maker-launchpad/languages`. Nothing is installed in your system.
- Only API Maker sees them : nothing changes in your shell.

<div class="am-facts" markdown>

| | |
|---|---|
| Node.js | The program `node` |
| Bun | The program `bun` |
| Deno | The program `deno` |

</div>

## Several projects

Each project has its own folder, its own ports and its own tab. Run several at once. **Delete** removes a project with everything it made, after you type its name.

<!-- am-video: launchpad-projects -->

## Good to know

??? note "The ports"
    New projects get free ports. These are the defaults :

    | Service | Port |
    |---|---|
    | API Maker : its APIs and its WebSockets | 38246 |
    | Admin panel | 4626 |
    | MongoDB of API Maker, if you choose it | 38248 |
    | Redis of API Maker | 7479 |
    | Your databases | MongoDB 27018 · PostgreSQL 5433 · MySQL 3307 · MariaDB 3308 · Percona 3309 · TiDB 4001 |

    The services listen on `127.0.0.1` on macOS and Windows, and on `0.0.0.0` on Linux. The address is a project setting.

??? note "The folder of a project"
    Launchpad keeps everything in the folder you picked : API Maker, its settings (`config/.env`, `config/docker-compose.yml`), the logs and the data of every database (`docker-data/…`). Docker only runs the containers : no data lives inside them.

??? note "The license"
    API Maker is open source, under the Apache License 2.0. There is no license key and no trial. [License](/v4/docs/getting-started/free-trial-and-license.html)

??? note "Closing the app"
    Closing Launchpad stops everything it started. If it closes by accident, a small watchdog stops API Maker and its containers for it.

## Cloud mode : your servers { #cloud-mode }

The **Cloud** switch, at the top right of Launchpad, turns it to your servers : it installs API Maker on servers you rent anywhere, over SSH, with HTTPS. The last step of the learning path shows it : [Put it on a server](/v4/docs/getting-started/install-on-server.html).

Other ways to install API Maker, with Docker or from npm, are on the website : [install options](https://apimaker.dev/api-maker-one-click-install-options).
