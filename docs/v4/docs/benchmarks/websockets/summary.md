---
title: "API Maker WebSocket benchmarks : all results, every server side by side"
description: "Every WebSocket result of API Maker on 7 Linode servers side by side - clients connected, memory per client, new clients a second and delivery times."
keywords: API Maker WebSocket benchmark results, WebSocket connections, memory per connection, notifications per second, delivery latency, can user connect code, shared CPU, dedicated CPU, Linode, API Maker
---

<nav class="am-bench-switch" aria-label="WebSocket benchmark servers"><div class="am-bench-switch__row am-bench-switch__row--shared"><span class="am-bench-switch__group">Shared CPU</span><div class="am-bench-switch__items"><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html">1 vCPU<small>1 GB · 26k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html">2 vCPU<small>4 GB · 338k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html">4 vCPU<small>8 GB · 802k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html">8 vCPU<small>32 GB · 3.66M clients</small></a></div></div><div class="am-bench-switch__row am-bench-switch__row--dedicated"><span class="am-bench-switch__group">Dedicated CPU</span><div class="am-bench-switch__items"><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html">2 vCPU<small>4 GB · 338k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html">4 vCPU<small>8 GB · 796k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html">8 vCPU<small>16 GB · 1.73M clients</small></a></div></div><div class="am-bench-switch__row am-bench-switch__row--compare"><span class="am-bench-switch__group">Compare</span><div class="am-bench-switch__items"><a class="am-bench-switch__item am-bench-switch__item--all" href="/v4/docs/benchmarks/websockets/index.html">WebSockets<small>the answers</small></a><a class="am-bench-switch__item am-bench-switch__item--all is-current" href="/v4/docs/benchmarks/websockets/summary.html" aria-current="page">All results<small>every server side by side</small></a><a class="am-bench-switch__item am-bench-switch__item--all" href="/v4/docs/benchmarks/websockets/scaling.html">Scale to N users<small>one server or many</small></a></div></div></nav>

<div class="am-hero am-bench-hero">
    <div class="am-hero__eyebrow"><i></i> WebSocket benchmarks · All results · API Maker 4.0.0 · 14 October 2026</div>
    <h1 class="am-hero__title">Every WebSocket result, <span>side by side.</span></h1>
    <p class="am-hero__lead">7 Linode servers, from 1 to 8 vCPUs, shared and dedicated CPU, API Maker with its MongoDB and Redis on the same machine, and 3 clusters of API servers which share one Redis. 50,167,783 clients let in, 214,875,630 notifications delivered, 28,019,607 HTTP calls, 0 failures. Each number links to its run, with the output.</p>
    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Most clients on one server</span>
            <span class="am-bench-kpi__value">3,662,564</span>
            <span class="am-bench-kpi__sub">8 shared vCPUs, 32 GB</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Memory per client</span>
            <span class="am-bench-kpi__value">8.5 to 8.8<small>KB</small></span>
            <span class="am-bench-kpi__sub">118,483 to 123,507 clients per GB</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">New clients / second</span>
            <span class="am-bench-kpi__value">2,602 to 10,939</span>
            <span class="am-bench-kpi__sub">both tokens and a subscription</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">0.83 to 2.51<small>ms</small></span>
            <span class="am-bench-kpi__sub">a notification for one person</span>
        </div>
    </div>
</div>

## Clients connected at once { #capacity }

<figure class="am-bench-chart" aria-label="WebSocket clients connected at once">
    <figcaption class="am-bench-chart__head"><strong>WebSocket clients connected at once</strong><span class="am-bench-chart__legend"><span><i class="am-bench-key am-bench-key--shared"></i>Shared CPU</span><span><i class="am-bench-key am-bench-key--dedicated"></i>Dedicated CPU</span></span></figcaption>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html">1 vCPU · 1 GB</a><small>shared · $5 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--shared"><span class="am-bench-bar__fill" style="width:1.0%"></span><span class="am-bench-bar__value">26,484</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html">2 vCPU · 4 GB</a><small>shared · $24 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--shared"><span class="am-bench-bar__fill" style="width:7.8%"></span><span class="am-bench-bar__value">338,016</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html">4 vCPU · 8 GB</a><small>shared · $48 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--shared"><span class="am-bench-bar__fill" style="width:18.6%"></span><span class="am-bench-bar__value">801,972</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html">8 vCPU · 32 GB</a><small>shared · $192 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--shared"><span class="am-bench-bar__fill" style="width:85.0%"></span><span class="am-bench-bar__value">3,662,564</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html">2 vCPU · 4 GB</a><small>dedicated · $36 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:7.8%"></span><span class="am-bench-bar__value">338,006</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html">4 vCPU · 8 GB</a><small>dedicated · $72 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:18.5%"></span><span class="am-bench-bar__value">795,888</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html">8 vCPU · 16 GB</a><small>dedicated · $144 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:40.2%"></span><span class="am-bench-bar__value">1,732,035</span></span></span></div>
</figure>

| Server | CPU · price / month | Clients connected | What ended first | API Maker | Whole server, used | Per client | Clients per $ a month |
|---|---|--:|---|--:|--:|--:|--:|
| [1 vCPU · 1 GB](/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html) | Shared · $5 | **26,484** | memory | 126 MB | 813 MB of 961 MB | 8.6 KB | 5,297 |
| [2 vCPU · 4 GB](/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html) | Shared · $24 | **338,016** | memory | 1,110 MB | 3,417 MB of 3,916 MB | 8.5 KB | 14,084 |
| [4 vCPU · 8 GB](/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html) | Shared · $48 | **801,972** | memory | 2,495 MB | 6,937 MB of 7,941 MB | 8.7 KB | 16,708 |
| [8 vCPU · 32 GB](/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html) | Shared · $192 | **3,662,564** | memory | 10,196 MB | 27,618 MB of 32,096 MB | 8.8 KB | 19,076 |
| [2 vCPU · 4 GB](/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html) | Dedicated · $36 | **338,006** | memory | 1,108 MB | 3,465 MB of 3,916 MB | 8.5 KB | 9,389 |
| [4 vCPU · 8 GB](/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html) | Dedicated · $72 | **795,888** | memory | 2,474 MB | 6,917 MB of 7,941 MB | 8.7 KB | 11,054 |
| [8 vCPU · 16 GB](/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html) | Dedicated · $144 | **1,732,035** | memory | 5,179 MB | 13,942 MB of 15,992 MB | 8.8 KB | 12,028 |

## Memory { #memory }

| With every client connected | [1 vCPU](/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html)<br><small>shared · 1 GB</small> | [2 vCPU](/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html)<br><small>shared · 4 GB</small> | [4 vCPU](/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html)<br><small>shared · 8 GB</small> | [8 vCPU](/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html)<br><small>shared · 32 GB</small> | [2 vCPU](/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html)<br><small>dedicated · 4 GB</small> | [4 vCPU](/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html)<br><small>dedicated · 8 GB</small> | [8 vCPU](/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html)<br><small>dedicated · 16 GB</small> |
|---|--:|--:|--:|--:|--:|--:|--:|
| Clients | [**26,484**](/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html#capacity) | [**338,016**](/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html#capacity) | [**801,972**](/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html#capacity) | [**3,662,564**](/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html#capacity) | [**338,006**](/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html#capacity) | [**795,888**](/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html#capacity) | [**1,732,035**](/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html#capacity) |
| API Maker (process) | [126 MB](/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html#memory-at-full) | [1,110 MB](/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html#memory-at-full) | [2,495 MB](/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html#memory-at-full) | [10,196 MB](/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html#memory-at-full) | [1,108 MB](/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html#memory-at-full) | [2,474 MB](/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html#memory-at-full) | [5,179 MB](/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html#memory-at-full) |
| Redis | 30 MB | 356 MB | 808 MB | 3,533 MB | 356 MB | 802 MB | 1,633 MB |
| Linux kernel (slab) | 200 MB | 1,635 MB | 3,715 MB | 16,443 MB | 1,627 MB | 3,691 MB | 7,839 MB |
| MongoDB of API Maker | 110 MB | 117 MB | 64 MB | 61 MB | 125 MB | 66 MB | 52 MB |
| Sandboxes | 143 MB | 91 MB | 206 MB | 245 MB | 99 MB | 203 MB | 334 MB |
| Whole server, used | **813 MB** | **3,417 MB** | **6,937 MB** | **27,618 MB** | **3,465 MB** | **6,917 MB** | **13,942 MB** |
| Available | 149 MB | 499 MB | 1,005 MB | 4,478 MB | 451 MB | 1,024 MB | 2,050 MB |
| Swap used | 176 MB | 310 MB | 609 MB | 2,691 MB | 270 MB | 594 MB | 1,525 MB |
| API Maker at rest, no client | 103 MB | 110 MB | 118 MB | 121 MB | 109 MB | 118 MB | 117 MB |
| Per client : API Maker | [3.3 KB](/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html#per-client) | [3.1 KB](/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html#per-client) | [3.3 KB](/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html#per-client) | [3.2 KB](/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html#per-client) | [3.1 KB](/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html#per-client) | [3.3 KB](/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html#per-client) | [3.2 KB](/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html#per-client) |
| Per client : Linux kernel | 4.3 KB | 4.3 KB | 4.4 KB | 4.5 KB | 4.3 KB | 4.4 KB | 4.5 KB |
| Per client : Redis | 1.0 KB | 1.0 KB | 1.1 KB | 1.1 KB | 1.0 KB | 1.1 KB | 1.1 KB |
| Per client : in all | **8.6 KB** | **8.5 KB** | **8.7 KB** | **8.8 KB** | **8.5 KB** | **8.7 KB** | **8.8 KB** |
| Clients per GB | 121,927 | 123,507 | 120,250 | 118,483 | 123,507 | 120,250 | 118,886 |

## New clients per second { #connect }

| 100 clients at a time | [1 vCPU](/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html)<br><small>shared · 1 GB</small> | [2 vCPU](/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html)<br><small>shared · 4 GB</small> | [4 vCPU](/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html)<br><small>shared · 8 GB</small> | [8 vCPU](/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html)<br><small>shared · 32 GB</small> | [2 vCPU](/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html)<br><small>dedicated · 4 GB</small> | [4 vCPU](/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html)<br><small>dedicated · 8 GB</small> | [8 vCPU](/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html)<br><small>dedicated · 16 GB</small> |
|---|--:|--:|--:|--:|--:|--:|--:|
| Connect : the token of the API user | [**5,905**](/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html#connect-1-token) | [**9,799**](/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html#connect-1-token) | [**15,228**](/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html#connect-1-token) | [**24,511**](/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html#connect-1-token) | [**7,417**](/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html#connect-1-token) | [**13,849**](/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html#connect-1-token) | [**21,780**](/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html#connect-1-token) |
| Connect : both tokens | [**5,302**](/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html#connect-2-tokens) | [**9,504**](/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html#connect-2-tokens) | [**12,826**](/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html#connect-2-tokens) | [**24,719**](/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html#connect-2-tokens) | [**7,077**](/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html#connect-2-tokens) | [**12,535**](/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html#connect-2-tokens) | [**19,391**](/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html#connect-2-tokens) |
| Connect with both tokens and subscribe | [**2,602**](/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html#subscribe) | [**4,041**](/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html#subscribe) | [**7,009**](/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html#subscribe) | [**10,939**](/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html#subscribe) | [**3,464**](/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html#subscribe) | [**6,627**](/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html#subscribe) | [**10,093**](/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html#subscribe) |
| Subscribe to an event with a can user connect code | [**2,097**](/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html#can-user-connect) | [**3,438**](/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html#can-user-connect) | [**5,916**](/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html#can-user-connect) | [**9,280**](/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html#can-user-connect) | [**2,891**](/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html#can-user-connect) | [**5,533**](/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html#can-user-connect) | [**8,963**](/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html#can-user-connect) |
| Subscribe : the code reads the database | [**959**](/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html#can-user-connect-database) | [**1,605**](/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html#can-user-connect-database) | [**2,735**](/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html#can-user-connect-database) | [**4,381**](/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html#can-user-connect-database) | [**1,368**](/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html#can-user-connect-database) | [**2,046**](/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html#can-user-connect-database) | [**3,919**](/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html#can-user-connect-database) |
| Subscribe : the code reads the clock | [**1,960**](/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html#can-user-connect-sandbox) | [**3,031**](/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html#can-user-connect-sandbox) | [**5,243**](/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html#can-user-connect-sandbox) | [**7,741**](/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html#can-user-connect-sandbox) | [**2,550**](/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html#can-user-connect-sandbox) | [**4,505**](/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html#can-user-connect-sandbox) | [**7,543**](/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html#can-user-connect-sandbox) |
| Subscribed after, p50 | 33.2 ms | 21.5 ms | 12.5 ms | 7.91 ms | 25.1 ms | 13.4 ms | 8.85 ms |
| Subscribed after, p99 | 47.5 ms | 31.2 ms | 18.9 ms | 13.4 ms | 35.0 ms | 19.3 ms | 12.8 ms |

## Notifications { #notifications }

| How late : at a pace | [1 vCPU](/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html)<br><small>shared · 1 GB</small> | [2 vCPU](/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html)<br><small>shared · 4 GB</small> | [4 vCPU](/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html)<br><small>shared · 8 GB</small> | [8 vCPU](/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html)<br><small>shared · 32 GB</small> | [2 vCPU](/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html)<br><small>dedicated · 4 GB</small> | [4 vCPU](/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html)<br><small>dedicated · 8 GB</small> | [8 vCPU](/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html)<br><small>dedicated · 16 GB</small> |
|---|--:|--:|--:|--:|--:|--:|--:|
| A notification for one person : delivery p50 | [**2.51 ms**](/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html#one-person) | [**1.45 ms**](/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html#one-person) | [**1.06 ms**](/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html#one-person) | [**0.94 ms**](/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html#one-person) | [**1.74 ms**](/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html#one-person) | [**1.04 ms**](/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html#one-person) | [**0.83 ms**](/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html#one-person) |
| … p99 | 3.82 ms | 3.15 ms | 2.03 ms | 6.54 ms | 3.70 ms | 2.03 ms | 1.27 ms |
| A broadcast : delivery p50 | [**10.3 ms**](/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html#broadcast) | [**8.82 ms**](/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html#broadcast) | [**7.56 ms**](/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html#broadcast) | [**8.70 ms**](/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html#broadcast) | [**10.3 ms**](/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html#broadcast) | [**8.00 ms**](/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html#broadcast) | [**6.53 ms**](/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html#broadcast) |
| … p99 | 21.6 ms | 18.0 ms | 16.4 ms | 19.9 ms | 18.3 ms | 17.3 ms | 14.0 ms |
| Rows inserted in a table : delivery p50 | [**51.3 ms**](/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html#insert) | [**25.3 ms**](/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html#insert) | [**18.1 ms**](/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html#insert) | [**13.4 ms**](/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html#insert) | [**35.1 ms**](/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html#insert) | [**20.7 ms**](/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html#insert) | [**12.9 ms**](/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html#insert) |
| … p99 | 103 ms | 44.4 ms | 30.0 ms | 35.5 ms | 54.8 ms | 34.5 ms | 19.8 ms |

| How many : notifications a second | [1 vCPU](/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html)<br><small>shared · 1 GB</small> | [2 vCPU](/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html)<br><small>shared · 4 GB</small> | [4 vCPU](/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html)<br><small>shared · 8 GB</small> | [8 vCPU](/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html)<br><small>shared · 32 GB</small> | [2 vCPU](/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html)<br><small>dedicated · 4 GB</small> | [4 vCPU](/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html)<br><small>dedicated · 8 GB</small> | [8 vCPU](/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html)<br><small>dedicated · 16 GB</small> |
|---|--:|--:|--:|--:|--:|--:|--:|
| A notification for one person | [**5,216**](/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html#one-person) | [**7,562**](/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html#one-person) | [**13,441**](/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html#one-person) | [**21,208**](/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html#one-person) | [**6,618**](/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html#one-person) | [**12,791**](/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html#one-person) | [**21,001**](/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html#one-person) |
| … HTTP calls a second | 5,285 | 7,657 | 13,711 | 21,628 | 6,757 | 13,049 | 21,252 |
| A broadcast | [**72,245**](/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html#broadcast) | [**103,387**](/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html#broadcast) | [**147,974**](/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html#broadcast) | [**196,995**](/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html#broadcast) | [**69,874**](/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html#broadcast) | [**117,698**](/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html#broadcast) | [**206,570**](/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html#broadcast) |
| … HTTP calls a second | 73 | 105 | 150 | 199 | 71 | 120 | 209 |
| Rows inserted in a table | [**40,498**](/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html#insert) | [**59,275**](/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html#insert) | [**92,279**](/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html#insert) | [**136,942**](/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html#insert) | [**49,312**](/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html#insert) | [**76,505**](/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html#insert) | [**132,499**](/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html#insert) |
| … HTTP calls a second | 416 | 604 | 932 | 1,396 | 506 | 779 | 1,350 |

## With every client connected { #full }

|  | [1 vCPU](/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html)<br><small>shared · 1 GB</small> | [2 vCPU](/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html)<br><small>shared · 4 GB</small> | [4 vCPU](/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html)<br><small>shared · 8 GB</small> | [8 vCPU](/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html)<br><small>shared · 32 GB</small> | [2 vCPU](/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html)<br><small>dedicated · 4 GB</small> | [4 vCPU](/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html)<br><small>dedicated · 8 GB</small> | [8 vCPU](/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html)<br><small>dedicated · 16 GB</small> |
|---|--:|--:|--:|--:|--:|--:|--:|
| Clients connected | [26,484](/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html#full) | [338,016](/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html#full) | [801,972](/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html#full) | [3,662,564](/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html#full) | [338,006](/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html#full) | [795,888](/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html#full) | [1,732,035](/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html#full) |
| A notification for one person : delivery p50 | **2.49 ms** | **1.47 ms** | **1.22 ms** | **1.28 ms** | **1.76 ms** | **1.03 ms** | **0.87 ms** |
| … p99 | 7.48 ms | 3.27 ms | 2.44 ms | 121 ms | 3.03 ms | 1.99 ms | 1.47 ms |
| Notifications a second, one person each | 5,226 | 6,967 | 10,799 | 8,384 | 5,705 | 9,745 | 15,938 |
| Get all with both tokens, no client : req/s | 2,095 | 3,379 | 6,072 | 9,529 | 3,058 | 5,268 | 9,672 |
| Get all with both tokens, every client connected : req/s | **1,983** | **3,006** | **4,767** | **3,997** | **2,614** | **4,185** | **7,305** |

## A restart { #restart }

| API Maker restarts | [1 vCPU](/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html)<br><small>shared · 1 GB</small> | [2 vCPU](/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html)<br><small>shared · 4 GB</small> | [4 vCPU](/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html)<br><small>shared · 8 GB</small> | [8 vCPU](/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html)<br><small>shared · 32 GB</small> | [2 vCPU](/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html)<br><small>dedicated · 4 GB</small> | [4 vCPU](/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html)<br><small>dedicated · 8 GB</small> | [8 vCPU](/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html)<br><small>dedicated · 16 GB</small> |
|---|--:|--:|--:|--:|--:|--:|--:|
| Clients connected | [19,863](/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html#restart) | [253,512](/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html#restart) | [601,479](/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html#restart) | – | [253,504](/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html#restart) | [596,916](/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html#restart) | – |
| All back after | **10.0 s** | **90.0 s** | **189 s** | – | **159 s** | **189 s** | – |
| A client was away, p50 | 7.4 s | 48.9 s | 76.7 s | – | 68.7 s | 79.1 s | – |
| A client was away, p99 | 9.1 s | 78.2 s | 173 s | – | 96.5 s | 172 s | – |
| Every client leaves at once : sockets closed after | 1.5 s | 10.1 s | 18.0 s | – | 15.1 s | 23.4 s | – |
| … Redis forgot them after | 2.6 s | 13.8 s | 26.9 s | – | 16.1 s | 29.1 s | – |

## Several servers { #clusters }

The same 8 dedicated vCPUs and 16 GB for API Maker, as one server, two, and four, with MongoDB and Redis on a server of their own : [Scale to N users](/v4/docs/benchmarks/websockets/scaling.html).

| | [1 × 8 vCPU · 16 GB](/v4/docs/benchmarks/websockets/scaling.html#cluster-1x8) | [2 × 4 vCPU · 8 GB](/v4/docs/benchmarks/websockets/scaling.html#cluster-2x4) | [4 × 2 vCPU · 4 GB](/v4/docs/benchmarks/websockets/scaling.html#cluster-4x2) |
|---|--:|--:|--:|
| Clients connected at once | **2,022,026** | **1,915,960** | **1,619,372** |
| … on each server | 2,022,026 | 957,980 | 404,843 |
| Memory per client, in all | 8.8 KB | 8.8 KB | 8.6 KB |
| New clients a second (both tokens, a subscription) | **12,412** | **12,696** | **10,297** |
| … connect only, both tokens | 19,917 | 21,417 | 17,882 |
| A notification for one person : delivery p50 | 1.01 ms | 1.18 ms | 1.37 ms |
| … p99 | 1.72 ms | 1.80 ms | 2.51 ms |
| Notifications a second, one person each | 24,305 | 24,977 | 25,566 |
| Notifications a second, broadcast | 217,711 | 228,910 | 272,609 |
| One server stops : clients dropped | 1,516,519 of 1,516,519 (100 %) | 383,192 of 766,384 (50 %) | 242,906 of 971,623 (25 %) |
| … all back after | 221 s | 68.0 s | 38.0 s |

## The servers

| | [1 vCPU](/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html) | [2 vCPU](/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html) | [4 vCPU](/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html) | [8 vCPU](/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html) | [2 vCPU](/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html) | [4 vCPU](/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html) | [8 vCPU](/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html) |
|---|---|---|---|---|---|---|---|
| Plan | Nanode 1 GB<br><small>g6-nanode-1</small> | Linode 4 GB<br><small>g6-standard-2</small> | Linode 8 GB<br><small>g6-standard-4</small> | Linode 32 GB<br><small>g6-standard-8</small> | Dedicated 4 GB<br><small>g6-dedicated-2</small> | Dedicated 8 GB<br><small>g6-dedicated-4</small> | Dedicated 16 GB<br><small>g6-dedicated-8</small> |
| CPU | AMD EPYC 7642<br><small>shared cpu</small> | AMD EPYC 7642<br><small>shared cpu</small> | AMD EPYC 7642<br><small>shared cpu</small> | AMD EPYC 7642<br><small>shared cpu</small> | AMD EPYC 7642<br><small>dedicated cpu</small> | AMD EPYC 7642<br><small>dedicated cpu</small> | AMD EPYC 7642<br><small>dedicated cpu</small> |
| Memory | 1 GB | 4 GB | 8 GB | 32 GB | 4 GB | 8 GB | 16 GB |
| Price / month | $5 | $24 | $48 | $192 | $36 | $72 | $144 |
| Load generator | Dedicated 8 GB | Dedicated 8 GB | Dedicated 16 GB | Dedicated 64 GB | Dedicated 8 GB | Dedicated 16 GB | Dedicated 32 GB |
| … busy at most | 66 % | 98 % | 91 % | 85 % | 98 % | 90 % | 84 % |

How every number was taken : [How the WebSocket benchmarks are made](/v4/docs/benchmarks/websockets/methodology.html). The data : [benchmark dataset](https://apimaker.dev/json/benchmark_dataset.json) (`https://apimaker.dev/json/benchmark_dataset.json`).