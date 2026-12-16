---
title: API Maker Next Release Notes
description: "What's new in the next release: API Maker is open source, and a drop-in replacement for Supabase. Enterprise gets rate limiting with plans and quotas."
keywords: API Maker release notes, changelog, what is new, open source, supabase alternative, drop-in replacement for supabase, rate limiting, rate limit, api quota, usage plan, throttling, 429 too many requests, ip block, cloudflare, API Maker
summary_line: Open source, and a drop-in replacement for Supabase
summary_highlights:
  - API Maker is open source, under the Apache License 2.0
  - Supabase apps run on it with one import changed
  - Enterprise - rate limiting with plans, quotas and blocks in your own database
---

<!-- The draft of the next release (exclude_docs of mkdocs.yml) : `git mv` it to v<number>.md when the release has its
     number, put that number in the title and the hero, and add its row to the nav. -->
<!-- The numbers of the hero are counted from the lists below when the page is built (build/mkdocs_hooks.py). -->
<div class="am-hero am-rn-hero">
    <span class="am-hero__eyebrow"><i></i>Release · December 2026</span>
    <h1 class="am-hero__title">API Maker <span>next release</span></h1>
    <p class="am-hero__lead">API Maker is open source now, and a drop-in replacement for Supabase : your app keeps supabase-js, changes one import, and runs on your own server.</p>
    <div class="am-rn-stats">
        <a class="am-rn-stat am-rn--feature" href="#features"><b class="am-rn-stat__n" data-count="features">3</b><span class="am-rn-stat__label">Features</span></a>
    </div>
    <div class="am-hero__actions">
        <a class="am-btn am-btn--primary" href="/v4/docs/supabase/index.html">Run a Supabase app</a>
        <a class="am-btn" href="/v4/docs/getting-started/local-run.html">Install API Maker</a>
    </div>
</div>

## Features { #features .am-rn-h .am-rn--feature data-date="December 2026" }

<div class="am-rn-cards" markdown>

- **Open source.** <span class="am-rn__icon am-rn__icon--green" aria-hidden="true">:material-source-branch:</span>API Maker is free and open source, under the Apache License 2.0. No license key, no trial, on one server or on many. [License →](/v4/docs/getting-started/free-trial-and-license.html){ .am-rn__more }
- **Drop-in replacement for Supabase.** <span class="am-rn__icon am-rn__icon--green" aria-hidden="true">:material-swap-horizontal:</span>API Maker answers Supabase's APIs on your own server : REST, Auth, Storage, Realtime, Edge Functions in real Deno, GraphQL and Queues. Your own provider sends the mails and the SMS of Auth, and one command writes the function for it. `npx api-maker supabase import` moves a project, with a restore point first, and `npx api-maker supabase restore` brings it back. 191 tests, run on Supabase itself first, pass on API Maker. A page of API Maker Launchpad does the move with buttons, an AI agent does it with [a skill](/v4/docs/ai/skills.html#supabase), and the panel has a Supabase section. [Run a Supabase app →](/v4/docs/supabase/index.html){ .am-rn__more }
- **Rate limiting, in API Maker Enterprise.** <span class="am-rn__icon am-rn__icon--green" aria-hidden="true">:material-speedometer:</span>Limit how often each end user, API user, tenant, header or IP calls your APIs. Plans and rules are rows of tables in your own database : a free plan, a pro plan, a partner limited apart, a network blocked until tonight. A change applies on every server at once. Calls are counted in memory : no call waits for Redis. `429` with `Retry-After` for one call too many. Open **Security → Rate Limits**, or call `g.sys.system.rateLimit` from your code. [Rate limiting →](/v4/docs/features/rate-limiting.html){ .am-rn__more }

</div>
