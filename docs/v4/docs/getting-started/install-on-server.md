---
title: Put API Maker on a Server
description: Install the free, open source API Maker on your own Ubuntu server over SSH with Launchpad - add the server, pick a layout, press Deploy. HTTPS included.
keywords: install API Maker on a server, deploy API Maker, API Maker Launchpad, Cloud mode, Ubuntu 24.04, Ubuntu 26.04, SSH, HTTPS, Caddy, upgrade, rollback, architectures, load balancing
---

# Put API Maker on a server

When your APIs are ready, they need a server that is always on. **Launchpad installs API Maker on your server for you**, from your computer, over SSH. You rent a server anywhere, and Launchpad does the rest : API Maker, its data and Redis, a reverse proxy with HTTPS, and the firewall.

!!! abstract "In short"
    1. Rent an **Ubuntu 24.04** or **26.04** server, from any provider.
    2. In Launchpad, switch to **Cloud**, and add the server.
    3. Make a project, choose the layout **All in one**, and press **Deploy**.

<!-- am-video: launchpad-cloud-mode -->

## What you need

| | |
|---|---|
| A server | **Ubuntu 24.04 LTS** or **Ubuntu 26.04 LTS**, x86-64 or ARM64. To start : 1 CPU core, 1 GB of memory, 20 GB of disk. Any provider works : Hetzner, DigitalOcean, AWS, Linode… |
| Its login | `root`, or a user with sudo : a password, a private key, or your SSH agent. |
| A domain (optional) | For HTTPS. Point it at the address of the server first. |

Nothing is installed on your computer for this, and there is no agent and no third-party service : Launchpad talks to your server over SSH.

!!! note "Ubuntu 26.04 : update the kernel"
    The first kernels of Ubuntu 26.04 (Linux 7.0, before 7.0.0-31 of September 2026) make MongoDB 8 stop at start
    ([SERVER-121912](https://jira.mongodb.org/browse/SERVER-121912)). Launchpad still runs it there, in a slower mode, and
    says so when it checks the server. Update the kernel and restart the server : `apt update && apt full-upgrade -y`,
    then `reboot`. MongoDB takes its faster mode back by itself.

## 1. Switch Launchpad to Cloud

Press **Cloud** at the top right of Launchpad. The sidebar now lists your projects, your servers and what Launchpad did on them.

--8<-- "docs/v4/common/screens/cloud-mode.html"

## 2. Add your server

Open **Servers** and press **Add a server**. Paste the email your provider sent : Launchpad fills in the form.

--8<-- "docs/v4/common/screens/cloud-add-server.html"

Press **Test the connection**. Launchpad checks the server : its system, its memory, its disk. The first time, it shows the fingerprint of the server's key : accept it, so a fake server is refused later. Press **Save the server**.

The password or key is kept encrypted on your computer, its key in the keychain of your system.

## 3. Make a project and choose a layout

On **Overview**, press **New project** and name it. A project holds environments : `production`, `staging`… Each environment is one API Maker, with its own servers. Press **Choose a layout** :

--8<-- "docs/v4/common/screens/cloud-layout.html"

Pick **All in one** : one server runs everything. It is cheap, simple, and enough to start. Press **Use this layout**. The layout plans a server named `main` : connect it to your server from the **Servers** tab of the environment.

## 4. Deploy

Open the **Settings** tab of the environment, and check the version of API Maker. Keep the edition it starts with : it is the open source one, free, with no license key. Then press **Review & deploy**.

--8<-- "docs/v4/common/screens/cloud-review.html"

The review lists what will be installed, server by server. Nothing changes before you press **Deploy**. For `production`, Launchpad asks you to type its name first.

--8<-- "docs/v4/common/screens/cloud-deployed.html"

The deployment shows each stage and the output of the server, live. It takes a few minutes. At the end, it shows the addresses of the admin panel and of the API.

## 5. Open the admin panel

Open the address of the admin panel, and sign in as on your computer. Then, before anyone else uses it, go through [Before you go live](/v4/docs/security/go-live.html) : new passwords, HTTPS, and your own API users.

To bring your work from your computer : your schemas, APIs and code travel with [Git](/v4/docs/Git/git.html). Secrets never travel : fill the default secret of the server on the server.

## HTTPS and addresses

Apps reach API Maker through the **reverse proxy** of the server : Caddy by default, or Ferron or Pingap.

- **Without a domain**, it answers on the address of the server : the admin panel on port `80`, the API on `8080`, the WebSockets on `8081`. Plain HTTP : fine to try, not for real users.
- **With your domains**, it answers over HTTPS. Its certificates come from Let's Encrypt and renew by themselves. Set the domains in the panel of the reverse proxy, then deploy.

The firewall lets the web reach the reverse proxy only. SSH always stays open.

## What Launchpad sets up { #what-launchpad-sets-up }

--8<-- "docs/v4/common/diagrams/install-topology.html"

- **API Maker** : one program, run by systemd as the service `api_maker_be`. systemd starts it at boot, and again if it stops.
- **Redis** of API Maker, in Docker, and **its own data** (not yours) : SQLite inside API Maker, or MongoDB in Docker. [Where API Maker keeps its data](/v4/docs/features/where-api-maker-keeps-its-data.html).
- **The reverse proxy**, in Docker, and the **sandboxes** of your code.
- **Your databases**, if you add some to the environment : PostgreSQL, MySQL, MariaDB or MongoDB, with their replicas.

## Every day

- **Health** checks every server : disk, memory, services, certificates.
- **Logs**, **terminals** and **files** of every server, without SSH by hand.
- **Operations** lists everything Launchpad did, with its output.

<!-- am-video: launchpad-day-two -->

## Upgrade and roll back { #upgrade }

Open the **Versions** tab of the environment, pick another version of API Maker, newer or older, then **Review changes** and deploy. The new version is installed next to the one that runs, then API Maker switches to it. With several servers, they switch one after the other.

You can also upgrade from the admin panel : [Deploy API Maker](/v4/docs/features/deploy-api-maker.html).

## Bigger setups { #architectures }

Start on one server, and grow without changing your APIs. Each layout of Launchpad matches one of the [reference architectures](https://apimaker.dev/architectures) of the website :

| Layout of Launchpad | What it is |
|---|---|
| **All in one** | API Maker, its data and Redis, and your database on one server. [Details](https://apimaker.dev/architectures/single-server) |
| **App + data** | API Maker on one server, the databases on another. [Details](https://apimaker.dev/architectures/separate-database) |
| **Dedicated databases** | API Maker, its own data, and your databases each on servers of their own. [Details](https://apimaker.dev/architectures/dedicated-data-tier) |
| **Load balanced** | Several API Maker servers behind a gateway : [what they share](#several-servers). [Details](https://apimaker.dev/architectures/load-balanced) |
| One environment per stage | DEV, QA, UAT and PROD, each with its own servers and data. [Details](https://apimaker.dev/architectures/environments) |

On the diagram of an environment, drag a part to another server, or **Shift**-click servers to cluster a database over them. The video below shows it.

<!-- am-videos: launchpad-clusters -->

### Several servers { #several-servers }

API Maker runs on one server or on many, to serve any number of users. Several servers are one installation : they share its data, so any server answers any call.

| Shared | Setting of each server |
|---|---|
| API Maker's own data, in MongoDB | `am__dataStore=mongodb://…` ([Where API Maker keeps its data](/v4/docs/features/where-api-maker-keeps-its-data.html)) |
| One Redis | `am__redisInternal` |
| The same three secrets | `am__passJWT`, `am__passDBEncryptDecrypt`, `am__passCommunication` |

Then a save reaches every server at once, a scheduler runs on one of them and moves when that one stops, a WebSocket message reaches the clients of all, and an upgrade from the panel upgrades each in turn. Any load balancer works in front : Caddy, Nginx, or the one of your cloud. [Every setting](/v4/docs/am-resources/api-maker-configurations.html).

## The files on the server { #files }

??? note "Where everything is"
    | Path | What it is |
    |---|---|
    | `/root/projects/sava_api_maker` | API Maker : its program and its uploads. |
    | `/root/config` | `.env` (its [configuration](/v4/docs/am-resources/api-maker-configurations.html)), one Docker Compose file per service, the reverse proxy, the settings of each database. |
    | `/root/docker-data` | The data of every container, the certificates too. |
    | `/root/logs` | The logs of API Maker (`api_maker_be.txt`), of the reverse proxy and of every operation. |
    | `/etc/systemd/system/api_maker_be.service` | The service of API Maker. |

    API Maker listens on port `38246` (its APIs and WebSockets), its MongoDB (when it keeps its data there) on `38248`, its Redis on `7479`.

!!! tip "Moving a server of API Maker v3 ?"
    Launchpad moves it to v4 in place, and rolls back on failure : see [Upgrade from v3](/v4/docs/getting-started/upgrade-from-v3.html).
