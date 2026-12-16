---
title: Your Own Code - a First Custom API
description: Write your first custom API in API Maker, one function behind a URL - set path and method, write code with g, test it in API Testing, call it from your app.
keywords: custom API, first custom API, write your own API, TypeScript, global object g, API Testing, hooks, events, schedulers, API Maker tutorial
---

# Your own code

The ready-made APIs read and write your tables. When you need more, like a report, a total, or a call to another service, you write a **custom API** : one function behind a URL. You write it in the admin panel, and it works as soon as you save it. There is nothing to build or deploy.

!!! abstract "In short"
    - A custom API has two parts : **Basic Info** (its name, path, method, and who may call it) and **Code** (one function).
    - Your function gets one object, `g` : the request in `g.req`, your databases in `g.sys.db`.
    - What the function returns is the answer. Save it, then press **Test**.

<!-- am-video: first-custom-api -->

## 1. Add a custom API

Open **Development → Custom API**, then press **+** (Add New). The dialog has three tabs : **Basic Info**, **Code** and **Docs**.

--8<-- "docs/v4/common/screens/ca-dialog.html"

**Basic Info** says where the API answers and who may call it. It is a few lines of TypeScript. Write these :

```typescript title="Basic Info" linenums="1"
import * as T from 'types';

let customApi: T.ICustomApiSettingsTypes = {
    name: 'Top Products',
    path: '/top-products',
    requestMethod: T.ERequestMethod.GET,
    apiAccessType: T.EAPIAccessType.TOKEN_ACCESS,   // callers need a token
    errorList: [],
};
module.exports = customApi;
```

## 2. Write the code

Open the **Code** tab. The language is TypeScript : you can pick another one above the editor.

--8<-- "docs/v4/common/screens/ca-code.html"

Write a function named `main`. It reads the most expensive products of the shop that [Your first API](/v4/docs/getting-started/first-api.html) installed, and returns their codes, names and prices :

```typescript title="Code" linenums="1"
import * as T from 'types';

async function main(g: T.IAMGlobal) {
    const limit = Number(g.req.query.limit || 5);          // ?limit=3 in the URL

    const products = await g.sys.db.query({
        instance: 'shop', database: 'app_db', collection: 'public.products',
        find: { status: 'ACTIVE' },
        sort: '-price_cents',                              // most expensive first
        limit: limit,
    });

    g.logger.log(`${products.length} products read`);
    return products.map((p: any) => ({ sku: p.sku, name: p.name, price: p.price_cents / 100 }));
}
module.exports = main;
```

Type `g.` in the editor : it lists what `g` holds. It also knows your instances, tables and fields, and completes them as you type.

## 3. Save and test

Press **Save**. Your API shows in the tree of the page. Press its **Test** button.

--8<-- "docs/v4/common/screens/ca-tree.html"

**API Testing** opens on your API. Press **SEND**.

--8<-- "docs/v4/common/screens/ca-test.html"

The answer is what `main` returned, inside the usual envelope : `{ "success": true, "statusCode": 200, "data": [ … ] }`. The **Logs** tab shows what `g.logger.log` wrote. Change the code, press **Save Code**, and press **SEND** again : the new code answers at once.

## 4. Call it from your app

The URL of a custom API is `/api/custom-api/<account>/<path>` :

```bash
curl -s "$AM/api/custom-api/admin/top-products?limit=3" \
  -H "x-am-authorization: $TOKEN"
```

The token is the one of [step 5 of Your first API](/v4/docs/getting-started/first-api.html#5-call-it-from-your-app).

## Where else your code can run

A custom API runs when an app calls its URL. Your code can also run at other moments :

| Code | It runs | Example |
|---|---|---|
| [Pre hook](/v4/docs/apis-all/hooks/preHook-api.html) | before an API | keep a person to their own rows |
| [Post hook](/v4/docs/apis-all/hooks/postHook-api.html) | after an API | hide a field in the answer |
| [Event](/v4/docs/apis-all/events/user-created-events-api.html) | after something happened | an order is saved : send an email |
| [Scheduler](/v4/docs/apis-all/schedulers/user-created-schedulers-api.html) | on a timer | every night : clean old carts |
| [WebSocket event](/v4/docs/pages/web-socket-event-page.html) | when your apps should hear of a change | a new order shows live on a screen |
| [Utility class](/v4/docs/utility-class/utility-class.html) | when your other code calls it | a price calculation used by ten APIs |
| [Test case](/v4/docs/test-cases/test-cases.html) | when you run the tests | check that Top Products answers |

## In another language

TypeScript, Python, PHP, C#, Go, Rust, Java and Kotlin all work. Pick the language above the editor : it offers a template. The [Hello world](/v4/docs/apis-all/custom-apis/user-created-custom-api.html#hello-world) of the custom APIs page shows the same function in all eight.

More : [Custom APIs](/v4/docs/apis-all/custom-apis/user-created-custom-api.html) (every setting, files, errors) · [the global object g](/v4/docs/pre-defined-terms/global-object-g.html) · [code examples](/v4/examples/index.html).
