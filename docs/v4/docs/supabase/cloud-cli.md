---
title: Deploy to API Maker Cloud From the Command Line
description: "Deploy to API Maker Cloud from a terminal: sign in with a code, deploy a folder without Git, build on your computer, and deploy from GitHub Actions with a token."
keywords: api maker cloud cli, deploy from command line, deploy supabase project cli, github actions deploy, prebuilt deploy, api-maker cloud
---

# The command line of the cloud

Deploys the folder you are in, without Git and without a browser. It needs Node.js 22 or newer and nothing else : npm fetches the command.

!!! abstract "In short"
    ```sh
    npx {{ am.cloud_cli }} cloud login      # once : a page of the cloud asks whether it is you
    npx {{ am.cloud_cli }} cloud deploy     # sends the folder, and shows the run until it is over
    ```

!!! tip "Shorter"
    With the client or the engine of API Maker Enterprise in your project, `npx api-maker cloud deploy` is the same.

## Sign in { #login }

`cloud login` shows a code and the address of a page. Compare the code there, and type your password on that page : never in the terminal. What the command line gets may deploy and look, nothing else. It is kept in `~/.api-maker/cloud.json`, which only you can read.

`cloud who` says who is signed in, and which projects there are. `cloud logout` takes it back. The page [/command-line]({{ am.cloud }}/command-line) lists every computer which is signed in.

## Deploy { #deploy }

```sh
npx {{ am.cloud_cli }} cloud deploy
npx {{ am.cloud_cli }} cloud deploy --environment="Shop, staging"
npx {{ am.cloud_cli }} cloud deploy --anew        # builds everything, also what did not change
npx {{ am.cloud_cli }} cloud deploy --no-wait     # does not wait for the end
npx {{ am.cloud_cli }} cloud deploy --json        # one line of JSON at the end, for scripts
```

It sends the files Git knows or would take. `node_modules`, builds and everything in `.gitignore` stay here. **A `.env` with your values is never sent**, and it says so.

The environment is asked once, and remembered for this folder. The command ends with `0` when everything is online, `1` when the deployment stopped, and `2` when it was called in a wrong way.

## Build here { #prebuilt }

```sh
npx {{ am.cloud_cli }} cloud deploy --prebuilt                    # builds each program here, and sends the result
npx {{ am.cloud_cli }} cloud deploy --prebuilt --env-file=.env.production
npx {{ am.cloud_cli }} cloud deploy --prebuilt=dist               # these files go online as they are
npx {{ am.cloud_cli }} cloud deploy --prebuilt=web:dist,admin:apps/admin/dist
```

For a server which is too small for the build, or a build which needs something of your machine. The public addresses and keys of the project are given to the build, so the pages talk to the right API. Pages and programs of Node.js can be built here. A `Dockerfile` can not.

## From a pipeline { #pipelines }

Make a token under **Secrets**, **Tokens for pipelines**. It deploys this one project, and nothing else.

{% raw %}
```yaml
# .github/workflows/deploy.yml
on: { push: { branches: [main] } }
jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v5
      - run: npx @sava-info-systems/api-maker-engine cloud deploy
        env:
          API_MAKER_CLOUD_TOKEN: ${{ secrets.API_MAKER_CLOUD_TOKEN }}
```
{% endraw %}

| Variable | |
|---|---|
| `API_MAKER_CLOUD_TOKEN` | The token. It comes before the one of `cloud login` |
| `API_MAKER_CLOUD_ENVIRONMENT` | Name or id of the environment, when a token is for several |
| `API_MAKER_HOME` | Another folder than `~/.api-maker` |

!!! tip "You do not need a pipeline for pushes"
    With [the GitHub button or a webhook](cloud.md#pushes) a push deploys by itself. A pipeline is for what has to happen before it.

## Look at a project first { #check }

```sh
npx {{ am.cloud_cli }} supabase check             # what a server of your own means for this project, from its files alone
npx {{ am.cloud_cli }} supabase check --strict    # fails when something does not work there
npx {{ am.cloud_cli }} supabase check -o json
```

It needs no account and sends nothing.
