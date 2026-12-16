---
title: "API Maker benchmarks : requests per second and memory on real servers"
description: "API Maker benchmarks on 7 Linode servers, 1 to 8 vCPUs, shared and dedicated : requests per second, latency and memory on MongoDB, PostgreSQL and MySQL."
keywords: API Maker benchmark, API Maker performance, requests per second, REST API benchmark, autocannon, MongoDB, PostgreSQL, MySQL, latency, memory usage, Linode, shared CPU, dedicated CPU, Rust API server
---

<nav class="am-bench-switch" aria-label="Benchmark servers"><div class="am-bench-switch__row am-bench-switch__row--shared"><span class="am-bench-switch__group">Shared CPU</span><div class="am-bench-switch__items"><a class="am-bench-switch__item" href="/v4/docs/benchmarks/linode-shared-1-vcpu-1gb.html">1 vCPU<small>1 GB · $5</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/linode-shared-2-vcpu-4gb.html">2 vCPU<small>4 GB · $24</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/linode-shared-4-vcpu-8gb.html">4 vCPU<small>8 GB · $48</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/linode-shared-8-vcpu-32gb.html">8 vCPU<small>32 GB · $192</small></a></div></div><div class="am-bench-switch__row am-bench-switch__row--dedicated"><span class="am-bench-switch__group">Dedicated CPU</span><div class="am-bench-switch__items"><a class="am-bench-switch__item" href="/v4/docs/benchmarks/linode-dedicated-2-vcpu-4gb.html">2 vCPU<small>4 GB · $36</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/linode-dedicated-4-vcpu-8gb.html">4 vCPU<small>8 GB · $72</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/linode-dedicated-8-vcpu-16gb.html">8 vCPU<small>16 GB · $144</small></a></div></div><div class="am-bench-switch__row am-bench-switch__row--compare"><span class="am-bench-switch__group">Compare</span><div class="am-bench-switch__items"><a class="am-bench-switch__item am-bench-switch__item--all" href="/v4/docs/benchmarks/summary.html">All results<small>every server side by side</small></a></div></div></nav>

<div class="am-hero am-bench-hero">
    <div class="am-hero__eyebrow"><i></i> Benchmarks · API Maker 4.0.0 · 7 servers · measured 12 October 2026</div>
    <h1 class="am-hero__title">How fast is API Maker ? <span>Measured, not promised.</span></h1>
    <p class="am-hero__lead">API Maker installed by its own installer on 7 Linode servers, from 1 to 8 vCPUs, shared and dedicated CPU, its databases on the same machine. Every API loaded for 15 seconds by autocannon from a second server, two rounds each, on MongoDB, PostgreSQL and MySQL : 136,821,729 requests, 0 errors. Every page shows the full autocannon output and what each part of the server held in memory.</p>
    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Get all · 8 vCPU dedicated</span>
            <span class="am-bench-kpi__value">12,640<small>req/s</small></span>
            <span class="am-bench-kpi__sub">a whole table, MongoDB · 1 vCPU : 2,435</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Get by id, cached · 8 vCPU</span>
            <span class="am-bench-kpi__value">47,980<small>req/s</small></span>
            <span class="am-bench-kpi__sub">answered from Redis · 1 vCPU : 12,140</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Custom API · 8 vCPU</span>
            <span class="am-bench-kpi__value">8,893<small>req/s</small></span>
            <span class="am-bench-kpi__sub">TypeScript, get all inside, run in the server · in the sandbox 7,569</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">API Maker memory</span>
            <span class="am-bench-kpi__value">84<small>MB</small></span>
            <span class="am-bench-kpi__sub">the process at rest · up to 112 MB on 8 vCPUs</span>
        </div>
    </div>
</div>

<!-- am-video: why-rust -->

## The servers

### Shared CPU

<div class="am-cards am-cards--wide">
    <a class="am-card am-card--green" href="/v4/docs/benchmarks/linode-shared-1-vcpu-1gb.html">
        <span class="am-card__icon">1</span>
        <span class="am-card__title">1 vCPU · 1 GB RAM · Shared CPU</span>
        <span class="am-card__text">Linode Nanode 1 GB (g6-nanode-1), $5 a month. Get all 2,435 req/s, get by id cached 12,140 req/s, custom API 1,909 req/s (MongoDB).</span>
        <span class="am-card__meta">12 October 2026 · 8,390,598 requests, 0 errors</span>
    </a>
    <a class="am-card am-card--green" href="/v4/docs/benchmarks/linode-shared-2-vcpu-4gb.html">
        <span class="am-card__icon">2</span>
        <span class="am-card__title">2 vCPU · 4 GB RAM · Shared CPU</span>
        <span class="am-card__text">Linode 4 GB (g6-standard-2), $24 a month. Get all 4,692 req/s, get by id cached 18,970 req/s, custom API 3,178 req/s (MongoDB).</span>
        <span class="am-card__meta">12 October 2026 · 13,338,901 requests, 0 errors</span>
    </a>
    <a class="am-card am-card--green" href="/v4/docs/benchmarks/linode-shared-4-vcpu-8gb.html">
        <span class="am-card__icon">4</span>
        <span class="am-card__title">4 vCPU · 8 GB RAM · Shared CPU</span>
        <span class="am-card__text">Linode 8 GB (g6-standard-4), $48 a month. Get all 7,423 req/s, get by id cached 26,444 req/s, custom API 5,178 req/s (MongoDB).</span>
        <span class="am-card__meta">12 October 2026 · 19,370,117 requests, 0 errors</span>
    </a>
    <a class="am-card am-card--green" href="/v4/docs/benchmarks/linode-shared-8-vcpu-32gb.html">
        <span class="am-card__icon">8</span>
        <span class="am-card__title">8 vCPU · 32 GB RAM · Shared CPU</span>
        <span class="am-card__text">Linode 32 GB (g6-standard-8), $192 a month. Get all 11,002 req/s, get by id cached 44,564 req/s, custom API 8,062 req/s (MongoDB).</span>
        <span class="am-card__meta">12 October 2026 · 30,678,581 requests, 0 errors</span>
    </a>
</div>

### Dedicated CPU

<div class="am-cards am-cards--wide">
    <a class="am-card am-card--blue" href="/v4/docs/benchmarks/linode-dedicated-2-vcpu-4gb.html">
        <span class="am-card__icon">2</span>
        <span class="am-card__title">2 vCPU · 4 GB RAM · Dedicated CPU</span>
        <span class="am-card__text">Linode Dedicated 4 GB (g6-dedicated-2), $36 a month. Get all 3,712 req/s, get by id cached 16,455 req/s, custom API 2,591 req/s (MongoDB).</span>
        <span class="am-card__meta">12 October 2026 · 10,989,400 requests, 0 errors</span>
    </a>
    <a class="am-card am-card--blue" href="/v4/docs/benchmarks/linode-dedicated-4-vcpu-8gb.html">
        <span class="am-card__icon">4</span>
        <span class="am-card__title">4 vCPU · 8 GB RAM · Dedicated CPU</span>
        <span class="am-card__text">Linode Dedicated 8 GB (g6-dedicated-4), $72 a month. Get all 7,614 req/s, get by id cached 32,588 req/s, custom API 5,228 req/s (MongoDB).</span>
        <span class="am-card__meta">12 October 2026 · 21,624,231 requests, 0 errors</span>
    </a>
    <a class="am-card am-card--blue" href="/v4/docs/benchmarks/linode-dedicated-8-vcpu-16gb.html">
        <span class="am-card__icon">8</span>
        <span class="am-card__title">8 vCPU · 16 GB RAM · Dedicated CPU</span>
        <span class="am-card__text">Linode Dedicated 16 GB (g6-dedicated-8), $144 a month. Get all 12,640 req/s, get by id cached 47,980 req/s, custom API 8,893 req/s (MongoDB).</span>
        <span class="am-card__meta">12 October 2026 · 32,429,901 requests, 0 errors</span>
    </a>
</div>

## Results at a glance

<figure class="am-bench-chart" aria-label="Get all, public : requests per second">
    <figcaption class="am-bench-chart__head"><strong>Get all, public : requests per second</strong><span class="am-bench-chart__legend"><span><i class="am-bench-key am-bench-key--mongodb"></i>MongoDB</span><span><i class="am-bench-key am-bench-key--postgres"></i>PostgreSQL</span><span><i class="am-bench-key am-bench-key--mysql"></i>MySQL</span></span></figcaption>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/linode-shared-1-vcpu-1gb.html">1 vCPU · 1 GB</a><small>shared · $5 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:15.0%"></span><span class="am-bench-bar__value">2,435</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:23.3%"></span><span class="am-bench-bar__value">3,787</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:28.4%"></span><span class="am-bench-bar__value">4,623</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/linode-shared-2-vcpu-4gb.html">2 vCPU · 4 GB</a><small>shared · $24 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:28.9%"></span><span class="am-bench-bar__value">4,692</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:34.3%"></span><span class="am-bench-bar__value">5,577</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:41.0%"></span><span class="am-bench-bar__value">6,660</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/linode-shared-4-vcpu-8gb.html">4 vCPU · 8 GB</a><small>shared · $48 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:45.7%"></span><span class="am-bench-bar__value">7,423</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:51.6%"></span><span class="am-bench-bar__value">8,395</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:57.7%"></span><span class="am-bench-bar__value">9,375</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/linode-shared-8-vcpu-32gb.html">8 vCPU · 32 GB</a><small>shared · $192 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:67.7%"></span><span class="am-bench-bar__value">11,002</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:80.3%"></span><span class="am-bench-bar__value">13,054</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:85.0%"></span><span class="am-bench-bar__value">13,816</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/linode-dedicated-2-vcpu-4gb.html">2 vCPU · 4 GB</a><small>dedicated · $36 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:22.8%"></span><span class="am-bench-bar__value">3,712</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:29.4%"></span><span class="am-bench-bar__value">4,782</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:33.3%"></span><span class="am-bench-bar__value">5,418</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/linode-dedicated-4-vcpu-8gb.html">4 vCPU · 8 GB</a><small>dedicated · $72 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:46.8%"></span><span class="am-bench-bar__value">7,614</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:54.8%"></span><span class="am-bench-bar__value">8,912</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:61.5%"></span><span class="am-bench-bar__value">10,000</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/linode-dedicated-8-vcpu-16gb.html">8 vCPU · 16 GB</a><small>dedicated · $144 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:77.8%"></span><span class="am-bench-bar__value">12,640</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:77.8%"></span><span class="am-bench-bar__value">12,641</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:84.6%"></span><span class="am-bench-bar__value">13,748</span></span></span></div>
    <p class="am-bench-chart__note">A whole table of ten rows, read from the database on every request.</p>
</figure>

<figure class="am-bench-chart" aria-label="Get by id with caching, public : requests per second">
    <figcaption class="am-bench-chart__head"><strong>Get by id with caching, public : requests per second</strong><span class="am-bench-chart__legend"><span><i class="am-bench-key am-bench-key--mongodb"></i>MongoDB</span><span><i class="am-bench-key am-bench-key--postgres"></i>PostgreSQL</span><span><i class="am-bench-key am-bench-key--mysql"></i>MySQL</span></span></figcaption>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/linode-shared-1-vcpu-1gb.html">1 vCPU · 1 GB</a><small>shared · $5 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:21.1%"></span><span class="am-bench-bar__value">12,140</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:21.0%"></span><span class="am-bench-bar__value">12,083</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:21.2%"></span><span class="am-bench-bar__value">12,193</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/linode-shared-2-vcpu-4gb.html">2 vCPU · 4 GB</a><small>shared · $24 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:33.0%"></span><span class="am-bench-bar__value">18,970</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:34.2%"></span><span class="am-bench-bar__value">19,622</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:34.6%"></span><span class="am-bench-bar__value">19,858</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/linode-shared-4-vcpu-8gb.html">4 vCPU · 8 GB</a><small>shared · $48 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:46.0%"></span><span class="am-bench-bar__value">26,444</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:46.3%"></span><span class="am-bench-bar__value">26,617</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:47.3%"></span><span class="am-bench-bar__value">27,185</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/linode-shared-8-vcpu-32gb.html">8 vCPU · 32 GB</a><small>shared · $192 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:77.6%"></span><span class="am-bench-bar__value">44,564</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:75.0%"></span><span class="am-bench-bar__value">43,050</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:75.1%"></span><span class="am-bench-bar__value">43,160</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/linode-dedicated-2-vcpu-4gb.html">2 vCPU · 4 GB</a><small>dedicated · $36 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:28.7%"></span><span class="am-bench-bar__value">16,455</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:28.8%"></span><span class="am-bench-bar__value">16,517</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:28.5%"></span><span class="am-bench-bar__value">16,379</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/linode-dedicated-4-vcpu-8gb.html">4 vCPU · 8 GB</a><small>dedicated · $72 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:56.7%"></span><span class="am-bench-bar__value">32,588</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:57.5%"></span><span class="am-bench-bar__value">33,015</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:57.3%"></span><span class="am-bench-bar__value">32,897</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="/v4/docs/benchmarks/linode-dedicated-8-vcpu-16gb.html">8 vCPU · 16 GB</a><small>dedicated · $144 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:83.5%"></span><span class="am-bench-bar__value">47,980</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:83.4%"></span><span class="am-bench-bar__value">47,888</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:85.0%"></span><span class="am-bench-bar__value">48,818</span></span></span></div>
    <p class="am-bench-chart__note">One row, answered from Redis.</p>
</figure>

| Server | CPU · price / month | Get all, MongoDB | Get all, PostgreSQL | Get all, MySQL | Get by id, cached | Custom API | API Maker at rest |
|---|---|--:|--:|--:|--:|--:|--:|
| [1 vCPU · 1 GB](/v4/docs/benchmarks/linode-shared-1-vcpu-1gb.html) | Shared · $5 | **2,435** | **3,787** | **4,623** | 12,140 | 1,909 | 84 MB |
| [2 vCPU · 4 GB](/v4/docs/benchmarks/linode-shared-2-vcpu-4gb.html) | Shared · $24 | **4,692** | **5,577** | **6,660** | 18,970 | 3,178 | 101 MB |
| [4 vCPU · 8 GB](/v4/docs/benchmarks/linode-shared-4-vcpu-8gb.html) | Shared · $48 | **7,423** | **8,395** | **9,375** | 26,444 | 5,178 | 109 MB |
| [8 vCPU · 32 GB](/v4/docs/benchmarks/linode-shared-8-vcpu-32gb.html) | Shared · $192 | **11,002** | **13,054** | **13,816** | 44,564 | 8,062 | 112 MB |
| [2 vCPU · 4 GB](/v4/docs/benchmarks/linode-dedicated-2-vcpu-4gb.html) | Dedicated · $36 | **3,712** | **4,782** | **5,418** | 16,455 | 2,591 | 99 MB |
| [4 vCPU · 8 GB](/v4/docs/benchmarks/linode-dedicated-4-vcpu-8gb.html) | Dedicated · $72 | **7,614** | **8,912** | **10,000** | 32,588 | 5,228 | 104 MB |
| [8 vCPU · 16 GB](/v4/docs/benchmarks/linode-dedicated-8-vcpu-16gb.html) | Dedicated · $144 | **12,640** | **12,641** | **13,748** | 47,980 | 8,893 | 111 MB |

Requests per second : the average of two rounds of 15 seconds with 100 connections, public APIs ; get by id cached and the custom API on MongoDB. **[All results](/v4/docs/benchmarks/summary.html)** puts every API of every server side by side, with the latencies and the memory. The page of each server gives every API public and with both tokens, on the three databases, with the full autocannon output and the memory and CPU of every part.

<!-- ws-benchmarks:start -->
## WebSockets

API Maker serves WebSockets on the port of its APIs. The same servers were filled with WebSocket clients, each with both tokens and a subscription : 26,484 clients connected at once on 1 vCPU and 1 GB, 3,662,564 on 8 vCPUs and 32 GB, 8.5 to 8.8 KB per client.

<div class="am-cards am-cards--wide">
    <a class="am-card am-card--green" href="/v4/docs/benchmarks/websockets/index.html"><span class="am-card__icon">W</span><span class="am-card__title">WebSocket benchmarks</span><span class="am-card__text">How many connections one server holds, the memory when it is full, new clients and notifications a second.</span></a>
    <a class="am-card am-card--blue" href="/v4/docs/benchmarks/websockets/scaling.html"><span class="am-card__icon">N</span><span class="am-card__title">Scale to N users</span><span class="am-card__text">One big server or several small ones, the picture of N users, and the rule to count the servers.</span></a>
    <a class="am-card am-card--purple" href="/v4/docs/benchmarks/websockets/summary.html"><span class="am-card__icon">Σ</span><span class="am-card__title">All WebSocket results</span><span class="am-card__text">Every server side by side : clients, memory per client, delivery times.</span></a>
</div>
<!-- ws-benchmarks:end -->

## What is measured

Every API is measured on MongoDB, PostgreSQL and MySQL, public and with both tokens (`x-am-authorization` + `x-am-user-authorization`, checked on every request) :

- **Get all** : The schema API of a table answers all its rows.
- **Get all with caching** : The same request on a table whose API settings say `enableCaching: true`.
- **Get all by stream** : `GET …/<table>/stream`.
- **Custom API calling get all** : A custom API written in TypeScript, `return await g.sys.db.getAll({ instance, database, collection })`.
- **Custom API in the sandbox** : The same custom API, with one line more.
- **Get all with a pre hook** : Get all, with both tokens, on a table whose get all API has a pre hook written in TypeScript.
- **Get by id** : One row by its primary key.
- **Get by id with caching** : One row by its primary key, on a table with `enableCaching: true`.
- **Insert one row** : `POST …/<table>/save-single-or-multiple` with one row of 9 columns in the body.
- **Custom API without a database** : what running code costs, in the server (lean code) and in the sandbox.
- **More connections** : from 10 to 1,000 clients at once.

The data is the [API Maker benchmark dataset](https://apimaker.dev/json/benchmark_dataset.json) (`https://apimaker.dev/json/benchmark_dataset.json`) : ten rows of customers, ten columns each, in every table.

## How it is measured

<ol class="am-steps">
<li><strong>A real installation</strong> API Maker is installed by its <a href="/v4/docs/getting-started/install-on-server.html">installer</a> with its default answers, MongoDB and Redis in Docker on the same server, PostgreSQL and MySQL from their official images.</li>
<li><strong>Only what is needed runs</strong> While a database is measured, the other ones are stopped. API Maker is restarted, its two sandboxes started and the swap emptied before each database.</li>
<li><strong>A second server makes the load</strong> autocannon runs on a dedicated server of the same data centre, on the private network, sized to the server under test and sampled too : it never comes near its limit.</li>
<li><strong>Every answer is checked</strong> Before its load, the answer of each API is checked (status, ten rows, the row), and the APIs with tokens are checked to refuse a request without them. Errors, non-2xx answers and timeouts are counted : 0 in 136,821,729 requests.</li>
<li><strong>Two rounds, the average</strong> 5 seconds of warm-up, then 15 seconds measured, two times, the second time in the reverse order. The page shows the average and the autocannon output of the round closer to it.</li>
<li><strong>Memory and CPU every second</strong> The server samples its CPU (with steal time), its memory, the API Maker process and every container while the load runs.</li>
</ol>

The whole method, with the settings of every API and the commands to run it yourself : [How API Maker is benchmarked](/v4/docs/benchmarks/methodology.html).

## Questions

### How many requests per second can API Maker serve ?

On the servers measured, with MongoDB, Redis and the database under test on the same machine, a whole table of ten rows (get all, public, MongoDB) was answered 2,435 times a second on 1 shared vCPU, 4,692 times a second on 2 shared vCPUs, 7,423 times a second on 4 shared vCPUs, 11,002 times a second on 8 shared vCPUs, 3,712 times a second on 2 dedicated vCPUs, 7,614 times a second on 4 dedicated vCPUs, 12,640 times a second on 8 dedicated vCPUs. A cached row reached 47,980 requests per second on 8 dedicated vCPUs.

### Is API Maker fast on a small server ?

On the smallest Linode server (1 vCPU, 1 GB, $5 a month), API Maker answered 2,435 requests per second for a whole table on MongoDB (PostgreSQL 3,787, MySQL 4,623) and 12,140 for a cached row.

### How much memory does API Maker need ?

The API Maker process held 84 to 112 MB at rest on these servers, with its two sandboxes running beside it. Most of the memory of a server goes to the databases and to the sandboxes which run your code : each server page shows every part, at rest and under load.

### Why is the database on the same server ?

It is the cheapest way to run API Maker, and the hardest test : API Maker, its sandboxes and the database share the same vCPUs, so every number counts the work of all of them.

### How are the benchmarks made ?

API Maker is installed by its own installer on a fresh server, the load comes from autocannon on a second server of the same data centre, every API runs two rounds of 15 seconds and the average is shown with the full autocannon output of a round.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "How many requests per second can API Maker serve ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "On the servers measured, with MongoDB, Redis and the database under test on the same machine, a whole table of ten rows (get all, public, MongoDB) was answered 2,435 times a second on 1 shared vCPU, 4,692 times a second on 2 shared vCPUs, 7,423 times a second on 4 shared vCPUs, 11,002 times a second on 8 shared vCPUs, 3,712 times a second on 2 dedicated vCPUs, 7,614 times a second on 4 dedicated vCPUs, 12,640 times a second on 8 dedicated vCPUs. A cached row reached 47,980 requests per second on 8 dedicated vCPUs."
      }
    },
    {
      "@type": "Question",
      "name": "Is API Maker fast on a small server ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "On the smallest Linode server (1 vCPU, 1 GB, $5 a month), API Maker answered 2,435 requests per second for a whole table on MongoDB (PostgreSQL 3,787, MySQL 4,623) and 12,140 for a cached row."
      }
    },
    {
      "@type": "Question",
      "name": "How much memory does API Maker need ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "The API Maker process held 84 to 112 MB at rest on these servers, with its two sandboxes running beside it. Most of the memory of a server goes to the databases and to the sandboxes which run your code : each server page shows every part, at rest and under load."
      }
    },
    {
      "@type": "Question",
      "name": "Why is the database on the same server ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "It is the cheapest way to run API Maker, and the hardest test : API Maker, its sandboxes and the database share the same vCPUs, so every number counts the work of all of them."
      }
    },
    {
      "@type": "Question",
      "name": "How are the benchmarks made ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "API Maker is installed by its own installer on a fresh server, the load comes from autocannon on a second server of the same data centre, every API runs two rounds of 15 seconds and the average is shown with the full autocannon output of a round."
      }
    }
  ]
}
</script>
