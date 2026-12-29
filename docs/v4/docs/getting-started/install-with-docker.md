---
title: Install with Docker
description: Run the free, open source API Maker on Linux with its Docker image, savainfosystems/api-maker - Docker Compose or docker run, upgrades, tags, backups.
keywords: API Maker Docker, open source backend docker, Docker Hub, docker compose, savainfosystems/api-maker, docker image, upgrade API Maker docker, self-hosted backend docker, linux/arm64, API Maker
---

# Install with Docker

API Maker is free and open source, and has an official image on Docker Hub : [`savainfosystems/api-maker`](https://hub.docker.com/r/savainfosystems/api-maker). Run it on any Linux server that has Docker. Your data stays in a folder of the server. A new version is a new image.

!!! abstract "In short"
    - One command starts API Maker and its Redis : `docker compose up -d`.
    - Everything that lasts is in `/var/lib/api-maker` : the settings, the uploads and the data.
    - Upgrade with `docker compose pull && docker compose up -d`. Your data stays.
    - Images for `linux/amd64` and `linux/arm64`.
    - Prefer clicks? [API Maker Launchpad](/v4/docs/getting-started/install-on-server.html) runs the same image for you.

<div class="am-facts" markdown>

| | |
|---|---|
| Image | `savainfosystems/api-maker` on Docker Hub |
| License | Apache-2.0 : free, with no license key |
| Processors | `linux/amd64` and `linux/arm64`, under one tag |
| Your data | `/var/lib/api-maker`, a folder of the server |
| Ports | `38246` the APIs and web sockets, `4626` the admin panel |
| Needs | Docker 24 or newer with Compose v2, the network of the server, the Docker socket |
| Upgrade | `docker compose pull && docker compose up -d` |

</div>

## Quick start

On a Linux server with Docker :

```sh
mkdir -p /opt/api-maker && cd /opt/api-maker
curl -fsSLO https://apimaker.dev/v4/docker-compose.yml
docker compose up -d
```

Open the admin panel at `http://<the address of your server>:4626`. Sign in with the default users, then change their passwords at once : see [Before you go live](/v4/docs/security/go-live.html).

To follow what API Maker says :

```sh
docker logs -f api-maker
```

### Is it well ? { #check }

```sh
curl http://127.0.0.1:38246/ping      # {"ping":"pong"}
docker stats --no-stream api-maker api-maker-redis
```

On our machine the first start answered after 0.9 seconds. At rest API Maker took 41 MB of memory, and its Redis 8 MB. A restart took 0.4 seconds.

The log of a good start ends like this :

```text
✅ Embedded store (SQLite) opened for API Maker's data. file=/var/lib/api-maker/data/api_maker.db
✅ Admin panel served on port : http://0.0.0.0:4626
✅ Server started on port : http://0.0.0.0:38246 (10 worker threads)
✅ WebSocket server started on the same port : ws://0.0.0.0:38246
```

<div class="am-says" markdown>

| The log says | What is missing |
|---|---|
| `/var/lib/api-maker is inside this container : the data goes with the container` | The folder of the server : `-v /var/lib/api-maker:/var/lib/api-maker` |
| `Docker is not reachable (no /var/run/docker.sock)` | The Docker socket : `-v /var/run/docker.sock:/var/run/docker.sock`. Without it your tables have their APIs, and custom APIs do not run |
| `cache events can not be subscribed … Connection refused` | Redis does not run, or `AM_REDIS_HOST` and `AM_REDIS_PORT` name another place |
| `The firewall of this machine tracks … connections at most` | Nothing on a small server. For many thousands of web sockets, raise it as the line says |

</div>

## The same without Compose

```sh
# Redis : a password of its own, on 127.0.0.1 and on docker0 (where the sandboxes reach it)
mkdir -p /var/lib/api-maker-redis && cd /var/lib/api-maker-redis
(umask 077
 [ -s password ] || LC_ALL=C tr -dc A-Za-z0-9 </dev/urandom | head -c 32 >password
 bridge=$(ip -4 -o addr show docker0 | awk '{ sub(/\/.*/, "", $4); print $4 }')
 printf 'requirepass %s\nbind 127.0.0.1 -%s\n' "$(cat password)" "$bridge" >api-maker.conf)
docker run -d --name api-maker-redis --network host --restart unless-stopped \
  -v /var/lib/api-maker-redis:/data redis:7.4-alpine redis-server /data/api-maker.conf --port 7479

# API Maker : it reads the password of Redis from its file
docker run -d --name api-maker --network host --restart unless-stopped \
  -v /var/lib/api-maker:/var/lib/api-maker \
  -v /var/lib/api-maker-redis:/var/lib/api-maker-redis:ro \
  -e AM_REDIS_PASSWORD_FILE=/var/lib/api-maker-redis/password \
  -v /var/run/docker.sock:/var/run/docker.sock \
  savainfosystems/api-maker:4
```

With ufw on, let the sandboxes reach Redis on docker0 (the Compose file needs it too) :

```sh
ufw allow in on docker0 to any port 7479 proto tcp
```

## What the container needs

| What | Why |
|---|---|
| `--network host` | API Maker runs the code of your custom APIs in containers of their own : its sandboxes. It reaches them on `127.0.0.1`. |
| The Docker socket | API Maker starts those sandboxes : `-v /var/run/docker.sock:/var/run/docker.sock`. |
| `/var/lib/api-maker`, at the same path | Everything that lasts. Mount it at the **same path** inside and outside : API Maker gives the uploads folder to its sandboxes by its path. |
| A Redis | API Maker needs one. The Compose file runs it on `127.0.0.1:7479` and on docker0, where the sandboxes reach it, with a password it makes at its first start : `/var/lib/api-maker-redis/password`. API Maker reads it from there. |

The first start writes a warning in the log when one of them is missing.

!!! warning "Docker Desktop on a Mac or Windows"
    The image is made for Linux servers. On your own computer, use [API Maker Launchpad](/v4/docs/getting-started/local-run.html) : it runs the same image, and checks everything for you.

## Your data

Everything that lasts is in `/var/lib/api-maker` :

| Path | What |
|---|---|
| `.env` | The settings. The first start writes it, with new secrets. Keep it with the data : the data is encrypted with one of the secrets. |
| `data/` | API Maker's own data, in SQLite. |
| `uploads/` | The files sent to your APIs, in a folder for each account. |
| `backups/` | The SQLite files, copied before another version opened them. The last 3 stay. |

To back up, copy the whole folder. Stop the container first : `docker compose stop api-maker`.

## Upgrade

```sh
cd /opt/api-maker
docker compose pull
docker compose up -d
```

Docker pulls the new image and makes the container again. The data stays as it is. Before the new version opens the SQLite files, the image copies them into `/var/lib/api-maker/backups/`.

The page **Upgrade/Downgrade Engine** of the admin panel does not upgrade API Maker in a container. It shows these steps instead.

### Stay on one version

The tag `4` follows every release of API Maker v4. To stay on one version, name it in `docker-compose.yml` :

```yaml
    image: savainfosystems/api-maker:4.8.1
```

### Go back to a version

Name the older version, then run `docker compose up -d`. If that version can not read the newer files of SQLite, stop the container, copy the files of its backup back into `/var/lib/api-maker/data/`, and start it again.

## Tags

| Tag | Points at |
|---|---|
| `4.8.1` | One release. It never moves. |
| `4.8` | The newest fix of 4.8. |
| `4` and `latest` | The newest release of API Maker v4. |
| `4.9.0-beta.1` and `beta` | Prereleases. They never become `latest`. |

Every tag holds the image of both processors, with an SBOM and a provenance attestation.

## Settings

The first start reads these variables, once. They go into `/var/lib/api-maker/.env` :

| Variable | Default |
|---|---|
| `AM_API_PORT` | `38246` |
| `AM_PANEL_PORT` | `4626` |
| `AM_BE_HOST_PORT` | Where browsers reach the APIs : the address the admin panel was opened with, on `38246` |
| `AM_REDIS_HOST`, `AM_REDIS_PORT`, `AM_REDIS_PASSWORD` | `127.0.0.1`, `7479`, none |
| `AM_REDIS_PASSWORD_FILE` | Read at every start : the file of the password of Redis, which its Redis writes. The Compose file sets it. The password in `.env` follows it. Remove it when API Maker uses another Redis. |
| `AM_SERVER_NAME` | The name of the host |

Every setting of API Maker can also be a variable of the container, at every start : `am__port=8080`. A variable wins over `.env`. See [the settings](/v4/docs/am-resources/api-maker-configurations.html).

Other variables : `TZ` sets the time zone. `AM_KEEP_BACKUPS` sets how many copies of the SQLite files stay (`3` ; `0` makes none).

## What is in the image

- `/opt/api-maker` : the program `api_maker_be`, its admin panel, `am_tools` and the agents of the sandboxes.
- Debian 13 slim, with the certificates and the time zones.
- `tini`, `busybox`, `procps`, the `ssh` client and the `docker` command.

```sh
docker exec -it api-maker sh           # a shell in the container
docker exec api-maker docker ps        # the sandboxes of API Maker
```
