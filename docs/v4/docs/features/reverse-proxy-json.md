---
title: Reverse Proxy settings as JSON
description: "Export every site and web server setting of a server as one JSON file, change it, and import it on any server. All or nothing."
keywords: reverse proxy, JSON, export, import, API, token, PATCH, JSON Merge Patch, settings, sites, edge.json, Launchpad, built-in web server, API Maker
---

# Reverse Proxy settings as JSON

Every site of a server and the settings of its web server fit in **one JSON file**. Download it, change it, and import
it on the same server or on another one. A program can do the same with the API of the reverse proxy.

!!! info "Part of API Maker Enterprise"
    This page is about [API Maker Enterprise](/v4/docs/enterprise/index.html), which you get on AWS, Google Cloud and Azure Marketplace.

!!! abstract "In short"
    - Page **Reverse Proxy**, tab **JSON** : the settings in an editor that checks them while you type. Download them,
      open a file, change them, then **Save and apply**.
    - An import is **all or nothing**. The server checks it the way it reads its files. When something is wrong,
      nothing changes. When the server can not run the new settings, it puts its files back as they were.
    - A program uses the **API** with a token of its own : tab **API access**.
    - **Launchpad** imports and exports the same file : Sites of a server, button **JSON**.

## The file

```json
{
  "kind": "api-maker-reverse-proxy",
  "version": 1,
  "about": { "server": "server-1", "exportedAt": "2026-12-10T10:00:00Z", "apiMaker": "4.8.0" },
  "edge": {
    "enabled": true,
    "apiMaker": { "mode": "domains", "adminDomain": "admin.example.com", "apiDomain": "api.example.com", "wsDomain": "api.example.com" },
    "tls": { "email": "ops@example.com" }
  },
  "sites": {
    "shop": {
      "name": "Shop",
      "type": "proxy",
      "domains": ["shop.example.com"],
      "targets": ["http://127.0.0.1:3000"],
      "encode": ["zstd", "gzip"]
    },
    "docs": {
      "name": "Docs",
      "type": "static",
      "domains": ["docs.example.com"],
      "root": "/srv/docs",
      "import": ["cache-pages"],
      "redirects": [{ "from": "/old", "to": "/new" }]
    },
    "cache-pages": {
      "name": "Cache of pages",
      "type": "snippet",
      "headerRules": [{ "set": { "Cache-Control": "public, max-age=3600" } }]
    }
  }
}
```

## Its keys

| Key | Needed | What it is |
|---|---|---|
| `kind` | yes | Always `"api-maker-reverse-proxy"`. It says what the file is : a wrong file is refused. |
| `version` | yes | Always `1` : the version of the shape of the file. |
| `about` | no | Where and when the file was exported. An import never reads it. |
| `edge` | no | The settings of the web server : what `edge.json` holds. Left out : they stay as they are. |
| `sites` | no | Every site, by its name. Left out : the sites stay as they are. |

### sites

- The name of a site is the name of its file : `"shop"` is `sites/shop.json`. Small letters, digits, `-` and `_`,
  starting with a letter or a digit, 64 letters at the most.
- Each site is what its file holds : its type, its domains or its port, and its rules. Every key is on the page
  [Reverse Proxy](/v4/docs/features/reverse-proxy.html).
- With `sites`, the sites of the server become **exactly** these : a site left out is removed. `"sites": {}` removes
  every site.
- A shared rule set is a site of the type `snippet`.
- `"disabled": true` keeps a site, without serving it.

### edge

The settings of the [built-in web server](/v4/docs/features/built-in-web-server.html), as `edge.json` holds them :

| Key | What it is |
|---|---|
| `enabled` | The built-in web server runs only when this is `true`. |
| `apiMaker` | How API Maker is reached : `mode` (`off`, `ip`, `domains`, `oneDomain`), its domains, the gateway. |
| `ports` | The ports of HTTP and HTTPS (80 and 443). |
| `tls` | Certificates : the email for the authorities, your own certificates, HSTS. |
| `http2` | Where HTTP/2 is offered. |
| `acceptProxyProtocolFrom` | The load balancers whose connections start with a PROXY protocol header. |
| `accessLog` | The access log of the sites. |
| `limits` | Limits of the connections. |

!!! warning "Careful with edge"
    `edge` decides how the admin panel itself is reached. A wrong domain there can make the admin panel unreachable.
    The page asks before it applies a change of `edge`. Leave `edge` out of a file when you only change sites.

`revision` and `managedBy` are never exported : API Maker sets them when it writes the files.

## What an import does

1. **It reads the file.** A wrong `kind`, an unknown key, a bad name of a site : refused.
2. **It checks the settings** the way the server reads its files : every rule, every site, the ports and domains that
   clash. Each problem says its place in the file : `sites.shop.routes[0].path : starts with /`.
3. **When something is wrong, nothing changes.** The settings that run go on.
4. **It writes the files.** A file whose settings do not change keeps its text, comments included.
5. **The server applies them** within seconds. The answer comes once the server runs them.
6. **When the server can not run them, it puts its files back** as they were, and says why.

A server whose settings Launchpad keeps refuses an import until you take them over (page Reverse Proxy, **Take over**).

### Only if nobody changed them since

An export gives the **checksum** of the settings. Send it back with an import : when the settings changed meanwhile,
the import is refused (409), and nothing is written. The tab JSON does it for you when you edit the settings of the
server. A file you open replaces the settings as it is.

### Change some settings only

A **merge** changes only what the file says. It follows JSON Merge Patch (RFC 7386) :

- a key given takes its new value ;
- an object given is merged into the one there ;
- `null` removes a key, or a site.

```json
{
  "kind": "api-maker-reverse-proxy",
  "version": 1,
  "sites": {
    "shop": { "disabled": true },
    "old-blog": null
  }
}
```

This turns the site `shop` off, removes the site `old-blog`, and leaves everything else as it is. The API merges with
`PATCH`.

## In the admin panel

<ol class="am-steps">
<li><strong>Open the tab JSON</strong> Page <b>Reverse Proxy</b>, tab <b>JSON</b>. The settings of the server chosen show in the editor. It checks them while you type, and offers the keys.</li>
<li><strong>Change them, or open a file</strong> <b>Open a file</b> puts the settings of a file in the editor, and checks them at once. Nothing is applied yet.</li>
<li><strong>Check</strong> The server says what would change : the sites added, changed and removed. Or what is wrong, with its place.</li>
<li><strong>Save and apply</strong> The page asks first when sites go away or <code>edge</code> changes. The answer comes once the server runs the new settings.</li>
</ol>

**Download** saves what the editor shows. The file holds the bcrypt hashes of the passwords of your sites : keep it
private.

## The API

A program (a deployment, a script) reads and changes the settings with a token of its own. The API is **off** until
you make a token.

### Make a token

Page **Reverse Proxy**, tab **API access**, **Make a token** :

| Choice | What it means |
|---|---|
| Name | What uses it : you find it again in the list of calls. |
| It may | **Read**, or **Read and change**. A token that reads can also check a file (`dryRun`). |
| It ends after | 30 days, 90 days, 180 days or 1 year. |
| Allowed from | Addresses or networks it works from (`203.0.113.10`, `10.0.0.0/8`). Empty : every address. |

--8<-- "docs/v4/common/screens/proxy-token.html"

The token is shown **once**. API Maker keeps only its SHA-256 hash : nobody can read it again, not even the root user.
Remove a token on the same tab : programs that use it are refused at once.

### The routes

| Route | What it does | Token |
|---|---|---|
| `GET /api/sites/reverse-proxy/servers` | The servers of the installation : their `id` and `name`. | read |
| `GET /api/sites/reverse-proxy/settings` | The settings of a server, with their checksum. | read |
| `PUT /api/sites/reverse-proxy/settings` | Replaces the settings with the file sent. | read and change |
| `PATCH /api/sites/reverse-proxy/settings` | Merges the file sent into the settings. | read and change |

| In the address | What it does |
|---|---|
| `server=<id or name>` | The server. Needed when the installation has several. |
| `dryRun=true` | Checks only : the answer says what would change. Nothing is written. |
| `takeOver=true` | Changes settings that Launchpad keeps. |

| Header | What it does |
|---|---|
| `Authorization: Bearer <token>` | The token. Always in this header, never in the address. |
| `Content-Type: application/json` | The body is the JSON file. |
| `If-Match: "<checksum>"` | Refused (409) when the settings changed since this checksum. |

### Examples

Put the token in a variable of the shell : it stays out of the history of the shell.

```bash
export AM_PROXY_TOKEN='amrp_…'
```

Read the settings into a file :

```bash
curl -s -H "Authorization: Bearer $AM_PROXY_TOKEN" \
  "https://api.example.com/api/sites/reverse-proxy/settings?server=server-1" | jq .data.document > reverse-proxy.json
```

Check a file, without applying it :

```bash
curl -s -X PUT -H "Authorization: Bearer $AM_PROXY_TOKEN" -H "Content-Type: application/json" \
  --data @reverse-proxy.json "https://api.example.com/api/sites/reverse-proxy/settings?server=server-1&dryRun=true"
```

Apply it :

```bash
curl -s -X PUT -H "Authorization: Bearer $AM_PROXY_TOKEN" -H "Content-Type: application/json" \
  --data @reverse-proxy.json "https://api.example.com/api/sites/reverse-proxy/settings?server=server-1"
```

Turn one site off :

```bash
curl -s -X PATCH -H "Authorization: Bearer $AM_PROXY_TOKEN" -H "Content-Type: application/json" \
  --data '{"kind":"api-maker-reverse-proxy","version":1,"sites":{"shop":{"disabled":true}}}' \
  "https://api.example.com/api/sites/reverse-proxy/settings?server=server-1"
```

### The answers

Every answer has the shape of the other answers of API Maker :

```json
{
  "success": true,
  "statusCode": 200,
  "data": {
    "outcome": "applied",
    "message": "Applied : the server runs the new settings.",
    "changes": { "added": ["docs"], "changed": ["shop"], "removed": [], "unchanged": 1, "edge": false },
    "checksum": "3f1c…",
    "revision": "rp-19b0e…"
  }
}
```

`outcome` is one of :

| outcome | What it means |
|---|---|
| `applied` | Written, and the server runs the new settings. |
| `written` | Written. The server did not say yet that it runs them (it does not run the built-in web server, or not within 20 seconds). |
| `checked` | `dryRun` : the settings can be applied. Nothing was written. |
| `unchanged` | The server has these settings already. Nothing was written. |

A file with a mistake changes nothing, and the answer names the place. Here a redirect said `video` in place of `/video` :

```json
{
  "success": false,
  "statusCode": 422,
  "errors": [{
    "file": "sites/shop.json",
    "at": "redirects[0].from",
    "place": "sites.shop.redirects[0].from",
    "message": "sites.shop.redirects[0].from : a path starts with / (/old-page, /old/* for every path below)",
    "code": 422
  }]
}
```

`GET …/settings` answers `{ server, checksum, document }`.

| Status | Why |
|---|---|
| 200 | Done. |
| 400 | No server named, a body that is no JSON object, a token in the address. |
| 401 | No token, an unknown token, or a token that ended. |
| 403 | A token that only reads tried to change, or a token used from an address it does not allow. |
| 409 | The settings changed since the `If-Match` checksum, or Launchpad keeps them (add `takeOver=true`). |
| 413 | A file longer than 4 MB. |
| 422 | Settings that can not be applied : each error says its place in the file. Or the server could not run them : it put its files back. |
| 429 | 10 wrong tokens from one address within 10 minutes : that address waits 10 minutes. |

### What keeps it safe

- The API is off until you make a token. Each token reads, or reads and changes : give a program no more than it needs.
- A token is 256 random bits. API Maker keeps only its hash, and shows it once.
- Each token ends (a year at the most), can be held to addresses, and is removed at once.
- A token in the address is refused : addresses end in logs. Send it over HTTPS only.
- Too many wrong tokens from one address : that address waits.
- Every call, and every import of the page, is written down for 30 days : which token, from where, what changed. Tab
  **API access**, **Last changes and calls**.
- An import is all or nothing, and the server keeps the settings it runs when it can not run new ones.

## Launchpad

The **Sites** of a server whose sites API Maker (built in) serves have a button **JSON** :

- The editor shows the sites as Launchpad writes them on the server.
- **Save to a file** and **Open a file** : the same file as the admin panel.
- **Check** says what an import changes. **Import** saves the sites in Launchpad. **Import and apply** sends them to
  the server too.
- The sites of the file become the sites of the server : a site left out is removed (Launchpad asks first).
- A site whose settings do not change keeps its form in Launchpad. The others become own files.
- Launchpad does not take `edge` : a deployment writes `edge.json` from the reverse proxy of the environment.

## On the server

On the server itself, the program of API Maker does the same, with no token :

```bash
api_maker_be edge export --file=reverse-proxy.json
api_maker_be edge import --file=reverse-proxy.json --dry-run
api_maker_be edge import --file=reverse-proxy.json
```

`--merge` merges instead of replacing. `--if-checksum=<checksum>` refuses when the settings changed since.
`--take-over` changes settings that Launchpad keeps. The exported file is readable by its owner alone.
