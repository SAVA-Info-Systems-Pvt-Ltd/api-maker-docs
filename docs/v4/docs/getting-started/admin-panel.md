---
title: The Admin Panel
description: Find your way in the admin panel of API Maker - sign in, the home page, menus, search, the command palette, the guided tour and the sample shop.
keywords: API Maker admin panel, sign in, dashboard, menus, command palette, search, guided tour, tour data, sample shop
---

# The admin panel

The admin panel is where you build everything : you connect databases, design tables, write code, test APIs and watch what happens. It runs in your browser, and API Maker serves it.

!!! abstract "In short"
    - Sign in with your email, your password and the letters of the picture.
    - The home page has five groups of pages : **Development**, **Testing**, **Deployment**, **Security** and **Maintenance**.
    - Press **⌘K** (**Ctrl K** on Windows and Linux) to jump to any page.

<!-- am-video: admin-panel-tour -->

## Sign in

Open the address of the admin panel. On your computer, Launchpad shows it on the dashboard of the project : `http://127.0.0.1:4626` by default.

--8<-- "docs/v4/common/screens/panel-login.html"

Type your email and your password, then the letters of the picture : that is the captcha. Press **Login**. Launchpad shows the email and password of the **Admin** user. On a server, change the passwords before anyone else can reach it : see [Before you go live](/v4/docs/security/go-live.html).

## The home page

--8<-- "docs/v4/common/screens/panel-dashboard.html"

The pictures of this page come from an earlier version, which had four groups. The panel has five now :

| Group | What you do there |
|---|---|
| **Development** | Connect your databases (**Instance API**). Write custom APIs, events, schedulers and WebSocket events. The diagram of your tables, and migration scripts. |
| **Testing** | Try any API in **API Testing**, run your test cases, make accounts for developers. |
| **Deployment** | Git, servers, databases in one click, sandboxes and upgrades of API Maker. |
| **Security** | Who may call what (**API User Permissions**, **API Group Permissions**), the sign-in of your users, your secrets, and the security report. |
| **Maintenance** | Which calls are logged, and the explorer to search them. |

## Menus and search

--8<-- "docs/v4/common/screens/panel-menu.html"

- **The menus** of the top bar reach every page, from any page.
- **The search box** of the home page lights up the pages that match what you type.
- **⌘K** (**Ctrl K**) opens the command palette : type a few letters of a page, then press Enter.
- **?** on any page numbers its controls and says what each one does.

## The sample shop

A new account is not empty. It holds sample items to read : custom APIs, a utility class, a WebSocket event and an auth provider. Its first database comes from the **Database Installer** : with **Insert default data** on, it holds a **sample shop** to try (the tables categories, customers, products, orders, order_items and reviews, with their rows), and more custom APIs, hooks, an event and a migration come with it. [Your first API](/v4/docs/getting-started/first-api.html) installs it.

## The guided tour { #the-guided-tour }

The panel has a guided tour. Press the **route icon** in the top bar to open it. It gives one small task at a time, on the real pages, and rings the control to press. A step ticks itself once it is done. Its first steps take a new account to a working API : the same path as these pages.

- **Clean start**, its first step, removes the sample shop. Keep the sample if you follow these docs.
- **Tour data** : see below.
- The tour can be switched off in its own window. The icon stays, so you can come back.

### Tour data { #tour-data }

Right after your database answers, the tour offers **tour data** : a small shop of customers, products and orders, made in a new database the way your kind of database works. Every next step then has rows to show. The same step removes it in one click. It never touches your own tables.

A connection string of PostgreSQL can name a database (`…:5432/shop`). Every call then works in that one, so the tour data goes there too, next to your tables. Removing it takes only its own tables.

## A tip about Launchpad { #launchpad-tip }

A server installed without [API Maker Launchpad](/v4/docs/getting-started/local-run.html) shows a short tour of Launchpad : the install script, the Docker image, npm, or by hand. The root user and administrators see it on the dashboard, at most once a week. **Don't show again** ends it. The user menu opens it at any time : **Try API Maker Launchpad**. A server that Launchpad runs never shows it.
