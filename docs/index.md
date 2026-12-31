---
title: "API Maker Docs: Open Source Backend, Supabase Alternative"
description: "Learn API Maker, the free, open source backend and drop-in Supabase replacement: install it, make your first API, move a Supabase app, go live on your server."
keywords: API Maker, documentation, tutorial, getting started, open source backend, supabase alternative, drop-in replacement for supabase, REST API generator, API Maker Launchpad, PostgreSQL, MySQL, MariaDB, MongoDB, custom APIs, TypeScript, self-hosted backend
---

<div class="am-hero">
    <div class="am-hero__eyebrow"><i></i> API Maker {{ am.version }} · Free and open source</div>
    <h1 class="am-hero__title">The open source backend. <span>Drop-in replacement for Supabase.</span></h1>
    <p class="am-hero__lead">API Maker connects to your database and gives every table ready-made, secure REST APIs. It also answers the APIs of Supabase, so a Supabase app runs on it with one import changed. Add your own logic in TypeScript, in one admin panel, on your own computer or servers.</p>
    <div class="am-hero__actions">
        <a class="am-btn am-btn--primary" href="/v4/docs/getting-started/how-it-works.html">Start learning</a>
        <a class="am-btn" href="/v4/docs/getting-started/local-run.html">Install API Maker</a>
        <a class="am-btn" href="/v4/docs/supabase/index.html">Coming from Supabase?</a>
        <a class="am-btn" href="https://github.com/SAVA-Info-Systems-Pvt-Ltd/api-maker" target="_blank" rel="noopener" title="The source code of API Maker on GitHub">★ Star on GitHub</a>
    </div>
</div>

## What is API Maker?

--8<-- "docs/v4/common/diagrams/big-picture.html"

- **You connect a database.** PostgreSQL, MySQL, MariaDB or MongoDB. TiDB and Percona work too.
- **Every table gets its APIs at once.** Read, search, save, update and delete. You write no code for them.
- **You add your own logic when you need it.** A custom API is one function, in TypeScript or JavaScript.
- **Nothing is open until you say so.** You choose which app may call which API.
- **You work in one admin panel**, in your browser. **API Maker Launchpad**, a free desktop app, installs everything for you.
- **It is free and open source**, under the Apache License 2.0, on one server or on many. The code is on [GitHub](https://github.com/SAVA-Info-Systems-Pvt-Ltd/api-maker), and so are these docs ([api-maker-docs](https://github.com/SAVA-Info-Systems-Pvt-Ltd/api-maker-docs)): fix a page with a pull request. [API Maker Enterprise](/v4/docs/enterprise/index.html) adds more for large teams.

## Coming from Supabase ? { #supabase }

API Maker answers Supabase's APIs on your own server. Your app keeps supabase-js, its database and its users.

<div class="am-cards">
    <a class="am-card am-card--green" href="/v4/docs/supabase/index.html">
        <span class="am-card__icon">⇄</span>
        <span class="am-card__title">Run a Supabase app</span>
        <span class="am-card__text">What changes, what does not, and the three commands.</span>
    </a>
    <a class="am-card am-card--green" href="/v4/docs/supabase/migrate.html">
        <span class="am-card__icon">→</span>
        <span class="am-card__title">Move, and go back</span>
        <span class="am-card__text">One command each way, with a restore point first.</span>
    </a>
    <a class="am-card am-card--purple" href="/v4/docs/supabase/supabase-js-cheat-sheet.html">
        <span class="am-card__icon">☰</span>
        <span class="am-card__title">supabase-js cheat sheet</span>
        <span class="am-card__text">Queries, sign-in, files and live updates, ready to copy.</span>
    </a>
    <a class="am-card am-card--red" href="/v4/docs/supabase/error-codes.html">
        <span class="am-card__icon">!</span>
        <span class="am-card__title">Supabase error codes</span>
        <span class="am-card__text">PGRST116, 42501, 23505 and the others, with their fix.</span>
    </a>
</div>

## Learn API Maker in 7 steps

Follow the steps in order. Each one is short, and each page shows the real screens.

<ol class="am-learn">
<li><a class="am-learn__card" href="/v4/docs/getting-started/how-it-works.html"><span class="am-learn__icon">1</span><span class="am-learn__title">How API Maker works</span><span class="am-learn__text">The big picture, in simple words : apps, APIs, your code, your databases.</span><span class="am-learn__time">5 min read</span></a></li>
<li><a class="am-learn__card" href="/v4/docs/getting-started/local-run.html"><span class="am-learn__icon">2</span><span class="am-learn__title">Install API Maker</span><span class="am-learn__text">Launchpad installs and starts it on your computer, in a few clicks.</span><span class="am-learn__time">10 min</span></a></li>
<li><a class="am-learn__card" href="/v4/docs/getting-started/admin-panel.html"><span class="am-learn__icon">3</span><span class="am-learn__title">The admin panel</span><span class="am-learn__text">Sign in, and learn where everything lives.</span><span class="am-learn__time">5 min</span></a></li>
<li><a class="am-learn__card" href="/v4/docs/getting-started/first-api.html"><span class="am-learn__icon">4</span><span class="am-learn__title">Your first API</span><span class="am-learn__text">Connect a database, save a row, read it back, see a mistake refused.</span><span class="am-learn__time">10 min</span></a></li>
<li><a class="am-learn__card" href="/v4/docs/getting-started/first-custom-api.html"><span class="am-learn__icon">5</span><span class="am-learn__title">Your own code</span><span class="am-learn__text">Write a custom API : one function behind a URL. Then call it.</span><span class="am-learn__time">10 min</span></a></li>
<li><a class="am-learn__card" href="/v4/docs/getting-started/secure-your-api.html"><span class="am-learn__icon">6</span><span class="am-learn__title">Secure your APIs</span><span class="am-learn__text">Give each app a login and a list of what it may call.</span><span class="am-learn__time">10 min</span></a></li>
<li><a class="am-learn__card" href="/v4/docs/getting-started/install-on-server.html"><span class="am-learn__icon">7</span><span class="am-learn__title">Put it on a server</span><span class="am-learn__text">Launchpad installs API Maker on your own server, with HTTPS.</span><span class="am-learn__time">15 min</span></a></li>
</ol>

New words on the way ? [Words to know](/v4/docs/getting-started/glossary.html) explains each one in a line.

## Find your way

<div class="am-cards">
    <a class="am-card am-card--green" href="/v4/docs/apis-all/overview.html">
        <span class="am-card__icon">⚡</span>
        <span class="am-card__title">All the APIs</span>
        <span class="am-card__text">Every API of a table, custom APIs and system APIs, with their URLs.</span>
    </a>
    <a class="am-card am-card--green" href="/v4/docs/schema/schema.html">
        <span class="am-card__icon">{ }</span>
        <span class="am-card__title">Your tables</span>
        <span class="am-card__text">The schema of a table : its fields, their rules, and the links between tables.</span>
    </a>
    <a class="am-card am-card--purple" href="/v4/docs/apis-all/custom-apis/user-created-custom-api.html">
        <span class="am-card__icon">ƒ</span>
        <span class="am-card__title">Your code</span>
        <span class="am-card__text">Custom APIs, hooks, events and schedulers, in TypeScript.</span>
    </a>
    <a class="am-card am-card--purple" href="/v4/examples/index.html">
        <span class="am-card__icon">&lt;/&gt;</span>
        <span class="am-card__title">Code examples</span>
        <span class="am-card__text">A working example for every call your code can make.</span>
    </a>
    <a class="am-card am-card--red" href="/v4/docs/security/overview.html">
        <span class="am-card__icon">⛨</span>
        <span class="am-card__title">Security</span>
        <span class="am-card__text">Who may call what, sign-in of your users, secrets, and the security report.</span>
    </a>
    <a class="am-card" href="/v4/docs/guides/index.html">
        <span class="am-card__icon">⚙</span>
        <span class="am-card__title">Run it</span>
        <span class="am-card__text">Caching, logs, Git, settings and upgrades.</span>
    </a>
    <a class="am-card am-card--green" href="/v4/docs/ssr/index.html">
        <span class="am-card__icon">▣</span>
        <span class="am-card__title">Websites</span>
        <span class="am-card__text">Websites rendered by the server, next to your data.</span>
    </a>
    <a class="am-card am-card--amber" href="/v4/docs/cheat-sheet.html">
        <span class="am-card__icon">☰</span>
        <span class="am-card__title">Cheat sheet</span>
        <span class="am-card__text">URLs, headers and the most used calls, on one page.</span>
    </a>
    <a class="am-card am-card--purple" href="/v4/docs/ai/llms.html">
        <span class="am-card__icon">✦</span>
        <span class="am-card__title">Docs for AI assistants</span>
        <span class="am-card__text">Point your AI assistant at these docs.</span>
    </a>
    <a class="am-card" href="/v4/docs/blog/release-notes/release_notes_summary.html">
        <span class="am-card__icon">↑</span>
        <span class="am-card__title">Release notes</span>
        <span class="am-card__text">What changed in each version, up to {{ am.version }}.</span>
    </a>
    <a class="am-card am-card--green" href="/v4/docs/benchmarks/index.html">
        <span class="am-card__icon">↗</span>
        <span class="am-card__title">Benchmarks</span>
        <span class="am-card__text">How fast it is, measured on real servers.</span>
    </a>
</div>

## About your database { #databases }

Reference pages which help with or without API Maker. What they say was tried on real servers.

<div class="am-cards">
    <a class="am-card am-card--green" href="/v4/docs/databases/data-types.html">
        <span class="am-card__icon">⇄</span>
        <span class="am-card__title">Data types compared</span>
        <span class="am-card__text">Six databases side by side. Paste a CREATE TABLE and get it for another one.</span>
    </a>
    <a class="am-card am-card--red" href="/v4/docs/databases/error-codes.html">
        <span class="am-card__icon">!</span>
        <span class="am-card__title">Database error codes</span>
        <span class="am-card__text">1062, 23505, 2627, ORA-00001 : paste an error, see what it means.</span>
    </a>
    <a class="am-card am-card--purple" href="/v4/docs/Database-connection-string/index.html">
        <span class="am-card__icon">⛁</span>
        <span class="am-card__title">Connection strings</span>
        <span class="am-card__text">For 73 drivers and tools, each one opened with a hard password.</span>
    </a>
</div>

## Watch

What API Maker does, in ninety seconds. Then the whole product in one demo, and your first API. The videos show API Maker Enterprise, which has every feature.

<!-- am-video: trailer -->

<!-- am-videos: full-demo, how-api-maker-works, first-api-quick-start -->

Every feature has a video, with chapters and a transcript : see the [video library](https://apimaker.dev/videos), from the [first steps](https://apimaker.dev/videos/playlists/start-here) to [the complete course](https://apimaker.dev/videos/playlists/complete-course).

## Stay in touch

[Twitter](https://twitter.com/api_maker) · [LinkedIn](https://www.linkedin.com/company/api-maker) · [YouTube](https://www.youtube.com/@api_maker) · report a problem at [API Maker on GitHub](https://github.com/SAVA-Info-Systems-Pvt-Ltd/api-maker/issues) · write to [{{ am.contact }}](mailto:{{ am.contact }}).
