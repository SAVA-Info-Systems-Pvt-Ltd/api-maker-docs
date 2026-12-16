---
title: Your First API in 10 Minutes
description: "Your first API in 10 minutes: install PostgreSQL with a small shop from the Database Installer, save and read rows in API Testing, then call it with curl."
keywords: API Maker tutorial, first API, quick start, Database Installer, API Testing, token, save single or multiple, get all, deep populate, schema validation, curl
---

# Your first API

A new account has no database yet. The **Database Installer** gives it one in a few clicks : PostgreSQL in a container, with a small shop inside (the tables `categories`, `customers`, `products`, `orders`, `order_items` and `reviews`, with their rows) and APIs to learn from. In ten minutes you save a product, read it back, and watch API Maker refuse a bad one. You do it all in the admin panel. At the end, your own app makes the same call.

!!! abstract "In short"
    1. In **Database Installer**, pick **PostgreSQL**, keep **Insert default data** on, and press **Install and create instance**.
    2. In **API Testing**, pick a table and an API, then press **SEND**.
    3. For your app : give the API user `default` a password in the default **secret**, then get a token.

!!! tip "Nothing installed yet ?"
    [Install API Maker](/v4/docs/getting-started/local-run.html) first. The Database Installer needs Docker on the server of API Maker : its page says when a server has none.

<!-- am-video: first-api-quick-start -->

## 1. Install a database

Open **Deployment → Database Installer** and pick **PostgreSQL**. The dialog has everything filled in : a free port, a user, a password made for this install, and the first database `app_db`. Name it `shop`, keep **Create its API Maker instance** and **Insert default data** on, then press **Install and create instance**.

--8<-- "docs/v4/common/screens/fa-installer.html"

The installer downloads the image, makes the container, starts the database and makes the first database. Then it makes the instance `shop` of API Maker, with its connection string in the default secret, and puts the default data in. The APIs of every table work at once : open **Development → Instance API (DB API)** to see the instance, its database and the tables of the shop. See [Database Installer](/v4/docs/features/database-installer.html#default-data) for what the default data holds.

!!! note "Your own database instead ?"
    Add an instance in **Instance API (DB API)** with the connection string of your database, kept in the default secret : see [MongoDB connection strings](/v4/docs/Database-connection-string/mongodb-connection-strings.html). Every engine has [its page](/v4/docs/Database-connection-string/mysql-connection-strings.html).

## 2. Save a category, then a product

Open **Testing → API Testing**. It calls any API of the account for you, with a token of the API user `default`.

--8<-- "docs/v4/common/screens/fa-request.html"

A product belongs to a category, so the category comes first.

1. Pick the instance `shop`, the database `app_db` and the table `public.categories`.
2. Pick the API **Save single-multiple**, open **Body**, and type :
   ```json
   { "name": "  Garden Tools ", "slug": "Garden-Tools" }
   ```
3. Press **SEND**. The answer shows the saved category : the spaces around the name are gone, and the slug is in small letters. Note its `id`.
4. Now pick the table `public.products`, the same API, and this body, with the `id` of the category :
   ```json
   {
       "sku": " gt-100 ",
       "name": "Pruning Shears",
       "category_id": 9,
       "price_cents": 2490
   }
   ```
5. Press **SEND**.

--8<-- "docs/v4/common/screens/fa-saved.html"

Look at what the [schema](/v4/docs/schema/schema.html) of `products` did on the way :

- the code `sku` lost its spaces and is in capitals ;
- `status` is `ACTIVE` and `stock` is `0` : their default values.

## 3. Read it back

Pick the API **Get all**. Open **Query Params** and fill three of them :

| Param | Value | What it does |
|---|---|---|
| `find` | `{"sku":"GT-100"}` | Only the product of this quick start : the shop has rows of its own. |
| `select` | `sku,name,price_cents,category_id` | Only these columns. |
| `deep` | `[{s_key:'category_id'}]` | Reads the category of each product, and puts it inside. |

Press **SEND**.

--8<-- "docs/v4/common/screens/fa-read.html"

`deep` needs only the column : the schema knows that `category_id` points to the table `categories`. It works across tables, databases and even different kinds of databases : see [deep](/v4/docs/apis-all/query-params/deep.html) and [find](/v4/docs/apis-all/query-params/find.html) for filters.

## 4. See a refusal

Save a product that breaks the rules : no category, a name too short, a negative price, a status the schema does not list.

```json
{ "sku": "GT-101", "name": "P", "price_cents": -5, "status": "SOLD" }
```

--8<-- "docs/v4/common/screens/fa-errors.html"

API Maker answers `400` with every problem at once, and saves nothing. Your app can show these messages next to the right fields.

## 5. Call it from your app

Your app does what API Testing did : it gets a token, then calls the URL with it. A new account has no password for its API user `default` : give it one first. Open **Security → Secret Management**, edit the secret named **Default**, type a password between the quotes of `default`, and press **Update Secret** :

--8<-- "docs/v4/common/screens/fa-secret.html"

```typescript
apiUserPasswords: {
    default: 'Choose_A_Password_1',    // the password of the API user "default"
},
```

Here with `curl`. `$AM` is the address of API Maker : `http://127.0.0.1:38246` on your computer. Get a token for the API user `default` :

```bash
curl -s -X POST "$AM/api/system-api/admin/token" \
  -H "Content-Type: application/json" \
  -d '{ "u": "default", "p": "Choose_A_Password_1" }'
```

```json
{ "success": true, "statusCode": 200, "data": { "token": "eyJhbGciOi…", "refresh_token": "eyJhbGciOi…", "expires_in": 259200 } }
```

Then call **Get all** with the token in `x-am-authorization` :

```bash
curl -s "$AM/api/schema/admin/shop/app_db/public.products?select=sku,name,price_cents&limit=2" \
  -H "x-am-authorization: eyJhbGciOi…"
```

The URL says everything : `/api/schema` (an API of a table) `/admin` (the account) `/shop/app_db/public.products` (instance, database, table). **API Testing** writes this code for you in 21 languages : press its code button.

!!! warning "The group Default allows everything"
    It is fine to learn, wrong for real users. Step 6 of this path, [Secure your APIs](/v4/docs/getting-started/secure-your-api.html), gives each app only what it needs.

## The rest of the sample

- **Custom APIs** : open **Development → Custom API**. The samples of every new account show a feature each, with comments : uploads to S3, a WebSocket notification, a captcha. The installer adds examples for the shop : deep populate of the orders, find and join, caching, a sign in of the customers.
- **Hooks** : a hook of the orders keeps each customer to their own orders, once you turn it on.
- **Schemas** : the six tables of the shop use many features of a [schema](/v4/docs/schema/schema.html) : conversions, defaults, unique columns, fixed values, links and JSON.
