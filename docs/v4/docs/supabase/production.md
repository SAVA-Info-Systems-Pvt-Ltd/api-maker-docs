---
title: "Self-Host a Supabase App: API Maker on Your Own Server"
description: Put the backend of a Supabase app on your own Linux server - your own keys, a firewall, HTTPS, a service that starts at boot, updates and backups.
keywords: self host supabase, supabase self hosted, supabase production, supabase on a vps, supabase docker alternative, supabase systemd, supabase https caddy, supabase backup, supabase jwt secret, api maker
---

# On your own server

This page puts the backend of your Supabase app on a Linux server of your own, ready for real users. Would you rather not look after a server ? [API Maker Cloud](cloud.md) does all of this, and builds your pages too. One program, API Maker, answers the APIs of Supabase there. PostgreSQL and Redis run beside it, and a web server in front gives it HTTPS.

!!! abstract "In short"
    - A Linux server with Docker and Node.js 22, your repository, `npm ci`.
    - **New keys before anything else** : a project of the Supabase CLI starts with keys everyone knows.
    - A firewall, a user of its own for the app, a systemd service, Caddy for HTTPS.
    - After that : `npx api-maker supabase migration up` for new migrations, and two files for a backup.

## What runs

| Program | What for | Port |
|---|---|---|
| API Maker | Supabase's APIs, and the admin panel | `54321` the APIs, `54323` the panel |
| PostgreSQL | Your data | `54322`, this server only |
| Redis | Caches, locks, Realtime across processes | This server only |
| Caddy, or Nginx | HTTPS in front | `443` and `80` |

The ports are the ones of your Supabase project ; `[api]` of `api_maker/config.toml` changes them.

API Maker starts PostgreSQL and Redis in Docker for you (`[db] docker`, `[redis] docker`). Or it uses the ones you run : `[db] url` and `[redis] url`. A PostgreSQL of your own must already have Supabase's schemas and roles : the image `supabase/postgres`, or a database a Supabase project made.

**How much memory ?** On our small project, at rest, the engine takes 31 MB, PostgreSQL 81 MB and Redis 5 MB. The [sandbox of the Edge Functions](functions.md#sandbox) comes on top, when you have some. What your app needs under load is another question : measure it with your own calls.

## 1. The server

You need a Linux server (x86-64 or ARM64) with [Docker](https://docs.docker.com/engine/install/) and [Node.js 22 or newer](https://nodejs.org/en/download), and two domains which point at it. Here : `api.example.com` and `panel.example.com`.

The engine runs on Ubuntu 22.04, Debian 12, Fedora 39, and on newer ones : it needs glibc 2.35. Red Hat 9, Amazon Linux 2023 and Alpine do not have it. The commands of this page were run on Ubuntu 24.04, on ARM64 and on x64 (a server of the Internet, its certificates from Let's Encrypt).

Close the server first. API Maker listens on every address of the machine, and the web should reach it through Caddy only :

```sh
sudo ufw allow OpenSSH
sudo ufw allow 80,443/tcp
sudo ufw enable
```

Then make a user for the app. It owns the folder of the app, and it may use Docker :

```sh
sudo adduser --disabled-password --gecos "" deploy
sudo usermod -aG docker deploy
sudo install -d -o deploy -g deploy /srv/my-app
```

Who may use Docker can do everything on the server : put nobody else into this group.

**Who runs what** : `deploy` runs the commands of this page. The ones which start with `sudo` are for your own user : `exit` brings you back to it.

## 2. Your app

```sh
sudo -iu deploy
git clone https://github.com/you/my-app.git /srv/my-app
cd /srv/my-app
npm ci
```

For a private repository, give `deploy` a [deploy key](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/managing-deploy-keys) first.

Your repository brings two things : the folder `api_maker/`, which the [move](migrate.md) wrote, and the engine, a package of `package.json` (`{{ am.client_js }}` brings it ; `{{ am.client_engine }}` is the engine alone).

## 3. Your own keys { #keys }

!!! danger "Never go online with the keys of your computer"
    Every project of the Supabase CLI has the same keys, and they are public : Supabase's CLI prints them on every computer. With them, anyone can read and write your whole database. Make your own keys before the server can be reached.

    A project whose `external_url` is an address on the Internet does not start with one of these keys : the engine says which one, and how to make another.

```sh
umask 077
{
  echo "SUPABASE_JWT_SECRET=$(openssl rand -hex 32)"
  echo "SUPABASE_PUBLISHABLE_KEY=sb_publishable_$(openssl rand -hex 16)"
  echo "SUPABASE_SECRET_KEY=sb_secret_$(openssl rand -hex 24)"
} >> api_maker/.env.secrets

npx api-maker supabase status     # the keys the engine uses now
```

- `umask 077` : what this shell writes from now on is for `deploy` alone, the data of the engine too.
- The legacy `anon` and `service_role` keys are made from the JWT secret : `status` shows them.
- `[auth]` of the settings may name the keys too, as Supabase reads them : `secret_key = "env(MY_SECRET_KEY)"`, `publishable_key`. A variable above wins.
- Look at the output. A variable of the same name in `.env`, `.env.local` or `supabase/.env` wins over `api_maker/.env.secrets` : change it there.
- The key which signs the tokens of your users is made once for the server, in `api_maker/data/keys.json`. Do the [settings of `supabase/`](project-mode.md#supabase-settings) name a file of its own for it (`signing_keys_path`) ? That file is not in Git : make one on the server with `npx supabase gen signing-key --append`.
- `api_maker/.env.secrets` is not committed : `.gitignore` names it.

## 4. The settings of the server

Two addresses change on a server. Add them to the same file, on the server :

```sh
cat >> api_maker/.env.secrets <<'EOS'
API_EXTERNAL_URL=https://api.example.com
SUPABASE_AUTH_SITE_URL=https://app.example.com
EOS
```

`api_maker/config.toml` reads them. Change it on your computer : one more line in the part `[api]`, which is there already, and a part `[auth]` at the end.

```toml
[api]
port = 54321
panel_port = 54323
external_url = "env(API_EXTERNAL_URL)"   # the new line. Not set on your computer : http://127.0.0.1:54321 there

[auth]
additional_redirect_urls = ["http://127.0.0.1:3000/**", "https://app.example.com/**"]
```

Commit and push it, then `git pull` on the server.

| Setting | What it decides |
|---|---|
| `external_url` | The address in the links of Auth, in the callback of each OAuth provider, and in the issuer of the tokens |
| `SUPABASE_AUTH_SITE_URL` | `[auth] site_url` of your Supabase project : where Auth sends people back |
| `additional_redirect_urls` | The other addresses Auth may send people to |

For each OAuth provider, add the new callback in the provider's own console : `https://api.example.com/auth/v1/callback`.

**Does your database call your project ?** A trigger or a cron job which sends a request to an Edge Function (`net.http_post`) needs the public address here : `https://api.example.com/functions/v1/…`. The name `host.docker.internal`, which works on your computer, stops at the firewall of the server. The webhooks which the engine delivers itself need nothing.

## 5. The first start

```sh
npx api-maker project start       # in the background ; its log : npx api-maker logs
npx api-maker supabase doctor     # the database, Redis, the ports, Deno, mails and SMS, Storage
```

The first start downloads PostgreSQL and Redis. It makes Supabase's schemas, runs your migrations, then `supabase/seed.sql`, as `supabase start` does the first time. For Edge Functions it also makes [their sandbox](functions.md#sandbox) (the image of Deno, about 190 MB) : the first calls wait for it.

`doctor` says that the mails of Auth go nowhere. [Step 8](#mail) gives them your provider.

!!! warning "Rows for tests ?"
    If `supabase/seed.sql` holds rows for tests, delete the file on the server before the first start.

**Change the passwords of the panel now.** A new engine has two users, the same everywhere : `admin@admin.com` with `Admin_123456789`, and `root@root.com` with `R00t_123456789`. Reach the panel through SSH, from your computer. The engine there uses the same ports, so stop it first :

```sh
npx api-maker stop            # on your computer, in the folder of the app
ssh -L 54321:127.0.0.1:54321 -L 54323:127.0.0.1:54323 you@api.example.com
```

Open `http://localhost:54323` :

- Sign in as `admin@admin.com`. Click your name at the top right, then **User Info**, **Change password**.
- Sign in as `root@root.com`. On the page **Admin Users**, edit the row of the root user, and give it a new password.

Then stop the engine on the server : `npx api-maker stop`. The next step starts it as a service.

## 6. A service which starts at boot

Write `/etc/systemd/system/my-app-backend.service` :

```ini
[Unit]
Description=API Maker of my-app
Requires=docker.service
After=docker.service network-online.target
Wants=network-online.target

[Service]
User=deploy
WorkingDirectory=/srv/my-app
Environment=PATH=/usr/local/bin:/usr/bin:/bin
Environment=BE_HOST_PORT=https://api.example.com
ExecStart=/usr/bin/env npx api-maker dev
Restart=always
RestartSec=3
TimeoutStopSec=90
LimitNOFILE=1048576

[Install]
WantedBy=multi-user.target
```

```sh
sudo systemctl daemon-reload
sudo systemctl enable --now my-app-backend
sudo journalctl -u my-app-backend -f     # its log ; Ctrl+C ends this view
```

- `npx api-maker dev` is the engine in the foreground, as systemd wants it. It is the same engine everywhere.
- `PATH` holds the folder of Node.js. With nvm it is another one : `which npx`, as `deploy`, says it. Put it first, such as `PATH=/home/deploy/.nvm/versions/node/v22.24.0/bin:/usr/bin:/bin`.
- `BE_HOST_PORT` tells the admin panel where the APIs are.
- systemd starts the engine again after a crash and after a reboot, and the engine starts its PostgreSQL and its Redis.

## 7. HTTPS

With [Caddy](https://caddyserver.com/docs/install), in `/etc/caddy/Caddyfile` :

```text
api.example.com {
    reverse_proxy 127.0.0.1:54321
}

panel.example.com {
    reverse_proxy 127.0.0.1:54323
}
```

`sudo systemctl reload caddy`. Caddy gets the certificates from Let's Encrypt, and passes the WebSockets of Realtime too.

**Is it there ?** Ask Auth for its health, from your own computer :

```sh
curl https://api.example.com/auth/v1/health -H "apikey: sb_publishable_…"
# {"version":"v2.199.0","name":"GoTrue","description":"GoTrue is a user registration and authentication API"}
```

The version is the one of Supabase Auth which API Maker answers like.

**The pages of your app may live on the same server.** One more block of the same file, for a folder of files, or for a program of Node.js :

```text
app.example.com {
    root * /var/www/app             # the folder your build made
    try_files {path} /index.html
    file_server
}

# or, for Next.js, TanStack Start, Nuxt…
app.example.com {
    reverse_proxy 127.0.0.1:3000
}
```

Then point the app at the server, and build it :

```sh
SUPABASE_URL=https://api.example.com
SUPABASE_PUBLISHABLE_KEY=sb_publishable_…     # the one of step 3
```

### A limit for sign-in { #limit }

Since 4.8.2 API Maker counts how often one address tries, as `[auth.rate_limit]` of your Supabase settings says. Past the number the answer is `429 over_request_rate_limit`.

| Setting | What is counted | In five minutes, unless you say more |
|---|---|---|
| `sign_in_sign_ups` | Sign-ups, and the codes and links people ask for | 30 |
| `token_refresh` | Sign-ins with a password, and new tokens | 150 |
| `token_verifications` | Codes people type in | 30 |
| `anonymous_users` | Guests | 30 in an hour |

Two things have to be true for it :

- `api_maker/config.toml` has `[auth.rate_limit]` with `enabled = true`. An import writes it ; add it to a project which moved before.
- The web server in front says who asks, in `X-Forwarded-For`. Caddy does it by itself. Without it every visitor has the address of the web server, and an address of your own network is not counted.

The web server may count too, before a request reaches API Maker. With Nginx :

```nginx
# in http { … } : 30 requests a minute for one address, and 30 at once
limit_req_zone $binary_remote_addr zone=auth:10m rate=30r/m;

# in the server { … } of api.example.com, beside its other locations
location /auth/v1/ {
    limit_req zone=auth burst=30 nodelay;
    limit_req_status 429;
    proxy_pass http://127.0.0.1:54321;
    proxy_set_header Host $host;
    proxy_set_header X-Forwarded-For $remote_addr;
    proxy_set_header X-Forwarded-Proto $scheme;
}
```

The other paths need two things more with Nginx, which Caddy does by itself : the headers of WebSockets, for Realtime, and room for the files of Storage (Nginx stops at 1 MB) :

```nginx
location / {
    proxy_pass http://127.0.0.1:54321;
    proxy_http_version 1.1;
    proxy_set_header Upgrade $http_upgrade;
    proxy_set_header Connection "upgrade";
    proxy_set_header Host $host;
    proxy_read_timeout 1h;
    client_max_body_size 50m;
}
```

Caddy has no limit for the number of requests built in : the module [caddy-ratelimit](https://github.com/mholt/caddy-ratelimit) adds one.

## 8. Your data, files and secrets

| What | How |
|---|---|
| Rows of a project of supabase.com | [Move a project of supabase.com](hosted.md#load) : the same commands, on the server |
| Files of Storage | `npx api-maker supabase storage pull` ([Storage](storage.md#bring-the-files-of-your-supabase-project)). Or keep them in [your own S3 bucket](storage.md#your-own-s3-bucket) |
| Secrets of the Edge Functions | `npx api-maker supabase secrets set --env-file <file>` |
| Mails and SMS of Auth | Your own provider sends them : see below |

### Mails and SMS { #mail }

On a server with a public address, Auth needs your own provider. Without one, sign-up and password reset answer an error.

Write its function on your computer, and commit it :

```sh
npx api-maker hook new send-email --provider=resend   # or sendgrid, postmark, smtp, http
```

On the server, run the command once more : it makes the secret of this machine. Then give it the keys of your provider :

```sh
sudo -iu deploy
cd /srv/my-app
git pull
npx api-maker hook new send-email
npx api-maker supabase secrets set RESEND_API_KEY=… MAIL_FROM="My App <hello@example.com>"
exit
sudo systemctl restart my-app-backend
```

`npx api-maker hook new send-sms` does the same for SMS. `npx api-maker doctor` names what is still missing. Then send yourself a test, on the page **Supabase → Mail and SMS** of the panel. [Mail and SMS](mail.md) has every provider.

## Update your app

```sh
sudo -iu deploy
cd /srv/my-app
git pull
npm ci
npx api-maker supabase migration up          # the new migrations, each in a transaction
exit
sudo systemctl restart my-app-backend
```

The engine goes on answering until the restart.

To update API Maker itself, run `npm update {{ am.client_js }}` on your computer, try, commit `package-lock.json`, then do the same.

## Back up, and restore { #backups }

Your repository holds the code. Two things hold the rest : the database, and what is not committed in `api_maker/` (the folder `data`, `.env.secrets`, `edge_functions/.env`).

As your own user :

```sh
umask 077                                    # the two files are for you alone

# Nothing changes while the copies are made. am-db-<name> : [project] name of config.toml
sudo systemctl stop my-app-backend
sudo docker stop am-db-my-app

# The database : its whole volume
sudo docker run --rm -v am-db-my-app:/db:ro alpine tar cz -C /db . > my-app-db-$(date +%F).tar.gz

# The keys (the one of Vault too), the secrets, the store of the engine, the files of Storage
sudo tar cz -C /srv/my-app/api_maker data .env.secrets edge_functions/.env > my-app-data-$(date +%F).tar.gz

sudo systemctl start my-app-backend          # starts the database too
```

Your app gets no answer while the copies are made. Do it at a quiet hour.

This is for the PostgreSQL which API Maker runs in Docker. With a PostgreSQL of your own (`[db] url`), `pg_basebackup` makes a whole copy.

`edge_functions/.env` is there once you set a secret of the Edge Functions or the keys of your mail provider. Leave it out before. With a `signing_keys_path` in the settings of `supabase/`, copy its file too.

Keep both files on another machine. They hold your users and your keys.

To restore on a new server, follow this page to step 5, without steps 3 and 4. Before the first start, unpack both files, as your own user :

```sh
sudo tar xzf my-app-data-2027-01-31.tar.gz -C /srv/my-app/api_maker
sudo docker run --rm -i -v am-db-my-app:/db alpine tar xz -C /db < my-app-db-2027-01-31.tar.gz
```

The first start takes the database it finds. The project is the same as before : users and their passwords, rows, files, rights, cron jobs, queues with the messages which wait.

- The new server needs the same kind of processor (x64 or ARM64) : these are PostgreSQL's own files.
- The server ran before ? Stop the engine, then remove its database first : `sudo docker rm -f am-db-my-app` and `sudo docker volume rm am-db-my-app`. Two databases in one volume break both.
- Try a restore once before you need one.

!!! danger "`pg_dump` is not a whole copy"
    `pg_dump` copies the rows while your app runs, and is good for bringing rows back. Do not make a server from it : after `pg_restore`, the rights you took away with `revoke` are back, so a function only your server may call is open to everyone. Queues and GraphQL are missing.

## Several servers { #several-servers }

One server carries most apps. To run several behind a load balancer, give them the same things to share :

| Shared | Setting |
|---|---|
| The database and Redis | `[db] url` and `[redis] url` |
| The engine's own data | MongoDB in place of the SQLite file : `am__dataStore` ([Where API Maker keeps its data](/v4/docs/features/where-api-maker-keeps-its-data.html)) |
| The keys of the project | The same `SUPABASE_…` variables on each server, and one signing key for all : `[auth] signing_keys_path`, a JSON file of `api_maker/` or `supabase/` with the key `npx supabase gen signing-key` makes. Keep it out of Git, and copy it to each server |
| The secrets of the engine | The same `am__passJWT`, `am__passDBEncryptDecrypt` and `am__passCommunication` |
| The files of Storage | [Your own S3 bucket](storage.md#your-own-s3-bucket) |

Realtime passes its messages from server to server through Redis. A database webhook is delivered once, whichever server saw the change.

## Related

- [The api_maker folder](project-mode.md) : every setting of `config.toml`.
- [The command line](cli.md) : every command, and what `doctor` finds.
- [`g` in your app](g.md#remote) : the calls of API Maker's code from your app, to the engine of this server.
- [Before you go live](/v4/docs/security/go-live.html) : the checklist of the admin panel and of API Maker's own APIs.
