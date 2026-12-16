---
title: Database Installer
description: Install MongoDB, PostgreSQL, MySQL or MariaDB in Docker in one click, with its API Maker instance - free port, random password and first database filled in.
keywords: database installer, install database, install mongodb, install postgresql, install mysql, install mariadb, docker database, one click database, create instance, docker container, connection string, API Maker Launchpad, API Maker
---

# Database Installer

Install MongoDB, PostgreSQL, MySQL or MariaDB on a server of your installation, in one click. API Maker runs it in a Docker container. It can make its instance too, so its APIs work at once.

You choose nothing you do not want to. The server finds a free name, a free port and a random password. It makes the first database. You can still change any of them under **Advanced**.

!!! abstract "In short"
    - Pick an engine. Press **Install and create instance**. The page follows the install step by step.
    - The connection string goes into your default secret. The instance reads it from there, like any other key.
    - Start, stop, restart, read the logs, copy the connection strings, or remove a database from the same page.
    - On a server or a folder of [API Maker Launchpad](/v4/docs/getting-started/install-on-server.html), the databases are laid out as Launchpad lays out its own. Launchpad manages them too.

<div class="am-facts" markdown>

| | |
|---|---|
| Where | `Dashboard → Deployment → Database Installer`. In **Add Instance**, the button **New database**. |
| Who | The root user and admins. An admin sees and manages the databases of its own account. The root user sees every database. |
| Engines | MongoDB 7.0 to 8.3 (alone, or a replica set of one member for transactions), PostgreSQL 14 to 18, MySQL 8.4 to 26.7, MariaDB 10.6 to 13.0. |
| Needs | Docker on the server. The page says when a server has none. |
| Data | A Docker volume, or a folder of the server on a server of Launchpad. It stays when the container goes, unless you choose to delete it. |
| Reach | This server and its sandboxes only. With several servers, choose **Every server**, and open the port in the firewall. |

</div>

## Install a database

1. Open **Database Installer** from the dashboard. Or press **New database** in **Add Instance**.
2. Pick **MongoDB**, **PostgreSQL**, **MySQL** or **MariaDB**.
3. Check the name and the version. With several servers, pick the server.
4. For MongoDB, turn **Run as a replica set** on if you need transactions or change streams. See [MongoDB alone or as a replica set](#mongodb-alone-or-as-a-replica-set).
5. Keep **Create its API Maker instance** on to make the instance at the same time.
6. Keep **Insert default data** on to get a small shop to try the APIs on. See [Default data](#default-data).
7. Press **Install and create instance**.

The dialog shows each step : the image is downloaded, the container is made, the database starts, the first database is made, then the instance and the default data. You can close the dialog. The install goes on, and the page shows it.

!!! tip "Your first instance"
    Until your account has an instance, **Add Instance** offers the four engines at its top. One click installs the database and makes the instance.

## What is filled in for you

| Value | What the server picks |
|---|---|
| Name | The name of the engine (`postgres`, `mysql`, `mongo`, `mariadb`), then `_2`, `_3`… No other database and no instance has it. It names the container, its data and the instance. |
| Port | The first free port from 27018 (MongoDB), 5433 (PostgreSQL), 3307 (MySQL) or 3308 (MariaDB). Nothing of the server listens on it. |
| Password | 24 random letters and digits. Nothing to escape in a URL. |
| User | `root` for MongoDB, MySQL and MariaDB. `postgres` for PostgreSQL. |
| First database | `app_db`. |

## MongoDB alone or as a replica set

By default, MongoDB runs alone. It is the simplest setup.

Turn **Run as a replica set** on when you need transactions or change streams. MongoDB then runs as a replica set of one member, named `rs0`.

| | Alone (default) | Replica set |
|---|---|---|
| Transactions, change streams | No | Yes |
| Connection string | `mongodb://root:…@127.0.0.1:27018/?authSource=admin&directConnection=true` | `mongodb://root:…@127.0.0.1:27018/?authSource=admin&replicaSet=rs0&directConnection=true` |

The table of databases shows **replica set** next to the version of a MongoDB which runs as one. You choose at install time. To change later, install a new database.

## Instances made in one click

The installer writes the connection string into a block of your default secret, under `installedDatabases.<name>.connectionString`. The instance names that key. Your connection string never sits in the instance or in your code.

A database has one instance at most. Press **Create instance** again and you get the same instance back. A second install under a name that is taken is refused.

## Default data

**Insert default data** is on by default when the installer makes the instance. It puts a small shop into the first database, and the sample items which use it.

| What | Details |
|---|---|
| Tables | `categories`, `customers`, `products`, `orders`, `order_items`, `reviews`. 166 rows in all, with their schemas. |
| Login | The auth provider `<name>_db_login` and the public API `/<name>/login`. The demo customers log in with the password in your default secret, at `installedDatabases.<name>.demoCustomerPassword`. Passwords are kept hashed. |
| Custom APIs | Deep populate of orders and of order lines, find-join of orders and of products, a cached list, the orders of the signed-in customer, the login with a captcha. On MongoDB, a copy of a collection and of a database too. |
| More | Pre hooks of the instance, the database and `orders` (off), the event `Shop Counts - <name> - tables`, and a migration script. |

The code reads its secrets with `g.sys.system.getSecret`. No password or key is written in it.

Keep the switch off for an empty database. A new account gets no instance : its own sample data needs no database.

## Manage the databases

The table lists the databases of every server : the engine and version, the server, the port, the state and the instance.

| Action | What it does |
|---|---|
| Start, Stop, Restart | The container. Its data stays. |
| Connect | The password, the connection string of API Maker, a URI with the first database, JDBC, and the shell inside the container. |
| Logs | The last lines the database printed. |
| Create instance | Its instance, when it has none yet. |
| Remove | The container. Choose to delete its data and to remove its instance too. |

!!! warning "Removing the data"
    **Also delete its data** removes the Docker volume or the folder of the database. This can not be undone.

## With API Maker Launchpad

The databases follow the layout of [API Maker Launchpad](/v4/docs/getting-started/install-on-server.html), so Launchpad can manage them too.

- **A server of Launchpad (Cloud mode)** : the container is `db_<name>` and its data is in `/root/docker-data/db_<name>`. The **Services** tab of the server shows it as **from API Maker**, with its start, stop, restart, logs and shell.
- **A folder of Launchpad (Local mode)** : the container and the Docker volume are the ones Launchpad gives a database of that name. Launchpad takes the database into the folder a few seconds later. It shows in its **Databases** tab, with the same data, port, password and instance. A MongoDB keeps its choice : alone or a replica set.

API Maker lists its databases in `config/api_maker_databases.json` of Launchpad. That is how Launchpad finds them.

## By hand, with Docker

Every container has the labels `dev.apimaker.db-installer.*` and the Docker Compose project `amdb_<name>` :

```bash
docker compose -p amdb_postgres ps
```

```bash
docker logs -f --tail 200 db_postgres
```
