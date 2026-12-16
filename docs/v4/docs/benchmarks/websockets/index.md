---
title: "API Maker WebSocket benchmarks : connections per server, memory per client, scaling"
description: "API Maker WebSocket benchmarks on 7 Linode servers - up to 3.66 million clients on one server, 8.5 to 8.8 KB per client, and how to scale."
keywords: API Maker WebSocket benchmark, WebSocket connections per server, concurrent WebSocket connections, memory per WebSocket connection, scale WebSockets, real-time notifications, can user connect code, emitEventWS, Redis pub/sub, autocannon, Linode, Rust WebSocket server
---

<nav class="am-bench-switch" aria-label="WebSocket benchmark servers"><div class="am-bench-switch__row am-bench-switch__row--shared"><span class="am-bench-switch__group">Shared CPU</span><div class="am-bench-switch__items"><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html">1 vCPU<small>1 GB · 26k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html">2 vCPU<small>4 GB · 338k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html">4 vCPU<small>8 GB · 802k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html">8 vCPU<small>32 GB · 3.66M clients</small></a></div></div><div class="am-bench-switch__row am-bench-switch__row--dedicated"><span class="am-bench-switch__group">Dedicated CPU</span><div class="am-bench-switch__items"><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html">2 vCPU<small>4 GB · 338k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html">4 vCPU<small>8 GB · 796k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html">8 vCPU<small>16 GB · 1.73M clients</small></a></div></div><div class="am-bench-switch__row am-bench-switch__row--compare"><span class="am-bench-switch__group">Compare</span><div class="am-bench-switch__items"><a class="am-bench-switch__item am-bench-switch__item--all is-current" href="/v4/docs/benchmarks/websockets/index.html" aria-current="page">WebSockets<small>the answers</small></a><a class="am-bench-switch__item am-bench-switch__item--all" href="/v4/docs/benchmarks/websockets/summary.html">All results<small>every server side by side</small></a><a class="am-bench-switch__item am-bench-switch__item--all" href="/v4/docs/benchmarks/websockets/scaling.html">Scale to N users<small>one server or many</small></a></div></div></nav>

<div class="am-hero am-bench-hero">
    <div class="am-hero__eyebrow"><i></i> WebSocket benchmarks · API Maker 4.0.0 · 7 servers and 3 clusters · measured 14 October 2026</div>
    <h1 class="am-hero__title">How many WebSocket users can API Maker hold ? <span>As many as the memory has room for.</span></h1>
    <p class="am-hero__lead">API Maker installed by its own installer on 7 Linode servers, from 1 to 8 vCPUs, its MongoDB and Redis on the same machine. A second server opened WebSocket clients, each with both tokens and a subscription of its own, until the server was full, and autocannon made the calls which notify them, 60 seconds a run : 50,167,783 clients let in, 214,875,630 notifications delivered. Every page shows the outputs and what each part of the server held in memory.</p>
    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Clients on one server · 8 vCPU, 32 GB</span>
            <span class="am-bench-kpi__value">3,662,564</span>
            <span class="am-bench-kpi__sub">connected at once · 1 vCPU, 1 GB : 26,484</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Memory per client</span>
            <span class="am-bench-kpi__value">8.5 to 8.8<small>KB</small></span>
            <span class="am-bench-kpi__sub">API Maker, the kernel and Redis together</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">New clients / second · 8 vCPU</span>
            <span class="am-bench-kpi__value">10,939</span>
            <span class="am-bench-kpi__sub">both tokens and a subscription · 1 vCPU : 2,602</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Notification delivered in</span>
            <span class="am-bench-kpi__value">0.83<small>ms</small></span>
            <span class="am-bench-kpi__sub">p50, from the HTTP call to the client</span>
        </div>
    </div>
</div>

## The answers

<div class="am-cards am-cards--wide">
    <a class="am-card am-card--green" href="#one-server"><span class="am-card__icon">1</span><span class="am-card__title">How many connections can one server hold ?</span><span class="am-card__text">26,484 on 1 vCPU and 1 GB, 3,662,564 on 8 vCPUs and 32 GB. Memory ends first, never the CPU.</span></a>
    <a class="am-card am-card--amber" href="#memory"><span class="am-card__icon">M</span><span class="am-card__title">How much memory when a server is full ?</span><span class="am-card__text">8.5 to 8.8 KB per client in all. Every part of each server, with every client connected.</span></a>
    <a class="am-card am-card--blue" href="#scale"><span class="am-card__icon">N</span><span class="am-card__title">How do we scale to N users ?</span><span class="am-card__text">More servers behind a load balancer, one Redis they share. The picture, and the rule to count the servers.</span></a>
    <a class="am-card am-card--purple" href="#big-or-small"><span class="am-card__icon">?</span><span class="am-card__title">One big server or several small ones ?</span><span class="am-card__text">The same 8 vCPUs and 16 GB as one, two and four servers, measured : 2.02M, 1.92M, 1.62M clients.</span></a>
    <a class="am-card am-card--blue" href="/v4/docs/benchmarks/websockets/scaling.html#architecture"><span class="am-card__icon">A</span><span class="am-card__title">What does the architecture look like ?</span><span class="am-card__text">The clients, a load balancer, API Maker servers which each hold their own clients, and the one Redis they share : the diagram, with what was measured.</span></a>
    <a class="am-card am-card--green" href="/v4/docs/benchmarks/websockets/summary.html#restart"><span class="am-card__icon">R</span><span class="am-card__title">What happens when a server restarts ?</span><span class="am-card__text">601,479 clients were all back after 189 s, in the memory they had before. When they all leave at once, their sockets are closed after 18.0 s.</span></a>
</div>

## How many connections one server holds { #one-server }

<figure class="am-bench-chart" aria-label="WebSocket clients connected at once">
    <figcaption class="am-bench-chart__head"><strong>WebSocket clients connected at once</strong><span class="am-bench-chart__legend"><span><i class="am-bench-key am-bench-key--shared"></i>Shared CPU</span><span><i class="am-bench-key am-bench-key--dedicated"></i>Dedicated CPU</span></span></figcaption>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html">1 vCPU · 1 GB</a><small>shared · $5 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--shared"><span class="am-bench-bar__fill" style="width:1.0%"></span><span class="am-bench-bar__value">26,484</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html">2 vCPU · 4 GB</a><small>shared · $24 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--shared"><span class="am-bench-bar__fill" style="width:7.8%"></span><span class="am-bench-bar__value">338,016</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html">4 vCPU · 8 GB</a><small>shared · $48 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--shared"><span class="am-bench-bar__fill" style="width:18.6%"></span><span class="am-bench-bar__value">801,972</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html">8 vCPU · 32 GB</a><small>shared · $192 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--shared"><span class="am-bench-bar__fill" style="width:85.0%"></span><span class="am-bench-bar__value">3,662,564</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html">2 vCPU · 4 GB</a><small>dedicated · $36 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:7.8%"></span><span class="am-bench-bar__value">338,006</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html">4 vCPU · 8 GB</a><small>dedicated · $72 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:18.5%"></span><span class="am-bench-bar__value">795,888</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html">8 vCPU · 16 GB</a><small>dedicated · $144 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:40.2%"></span><span class="am-bench-bar__value">1,732,035</span></span></span></div>
    <p class="am-bench-chart__note">Each client connected with both tokens and one subscription of its own, MongoDB, Redis and two sandboxes on the same server.</p>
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

A client which waits costs memory, and almost no CPU : the server pings it once a minute. So the number of clients a server holds follows its memory, shared or dedicated CPU alike. The page of each server gives every level of clients on the way, with what each part held.

## Memory when a server is full { #memory }

<div class="am-bench-stack-legend"><span><i class="am-bench-stack__seg--am"></i>API Maker</span><span><i class="am-bench-stack__seg--mongo"></i>MongoDB of API Maker</span><span><i class="am-bench-stack__seg--redis"></i>Redis</span><span><i class="am-bench-stack__seg--sandbox"></i>Sandboxes</span><span><i class="am-bench-stack__seg--os"></i>Linux : its sockets, Docker, the rest</span><span><i class="am-bench-stack__seg--free"></i>Available</span></div>

<div class="am-bench-mem"><span class="am-bench-mem__name"><a href="/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html#memory-at-full">1 vCPU · 1 GB</a></span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">26k clients</span><div class="am-bench-stack" role="img" aria-label="&lt;a href="/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html#memory-at-full"&gt;1 vCPU · 1 GB&lt;/a&gt; : 813 MB of 961 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:13.1%" title="API Maker : 126 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:11.5%" title="MongoDB of API Maker : 110 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:3.1%" title="Redis : 30 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:14.9%" title="Sandboxes : 143 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:42.0%" title="Linux : its sockets, Docker, the rest : 404 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name"><a href="/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html#memory-at-full">2 vCPU · 4 GB</a></span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">338k clients</span><div class="am-bench-stack" role="img" aria-label="&lt;a href="/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html#memory-at-full"&gt;2 vCPU · 4 GB&lt;/a&gt; : 3,417 MB of 3916 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:28.3%" title="API Maker : 1,110 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:3.0%" title="MongoDB of API Maker : 117 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:9.1%" title="Redis : 356 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:2.3%" title="Sandboxes : 91 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:44.5%" title="Linux : its sockets, Docker, the rest : 1,743 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name"><a href="/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html#memory-at-full">4 vCPU · 8 GB</a></span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">802k clients</span><div class="am-bench-stack" role="img" aria-label="&lt;a href="/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html#memory-at-full"&gt;4 vCPU · 8 GB&lt;/a&gt; : 6,937 MB of 7941 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:31.4%" title="API Maker : 2,495 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:0.8%" title="MongoDB of API Maker : 64 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:10.2%" title="Redis : 808 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:2.6%" title="Sandboxes : 206 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:42.4%" title="Linux : its sockets, Docker, the rest : 3,364 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name"><a href="/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html#memory-at-full">8 vCPU · 32 GB</a></span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">3.66M clients</span><div class="am-bench-stack" role="img" aria-label="&lt;a href="/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html#memory-at-full"&gt;8 vCPU · 32 GB&lt;/a&gt; : 27,618 MB of 32096 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:31.8%" title="API Maker : 10,196 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:0.2%" title="MongoDB of API Maker : 61 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:11.0%" title="Redis : 3,533 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:0.8%" title="Sandboxes : 245 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:42.3%" title="Linux : its sockets, Docker, the rest : 13,582 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name"><a href="/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html#memory-at-full">2 vCPU · 4 GB</a></span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">338k clients</span><div class="am-bench-stack" role="img" aria-label="&lt;a href="/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html#memory-at-full"&gt;2 vCPU · 4 GB&lt;/a&gt; : 3,465 MB of 3916 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:28.3%" title="API Maker : 1,108 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:3.2%" title="MongoDB of API Maker : 125 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:9.1%" title="Redis : 356 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:2.5%" title="Sandboxes : 99 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:45.4%" title="Linux : its sockets, Docker, the rest : 1,778 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name"><a href="/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html#memory-at-full">4 vCPU · 8 GB</a></span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">796k clients</span><div class="am-bench-stack" role="img" aria-label="&lt;a href="/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html#memory-at-full"&gt;4 vCPU · 8 GB&lt;/a&gt; : 6,917 MB of 7941 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:31.2%" title="API Maker : 2,474 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:0.8%" title="MongoDB of API Maker : 66 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:10.1%" title="Redis : 802 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:2.6%" title="Sandboxes : 203 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:42.5%" title="Linux : its sockets, Docker, the rest : 3,372 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name"><a href="/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html#memory-at-full">8 vCPU · 16 GB</a></span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">1.73M clients</span><div class="am-bench-stack" role="img" aria-label="&lt;a href="/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html#memory-at-full"&gt;8 vCPU · 16 GB&lt;/a&gt; : 13,942 MB of 15992 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:32.4%" title="API Maker : 5,179 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:0.3%" title="MongoDB of API Maker : 52 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:10.2%" title="Redis : 1,633 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:2.1%" title="Sandboxes : 334 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:42.2%" title="Linux : its sockets, Docker, the rest : 6,743 MB"></span></div></div></div>

| Server | Clients | API Maker | Redis | Linux kernel | Per client : API Maker · kernel · Redis | Per client, in all |
|---|--:|--:|--:|--:|--:|--:|
| [1 vCPU · 1 GB](/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html#memory-at-full) | 26,484 | **126 MB** | 30 MB | 200 MB | 3.3 · 4.3 · 1.0 KB | **8.6 KB** |
| [2 vCPU · 4 GB](/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html#memory-at-full) | 338,016 | **1,110 MB** | 356 MB | 1,635 MB | 3.1 · 4.3 · 1.0 KB | **8.5 KB** |
| [4 vCPU · 8 GB](/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html#memory-at-full) | 801,972 | **2,495 MB** | 808 MB | 3,715 MB | 3.3 · 4.4 · 1.1 KB | **8.7 KB** |
| [8 vCPU · 32 GB](/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html#memory-at-full) | 3,662,564 | **10,196 MB** | 3,533 MB | 16,443 MB | 3.2 · 4.5 · 1.1 KB | **8.8 KB** |
| [2 vCPU · 4 GB](/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html#memory-at-full) | 338,006 | **1,108 MB** | 356 MB | 1,627 MB | 3.1 · 4.3 · 1.0 KB | **8.5 KB** |
| [4 vCPU · 8 GB](/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html#memory-at-full) | 795,888 | **2,474 MB** | 802 MB | 3,691 MB | 3.3 · 4.4 · 1.1 KB | **8.7 KB** |
| [8 vCPU · 16 GB](/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html#memory-at-full) | 1,732,035 | **5,179 MB** | 1,633 MB | 7,839 MB | 3.2 · 4.5 · 1.1 KB | **8.8 KB** |

## Scale to N users { #scale }

<div class="am-diagram">
<svg viewBox="0 0 760 392" role="img" aria-label="How API Maker serves N WebSocket users : the clients keep a WebSocket open to a load balancer, which passes each one to an API Maker server ; every server holds the clients which reached it, about 8 to 9 KB each ; all the servers share one Redis, which keeps a key and a channel per subscription and carries every notification to the server which holds the client, and one MongoDB. More users : more servers.">
<title>N WebSocket users : a load balancer, API Maker servers which each hold their clients, one Redis they share</title>
<defs>
    <marker id="wsn-arr" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0.5 L8 4 L0 7.5 Z" class="am-d__arrow am-d__arrow--req"/></marker>
    <marker id="wsn-arr-ok" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0.5 L8 4 L0 7.5 Z" class="am-d__arrow am-d__arrow--ok"/></marker>
    <marker id="wsn-arr-your" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0.5 L8 4 L0 7.5 Z" class="am-d__arrow am-d__arrow--your"/></marker>
</defs>

<!-- the users -->
<rect x="150" y="10" width="458" height="44" rx="9" class="am-d__node am-d__node--req"/><text x="379" y="28" text-anchor="middle" class="am-d__t">N users : browsers, mobile apps, devices</text><text x="379" y="41" text-anchor="middle" class="am-d__x">each keeps one WebSocket open : wss://ws.example.com/?x-am-authorization=…&x-am-user-authorization=…</text>
<path d="M379 54 V78" class="am-d__wire am-d__wire--req am-d__flow" marker-end="url(#wsn-arr)"/>

<!-- the load balancer -->
<rect x="150" y="78" width="458" height="44" rx="9" class="am-d__node "/><text x="379" y="96" text-anchor="middle" class="am-d__t">Load balancer : Caddy, HAProxy, or the one of your cloud</text><text x="379" y="109" text-anchor="middle" class="am-d__x">ends TLS, hands each WebSocket to one server. No sticky session : a WebSocket stays where it connected</text>

<!-- the servers -->
<rect x="140" y="136" width="478" height="100" rx="12" class="am-d__node am-d__node--am"/>
<rect x="150" y="150" width="142" height="74" rx="9" class="am-d__node am-d__node--raised"/><text x="221" y="168" text-anchor="middle" class="am-d__t">API Maker server 1</text><text x="221" y="181" text-anchor="middle" class="am-d__x">holds the clients which</text><text x="221" y="194" text-anchor="middle" class="am-d__x">reached it : a socket,</text><text x="221" y="207" text-anchor="middle" class="am-d__x am-d__c--blue">about 8 to 9 KB each</text>
<path d="M221 122 V150" class="am-d__wire am-d__wire--req am-d__flow" marker-end="url(#wsn-arr)"/>
<path d="M221 224 V262" class="am-d__wire am-d__wire--ok am-d__flow am-d__flow--back" marker-start="url(#wsn-arr-ok)"/>
<rect x="308" y="150" width="142" height="74" rx="9" class="am-d__node am-d__node--raised"/><text x="379" y="168" text-anchor="middle" class="am-d__t">API Maker server 2</text><text x="379" y="181" text-anchor="middle" class="am-d__x">holds the clients which</text><text x="379" y="194" text-anchor="middle" class="am-d__x">reached it : a socket,</text><text x="379" y="207" text-anchor="middle" class="am-d__x am-d__c--blue">about 8 to 9 KB each</text>
<path d="M379 122 V150" class="am-d__wire am-d__wire--req am-d__flow" marker-end="url(#wsn-arr)"/>
<path d="M379 224 V262" class="am-d__wire am-d__wire--ok am-d__flow am-d__flow--back" marker-start="url(#wsn-arr-ok)"/>
<rect x="466" y="150" width="142" height="74" rx="9" class="am-d__node am-d__node--raised"/><text x="537" y="168" text-anchor="middle" class="am-d__t">API Maker server 3</text><text x="537" y="181" text-anchor="middle" class="am-d__x">holds the clients which</text><text x="537" y="194" text-anchor="middle" class="am-d__x">reached it : a socket,</text><text x="537" y="207" text-anchor="middle" class="am-d__x am-d__c--blue">about 8 to 9 KB each</text>
<path d="M537 122 V150" class="am-d__wire am-d__wire--req am-d__flow" marker-end="url(#wsn-arr)"/>
<path d="M537 224 V262" class="am-d__wire am-d__wire--ok am-d__flow am-d__flow--back" marker-start="url(#wsn-arr-ok)"/>
<text x="458" y="147" text-anchor="middle" class="am-d__tag am-d__c--blue">API Maker servers</text>

<!-- one more -->
<rect x="632" y="150" width="116" height="74" rx="9" class="am-d__node am-d__node--your am-d__fill--your"/>
<text x="690" y="170" text-anchor="middle" class="am-d__t am-d__c--purple">+ 1 server</text>
<text x="690" y="185" text-anchor="middle" class="am-d__x">+ 26k to 3.66M clients,</text>
<text x="690" y="198" text-anchor="middle" class="am-d__x">by its memory.</text>
<text x="690" y="211" text-anchor="middle" class="am-d__x">Nothing else changes</text>

<!-- redis and mongodb -->
<rect x="150" y="262" width="300" height="62" rx="9" class="am-d__node am-d__node--ok am-d__fill--ok"/><text x="300" y="280" text-anchor="middle" class="am-d__t">Redis of API Maker (internal)</text><text x="300" y="293" text-anchor="middle" class="am-d__x">a key and a channel for every subscription :</text><text x="300" y="306" text-anchor="middle" class="am-d__x am-d__c--green">about 1.0 to 1.1 KB per client · carries every notification</text><text x="300" y="319" text-anchor="middle" class="am-d__x">to the server which holds the client</text>
<rect x="466" y="262" width="142" height="62" rx="9" class="am-d__node "/><text x="537" y="280" text-anchor="middle" class="am-d__t">MongoDB of API Maker</text><text x="537" y="293" text-anchor="middle" class="am-d__x">accounts, events, groups,</text><text x="537" y="306" text-anchor="middle" class="am-d__x">the can user connect code</text><text x="537" y="319" text-anchor="middle" class="am-d__x">(read once, then kept)</text>

<!-- what notifies -->
<rect x="12" y="150" width="116" height="74" rx="9" class="am-d__node am-d__node--your am-d__fill--your"/><text x="70" y="168" text-anchor="middle" class="am-d__t am-d__c--purple">What notifies</text><text x="70" y="181" text-anchor="middle" class="am-d__x">an API call which</text><text x="70" y="194" text-anchor="middle" class="am-d__x">succeeds, on any server,</text><text x="70" y="207" text-anchor="middle" class="am-d__code">or emitEventWS(…)</text>
<path d="M70 224 V293 H150" class="am-d__wire am-d__wire--your am-d__flow" marker-end="url(#wsn-arr-your)"/>
<text x="76" y="252" class="am-d__x am-d__c--purple">publish</text>

<!-- the rule -->
<rect x="12" y="338" width="736" height="44" rx="9" class="am-d__node"/>
<text x="24" y="356" class="am-d__t">Servers = N ÷ clients one server holds, + 1 spare.</text>
<text x="24" y="371" class="am-d__x">Memory of the API servers : N × 8 to 9 KB, over the servers. Memory of Redis : N × 1.0 to 1.1 KB per subscription. Measured : 1,915,960 clients on 2 servers, 1,619,372 on 4.</text>
</svg>
</div>

A WebSocket stays on the server it reached, and what is said to a client can come from any server : the server which answers an API call, or runs `emitEventWS`, publishes the notification in Redis, and the server which holds the client sends it. So more users are more servers, and nothing else : no sticky session, no broker to add. How it was measured, and what ends first : [Scale to N users](/v4/docs/benchmarks/websockets/scaling.html).

## One big server or several small ones { #big-or-small }

The same 8 dedicated vCPUs and 16 GB for API Maker, at the same price, as one server, two, and four ; MongoDB and Redis on a server of their own each time.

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

Several servers hold about what one big server holds, and lose only their share of the clients when one of them stops. [The whole comparison](/v4/docs/benchmarks/websockets/scaling.html#big-or-small).

## New clients and notifications { #rates }

<figure class="am-bench-chart" aria-label="New clients per second : both tokens and a subscription">
    <figcaption class="am-bench-chart__head"><strong>New clients per second : both tokens and a subscription</strong><span class="am-bench-chart__legend"><span><i class="am-bench-key am-bench-key--shared"></i>Shared CPU</span><span><i class="am-bench-key am-bench-key--dedicated"></i>Dedicated CPU</span></span></figcaption>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html">1 vCPU · 1 GB</a><small>shared · $5 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--shared"><span class="am-bench-bar__fill" style="width:20.2%"></span><span class="am-bench-bar__value">2,602</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html">2 vCPU · 4 GB</a><small>shared · $24 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--shared"><span class="am-bench-bar__fill" style="width:31.4%"></span><span class="am-bench-bar__value">4,041</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html">4 vCPU · 8 GB</a><small>shared · $48 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--shared"><span class="am-bench-bar__fill" style="width:54.5%"></span><span class="am-bench-bar__value">7,009</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html">8 vCPU · 32 GB</a><small>shared · $192 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--shared"><span class="am-bench-bar__fill" style="width:85.0%"></span><span class="am-bench-bar__value">10,939</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html">2 vCPU · 4 GB</a><small>dedicated · $36 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:26.9%"></span><span class="am-bench-bar__value">3,464</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html">4 vCPU · 8 GB</a><small>dedicated · $72 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:51.5%"></span><span class="am-bench-bar__value">6,627</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html">8 vCPU · 16 GB</a><small>dedicated · $144 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:78.4%"></span><span class="am-bench-bar__value">10,093</span></span></span></div>
    <p class="am-bench-chart__note">100 clients at a time connect, subscribe and leave, for 60 seconds.</p>
</figure>

<figure class="am-bench-chart" aria-label="Notifications per second : a broadcast to 1,000 clients">
    <figcaption class="am-bench-chart__head"><strong>Notifications per second : a broadcast to 1,000 clients</strong><span class="am-bench-chart__legend"><span><i class="am-bench-key am-bench-key--shared"></i>Shared CPU</span><span><i class="am-bench-key am-bench-key--dedicated"></i>Dedicated CPU</span></span></figcaption>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html">1 vCPU · 1 GB</a><small>shared · $5 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--shared"><span class="am-bench-bar__fill" style="width:29.7%"></span><span class="am-bench-bar__value">72,245</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html">2 vCPU · 4 GB</a><small>shared · $24 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--shared"><span class="am-bench-bar__fill" style="width:42.5%"></span><span class="am-bench-bar__value">103,387</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html">4 vCPU · 8 GB</a><small>shared · $48 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--shared"><span class="am-bench-bar__fill" style="width:60.9%"></span><span class="am-bench-bar__value">147,974</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html">8 vCPU · 32 GB</a><small>shared · $192 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--shared"><span class="am-bench-bar__fill" style="width:81.1%"></span><span class="am-bench-bar__value">196,995</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html">2 vCPU · 4 GB</a><small>dedicated · $36 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:28.8%"></span><span class="am-bench-bar__value">69,874</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html">4 vCPU · 8 GB</a><small>dedicated · $72 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:48.4%"></span><span class="am-bench-bar__value">117,698</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html">8 vCPU · 16 GB</a><small>dedicated · $144 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:85.0%"></span><span class="am-bench-bar__value">206,570</span></span></span></div>
    <p class="am-bench-chart__note">autocannon calls the emit event WS API as fast as the server takes ; what the clients received each second.</p>
</figure>

## The servers

### Shared CPU

<div class="am-cards am-cards--wide">
    <a class="am-card am-card--green" href="/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html">
        <span class="am-card__icon">1</span>
        <span class="am-card__title">1 vCPU · 1 GB RAM · Shared CPU</span>
        <span class="am-card__text">Linode Nanode 1 GB, $5 a month. 26,484 clients connected at once, 8.6 KB each. 2,602 new clients a second, a notification delivered in 2.51 ms.</span>
        <span class="am-card__meta">14 October 2026 · 1,178,093 clients let in, 8,974,494 notifications</span>
    </a>
    <a class="am-card am-card--green" href="/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html">
        <span class="am-card__icon">2</span>
        <span class="am-card__title">2 vCPU · 4 GB RAM · Shared CPU</span>
        <span class="am-card__text">Linode 4 GB, $24 a month. 338,016 clients connected at once, 8.5 KB each. 4,041 new clients a second, a notification delivered in 1.45 ms.</span>
        <span class="am-card__meta">14 October 2026 · 2,479,554 clients let in, 12,715,952 notifications</span>
    </a>
    <a class="am-card am-card--green" href="/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html">
        <span class="am-card__icon">4</span>
        <span class="am-card__title">4 vCPU · 8 GB RAM · Shared CPU</span>
        <span class="am-card__text">Linode 8 GB, $48 a month. 801,972 clients connected at once, 8.7 KB each. 7,009 new clients a second, a notification delivered in 1.06 ms.</span>
        <span class="am-card__meta">14 October 2026 · 4,344,936 clients let in, 18,566,111 notifications</span>
    </a>
    <a class="am-card am-card--green" href="/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html">
        <span class="am-card__icon">8</span>
        <span class="am-card__title">8 vCPU · 32 GB RAM · Shared CPU</span>
        <span class="am-card__text">Linode 32 GB, $192 a month. 3,662,564 clients connected at once, 8.8 KB each. 10,939 new clients a second, a notification delivered in 0.94 ms.</span>
        <span class="am-card__meta">14 October 2026 · 8,562,774 clients let in, 22,866,139 notifications</span>
    </a>
</div>

### Dedicated CPU

<div class="am-cards am-cards--wide">
    <a class="am-card am-card--blue" href="/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html">
        <span class="am-card__icon">2</span>
        <span class="am-card__title">2 vCPU · 4 GB RAM · Dedicated CPU</span>
        <span class="am-card__text">Linode Dedicated 4 GB, $36 a month. 338,006 clients connected at once, 8.5 KB each. 3,464 new clients a second, a notification delivered in 1.74 ms.</span>
        <span class="am-card__meta">14 October 2026 · 2,080,093 clients let in, 9,736,661 notifications</span>
    </a>
    <a class="am-card am-card--blue" href="/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html">
        <span class="am-card__icon">4</span>
        <span class="am-card__title">4 vCPU · 8 GB RAM · Dedicated CPU</span>
        <span class="am-card__text">Linode Dedicated 8 GB, $72 a month. 795,888 clients connected at once, 8.7 KB each. 6,627 new clients a second, a notification delivered in 1.04 ms.</span>
        <span class="am-card__meta">14 October 2026 · 4,102,260 clients let in, 15,486,511 notifications</span>
    </a>
    <a class="am-card am-card--blue" href="/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html">
        <span class="am-card__icon">8</span>
        <span class="am-card__title">8 vCPU · 16 GB RAM · Dedicated CPU</span>
        <span class="am-card__text">Linode Dedicated 16 GB, $144 a month. 1,732,035 clients connected at once, 8.8 KB each. 10,093 new clients a second, a notification delivered in 0.83 ms.</span>
        <span class="am-card__meta">14 October 2026 · 6,038,773 clients let in, 23,621,794 notifications</span>
    </a>
</div>

## How it is measured

<ol class="am-steps">
<li><strong>A real installation</strong> API Maker is installed by its <a href="/v4/docs/getting-started/install-on-server.html">installer</a> with its default answers, MongoDB and Redis in Docker on the same server. Nothing else runs : no reverse proxy, no other database.</li>
<li><strong>Real clients, from a second server</strong> A dedicated server of the same data centre opens the WebSocket clients, from 11 addresses of its own (one address reaches one port of a server about 64,000 times). A client connects with both tokens, is told <code>CONNECTED</code>, sends one <code>REGISTER</code> with a condition of its own, and answers the pings of the server.</li>
<li><strong>autocannon makes the HTTP calls</strong> The calls which notify the clients (the emit event WS API, the insert API of a table) and get all are made by autocannon, as in the API benchmarks. The clients count what they are told, and how late.</li>
<li><strong>60 seconds a run</strong> Every measured run lasts 60 seconds, after a warm-up. Clients which were refused, notifications which did not arrive and calls which failed are counted.</li>
<li><strong>Clients are added until the server is full</strong> Level after level, each held 30 seconds while the server is sampled (the last one 60). The run stops when what is available, less what Linux moved to the swap since the clients began to connect, is under 5 % of the memory of the server, or when it lets nobody else in : the clients fit in memory, not in the swap.</li>
<li><strong>Memory and CPU every second</strong> The server samples its memory, its CPU, the API Maker process, every container, the sockets of the kernel and the table of its firewall while the clients are there.</li>
</ol>

The whole method, the events, the can user connect codes and the commands : [How the WebSocket benchmarks are made](/v4/docs/benchmarks/websockets/methodology.html). The data is the [API Maker benchmark dataset](https://apimaker.dev/json/benchmark_dataset.json) (`https://apimaker.dev/json/benchmark_dataset.json`). The APIs themselves : [API benchmarks](/v4/docs/benchmarks/index.html).

## Questions

### How many WebSocket connections can one API Maker server hold ?

As many as its memory has room for : 26,484 on 1 shared vCPU and 1 GB, 338,016 on 2 shared vCPUs and 4 GB, 801,972 on 4 shared vCPUs and 8 GB, 3,662,564 on 8 shared vCPUs and 32 GB, 338,006 on 2 dedicated vCPUs and 4 GB, 795,888 on 4 dedicated vCPUs and 8 GB, 1,732,035 on 8 dedicated vCPUs and 16 GB, with MongoDB, Redis and two sandboxes on the same machine. A client which waits costs 8.5 to 8.8 KB of the server in all, and almost no CPU.

### How much memory does a WebSocket connection use ?

8.5 to 8.8 KB in all on the servers measured, for a client connected with both tokens and one subscription : most of it in the API Maker process, the rest in the Linux kernel (the socket) and in Redis (the subscription).

### How do I scale to N WebSocket users ?

Add API Maker servers behind a load balancer : each holds the clients which reached it, and they share one Redis, which carries every notification to the server which holds the client. Count the servers from the memory : N users × 8.5 to 8.8 KB, plus one spare server. Measured : 1,915,960 clients on 2 servers, 1,619,372 on 4 servers. See [Scale to N users](/v4/docs/benchmarks/websockets/scaling.html).

### One big server or several small ones ?

For the same price, they hold about the same number of clients : 2,022,026 on 1 × 8 vCPU · 16 GB, 1,915,960 on 2 × 4 vCPU · 8 GB, 1,619,372 on 4 × 2 vCPU · 4 GB. Several servers lose only a part of the clients when one of them stops, and can be restarted one at a time ; one big server has less to run. See [Scale to N users](/v4/docs/benchmarks/websockets/scaling.html).

### How fast are WebSocket notifications ?

A notification for one person reached its client in 0.8 to 2.5 ms (p50) from the HTTP call which emitted it, at 1,000 notifications a second. In a broadcast, a server told up to 206,570 clients a second.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "How many WebSocket connections can one API Maker server hold ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "As many as its memory has room for : 26,484 on 1 shared vCPU and 1 GB, 338,016 on 2 shared vCPUs and 4 GB, 801,972 on 4 shared vCPUs and 8 GB, 3,662,564 on 8 shared vCPUs and 32 GB, 338,006 on 2 dedicated vCPUs and 4 GB, 795,888 on 4 dedicated vCPUs and 8 GB, 1,732,035 on 8 dedicated vCPUs and 16 GB, with MongoDB, Redis and two sandboxes on the same machine. A client which waits costs 8.5 to 8.8 KB of the server in all, and almost no CPU."
      }
    },
    {
      "@type": "Question",
      "name": "How much memory does a WebSocket connection use ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "8.5 to 8.8 KB in all on the servers measured, for a client connected with both tokens and one subscription : most of it in the API Maker process, the rest in the Linux kernel (the socket) and in Redis (the subscription)."
      }
    },
    {
      "@type": "Question",
      "name": "How do I scale to N WebSocket users ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Add API Maker servers behind a load balancer : each holds the clients which reached it, and they share one Redis, which carries every notification to the server which holds the client. Count the servers from the memory : N users × 8.5 to 8.8 KB, plus one spare server. Measured : 1,915,960 clients on 2 servers, 1,619,372 on 4 servers. See Scale to N users."
      }
    },
    {
      "@type": "Question",
      "name": "One big server or several small ones ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "For the same price, they hold about the same number of clients : 2,022,026 on 1 × 8 vCPU · 16 GB, 1,915,960 on 2 × 4 vCPU · 8 GB, 1,619,372 on 4 × 2 vCPU · 4 GB. Several servers lose only a part of the clients when one of them stops, and can be restarted one at a time ; one big server has less to run. See Scale to N users."
      }
    },
    {
      "@type": "Question",
      "name": "How fast are WebSocket notifications ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "A notification for one person reached its client in 0.8 to 2.5 ms (p50) from the HTTP call which emitted it, at 1,000 notifications a second. In a broadcast, a server told up to 206,570 clients a second."
      }
    }
  ]
}
</script>
