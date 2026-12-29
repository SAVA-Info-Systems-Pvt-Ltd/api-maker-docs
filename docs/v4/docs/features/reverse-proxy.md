---
title: "Reverse Proxy: Domains and HTTPS"
description: "Set up every Caddyfile rule in API Maker's built-in web server: conditions, redirects, rewrites, headers, error pages, compression."
keywords: reverse proxy, caddy ui, caddyfile to json, caddy admin panel, Caddyfile, Caddy, import Caddyfile, redirects, rewrites, headers, matchers, error pages, compression, gzip, zstd, brotli, basic auth, static sites, HTTPS, certificates, API Maker
---

# Reverse Proxy

The page **Reverse Proxy** sets up the sites that the [built-in web server](/v4/docs/features/built-in-web-server.html)
serves next to API Maker : other programs behind it, folders of files, redirects. It does what a Caddyfile does.

!!! info "Part of API Maker Enterprise"
    This page is about [API Maker Enterprise](/v4/docs/enterprise/index.html), which you get on AWS, Google Cloud and Azure Marketplace.

!!! abstract "In short"
    - Root user only : **Settings → Reverse Proxy**. Launchpad edits the same files.
    - Paste a Caddyfile : API Maker turns it into sites, with a note for each line that has no equal.
    - Conditions, redirects, rewrites, header rules, error pages, compression, passwords, shared rule sets.
    - Rules are compiled once, when the settings load. A site without them runs the same code as before.
    - Every site and the web server settings as one JSON file : export, import, and an API for programs. See
      [Reverse Proxy settings as JSON](/v4/docs/features/reverse-proxy-json.html).

## Open the page

- Log in as the **root user**. Open **Settings**, then the tile **Reverse Proxy**. The header menu has it too.
- Other users do not see it. Its routes and its server operations refuse every user but the root user.
- With several servers, pick one at the top : each server has its own folder of settings.
- Settings that Launchpad keeps show read only, with a **Take over** button, as on the Web Server page.

The page has two grids :

- **Sites** : each site, the addresses it answers on, what it does, its rules, and a switch to turn it on or off. A
  site with a problem shows it below its row.
- **Shared rule sets** : rules that several sites import (Caddy's snippets), and the sites that use them.

**Add a site** starts from an example : an app on this server, a website of files, and more. **Import a Caddyfile**
reads a Caddyfile. **Check** asks the server whether it can apply the sites : it writes nothing. **Save and apply**
writes the files, and the server applies them within two seconds.

## A first site, from a Caddyfile { #first-site }

**1. Paste the Caddyfile you have.** This one has a shop behind a proxy and a folder of docs, with rules both share :

```text title="Caddyfile" linenums="1"
{
    email ops@example.com
}

(common) {
    encode zstd gzip
    header -Server
}

shop.example.com {
    import common
    redir /video /videos permanent
    @pictures path *.webp *.svg
    header @pictures Cache-Control "public, max-age=2592000"
    reverse_proxy 127.0.0.1:3000 {
        health_uri /health
    }
    handle_errors {
        respond "Back in a moment" 503
    }
}

docs.example.com {
    import common
    root * /srv/docs
    try_files {path} {path}.html =404
    file_server
    tls {
        dns cloudflare {env.CF_TOKEN}
    }
}
```

**2. Click Read it.** Each block becomes a file. What API Maker does another way is a note with its line :

--8<-- "docs/v4/common/screens/proxy-caddyfile.html"

**3. Look at a site**, then **Save and apply** :

--8<-- "docs/v4/common/screens/proxy-site.html"

**4. Ask it.** We sent these requests to the shop :

| Request | Answer | The rule |
|---|---|---|
| `GET /desk` | `200`, the page of the shop. No header `Server` | The proxy, and the shared rule set |
| The same, with `Accept-Encoding: gzip` | `200`, `Content-Encoding: gzip` : 132 bytes in place of 1,994 | `encode` |
| `GET /video` | `301`, `Location: /videos` | `redir` |
| `GET /logo.svg` | `200`, `Cache-Control: public, max-age=2592000` | `header @pictures` |
| `GET /desk` while the shop is off | `503`, `Back in a moment` | `handle_errors` |

## The editor of a site

| Tab | What it sets |
|---|---|
| General | name, type, domains or port, how port 80 answers, the folder, the targets |
| Routes | paths to folders, programs, redirects, fixed answers (sites of routes) |
| Conditions | named conditions that the other rules use |
| Redirects | old paths to new addresses |
| Rewrites | the path changed inside the server |
| Headers | headers of the answers, under a condition |
| Error pages | what an error answers with |
| Security | allow and deny lists, passwords, the largest body |
| Speed and log | compression, timeouts, health checks of the targets, the access log |
| File | the file of the site, as JSON |
| Test a request | what the rules do with one request, step by step |

**Check** says every problem in simple words, with the file and the place of the rule.

## Sites

One site, one file : `sites/<slug>.json` in the folder of the built-in web server.

| Type | What it serves |
|---|---|
| `proxy` | other programs (`http://127.0.0.1:3000`), with health checks and web sockets |
| `static` | the files of a folder, single page apps too |
| `ssr` | an SSR website of API Maker |
| `redirect` | every request to another address |
| `routes` | routes of your own |
| `snippet` | a shared rule set : never served, imported by sites |

A site has domains (HTTPS, certificates from Let's Encrypt) or a port of its own (plain HTTP).

### How port 80 answers (`http`)

| `http` | In a Caddyfile | Port 80 |
|---|---|---|
| `redirect` (the default) | `a.example.com` | sends to HTTPS (308) |
| `serve` | `http://a.example.com, https://a.example.com` | serves the site too |
| `only` | `http://a.example.com` | serves the site ; no HTTPS, no certificate |

## Conditions

A condition says which requests a rule takes. Name it once in `matchers`, then use its name in `match`. A rule can also
have a condition of its own, in `when`.

Every field given must hold. A field with several values holds when one of them does.

| Field | Holds when |
|---|---|
| `path` | the path is `/a` exactly ; `/a*` starts with `/a` ; `*.html` ends with `.html` ; `/a/*/b` (`*` is one part) |
| `method` | the method is one of these (`GET`, `POST`) |
| `host` | the name asked for (`a.example.com`, `*.example.com`) |
| `header` | the header has one of these values (`*text/html*` holds it). No value : the header is there. `!Name` : it is not |
| `query` | the parameter of the query has one of these values (`*` : any value) |
| `remoteIp` | the address of the client is one of these (networks too : `10.0.0.0/8`) |
| `pathRegexp` | the path matches the regular expression. Its groups are `{re.1}`, `{re.2}`... |
| `headerRegexp` | the header matches the regular expression |
| `protocol` | `http` or `https` |
| `file` | a file of the folder is there (`tryFiles`, placeholders allowed). One ending with `/` must be a folder |
| `not` | the condition in it does not hold |

```json5
{
  "matchers": {
    "pages": { "path": ["*.html", "/"] },
    "wantsMarkdown": { "header": { "Accept": ["*text/markdown*"] } },
    "hasIndex": { "file": { "tryFiles": ["{path}/index.html"] }, "not": { "path": ["*/"] } }
  }
}
```

Paths are compared decoded and in any case. Regular expressions run in linear time, with a limit of size.

## Redirects

```json5
{
  "redirects": [
    { "from": "/video", "to": "/videos", "status": 301 },
    { "from": "/old/*", "to": "/new/{rest}" },
    { "from": "/shop", "to": "https://shop.example.com{uri}", "status": 302 }
  ]
}
```

- `from` : a path, exactly. Ending with `*` : every path below it ; `{rest}` is what follows.
- `to` : a path or an address. `status` : 301 (the default), 302, 303, 307 or 308.
- Exact paths are found in one lookup, however many there are.
- Redirects run before the password of the site, as `redir` does in Caddy.

## Rewrites

A rewrite changes the path inside the server. The browser sees nothing. Each rewrite has one of these :

| Key | What it does | Caddyfile |
|---|---|---|
| `to` | the new path (`{path}/index.html`, `/index.html?x=1`) | `rewrite` |
| `regex` + `replace` | `^(.+)\.html$` and `$1.md` | `uri path_regexp` |
| `stripPrefix` | takes a part from the start of the path | `uri strip_prefix` |
| `tryFiles` | the first one there in the folder (`{path}`, `{path}/`, `/index.html`) ; `=404` at the end answers 404 | `try_files` |

`ifExists` : `to` and `regex` apply only when the new path is a file of the folder (or a folder, for a path that ends
with `/`).

```json5
{
  "rewrites": [
    { "match": "hasIndex", "to": "{path}/index.html" },
    { "match": "wantsMarkdown", "regex": "^(.+)\\.html$", "replace": "$1.md", "ifExists": true },
    { "tryFiles": ["{path}", "{path}/", "/index.html"] }
  ]
}
```

A rewrite always stays a path of the site : it starts with `/`, and `..` is refused.

## Header rules

```json5
{
  "headerRules": [
    { "match": "pages", "set": { "Cache-Control": "no-cache" } },
    { "add": { "Vary": "Accept" } },
    { "remove": ["Server"] },
    { "default": { "X-Frame-Options": "DENY" } }
  ]
}
```

- `set` takes the place of the header. `add` adds one next to it. `remove` takes it away. `default` sets it only when the
  answer has none.
- They run in their order : for the same header, the later rule wins, as in Caddy.
- Their conditions read the request as it came, before any rewrite. Caddy does the same : a clean URL (`/about`) is no
  `*.html` for them.
- A value that would hold a line break is dropped.

## Error pages

```json5
{
  "errors": [
    { "status": [404], "page": "/404.html" },
    { "status": ["5xx"], "respond": { "status": 503, "body": "Back in a moment" } },
    { "status": [410], "redirect": { "to": "/", "status": 302 } }
  ]
}
```

- `status` : `404`, `4xx`, `5xx`. Empty : every error.
- One of `page` (a file of the folder, sent with the status of the error), `respond` or `redirect`.
- They take the errors of this server : no route, no file, no target that answers. The errors of a target take them only
  with `fromTargets: true`.

## Compression

```json5
{ "encode": ["zstd", "gzip"] }
```

- `zstd`, `br` and `gzip`, in your order of preference. The first one the browser accepts is used.
- Answers are compressed while they are sent. A long answer, or server-sent events, keep flowing.
- Never for ranges, `HEAD`, 204 and 304, `Cache-Control: no-transform`, answers already compressed, or answers shorter
  than 512 bytes.
- Static sites keep their own compressed copies (`.br`, `.gz`) : nothing is compressed twice.

## A site of files

| Key | What it does |
|---|---|
| `root` | the folder |
| `spa` | a single page app : an unknown path answers `index.html` |
| `listing` | a folder without an index lists its files |
| `index` | the files a folder answers with, the first one there (default `index.html`) |
| `canonical` | `false` : `/docs` answers the index at once, without first sending the browser to `/docs/` |

A site of files never serves a file outside its folder, follows no link out of it, and hides dotfiles.

## A reverse proxy

| Key | What it does |
|---|---|
| `targets` | the programs (`http://127.0.0.1:3000`, `https://10.0.0.5`) |
| `policy` | `least_conn`, `round_robin`, `ip_hash`, `first`, `random` |
| `hostHeader` | the `Host` sent : `client`, `target`, or a text. Empty : as before |
| `requestHeaders` | headers of the requests sent on (`set`, `add`, `remove`, placeholders allowed) |
| `forwarded` | `X-Forwarded-*` of the client : `append` (the default), `replace` (dropped), `trusted` (kept from `trustedProxies` only) |
| `dialTimeoutSeconds` | how long a connection to a target may take (default 5) |
| `responseTimeoutSeconds` | how long a target may take to start its answer (default : no limit) |
| `tryForSeconds` | how long a request tries the other targets (default 5) |
| `healthPath`, `healthEverySeconds` | the check of the targets (default : `/ping` every 10 seconds) |
| `targetTls` | `https` targets : `serverName`, `trustedRoots` (PEM), `skipVerify` |

`skipVerify` is refused for a target on the internet : only a target on this machine or on a private network can skip
the check of its certificate.

```json5
{
  "name": "Shop",
  "type": "proxy",
  "domains": ["shop.example.com"],
  "targets": ["http://127.0.0.1:3000"],
  "hostHeader": "client",
  "forwarded": "replace",
  "requestHeaders": { "set": { "X-Real-IP": "{remote_host}" } },
  "encode": ["zstd", "gzip"]
}
```

Web sockets go through by themselves.

## Security

| Key | What it does |
|---|---|
| `allowFrom` | only these addresses or networks are answered |
| `denyFrom` | these addresses or networks get 403 |
| `basicAuth` | users and their bcrypt hashes : a request needs one |
| `maxBodyMb` | the largest body of a request ; a larger one gets 413 |
| `accessLog` | `{ "off": true }`, or `{ "file": "/var/log/sites/shop.log" }` : the lines of this site in a file of its own |

- Type the password on the page : the server makes its bcrypt hash. The password is never kept.
- The file of a log is a full path. It can not be a file of the system, of API Maker or of secrets. `/var/log` is fine.
- Every rule is checked before a file is written. A file with a problem changes nothing : the settings that run go on.

## Shared rule sets

A site of the type `snippet` is never served. Sites take its rules with `import`.

```json5
// sites/cache-pages.json
{ "name": "Cache of pages", "type": "snippet",
  "headerRules": [{ "set": { "Cache-Control": "public, max-age=3600" } }], "encode": ["gzip"] }

// sites/docs.json
{ "name": "Docs", "type": "static", "domains": ["docs.example.com"], "root": "/srv/docs",
  "import": ["cache-pages"] }
```

- Lists of rules : the rule set's first, then the site's own.
- Named conditions, users, headers : the site's own win.
- One value (the folder, compression, limits) : the site's own when it sets one.
- A rule set can import rule sets, 4 deep. A loop is a problem of the site.

They are put together when the settings load : a request never looks a rule set up.

## Placeholders

Texts of `to`, `set`, `add` and `requestHeaders` can hold placeholders :

| Placeholder | Is |
|---|---|
| `{path}`, `{uri}`, `{query}` | the path, the path with its query, the query |
| `{host}`, `{hostport}`, `{port}`, `{scheme}`, `{method}` | of the request |
| `{remote_host}`, `{remote}`, `{remote_port}` | the address of the client |
| `{dir}`, `{file}` | the folder and the file of the path |
| `{orig_path}`, `{orig_uri}` | the path before the rewrites |
| `{rest}` | what follows the `*` of a redirect or a route |
| `{header.Name}`, `{query.name}`, `{cookie.name}`, `{labels.0}` | a header, a parameter, a cookie, a part of the name |
| `{re.1}` | a group of `pathRegexp` |
| `{upstream_hostport}` | the target that answers (proxy) |
| `{err.status_code}`, `{err.status_text}` | the error (error pages) |

Caddy's long names work too : `{http.request.uri.path}` is `{path}`. `\{` writes a brace.

## Import a Caddyfile

- **The panel** : **Import a Caddyfile**, paste it, then **Read it**. Read the notes, tick the files you want, then add
  them. Nothing is applied before **Save and apply**.
- **Launchpad** : the button **Caddyfile** of the Sites of a server that uses API Maker (built in).
- **On the server** :

```bash
api_maker_be edge caddyfile --file=/etc/caddy/Caddyfile
api_maker_be edge caddyfile --file=/etc/caddy/Caddyfile --json
```

It writes nothing. It prints the files and the notes. `{$NAME}` takes the variable of the environment on the server ;
the panel fills none.

It knows :

- site addresses, `http://` and `https://`, ports, several names ;
- `reverse_proxy` with `to`, `lb_policy`, `lb_try_duration`, `health_uri`, `health_interval`, `header_up`,
  `header_down`, `trusted_proxies`, and `transport http` (`tls`, `tls_server_name`, `tls_trusted_ca_certs`,
  `tls_insecure_skip_verify`, `dial_timeout`, `response_header_timeout`) ;
- `root`, `file_server` (`browse`, `index`, `disable_canonical_uris`), `encode`, `header`, `redir`, `rewrite`, `uri`,
  `try_files`, `respond`, `error`, `abort`, `handle`, `handle_path`, `route`, `handle_errors`, `basic_auth`,
  `request_body`, `log`, `skip_log`, `tls` ;
- named matchers : `path`, `method`, `host`, `header`, `header_regexp`, `path_regexp`, `query`, `remote_ip`,
  `client_ip`, `protocol`, `file`, `not` ;
- snippets and `import` ;
- the global options `email`, `log` and `admin`.

A line with no equal gets a note and is left out : expression matchers (CEL), `invoke`, the DNS challenge, plugins.
The directives run in Caddy's order, so the sites behave as with Caddy.

## Test a request

The tab **Test a request** of a site : give a method, a path, headers, an address. The server says what each rule does,
step by step, and what the answer would be. Nothing is sent to a target.

## Order of the work on a request

1. Allow and deny lists.
2. Header rules : their conditions read the request as it came.
3. Redirects.
4. The password of the site.
5. Rewrites, in their order.
6. The site : files, the proxy, the redirect, or the first route that takes the request.
7. Error pages.
8. Headers, compression, HSTS, the access log.

## Speed

- Everything is compiled once, when the settings load : paths into exact, prefix and suffix tests, regular expressions,
  header names, placeholders, redirects into one table.
- A site without the new rules runs the same code as before : nothing more per request.
- With rules, a request allocates only what its conditions need. A file condition is one `stat`.
- Compression streams, and is never done twice.

## As JSON, and from a program

The tab **JSON** shows every site and the web server settings as one JSON file : download it, open one, change it,
apply it. A program does the same with a token of the tab **API access**. See
[Reverse Proxy settings as JSON](/v4/docs/features/reverse-proxy-json.html).

## Launchpad

Launchpad and the panel write the same files. In Launchpad, the **Sites** of a server that uses API Maker (built in) :

- **Own file** takes every key of this page, checked by the same schema. Its examples include a website with clean
  URLs and caching, old pages to new ones, an app with web sockets behind a proxy, a shared rule set, and Markdown for
  AI assistants.
- **Caddyfile** converts a Caddyfile on the server, with its notes.
- **From the server** takes the sites made in the panel into Launchpad, so the next deployment keeps them.
- A site with `http: "only"` opens port 80 only. A rule set opens no port.
