---
title: TypeScript and JavaScript
description: Write custom APIs, hooks, schedulers and event listeners of API Maker in TypeScript (Node.js, Bun or Deno) - async function main(g), npm packages and many examples.
keywords: typescript, javascript, node.js, bun, deno, custom api, async function main, g.sys.db.getAll, npm packages, API Maker
---

# TypeScript and JavaScript

Code in TypeScript is compiled to JavaScript when you save it, and runs on the runtime you choose in [Sandbox Settings](/v4/docs/settings/sandboxSettings.html) : **Node.js** (the default), **Bun** or **Deno**, in the version you pick there, with only the npm packages you add.

!!! abstract "In short"
    - Write `async function main(g)` and export it : `module.exports = main`.
    - It runs on Node.js (24), Bun (1) or Deno (2.9.9), as [Sandbox Settings](/v4/docs/settings/sandboxSettings.html) say.
    - Refuse a request with `throw [{ code: 400, message }]`.

<!-- am:example -->
```typescript title="hello.ts" linenums="1"
import * as T from 'types';

async function main(g: T.IAMGlobal) {
    return { hello: g.req.body.name || 'world' };
}
module.exports = main;
```

<div class="am-facts" markdown>

| | Node.js | Bun | Deno |
|---|---|---|---|
| Image | `node:<version>-slim` (24) | `oven/bun:<version>-slim` (1) | `denoland/deno:debian-<version>` (2.9.9) |
| Oldest version | 20 | 1.0 | 2.6.8 |
| Packages | `npm install` | `bun add` | `deno install` : npm, and JSR (`jsr:@std/encoding`) |
| What the code may do | everything in its sandbox | everything in its sandbox | what its [permissions](/v4/docs/settings/sandboxSettings.html#permissions) say : everything unless you hold something back |
| Code coverage of test cases | yes | no : Bun has no V8 profiler | yes |
| Downloads while code runs | none | none (automatic install off) | none for its packages |

</div>

The code, the [global object `g`](/v4/docs/pre-defined-terms/global-object-g.html), utility classes, `types` and the [examples of `g.sys`](/v4/examples/index.html) are the same on all of them : switching the runtime needs no change of code, unless the code uses something only one runtime has (`Bun.file`, `Deno.env`).

On Deno, code names a package as it is installed (`require('zod')`, `import { z } from 'zod'`) or with its registry (`npm:zod`, `jsr:@std/encoding/hex`), as Edge Functions do. Either way it is one of the [packages](/v4/docs/settings/sandboxSettings.html#packages) you added.

## The request and the answer

<!-- am:example -->
```typescript title="Read the request, shape the answer" linenums="1"
import * as T from 'types';

async function main(g: T.IAMGlobal) {
    const status = g.req.query.status || 'open';
    const signed = !!g.req.headers['x-am-authorization'];
    g.res.statusCode = T.EStatusCode.CREATED;
    g.res.headers = { 'X-Request-Kind': 'orders' };
    return { customer: g.req.params.id, status, signed };
}
module.exports = main;
```

### Bytes as the answer

A file, a picture, a PDF : return its bytes (a `Buffer`, or any `Uint8Array` : `Buffer.from(await answer.arrayBuffer())` for what `fetch` downloaded), or put them in `g.res.output`, and name their kind of content. The answer is those bytes as they are, whatever the kind of content, with the headers of the code. (A text under a kind of bytes, `image/gif`, is read as base64.)

<!-- am:example -->
```typescript title="A picture as the answer" linenums="1"
import * as T from 'types';

async function main(g: T.IAMGlobal) {
    const picture = Buffer.from('R0lGODlhAQABAIAAAP///////yH5BAEKAAEALAAAAAABAAEAAAICTAEAOwA=', 'base64');
    g.res.contentType = 'image/gif' as T.EContentType;
    g.res.headers = { 'Content-Disposition': 'inline; filename="pixel.gif"' };
    return picture;
}
module.exports = main;
```

## Calling API Maker : `g.sys`

<!-- am:example -->
```typescript title="Database calls" linenums="1"
import * as T from 'types';

async function main(g: T.IAMGlobal) {
    const table = { instance: 'mysql_8', database: 'inventory', collection: 'customers' };
    const rows = await g.sys.db.getAll({ ...table, queryParams: { limit: 10, sort: '-customer_id' } });
    const two = await g.sys.db.getById({ ...table, id: 2 });
    const count = await g.sys.db.count({ ...table, find: { country: 'IN' } });
    return { first: rows[0], two, inIndia: count };
}
module.exports = main;
```

<!-- am:example -->
```typescript title="Calls at the same time" linenums="1"
import * as T from 'types';

async function main(g: T.IAMGlobal) {
    const shop = { instance: 'mongodb', database: 'shop' };
    const [orders, products] = await Promise.all([
        g.sys.db.count({ ...shop, collection: 'orders' }),
        g.sys.db.count({ ...shop, collection: 'products' }),
    ]);
    return { orders, products };
}
module.exports = main;
```

<!-- am:example -->
```typescript title="Rows as they arrive" linenums="1"
import * as T from 'types';

async function main(g: T.IAMGlobal) {
    let amount = 0;
    await g.sys.db.getAllByStream({ instance: 'mysql_8', database: 'inventory', collection: 'orders' }, (row: any) => {
        amount += row.amount || 0;
    });
    return { amount };
}
module.exports = main;
```

Every call of `g.sys` has its own page of examples : [database](/v4/examples/sys/db/getAll.html), [generated APIs](/v4/examples/sys/db/getAll.html#without-a-schema), [system APIs](/v4/examples/sys/system/system.html), [cache](/v4/docs/apis-all/system-apis/system-generated-set-redis-key-api.html#from-code).

## Errors

Throw a list of errors to answer with them :

<!-- am:example errors -->
```typescript title="Refuse a request" linenums="1"
import * as T from 'types';

async function main(g: T.IAMGlobal) {
    if (!g.req.body.quantity) {
        throw [{ code: T.EStatusCode.BAD_REQUEST, message: `'quantity' is missing.` }];
    }
    return { ok: true };
}
module.exports = main;
```

<!-- am:example -->
```typescript title="Catch the errors of a call" linenums="1"
import * as T from 'types';

async function main(g: T.IAMGlobal) {
    try {
        await g.sys.db.removeById({ instance: 'mysql_8', database: 'inventory', collection: 'customers', id: 404 });
        return { removed: true };
    } catch (errors) {
        g.logger.warn('not removed : ', errors[0].message);
        return { removed: false, code: errors[0].code };
    }
}
module.exports = main;
```

An exception answers `500` with its message and the lines of your TypeScript (the source map of the save is applied).

## Logs, printing and shared values

<!-- am:example -->
```typescript title="Logs and shared values" linenums="1"
import * as T from 'types';

async function main(g: T.IAMGlobal) {
    g.logger.log('order ', 7, ' paid');
    console.log('kept in the console of the account');
    g.shared.calls = (g.shared.calls || 0) + 1;   // lives as long as the runner
    g.res.shared.started = true;                  // travels with this request : pre hook → API → post hook
    return g.shared.calls;
}
module.exports = main;
```

## Hooks

<!-- am:example -->
```typescript title="Pre hook : only my rows" linenums="1"
import * as T from 'types';

async function main(g: T.IAMGlobal) {
    const person = g.req.auth?.authAMDB || {};
    g.req.query.find = { ...(g.req.query.find || {}), owner_id: person.id };
}
module.exports = main;
```

<!-- am:example -->
```typescript title="Post hook : hide a column" linenums="1"
import * as T from 'types';

async function main(g: T.IAMGlobal) {
    g.res.output = (g.res.output || []).map(({ password, ...row }: any) => row);
}
module.exports = main;
```

## Packages

Add the package in [Sandbox Settings](/v4/docs/settings/sandboxSettings.html#packages) (`dayjs` `1.11.13`), then import it :

```typescript title="An npm package" linenums="1"
import * as T from 'types';
import * as dayjs from 'dayjs';

async function main(g: T.IAMGlobal) {
    return { tomorrow: dayjs().add(1, 'day').format('YYYY-MM-DD') };
}
module.exports = main;
```

- Versions are what npm takes : `4.17.21`, `^4.17.0`, `latest`.
- Nothing is installed unless you add it : a new sandbox has only the packages of its runtime.
- Types of the packages are read by the code editors from the sandbox.

## Utility classes

Code in TypeScript imports the [utility classes](/v4/docs/utility-class/utility-class.html) written in TypeScript on every runtime (`import { Tax } from 'utils/Tax';`), and they import each other and your packages. A class written in [another language](/v4/docs/languages/index.html#utility-classes) is for the code of that language.

## How it runs

- The code is compiled to JavaScript when you save it; the runner keeps the compiled function by the hash of the code.
- One runner serves many requests at once on its event loop; the sandbox opens more runners while all are busy.
- Values keep their kind inside one sandbox (dates are `Date`, ids are `ObjectId`); a request which comes from outside reaches the code as JSON.

## Debugging { #debugging }

- Turn debugging on in the debug settings, set a breakpoint in the margin of the editor and send the request : the code stops on the line of your TypeScript, on Node.js, on Bun and on Deno alike (its source map is applied for you), and the **Debug** tab of the API testing page shows its variables and its console.
- Learn more [Debugging](/v4/docs/features/debugging.html).

## Related

- [Languages and runtimes](/v4/docs/languages/index.html) · [The global object g](/v4/docs/pre-defined-terms/global-object-g.html) · [Code examples](/v4/examples/index.html) · [Sandbox settings](/v4/docs/settings/sandboxSettings.html)
