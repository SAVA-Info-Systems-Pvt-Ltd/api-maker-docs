---
title: CI/CD Deployment
description: "Build Git repositories and deploy them from API Maker: npm, yarn, pnpm, Bun or Deno builds, copies, SSH, Docker, webhooks, schedules and secrets."
keywords: ci/cd, cicd, pipeline, deployment pipeline, continuous deployment, build, deploy, npm build, yarn, pnpm, bun, deno, node.js script, deployment hook, webhook, github webhook, gitlab webhook, bitbucket webhook, gitea webhook, slack notification, health check, docker restart, ssh deploy, secrets in scripts, API Maker
---
{% raw %}
# CI/CD Deployment

Build the Git repositories you attached to API Maker, and deploy what they make. A **pipeline** fetches the last commit of a branch, then runs its **stages** in their order : a build of a JavaScript project, copies of what it made into a folder of any server, a call of a URL, an email, a restart of a container, the pull of this API Maker project, or a script you write in bash, Node.js, Bun or Deno.

!!! info "Part of API Maker Enterprise"
    This page is about [API Maker Enterprise](/v4/docs/enterprise/index.html), which you get on AWS, Google Cloud and Azure Marketplace.

!!! abstract "In short"
    - Most stages need **nothing written** : **Build** (npm, yarn, pnpm, Bun, Deno), **Copy files**, **Call a URL**, **Email**, **Container** (restart, stop, start), **Pull project**. You fill a few fields, API Maker does the rest.
    - A **Script** stage runs what you write in **bash**, **Node.js**, **Bun** or **Deno** : on the server, in a new container of a Docker image, in a running container, or on an SSH server.
    - Write `${{ secrets.Default.dbPassword }}` where a value of a secret goes : the value takes its place when the stage runs, and the log shows `***`.
    - It starts from its **Run** button, a **push on your Git host** (GitHub, GitLab, Bitbucket, Gitea, Forgejo, Gogs, Azure DevOps, any caller), a **new commit** of its branch, a **schedule**, the **AI Assistant** and **MCP**. Each start is turned on or off for each pipeline.
    - The deployment hooks moved here from the Git page. A hook pulls this project, as before, or runs a pipeline.

<div class="am-facts" markdown>

| | |
|---|---|
| Where | `Dashboard → Deployment → CI/CD Deployment`. Tabs **Pipelines**, **Runs**, **Deployment hooks**, **SSH servers**. |
| Who | Admins. A developer does not see the page. Whoever changes a script can print a secret, so only admins change pipelines. |
| Source | A Git repository attached to the account on the Git page or in the IDE : any host of git over HTTPS. Each run fetches the last commit into a folder of its own. The files you change in the IDE are never touched. |
| Needs | Docker for stages in Docker and for Container stages. bash, Node.js, Bun or Deno on the server for scripts and builds on the server. The `ssh` program of OpenSSH for SSH servers. [Outgoing Email](/v4/docs/features/outgoing-email.html) for emails. The page says when something is missing. |
| Kept | The runs and their logs, 90 days and 200 a pipeline. Nothing of CI/CD is part of the Git of the project : servers, folders and machines belong to one installation. |

</div>

## Make a pipeline

1. Open **CI/CD Deployment** from the dashboard. Press **New pipeline**, or start from a template :

    | Template | What it makes |
    |---|---|
    | Build a website | Build with npm in `node:22`, `dist` copied to a folder of every server, a chat told. Nothing to write. |
    | Deploy over SSH | Build, copy the output to a folder of your server, then reload it there after an approval. |
    | Check a site | Calls your site every 15 minutes and emails you when it does not answer. Nothing to write. |
    | Pull this project | The branch of this API Maker project pulled into the installation, with its migration scripts. |
    | Run a script | A bash script on this server, every night. |

2. Give it a name. Choose its **repository** and its **branch**, or no repository. Choose the server it **runs on** : the first server of the installation, or another one.
3. Add its stages with the buttons of **Add** : **Build**, **Copy files**, **Call a URL**, **Email**, **Container**, **Pull project**, **Script**. Open a stage to change it. Move the stages with the arrows.
4. Add its **variables** : every stage gets them.
5. Choose **what starts it**. Turn it **On** : its hooks, new commits and schedule start it from then on.
6. Press **Save**, or **Save and run**.

## Stages

Each stage has a name, a time limit (30 minutes by default, 6 hours at most), and says when it runs :

| Runs when | |
|---|---|
| Earlier stages passed | What most stages do. |
| Always | Even after a failure : to clean up, or to tell somebody. |
| A stage failed | Only after a failure : to roll back, or to tell somebody. |

Turn **Waits for an approval** on for production : the run stops before the stage until a person approves it on the page. A rejection stops the run. The AI never approves.

| Stage | Does | Write a script ? |
|---|---|---|
| [Build](#build) | Installs the packages of a JavaScript project, then runs scripts of its `package.json`. | No |
| [Copy files](#copy-files) | Copies a file or a folder of the workspace into a folder of a server, of every server, or of an SSH server. | No |
| [Call a URL](#call-a-url) | Sends a request : tells a chat, starts a deployment elsewhere, checks that a site answers. | No |
| [Email](#email) | Sends an email through Outgoing Email of your account. | No |
| [Container](#container) | Restarts, stops or starts a container of Docker. | No |
| [Pull project](#pull-project) | Pulls the branch of this API Maker project into the installation. | No |
| [Script](#script) | Runs what you write : bash, Node.js, Bun or Deno. | Yes |

### Build

Builds a JavaScript project of the workspace. Choose the tool, where it builds, the folder of `package.json` and the scripts to run. The page shows the commands it runs.

| With | Installs the packages | Then runs |
|---|---|---|
| npm | `npm ci` with `package-lock.json`, else `npm install` | `npm run <script>` |
| yarn | `yarn install --frozen-lockfile` with `yarn.lock`, else `yarn install` | `yarn run <script>` |
| pnpm | `pnpm install --frozen-lockfile` with `pnpm-lock.yaml`, else `pnpm install` | `pnpm run <script>` |
| Bun | `bun install --frozen-lockfile` with `bun.lock`, else `bun install` | `bun run <script>` |
| Deno | `deno install --frozen` with `deno.lock`, else `deno install` | `deno task <script>` : a task of `deno.json`, or a script of `package.json` |

- **Builds in** : a **Docker image** (`node:22` for npm, yarn and pnpm, `oven/bun:1` for Bun, `denoland/deno:debian` for Deno : nothing to install on the server), or **this server** with its own Node.js, Bun or Deno.
- **Folder** : where `package.json` is, in the workspace. Empty for its root, `web` for a folder `web` of the repository.
- **Install the packages first** : on by default. The packages are kept in the cache of the pipeline, so the next run downloads only what changed.
- **Scripts** : scripts of `package.json`, in order, separated by commas : `lint, test, build`. Each one must pass.
- yarn and pnpm are made ready with `corepack` when the image or the server lacks them.

!!! example "A React, Angular or Vue site"
    **Build** with npm in `node:22`, scripts `build`. Then **Copy files** `dist` (Angular : `dist/<project>/browser`) to the folder your web server serves. The [built-in web server](/v4/docs/features/built-in-web-server.html) of API Maker can serve that folder.

### Copy files

A file or a folder of the workspace (`dist`, empty for the whole workspace), into a folder :

| To | |
|---|---|
| A server | A server of this installation : the one of the run, or another one. No credentials : the servers of an installation trust each other. |
| Every server | Every server of the installation : for a site all of them serve. |
| SSH server | A folder of an SSH server of the account, through `ssh` and `tar`. |

**Replace the folder** (on by default) makes the folder what is copied and nothing else, at once : the files go beside it first, then the folder is swapped. A site served from it never shows half of it. Off, the files are written over the folder and the others stay.

The folder is a whole path. Folders of the system (`/`, `/etc`, `/usr`, `/var/www`…) are refused : copy into a folder of its own, as `/var/www/shop` or `/srv/sites/shop`.

### Call a URL

Sends one request, from the server of the run. It passes when the answer is `2xx`.

| Field | |
|---|---|
| Method | `GET`, `POST`, `PUT`, `PATCH`, `DELETE`, `HEAD`. |
| Address | `https://…` or `http://…`. A placeholder of a secret may be the whole address : `${{ secrets.Default.slackWebhook }}`. |
| Headers | Name and value, up to 30 : `Authorization: Bearer ${{ secrets.Default.token }}`. |
| Body | Sent as JSON when it begins with `{` or `[`, as text otherwise, unless a header `Content-Type` says else. |
| Try again until it answers well | Every 10 seconds, within the time limit of the stage : for a site which starts after a deployment. |

Values of the run go into the address, the headers and the body by their names : `${AM_PIPELINE}`, `${AM_RUN_NUMBER}`, `${AM_RUN_STATE}`, `${AM_FAILED_STAGE}`, `${AM_BRANCH}`, `${AM_COMMIT_SHORT}`, `${AM_COMMIT_MESSAGE}`, `${AM_TRIGGERED_BY}`, `${AM_SERVER}`, and the variables of the pipeline as `${NAME}`. Only the braced form is read : `$set` of a body of MongoDB stays as it is.

The log shows the status of the answer and its first 2,000 letters. Redirects are followed. One request waits 60 seconds at most.

=== "Slack"

    Method `POST`, address `${{ secrets.Default.slackWebhook }}` (an *Incoming Webhook* of Slack, kept in a secret), body :

    ```json
    {"text": "${AM_PIPELINE} #${AM_RUN_NUMBER} : ${AM_RUN_STATE} — ${AM_COMMIT_SHORT} ${AM_COMMIT_MESSAGE}"}
    ```

    Set **Runs when** to **Always** : the chat hears of every run, passed or failed.

=== "Microsoft Teams"

    Method `POST`, the address of a *Workflow* webhook of the channel, body :

    ```json
    {"type": "message", "attachments": [{"contentType": "application/vnd.microsoft.card.adaptive", "content": {"type": "AdaptiveCard", "version": "1.4", "body": [{"type": "TextBlock", "text": "${AM_PIPELINE} #${AM_RUN_NUMBER} : ${AM_RUN_STATE}"}]}}]}
    ```

=== "Discord"

    Method `POST`, the address of a webhook of the channel, body :

    ```json
    {"content": "${AM_PIPELINE} #${AM_RUN_NUMBER} : ${AM_RUN_STATE}"}
    ```

=== "Google Chat"

    Method `POST`, the address of a webhook of the space, body :

    ```json
    {"text": "${AM_PIPELINE} #${AM_RUN_NUMBER} : ${AM_RUN_STATE}"}
    ```

=== "Health check"

    Method `GET`, address `https://shop.example.com/health`, **Try again until it answers well** on, time limit 3 minutes. Put it after the stage which restarts the site : the run passes only once the site answers.

=== "Another service"

    Method `POST`, the deploy hook of Vercel, Netlify, Render or Coolify, no body. Or an API of your own, with a header `Authorization: Bearer ${{ secrets.Default.deployToken }}`.

### Email

Sends an email through [Outgoing Email (SMTP)](/v4/docs/features/outgoing-email.html) of your account : your own mail server, or the one of the root user when it shares it with you. The page says when no email can go out yet.

| Field | |
|---|---|
| To | Addresses separated by commas, up to 20. |
| Subject | One line. Starts as `${AM_PIPELINE} #${AM_RUN_NUMBER} : ${AM_RUN_STATE}`. |
| Message | Your words. Empty : a summary of the run (`Run #12 of Shop failed at the stage Build.`). |

Under the message, the email lists the pipeline, the run, its state, the branch, the commit, what started it and the server. It is green while every stage before it passed, red after a failure. A new Email stage **Runs when** **Always**. Set it to **A stage failed** to hear only of failures.

### Container

Restarts, stops or starts a container of Docker on the server of the run, by its name or its id as `docker ps` shows it.

| Action | |
|---|---|
| Restart | Stops it (10 seconds to end well) and starts it again : it reads the files a stage before copied. |
| Stop | Stops it : 10 seconds to end well, then it is killed. |
| Start | Starts it when it does not run. A container which runs already passes. |

!!! example "Copy, then restart"
    Your app runs in a container `shop-api` with the folder `/srv/shop-api` mounted into it. **Copy files** `dist` to `/srv/shop-api`, then **Container** `shop-api`, **Restart**, then **Call a URL** its health page, trying again until it answers.

### Pull project

The branch of this API Maker project is pulled into the installation, as **Pull** of the Git page does, with its new migration scripts. Turn **Leave the secrets** on to keep the secrets of this installation.

### Script

A script you write, in the language you choose :

| Language | |
|---|---|
| Bash | Commands of bash, in order. The script stops at the first command which fails, and the stage fails : `set -e`, and a pipe fails when a command of it fails. |
| Node.js | JavaScript run by Node.js as a module : `import`, and `await` at its top. An error thrown, or `process.exit(1)`, fails the stage. |
| Bun | TypeScript or JavaScript run by Bun. `Bun.$` runs commands, `Bun.env` holds the variables. |
| Deno | TypeScript or JavaScript run by Deno, which may do everything the stage may. `Deno.Command` runs commands, `Deno.env` holds the variables. |

The file of a Node.js, Bun or Deno script sits in the folder the stage starts in while it runs, so its imports find the packages of the workspace. It is removed after, however the script ends.

| Runs on | |
|---|---|
| This server | On the server of the run, in the workspace : the files of the commit. Its bash, Node.js, Bun or Deno. The script gets no variable of the server itself. |
| Docker image | A new container of the image (`node:22`, `oven/bun:1`, `denoland/deno:debian`, `python:3.13`, `rust:1`…), pulled the first time. The workspace is at `/workspace`, the cache of the pipeline at `/cache`. The container is removed after. |
| Running container | A container which runs already on the server of the run, as `docker exec` does : restart a service, run its migrations. |
| SSH server | An SSH server of the account : the script runs there, with its bash, Node.js, Bun or Deno. |

=== "Bash"

    ```bash
    # A Go service : built in golang:1.24, the binary left in the workspace for a stage « Copy files ».
    go build -o dist/shop-api ./cmd/api
    echo "Built $AM_PIPELINE #$AM_RUN_NUMBER from $AM_COMMIT_SHORT"
    ```

=== "Node.js"

    ```javascript
    // Node.js 18 and later have fetch. The variables are in process.env.
    import { readFileSync } from 'node:fs';

    const pkg = JSON.parse(readFileSync('package.json', 'utf8'));
    const answer = await fetch('https://api.example.com/releases', {
        method: 'POST',
        headers: { 'content-type': 'application/json', authorization: `Bearer ${process.env.RELEASE_TOKEN}` },
        body: JSON.stringify({ name: pkg.name, version: pkg.version, commit: process.env.AM_COMMIT }),
    });
    if (!answer.ok) throw new Error(`The release was refused : ${answer.status}`);
    console.log(`Release ${pkg.version} noted for ${process.env.AM_PIPELINE} #${process.env.AM_RUN_NUMBER}`);
    ```

=== "Bun"

    ```typescript
    // TypeScript, run as it is. Bun.$ runs commands of the shell.
    const files: string[] = await Array.fromAsync(new Bun.Glob('dist/**/*.js').scan('.'));
    const kilobytes = files.reduce((sum, file) => sum + Bun.file(file).size, 0) / 1024;
    console.log(`${files.length} files, ${kilobytes.toFixed(1)} KB`);
    if (kilobytes > 2048) throw new Error('The bundle grew past 2 MB');
    await Bun.$`ls -la dist`;
    ```

=== "Deno"

    ```typescript
    // TypeScript, run as it is. Deno.Command runs programs.
    const files = [...Deno.readDirSync('dist')].filter((file) => file.isFile);
    const kilobytes = files.reduce((sum, file) => sum + Deno.statSync(`dist/${file.name}`).size, 0) / 1024;
    console.log(`${files.length} files, ${kilobytes.toFixed(0)} KB of ${Deno.env.get('AM_PIPELINE')}`);
    if (kilobytes > 5000) Deno.exit(1);   // a failure : the stage fails
    await new Deno.Command('ls', { args: ['-la', 'dist'], stdout: 'inherit' }).output();
    ```

Node.js, Bun or Deno on the server : install them there, or run the stage in a Docker image (`node:22`, `oven/bun:1`, `denoland/deno:debian`). The page says when the server lacks them.

## Variables

Every script gets these variables, then the ones of the pipeline. A Call a URL and an Email name them as `${NAME}`.

| Variable | |
|---|---|
| `AM_RUN_ID`, `AM_RUN_NUMBER` | The run, and its number in the pipeline. |
| `AM_PIPELINE`, `AM_PIPELINE_ID` | The pipeline. |
| `AM_STAGE`, `AM_STAGE_NUMBER` | The stage. |
| `AM_BRANCH`, `AM_COMMIT`, `AM_COMMIT_SHORT`, `AM_COMMIT_MESSAGE` | What the run builds. |
| `AM_TRIGGER`, `AM_TRIGGERED_BY` | What started it : `manual`, `hook`, `commit`, `schedule`, `assistant`, `mcp`, and who. |
| `AM_RUN_STATE` | `passing` while every stage before passed, `failed` after a failure. |
| `AM_FAILED_STAGE` | The name of the first stage which failed, empty when none did. |
| `AM_WORKSPACE`, `AM_CACHE` | The workspace and the cache, on the server or in the container. |
| `AM_SERVER`, `CI` | The server of the run. `CI` is `true`. |

The **variables of the pipeline** are names and values : `NODE_ENV = production`. A value may hold a placeholder of a secret. Names beginning with `AM_` belong to API Maker.

The **cache** stays between the runs of a pipeline : a Build keeps its packages there, and a script may too (`npm ci --cache $AM_CACHE/npm`). **Empty its cache** on the tab Pipelines.

## Secrets

Write a placeholder where the value goes : in a script, a variable, a folder, an address, a header, a body, an email.

```bash
psql "postgresql://app:${{ secrets.Default.db.password }}@db.internal/app" -c 'select 1'
```

`secrets.<secret name>.<path of the value>` : a secret of [Secret Management](/v4/docs/secrets/secrets.html), and a value in its keys (`db.password`, `servers.0.host`). The editor lists the secrets and their values by their names : pick one, then **Insert** it into a script, or **Copy** it and paste it into a field.

- The value is written where the placeholder is, as it is. In Node.js, Bun and Deno, give the secret to a variable of the pipeline and read `process.env.NAME` : safe for any value, quotes and new lines included.
- The value goes into the script the stage runs, never on a command line and never into the environment of a container.
- Every value is replaced by `***` in the log : the value, each of its lines, its Base64 and its form in an address.
- The page never sees a value. Neither do the AI Assistant and MCP.
- A placeholder of a secret which is not there is a warning when you save, and fails the run when it runs.

## SSH servers

Add a machine on the tab **SSH servers** : a name, its host and port, a user, and the secret which holds its private key (or its password). Only the name of the secret is kept here.

1. Put the private key in a secret on **Secret Management**, for example `deployKey` of `Default`. Its public key goes into `~/.ssh/authorized_keys` of the user on the machine.
2. Add the SSH server, choose that secret and its value.
3. Press **Test the connection**. The first connection learns the key of the host. Every connection after checks it. **Forget the key of the host** only when you know why it changed.

## What starts a pipeline

| Start | |
|---|---|
| The Run button | On the tab Pipelines, with its branch or another one. Always. |
| A push on your Git host | A [deployment hook](#deployment-hooks) which runs the pipeline. |
| A new commit | The branch is looked at every 1, 5, 15, 30 or 60 minutes. No webhook to set up. |
| A schedule | A cron expression in a time zone : `0 2 * * *` is every day at 2:00, `*/15 * * * *` every 15 minutes. At most once a minute. |
| The AI Assistant and MCP | When you ask them. They read how its runs went. |

One run of a pipeline goes at a time. A start while a run goes waits in the queue ; a later start takes the place of the one which waits, so the newest commit wins.

!!! info "How light the look for a new commit is"
    One server of the installation asks the Git host for the heads of its branches — the request `git ls-remote` makes. It is one HTTPS request of a few kilobytes : no file is downloaded, nothing is cloned. Every minute, that is 1,440 small requests a day. A run starts only when the head of the branch moved. The first look only notes where the branch is.

## Deployment hooks

A deployment hook is an address of your server which a Git host calls on a push, or another CI calls when it is done. They moved here from the Git page : open the tab **Deployment hooks**. Each hook does one thing :

| Does | |
|---|---|
| Pulls this project | The branch of the account (or the one the address names) is pulled, as before. Hooks made before keep working, at the same address. |
| Runs a pipeline | A push of the branch the pipeline follows starts a run. A push of another branch, a tag or a ping does nothing, and says so. The pipeline must be on. |

The dialog of a hook says, for each Git host, where its webhook is set and what goes in each of its fields. The secret goes in the field of the host, never in the address :

| Host | Where | How it proves the secret |
|---|---|---|
| GitHub | Settings → Webhooks → Add webhook. Content type `application/json`, event *Just the push event*. | The HMAC SHA-256 of the body, with the secret of the hook. |
| GitLab | Settings → Webhooks. Trigger *Push events*. | The **Secret token** of the webhook. |
| Bitbucket | Repository settings → Webhooks. Trigger *Repository push*. | The HMAC SHA-256 of the body. |
| Gitea, Forgejo, Gogs | Settings → Webhooks → Add webhook → Gitea. Content type `POST` `application/json`. | The HMAC SHA-256 of the body. |
| Azure DevOps | Project settings → Service hooks → Web Hooks, *Code pushed*. | Basic authentication : the secret as the password. |
| Any other caller | Another CI, a script. | `&secret=…` in the address, or the header `X-AM-Secret`. |

```text
POST /api/sites/deploy/<account path>/<hook URL>?token=<access token>
GET  /api/sites/deploy/<account path>/<hook URL>?token=<access token>&secret=<secret>[&branch=main]
```

!!! example "A step of another CI"
    The last step of a job of GitHub Actions, GitLab CI or Jenkins starts a pipeline of API Maker once the tests passed :

    ```bash
    curl -fsS -X POST \
      -H "X-AM-Secret: $AM_HOOK_SECRET" \
      "https://api.example.com/api/sites/deploy/acme/release_hook?token=$AM_HOOK_TOKEN"
    ```

Allowed addresses, and the recent callers, are on the dialog of the hook as before.

## Runs

The tab **Runs** lists the runs of every pipeline, by pipeline and by state. A run opens on its page : who started it, the commit it builds, its stages with their times, and its log, live while it runs. Show the log of one stage, copy it, approve or reject the stage which waits, **Stop** a run which goes, **Run again** one which ended.

A run whose server stopped is ended by another server after two minutes. A run queued for a server which does not answer for ten minutes fails ; one queued for the first server goes to the first server of the moment.

## AI Assistant and MCP

The AI Assistant and AI apps connected to the [AI MCP Server](/v4/docs/features/ai-mcp-server.html) have three actions :

| Action | |
|---|---|
| `list_pipelines` | The pipelines : names, the kind of each stage, whether the AI may start them, their last run. Never a script, a variable or a secret. |
| `run_pipeline` | Starts a pipeline which lets the AI start it : setting **The AI Assistant and MCP** of the pipeline. A person approves the action as the mode of the assistant says. |
| `get_pipeline_run` | How a run goes : its state, each stage, why it failed, the last lines of its log with the secrets masked. |

Ask in your words : *« Deploy the shop from the branch release »*, *« Why did the last run of Website fail ? »*. The AI never changes a pipeline and never approves a stage.

## Examples

### A website, nothing written

| # | Stage | Fields |
|---|---|---|
| 1 | Build | npm, Docker image `node:22`, scripts `test, build` |
| 2 | Copy files | `dist` to **Every server**, `/srv/sites/shop`, replace the folder |
| 3 | Call a URL | `POST ${{ secrets.Default.slackWebhook }}`, body `{"text": "${AM_PIPELINE} #${AM_RUN_NUMBER} : ${AM_RUN_STATE}"}`, runs **Always** |

Starts : a push on GitHub through a deployment hook, or a new commit of `main` every minute.

### An app in Docker, checked after its restart

| # | Stage | Fields |
|---|---|---|
| 1 | Build | pnpm, Docker image `node:22`, folder `api`, scripts `build` |
| 2 | Copy files | `api/dist` to **A server** (the one of the run), `/srv/shop-api/dist` |
| 3 | Container | `shop-api`, **Restart** |
| 4 | Call a URL | `GET https://api.shop.example.com/health`, try again until it answers well, 3 minutes |
| 5 | Email | `ops@example.com`, runs when **A stage failed** |

### Deploy over SSH, with an approval and a roll back

| # | Stage | Fields |
|---|---|---|
| 1 | Build | npm, Docker image `node:22`, scripts `build` |
| 2 | Copy files | `dist` to the SSH server `Web server`, `/var/www/app` |
| 3 | Script | bash on `Web server`, waits for an approval : `sudo systemctl reload nginx` |
| 4 | Script | bash on `Web server`, runs when **A stage failed** : `sudo systemctl restart app` |

### A backup every night

| # | Stage | Fields |
|---|---|---|
| 1 | Script | bash in the Docker image `postgres:16` : `pg_dump "$DATABASE_URL" | gzip > backup.sql.gz` |
| 2 | Copy files | `backup.sql.gz` to the SSH server `Backups`, `/srv/backups/shop`, replace off |
| 3 | Email | `ops@example.com`, runs when **A stage failed** |

Variable `DATABASE_URL = ${{ secrets.Default.databaseUrl }}`. Starts : a schedule `0 2 * * *` in your time zone.

### Two apps of one repository

A repository with `web` and `admin`. Two **Build** stages, folders `web` and `admin`, then two **Copy files**, `web/dist` and `admin/dist`, to two folders.

## When a run fails

| The log says | Do |
|---|---|
| `Node.js is not here : build in a Docker image (node:22), or install Node.js.` | Choose **Docker image** for the stage, or install Node.js on the server. |
| `npm ci` : *package-lock.json and package.json are not in sync* | Run `npm install` on your computer and commit `package-lock.json`. |
| `Missing script: "build"` | The scripts of the Build are names of `package.json` : look at its `scripts`. |
| `No container named shop-api is on this server.` | The container runs on another server : choose that server for the pipeline, or check its name with `docker ps`. |
| `The answer was 401 Unauthorized` | The header or the token of the Call a URL : check the secret it names. |
| `No email goes out : …` | Set up [Outgoing Email (SMTP)](/v4/docs/features/outgoing-email.html), then send its test mail. |
| `there is no active secret named …` or `the secret … has no value at …` | Add the secret, or its value, on Secret Management, or fix the placeholder. |
| `ssh could not connect to … : read its words above` | Test the connection on the tab SSH servers : host, port, user, key, the key of the host. |

## Related

- [Git integration](/v4/docs/Git/git.html) · [Secrets](/v4/docs/secrets/secrets.html) · [Outgoing Email](/v4/docs/features/outgoing-email.html) · [Deploy API Maker](/v4/docs/features/deploy-api-maker.html) · [Built-in web server](/v4/docs/features/built-in-web-server.html) · [AI MCP Server](/v4/docs/features/ai-mcp-server.html)
{% endraw %}
