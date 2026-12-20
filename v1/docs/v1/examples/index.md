---
title: Code Examples
description: A working TypeScript snippet for every method your code can call in API Maker - g.sys.db and g.sys.db.gen for the database APIs, g.sys.system, g.sys.cache, the request and response objects, the shared space and the logger.
keywords: API Maker code examples, g.sys.db, g.sys.system, g.sys.cache, custom API examples, TypeScript
---

# Code examples

Custom APIs, hooks, events, schedulers, migrations, process initializers and test cases all receive the same [global object `g`](/v1/docs/pre-defined-terms/global-object-g.html). Every page of this section is one method of it, with a snippet you can paste into the editor of the admin panel.

Every snippet has the same shape :

```typescript linenums="1"
import * as T from 'types';          // the types of API Maker
import * as db from 'db-interfaces'; // the interfaces generated from your schemas

async function main(g: T.IAMGlobal) {
    // your code, with await on every call of g.sys
    return { hello: 'world' };       // what the caller receives in data
}
module.exports = main;
```

<div class="am-cards">
    <a class="am-card am-card--green" href="/v1/examples/sys/db/getAll.html"><span class="am-card__icon">db</span><span class="am-card__title">g.sys.db</span><span class="am-card__text">The 17 schema APIs of a table, from get all to distinct with query.</span></a>
    <a class="am-card" href="/v1/examples/sys/db/gen/getAllGen.html"><span class="am-card__icon">gen</span><span class="am-card__title">g.sys.db.gen</span><span class="am-card__text">The same 17 operations without the schema.</span></a>
    <a class="am-card am-card--purple" href="/v1/examples/sys/system/system.html"><span class="am-card__icon">sys</span><span class="am-card__title">g.sys.system</span><span class="am-card__text">Encrypt, hash, tokens, secrets, queries, indexes, events, validation, external calls.</span></a>
    <a class="am-card am-card--amber" href="/v1/examples/sys/cache/setKey.html"><span class="am-card__icon">⚡</span><span class="am-card__title">g.sys.cache</span><span class="am-card__text">Redis keys and cache resets.</span></a>
    <a class="am-card" href="/v1/examples/req/body/reqBody.html"><span class="am-card__icon">req</span><span class="am-card__title">g.req</span><span class="am-card__text">Body, headers, params, query params, event data and the tokens of the caller.</span></a>
    <a class="am-card" href="/v1/examples/res/output/output.html"><span class="am-card__icon">res</span><span class="am-card__title">g.res</span><span class="am-card__text">Output, status code, errors, warnings, content type.</span></a>
    <a class="am-card am-card--purple" href="/v1/examples/custom-apis/custom-api.html"><span class="am-card__icon">&lt;/&gt;</span><span class="am-card__title">Custom API</span><span class="am-card__text">A complete custom API, from the settings to the code.</span></a>
    <a class="am-card" href="/v1/docs/pre-defined-terms/global-object-g.html#glogger-and-gshared"><span class="am-card__icon">≡</span><span class="am-card__title">g.logger and g.shared</span><span class="am-card__text">Logs which reach the caller and the log table, and values shared between hooks.</span></a>
</div>

!!! tip "The second argument"
    Every `g.sys` call takes an optional second argument. With `true`, the call returns the whole [response envelope](/v1/docs/apis-all/response-format.html) and never throws : `const res = await g.sys.db.count({ ... }, true); if (!res.success) ...`. Without it, the call returns `data` and throws the errors, so the caller of your API gets them.
