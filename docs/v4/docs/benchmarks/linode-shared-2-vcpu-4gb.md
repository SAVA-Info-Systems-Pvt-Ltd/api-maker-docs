---
title: "API Maker benchmark : 2 vCPU, 4 GB RAM (Linode shared CPU)"
description: "API Maker on 2 shared vCPUs, 4 GB (Linode) : 4,692 req/s get all, 18,970 cached, on MongoDB, PostgreSQL and MySQL, with memory and autocannon output."
keywords: API Maker benchmark, 2 vCPU, 4 GB RAM, Linode shared CPU, requests per second, autocannon, MongoDB, PostgreSQL, MySQL, REST API performance, pre hook, caching, memory usage, Rust API server
---

<nav class="am-bench-switch" aria-label="Benchmark servers"><div class="am-bench-switch__row am-bench-switch__row--shared"><span class="am-bench-switch__group">Shared CPU</span><div class="am-bench-switch__items"><a class="am-bench-switch__item" href="/v4/docs/benchmarks/linode-shared-1-vcpu-1gb.html">1 vCPU<small>1 GB · $5</small></a><a class="am-bench-switch__item is-current" href="/v4/docs/benchmarks/linode-shared-2-vcpu-4gb.html" aria-current="page">2 vCPU<small>4 GB · $24</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/linode-shared-4-vcpu-8gb.html">4 vCPU<small>8 GB · $48</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/linode-shared-8-vcpu-32gb.html">8 vCPU<small>32 GB · $192</small></a></div></div><div class="am-bench-switch__row am-bench-switch__row--dedicated"><span class="am-bench-switch__group">Dedicated CPU</span><div class="am-bench-switch__items"><a class="am-bench-switch__item" href="/v4/docs/benchmarks/linode-dedicated-2-vcpu-4gb.html">2 vCPU<small>4 GB · $36</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/linode-dedicated-4-vcpu-8gb.html">4 vCPU<small>8 GB · $72</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/linode-dedicated-8-vcpu-16gb.html">8 vCPU<small>16 GB · $144</small></a></div></div><div class="am-bench-switch__row am-bench-switch__row--compare"><span class="am-bench-switch__group">Compare</span><div class="am-bench-switch__items"><a class="am-bench-switch__item am-bench-switch__item--all" href="/v4/docs/benchmarks/summary.html">All results<small>every server side by side</small></a></div></div></nav>

<div class="am-hero am-bench-hero">
    <div class="am-hero__eyebrow"><i></i> Benchmark · Linode (Akamai Cloud) · Shared CPU · 12 October 2026</div>
    <h1 class="am-hero__title">2 vCPU, 4 GB RAM : <span>4,692 to 6,660 requests per second</span> for a whole table.</h1>
    <p class="am-hero__lead">API Maker 4.0.0 on a Linode 4 GB (g6-standard-2) : 2 shared vCPUs and 4 GB of RAM at $24 a month, its databases on the same machine. Every API was loaded for 15 seconds by autocannon from a second server, two times, on MongoDB, PostgreSQL and MySQL, public and with two tokens, while the server sampled the memory and CPU of every part each second.</p>
    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Get all · MongoDB</span>
            <span class="am-bench-kpi__value">4,692<small>req/s</small></span>
            <span class="am-bench-kpi__sub">PostgreSQL 5,577 · MySQL 6,660</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Get by id, cached</span>
            <span class="am-bench-kpi__value">18,970<small>req/s</small></span>
            <span class="am-bench-kpi__sub">answered from Redis · PostgreSQL 19,622 · MySQL 19,858</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Custom API · MongoDB</span>
            <span class="am-bench-kpi__value">3,178<small>req/s</small></span>
            <span class="am-bench-kpi__sub">TypeScript, lean : run in the server · in the sandbox 3,015</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">API Maker memory</span>
            <span class="am-bench-kpi__value">101<small>MB</small></span>
            <span class="am-bench-kpi__sub">at rest · 125 MB at most under load</span>
        </div>
    </div>
</div>

## The server

<div class="am-facts" markdown>

| | |
|---|---|
| Server | Linode (Akamai Cloud), Linode 4 GB (g6-standard-2), shared cpu, $24 / month |
| CPU | AMD EPYC 7642 48-Core Processor, 2 shared vCPUs (KVM)<br><small>KVM guest, 1 thread per core · L1d 128 KiB (2 instances) · L2 1 MiB (2 instances) · L3 32 MiB (2 instances) · BogoMIPS 4600.00</small> |
| Memory | 4 GB (3,915 MB usable), swap 4.3 GB (496 MB of Linode + 3.8 GB made by the installer) |
| Disk, region | 80 GB SSD, Mumbai, India (ap-west) |
| System | Ubuntu 24.04.4 LTS, Linux 6.8.0-134, Docker 29.9.0 |
| API Maker | 4.0.0 : release build of api_maker_be_rust 864bb64 (opt-level 3, fat LTO), installed by its installer (https://apimaker.dev/v4/install.sh), no reverse proxy |
| Settings | the defaults of the installer (lean code of the account runs in the server with QuickJS : sandbox.codeInServer), and the sandboxes kept running for the whole run (removeSandboxInactiveSinceMinutes 1440) |
| Databases | MongoDB 8.0.10 (the MongoDB of API Maker, a replica set of one member, in Docker) · Redis 7.0.5 (the Redis of API Maker, in Docker) · PostgreSQL 18.6 (official image postgres:18, max_connections 500) · MySQL 8.4.11 (official image mysql:8.4, max_connections 500) : all on the same server |
| Sandboxes | TypeScript on Node.js 24.21.0 (an image of 403 MB built by API Maker), 2 sandboxes of the account (its sandbox count), each opening up to 2 runners when it is busy (one per vCPU) |
| Load generator | Dedicated 16 GB (g6-dedicated-8) : AMD EPYC 7713 64-Core Processor, 8 dedicated vCPUs, Ubuntu 24.04.4 LTS, Node.js 24.21.0, autocannon 8.0.0 with 5 worker threads |
| Network | Private network of the same data centre, round trip 0.36 ms (ping) |
| Host | A strict anti-affinity placement group kept the three shared CPU servers (2, 4 and 8 vCPUs) on three different hosts. All seven servers were measured at the same time, each by a load generator of its own. |
| Date | 12 October 2026, 05:30 to 06:44 UTC |

</div>

Only what a database needs was running while it was measured : API Maker and its two sandboxes, its MongoDB and Redis (API Maker always needs them) and the database under test. The other benchmark databases were stopped, API Maker was restarted and the swap emptied back into memory before each database, when it fitted there. How every number was taken : [How API Maker is benchmarked](/v4/docs/benchmarks/methodology.html). Every server side by side : [All results](/v4/docs/benchmarks/summary.html).

## The data

Every table holds the ten rows of the [API Maker benchmark dataset](https://apimaker.dev/json/benchmark_dataset.json) : `https://apimaker.dev/json/benchmark_dataset.json`. Ten customers, ten columns each ; a *get all* answers all ten (2,418 bytes of JSON on MongoDB), a *get by id* one of them.

<div class="am-bench-data" markdown>

| `_id` | `customer_id` | `first_name` | `last_name` | `phone` | `last_update` | `pincode` | `shipping_id` | `dob` | `country` |
|---|---|---|---|---|---|---|---|---|---|
| 60ae2488c37cd955cc144161 | 2 | NICK | WAHLBERG | 1123456789 | 2006-02-15T04:34:00.330Z | 111111 | 2 | 2022-10-30T03:25:03.000Z | India |
| 60ae24c8c37cd955cc144162 | 1 | PENELOPE | GUINESS | 123456789 | 2006-02-15T04:34:00.330Z | 100050 | 1 | 2022-10-30T03:25:03.000Z | India |
| 60ae247ac37cd955cc144160 | 3 | ED | CHASE | 2123456789 | 2006-02-15T04:34:00.330Z | 222222 | 3 | 2022-10-30T03:25:03.000Z | India |
| 60ace1401efc56684403c68c | 4 | JENNIFER | DAVIS | 3123456789 | 2006-02-15T04:34:00.330Z | 100050 | 4 | 2022-10-30T03:25:03.000Z | India |
| 60accda51efc56684403c685 | 5 | JOHNNY | LOLLOBRIGIDA | 4123456789 | 2006-02-15T04:34:00.330Z | 485125 | 1 | 2022-10-30T03:25:03.000Z | India |
| 606b7d364bebce00196eade7 | 6 | JOHNNY | LOLLOBRIGIDA | 5123456789 | 2006-02-15T04:34:00.330Z | 123456 | 2 | 2022-10-30T03:25:03.000Z | India |
| 606b75961055000018fa9d98 | 7 | GRACE | MOSTEL | 6123456789 | 2006-02-15T04:34:00.330Z | 356589 | 3 | 2022-10-30T03:25:03.000Z | India |
| 6064dd02730026001956663e | 8 | MATTHEW | JOHANSSON | 7123456789 | 2006-02-15T04:34:00.330Z | 100050 | 4 | 2022-10-30T03:25:03.000Z | India |
| 6064dcb8730026001956663c | 9 | JOE | SWANK | 8123456789 | 2006-02-15T04:34:00.330Z | 251415 | 1 | 2022-10-30T03:25:03.000Z | India |
| 6064c4c02bafb90018955299 | 10 | CHRISTIAN | GABLE | 9123456789 | 2006-02-15T04:34:00.330Z | 100050 |  | 2022-10-30T03:25:03.000Z | India |

</div>

## Results at a glance

Requests per second, the average of two rounds of 15 seconds with 100 connections. *Public* APIs need no token ; *both tokens* means every request carries `x-am-authorization` (the token of an API user, whose groups decide what it may call) and `x-am-user-authorization` (the token of a row of the `customers` table, made by a DB token generator), and API Maker checks both.

<figure class="am-bench-chart" aria-label="Requests per second · 2 vCPU, 4 GB RAM, shared CPU">
    <figcaption class="am-bench-chart__head"><strong>Requests per second · 2 vCPU, 4 GB RAM, shared CPU</strong><span class="am-bench-chart__legend"><span><i class="am-bench-key am-bench-key--mongodb"></i>MongoDB</span><span><i class="am-bench-key am-bench-key--postgres"></i>PostgreSQL</span><span><i class="am-bench-key am-bench-key--mysql"></i>MySQL</span></span></figcaption>
    <div class="am-bench-row"><span class="am-bench-row__label">Get all<small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:20.1%"></span><span class="am-bench-bar__value">4,692</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:23.9%"></span><span class="am-bench-bar__value">5,577</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:28.5%"></span><span class="am-bench-bar__value">6,660</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get all<small>both tokens</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:18.9%"></span><span class="am-bench-bar__value">4,425</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:22.6%"></span><span class="am-bench-bar__value">5,290</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:25.3%"></span><span class="am-bench-bar__value">5,902</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get all with caching<small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:77.9%"></span><span class="am-bench-bar__value">18,195</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:76.3%"></span><span class="am-bench-bar__value">17,836</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:78.0%"></span><span class="am-bench-bar__value">18,227</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get all with caching<small>both tokens</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:60.5%"></span><span class="am-bench-bar__value">14,144</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:60.3%"></span><span class="am-bench-bar__value">14,083</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:57.3%"></span><span class="am-bench-bar__value">13,394</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get all by stream<small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:19.5%"></span><span class="am-bench-bar__value">4,548</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:25.1%"></span><span class="am-bench-bar__value">5,866</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:24.9%"></span><span class="am-bench-bar__value">5,815</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get all by stream<small>both tokens</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:18.4%"></span><span class="am-bench-bar__value">4,297</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:22.2%"></span><span class="am-bench-bar__value">5,189</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:22.8%"></span><span class="am-bench-bar__value">5,317</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Custom API calling get all <span class="am-bench-engine am-bench-engine--quickjs" tabindex="0" aria-label="QuickJS : in the server itself. This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest." data-am-tip-title="QuickJS : in the server itself" data-am-tip="This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest.">QuickJS</span><small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:13.6%"></span><span class="am-bench-bar__value">3,178</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:16.3%"></span><span class="am-bench-bar__value">3,806</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:17.5%"></span><span class="am-bench-bar__value">4,090</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Custom API calling get all <span class="am-bench-engine am-bench-engine--quickjs" tabindex="0" aria-label="QuickJS : in the server itself. This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest." data-am-tip-title="QuickJS : in the server itself" data-am-tip="This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest.">QuickJS</span><small>both tokens</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:12.7%"></span><span class="am-bench-bar__value">2,957</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:14.8%"></span><span class="am-bench-bar__value">3,461</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:15.7%"></span><span class="am-bench-bar__value">3,666</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Custom API in the sandbox <span class="am-bench-engine am-bench-engine--sandbox" tabindex="0" aria-label="Sandbox : a container of the account. This code runs in the sandbox of the account, a container with Node.js 24 : the request goes from API Maker to a runner of the sandbox and back. Code which needs more than lean code (a package, the time of the machine, g.shared) runs here." data-am-tip-title="Sandbox : a container of the account" data-am-tip="This code runs in the sandbox of the account, a container with Node.js 24 : the request goes from API Maker to a runner of the sandbox and back. Code which needs more than lean code (a package, the time of the machine, g.shared) runs here.">Sandbox</span><small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:12.9%"></span><span class="am-bench-bar__value">3,015</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:14.7%"></span><span class="am-bench-bar__value">3,423</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:16.4%"></span><span class="am-bench-bar__value">3,834</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get all with a pre hook <span class="am-bench-engine am-bench-engine--quickjs" tabindex="0" aria-label="QuickJS : in the server itself. This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest." data-am-tip-title="QuickJS : in the server itself" data-am-tip="This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest.">QuickJS</span><small>both tokens</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:14.3%"></span><span class="am-bench-bar__value">3,339</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:16.6%"></span><span class="am-bench-bar__value">3,884</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:18.8%"></span><span class="am-bench-bar__value">4,389</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get by id<small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:23.1%"></span><span class="am-bench-bar__value">5,397</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:27.1%"></span><span class="am-bench-bar__value">6,325</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:30.6%"></span><span class="am-bench-bar__value">7,155</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get by id<small>both tokens</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:21.2%"></span><span class="am-bench-bar__value">4,947</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:24.6%"></span><span class="am-bench-bar__value">5,739</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:28.0%"></span><span class="am-bench-bar__value">6,551</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get by id with caching<small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:81.2%"></span><span class="am-bench-bar__value">18,970</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:84.0%"></span><span class="am-bench-bar__value">19,622</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:85.0%"></span><span class="am-bench-bar__value">19,858</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get by id with caching<small>both tokens</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:62.9%"></span><span class="am-bench-bar__value">14,695</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:64.2%"></span><span class="am-bench-bar__value">14,989</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:65.9%"></span><span class="am-bench-bar__value">15,385</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Insert one row<small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:10.1%"></span><span class="am-bench-bar__value">2,352</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:12.9%"></span><span class="am-bench-bar__value">3,021</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:10.1%"></span><span class="am-bench-bar__value">2,371</span></span></span></div>
</figure>

| API | Access | MongoDB | PostgreSQL | MySQL |
|---|---|--:|--:|--:|
| [Get all](#get-all) | Public | **4,692** <small>p99 40 ms</small> | **5,577** <small>p99 22 ms</small> | **6,660** <small>p99 17 ms</small> |
| [Get all](#get-all) | Both tokens | **4,425** <small>p99 38 ms</small> | **5,290** <small>p99 22 ms</small> | **5,902** <small>p99 20 ms</small> |
| [Get all with caching](#get-all-with-caching) | Public | **18,195** <small>p99 8 ms</small> | **17,836** <small>p99 8 ms</small> | **18,227** <small>p99 8 ms</small> |
| [Get all with caching](#get-all-with-caching) | Both tokens | **14,144** <small>p99 10 ms</small> | **14,083** <small>p99 12 ms</small> | **13,394** <small>p99 10 ms</small> |
| [Get all by stream](#get-all-by-stream) | Public | **4,548** <small>p99 39 ms</small> | **5,866** <small>p99 20 ms</small> | **5,815** <small>p99 21 ms</small> |
| [Get all by stream](#get-all-by-stream) | Both tokens | **4,297** <small>p99 39 ms</small> | **5,189** <small>p99 23 ms</small> | **5,317** <small>p99 22 ms</small> |
| [Custom API calling get all](#custom-api-calling-get-all) <span class="am-bench-engine am-bench-engine--quickjs" tabindex="0" aria-label="QuickJS : in the server itself. This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest." data-am-tip-title="QuickJS : in the server itself" data-am-tip="This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest.">QuickJS</span> | Public | **3,178** <small>p99 50 ms</small> | **3,806** <small>p99 30 ms</small> | **4,090** <small>p99 28 ms</small> |
| [Custom API calling get all](#custom-api-calling-get-all) <span class="am-bench-engine am-bench-engine--quickjs" tabindex="0" aria-label="QuickJS : in the server itself. This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest." data-am-tip-title="QuickJS : in the server itself" data-am-tip="This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest.">QuickJS</span> | Both tokens | **2,957** <small>p99 54 ms</small> | **3,461** <small>p99 32 ms</small> | **3,666** <small>p99 31 ms</small> |
| [Custom API in the sandbox](#custom-api-in-the-sandbox) <span class="am-bench-engine am-bench-engine--sandbox" tabindex="0" aria-label="Sandbox : a container of the account. This code runs in the sandbox of the account, a container with Node.js 24 : the request goes from API Maker to a runner of the sandbox and back. Code which needs more than lean code (a package, the time of the machine, g.shared) runs here." data-am-tip-title="Sandbox : a container of the account" data-am-tip="This code runs in the sandbox of the account, a container with Node.js 24 : the request goes from API Maker to a runner of the sandbox and back. Code which needs more than lean code (a package, the time of the machine, g.shared) runs here.">Sandbox</span> | Public | **3,015** <small>p99 64 ms</small> | **3,423** <small>p99 51 ms</small> | **3,834** <small>p99 46 ms</small> |
| [Get all with a pre hook](#get-all-with-a-pre-hook) <span class="am-bench-engine am-bench-engine--quickjs" tabindex="0" aria-label="QuickJS : in the server itself. This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest." data-am-tip-title="QuickJS : in the server itself" data-am-tip="This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest.">QuickJS</span> | Both tokens | **3,339** <small>p99 50 ms</small> | **3,884** <small>p99 31 ms</small> | **4,389** <small>p99 27 ms</small> |
| [Get by id](#get-by-id) | Public | **5,397** <small>p99 33 ms</small> | **6,325** <small>p99 19 ms</small> | **7,155** <small>p99 16 ms</small> |
| [Get by id](#get-by-id) | Both tokens | **4,947** <small>p99 35 ms</small> | **5,739** <small>p99 21 ms</small> | **6,551** <small>p99 19 ms</small> |
| [Get by id with caching](#get-by-id-with-caching) | Public | **18,970** <small>p99 8 ms</small> | **19,622** <small>p99 7 ms</small> | **19,858** <small>p99 7 ms</small> |
| [Get by id with caching](#get-by-id-with-caching) | Both tokens | **14,695** <small>p99 10 ms</small> | **14,989** <small>p99 10 ms</small> | **15,385** <small>p99 9 ms</small> |
| [Insert one row](#insert-one-row) | Public | **2,352** <small>p99 83 ms</small> | **3,021** <small>p99 38 ms</small> | **2,371** <small>p99 49 ms</small> |
| [Custom API without a database](#custom-api-without-a-database) | Public | **14,731** <small>p99 10 ms</small> | | |
| [Custom API without a database, in the sandbox](#custom-api-without-a-database) | Public | **12,669** <small>p99 12 ms</small> | | |

<span class="am-pill am-pill--green">0 errors</span> Every one of the **13,338,901 requests** of these runs was answered with status 200 or 201 : no error, no timeout.

## Memory

What each part of the server held, in MB : at rest (the 60 seconds after API Maker and its sandboxes started, before any request) and under load. The bars show the second the whole server held the most memory while its database was loaded, out of the 3,915 MB of the server ; the table gives the most each part held on its own. API Maker is the resident memory of its process ; a container is counted the way `docker stats` counts it.


<div class="am-bench-stack-legend"><span><i class="am-bench-stack__seg--am"></i>API Maker</span><span><i class="am-bench-stack__seg--mongo"></i>MongoDB of API Maker</span><span><i class="am-bench-stack__seg--redis"></i>Redis</span><span><i class="am-bench-stack__seg--data"></i>PostgreSQL / MySQL</span><span><i class="am-bench-stack__seg--sandbox"></i>Sandboxes</span><span><i class="am-bench-stack__seg--os"></i>Linux, Docker, the rest</span><span><i class="am-bench-stack__seg--free"></i>Available</span></div>

<div class="am-bench-mem"><span class="am-bench-mem__name">MongoDB</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">at rest</span><div class="am-bench-stack" role="img" aria-label="MongoDB : 803 MB of 3915 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:2.6%" title="API Maker : 101 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:3.2%" title="MongoDB of API Maker : 125 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.1%" title="Redis : 3 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:1.3%" title="Sandboxes : 50 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:13.4%" title="Linux, Docker, the rest : 524 MB"></span></div><span class="am-bench-mem__when">under load</span><div class="am-bench-stack" role="img" aria-label="MongoDB : 1321 MB of 3915 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:3.1%" title="API Maker : 123 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:6.8%" title="MongoDB of API Maker : 265 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.1%" title="Redis : 3 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:9.9%" title="Sandboxes : 387 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:13.9%" title="Linux, Docker, the rest : 543 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">PostgreSQL</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">at rest</span><div class="am-bench-stack" role="img" aria-label="PostgreSQL : 1026 MB of 3915 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:2.5%" title="API Maker : 99 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:6.5%" title="MongoDB of API Maker : 255 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.1%" title="Redis : 3 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--data" style="width:1.1%" title="PostgreSQL : 42 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:1.3%" title="Sandboxes : 50 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:14.8%" title="Linux, Docker, the rest : 578 MB"></span></div><span class="am-bench-mem__when">under load</span><div class="am-bench-stack" role="img" aria-label="PostgreSQL : 1297 MB of 3915 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:3.0%" title="API Maker : 117 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:6.5%" title="MongoDB of API Maker : 255 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.1%" title="Redis : 3 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--data" style="width:3.7%" title="PostgreSQL : 143 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:5.8%" title="Sandboxes : 226 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:14.1%" title="Linux, Docker, the rest : 553 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">MySQL</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">at rest</span><div class="am-bench-stack" role="img" aria-label="MySQL : 1359 MB of 3915 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:2.5%" title="API Maker : 98 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:6.5%" title="MongoDB of API Maker : 255 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.1%" title="Redis : 3 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--data" style="width:10.8%" title="MySQL : 424 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:1.3%" title="Sandboxes : 50 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:13.5%" title="Linux, Docker, the rest : 530 MB"></span></div><span class="am-bench-mem__when">under load</span><div class="am-bench-stack" role="img" aria-label="MySQL : 1658 MB of 3915 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:3.0%" title="API Maker : 118 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:6.5%" title="MongoDB of API Maker : 255 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.1%" title="Redis : 3 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--data" style="width:12.6%" title="MySQL : 495 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:6.5%" title="Sandboxes : 256 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:13.6%" title="Linux, Docker, the rest : 532 MB"></span></div></div></div>

| Part | MongoDB<br><small>at rest → under load</small> | PostgreSQL<br><small>at rest → under load</small> | MySQL<br><small>at rest → under load</small> |
|---|--:|--:|--:|
| **API Maker** (process), in RAM | 101 → **125** | 99 → **120** | 98 → **121** |
| … and in swap | 0 → **0** | 0 → **0** | 0 → **0** |
| MongoDB of API Maker, in RAM | 125 → **265** | 255 → **255** | 255 → **255** |
| … and in swap | 0 → **0** | 0 → **0** | 0 → **0** |
| Redis, in RAM | 3 → **4** | 3 → **3** | 3 → **3** |
| Database under test, in RAM | MongoDB above | 42 → **150** | 424 → **495** |
| … and in swap | MongoDB above | 0 → **0** | 0 → **0** |
| Sandboxes (2 containers), in RAM | 50 → **394** | 50 → **226** | 50 → **256** |
| … and in swap | 0 → **0** | 0 → **0** | 0 → **0** |
| **Whole server**, RAM used | 803 → **1321** | 1026 → **1297** | 1359 → **1658** |
| Swap used | 0 → **0** | 0 → **0** | 0 → **0** |

## CPU

On 2 vCPUs, API Maker, the database and the sandboxes share the same 2 vCPUs : every request costs the work of all of them. During *get all, public*, the CPU was split this way (average of the 15 seconds, in vCPUs : 2.0 is the whole server ; a process counts its own kernel time) :

| | MongoDB | PostgreSQL | MySQL |
|---|--:|--:|--:|
| API Maker | 0.8 vCPU | 1.0 vCPU | 1.0 vCPU |
| The database | 0.9 vCPU | 0.6 vCPU | 0.6 vCPU |
| MongoDB of API Maker (when it is not the one tested) | – | 0.0 vCPU | 0.0 vCPU |
| Sandboxes (idle : no code runs in get all) | 0.0 vCPU | 0.0 vCPU | 0.0 vCPU |
| Whole server busy (of its 2 vCPUs) | 100 % | 97 % | 97 % |
| … of which kernel time (network, disk), counted in the lines above too | 33 % | 37 % | 40 % |

Steal time (CPU the hypervisor gave to other servers) was 0 % on average, 1 % at most. The load generator, sampled the same way, was never more than 29 % busy over its 8 cores : it was never the limit.

## Get all

The schema API of a table answers all its rows : `GET /api/schema/<user>/<instance>/<database>/<table>`. Every request reads the ten rows from the database, converts them with the schema of the table and sends them as JSON. [About this API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-get-all-api.html).

### Get all : public

No token : the API is public. Each answer : 2,418 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">4,692</span>
            <span class="am-bench-kpi__sub">72,620 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">20<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 20.4 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">40<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 973 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>4,842</b> · 2 : <b>4,543</b> req/s · spread 6.4 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.8 vCPU</b>, <b>114 MB</b> RSS · MongoDB <b>0.9 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>50 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>33 %</b> · memory used <b>854 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get all, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.239:38246/api/schema/bench/mongodb/am_bench/customers_public"
    Running 15s test @ http://192.168.133.239:38246/api/schema/bench/mongodb/am_bench/customers_public
    100 connections
    5 workers

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬──────────┬────────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev    │ Max    │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼──────────┼────────┤
    │ Latency │ 7 ms │ 20 ms │ 31 ms │ 40 ms │ 20.42 ms │ 25.63 ms │ 973 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴──────────┴────────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 4,563   │ 4,563   │ 4,691   │ 5,827   │ 4,841.47 │ 350.71 │ 4,563   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 12.5 MB │ 12.5 MB │ 12.8 MB │ 15.9 MB │ 13.2 MB  │ 957 kB │ 12.5 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 2            │
    ├────────────┼──────────────┤
    │ 1          │ 5            │
    ├────────────┼──────────────┤
    │ 2.5        │ 7            │
    ├────────────┼──────────────┤
    │ 10         │ 12           │
    ├────────────┼──────────────┤
    │ 25         │ 17           │
    ├────────────┼──────────────┤
    │ 50         │ 20           │
    ├────────────┼──────────────┤
    │ 75         │ 23           │
    ├────────────┼──────────────┤
    │ 90         │ 26           │
    ├────────────┼──────────────┤
    │ 97.5       │ 31           │
    ├────────────┼──────────────┤
    │ 99         │ 40           │
    ├────────────┼──────────────┤
    │ 99.9       │ 95           │
    ├────────────┼──────────────┤
    │ 99.99      │ 966          │
    ├────────────┼──────────────┤
    │ 99.999     │ 973          │
    └────────────┴──────────────┘

    73k requests in 15.02s, 199 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">5,577</span>
            <span class="am-bench-kpi__sub">81,663 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">18<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 17.9 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">22<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 32 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>5,445</b> · 2 : <b>5,709</b> req/s · spread 4.7 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.0 vCPU</b>, <b>109 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.6 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>50 MB</b> · whole server busy <b>97 %</b>, of which kernel (network, disk) <b>37 %</b> · memory used <b>1011 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get all, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.239:38246/api/schema/bench/postgres/am_bench/public.customers_public"
    Running 15s test @ http://192.168.133.239:38246/api/schema/bench/postgres/am_bench/public.customers_public
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 14 ms │ 18 ms │ 21 ms │ 22 ms │ 17.87 ms │ 1.88 ms │ 32 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬───────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%   │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼───────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 5,055   │ 5,055   │ 5,375 │ 6,135   │ 5,444.94 │ 315.33 │ 5,052   │
    ├───────────┼─────────┼─────────┼───────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 12.2 MB │ 12.2 MB │ 13 MB │ 14.9 MB │ 13.2 MB  │ 764 kB │ 12.2 MB │
    └───────────┴─────────┴─────────┴───────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 3            │
    ├────────────┼──────────────┤
    │ 0.1        │ 7            │
    ├────────────┼──────────────┤
    │ 1          │ 13           │
    ├────────────┼──────────────┤
    │ 2.5        │ 14           │
    ├────────────┼──────────────┤
    │ 10         │ 16           │
    ├────────────┼──────────────┤
    │ 25         │ 17           │
    ├────────────┼──────────────┤
    │ 50         │ 18           │
    ├────────────┼──────────────┤
    │ 75         │ 19           │
    ├────────────┼──────────────┤
    │ 90         │ 20           │
    ├────────────┼──────────────┤
    │ 97.5       │ 21           │
    ├────────────┼──────────────┤
    │ 99         │ 22           │
    ├────────────┼──────────────┤
    │ 99.9       │ 27           │
    ├────────────┼──────────────┤
    │ 99.99      │ 30           │
    ├────────────┼──────────────┤
    │ 99.999     │ 32           │
    └────────────┴──────────────┘

    82k requests in 15.02s, 198 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">6,660</span>
            <span class="am-bench-kpi__sub">101,606 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">14<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 14.3 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">17<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 30 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>6,774</b> · 2 : <b>6,545</b> req/s · spread 3.4 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.0 vCPU</b>, <b>108 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.6 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>50 MB</b> · whole server busy <b>97 %</b>, of which kernel (network, disk) <b>40 %</b> · memory used <b>1372 MB</b> of 3915 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get all, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.239:38246/api/schema/bench/mysql/am_bench/customers_public"
    Running 15s test @ http://192.168.133.239:38246/api/schema/bench/mysql/am_bench/customers_public
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 13 ms │ 14 ms │ 17 ms │ 17 ms │ 14.26 ms │ 1.12 ms │ 30 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬───────┬───────┬─────────┬─────────┬──────────┬────────┬───────┐
    │ Stat      │ 1%    │ 2.5%  │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min   │
    ├───────────┼───────┼───────┼─────────┼─────────┼──────────┼────────┼───────┤
    │ Req/Sec   │ 6,595 │ 6,595 │ 6,807   │ 6,847   │ 6,774.27 │ 70.77  │ 6,593 │
    ├───────────┼───────┼───────┼─────────┼─────────┼──────────┼────────┼───────┤
    │ Bytes/Sec │ 16 MB │ 16 MB │ 16.5 MB │ 16.6 MB │ 16.4 MB  │ 173 kB │ 16 MB │
    └───────────┴───────┴───────┴─────────┴─────────┴──────────┴────────┴───────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 2            │
    ├────────────┼──────────────┤
    │ 0.1        │ 11           │
    ├────────────┼──────────────┤
    │ 1          │ 12           │
    ├────────────┼──────────────┤
    │ 2.5        │ 13           │
    ├────────────┼──────────────┤
    │ 10         │ 13           │
    ├────────────┼──────────────┤
    │ 25         │ 14           │
    ├────────────┼──────────────┤
    │ 50         │ 14           │
    ├────────────┼──────────────┤
    │ 75         │ 15           │
    ├────────────┼──────────────┤
    │ 90         │ 16           │
    ├────────────┼──────────────┤
    │ 97.5       │ 17           │
    ├────────────┼──────────────┤
    │ 99         │ 17           │
    ├────────────┼──────────────┤
    │ 99.9       │ 21           │
    ├────────────┼──────────────┤
    │ 99.99      │ 26           │
    ├────────────┼──────────────┤
    │ 99.999     │ 28           │
    └────────────┴──────────────┘

    102k requests in 15.02s, 246 MB read
    ```

    </div>

### Get all : both tokens

With `x-am-authorization` and `x-am-user-authorization`, both checked on every request. Each answer : 2,418 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">4,425</span>
            <span class="am-bench-kpi__sub">66,986 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">22<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 21.9 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">38<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 82 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>4,466</b> · 2 : <b>4,384</b> req/s · spread 1.9 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.9 vCPU</b>, <b>115 MB</b> RSS · MongoDB <b>0.8 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>50 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>31 %</b> · memory used <b>873 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get all, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.239:38246/api/schema/bench/mongodb/am_bench/customers"
    Running 15s test @ http://192.168.133.239:38246/api/schema/bench/mongodb/am_bench/customers
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 10 ms │ 22 ms │ 35 ms │ 38 ms │ 21.89 ms │ 6.21 ms │ 82 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 4,303   │ 4,303   │ 4,479   │ 4,579   │ 4,466.27 │ 79.84  │ 4,300   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 11.8 MB │ 11.8 MB │ 12.3 MB │ 12.5 MB │ 12.2 MB  │ 220 kB │ 11.8 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 2            │
    ├────────────┼──────────────┤
    │ 0.1        │ 4            │
    ├────────────┼──────────────┤
    │ 1          │ 8            │
    ├────────────┼──────────────┤
    │ 2.5        │ 10           │
    ├────────────┼──────────────┤
    │ 10         │ 14           │
    ├────────────┼──────────────┤
    │ 25         │ 18           │
    ├────────────┼──────────────┤
    │ 50         │ 22           │
    ├────────────┼──────────────┤
    │ 75         │ 26           │
    ├────────────┼──────────────┤
    │ 90         │ 29           │
    ├────────────┼──────────────┤
    │ 97.5       │ 35           │
    ├────────────┼──────────────┤
    │ 99         │ 38           │
    ├────────────┼──────────────┤
    │ 99.9       │ 52           │
    ├────────────┼──────────────┤
    │ 99.99      │ 74           │
    ├────────────┼──────────────┤
    │ 99.999     │ 82           │
    └────────────┴──────────────┘

    67k requests in 15.02s, 183 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">5,290</span>
            <span class="am-bench-kpi__sub">79,428 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">18<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 18.4 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">22<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 29 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>5,283</b> · 2 : <b>5,296</b> req/s · spread 0.2 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.1 vCPU</b>, <b>117 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.5 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>226 MB</b> · whole server busy <b>98 %</b>, of which kernel (network, disk) <b>34 %</b> · memory used <b>1289 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get all, both tokens · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.239:38246/api/schema/bench/postgres/am_bench/public.customers"
    Running 15s test @ http://192.168.133.239:38246/api/schema/bench/postgres/am_bench/public.customers
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 16 ms │ 18 ms │ 21 ms │ 22 ms │ 18.38 ms │ 1.31 ms │ 29 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 5,151   │ 5,151   │ 5,315   │ 5,395   │ 5,295.87 │ 70.87  │ 5,148   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 12.5 MB │ 12.5 MB │ 12.9 MB │ 13.1 MB │ 12.8 MB  │ 173 kB │ 12.5 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 5            │
    ├────────────┼──────────────┤
    │ 0.01       │ 7            │
    ├────────────┼──────────────┤
    │ 0.1        │ 15           │
    ├────────────┼──────────────┤
    │ 1          │ 16           │
    ├────────────┼──────────────┤
    │ 2.5        │ 16           │
    ├────────────┼──────────────┤
    │ 10         │ 17           │
    ├────────────┼──────────────┤
    │ 25         │ 18           │
    ├────────────┼──────────────┤
    │ 50         │ 18           │
    ├────────────┼──────────────┤
    │ 75         │ 19           │
    ├────────────┼──────────────┤
    │ 90         │ 20           │
    ├────────────┼──────────────┤
    │ 97.5       │ 21           │
    ├────────────┼──────────────┤
    │ 99         │ 22           │
    ├────────────┼──────────────┤
    │ 99.9       │ 25           │
    ├────────────┼──────────────┤
    │ 99.99      │ 28           │
    ├────────────┼──────────────┤
    │ 99.999     │ 29           │
    └────────────┴──────────────┘

    80k requests in 15.02s, 193 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">5,902</span>
            <span class="am-bench-kpi__sub">89,533 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">16<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 16.3 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">20<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 30 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>5,835</b> · 2 : <b>5,970</b> req/s · spread 2.3 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.1 vCPU</b>, <b>117 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.5 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>256 MB</b> · whole server busy <b>98 %</b>, of which kernel (network, disk) <b>37 %</b> · memory used <b>1639 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get all, both tokens · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.239:38246/api/schema/bench/mysql/am_bench/customers"
    Running 15s test @ http://192.168.133.239:38246/api/schema/bench/mysql/am_bench/customers
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 14 ms │ 16 ms │ 19 ms │ 20 ms │ 16.25 ms │ 1.38 ms │ 30 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬───────┬───────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%    │ 2.5%  │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼───────┼───────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 5,755 │ 5,755 │ 5,959   │ 6,411   │ 5,969.74 │ 157.58 │ 5,754   │
    ├───────────┼───────┼───────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 14 MB │ 14 MB │ 14.4 MB │ 15.5 MB │ 14.5 MB  │ 382 kB │ 13.9 MB │
    └───────────┴───────┴───────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 2            │
    ├────────────┼──────────────┤
    │ 0.01       │ 2            │
    ├────────────┼──────────────┤
    │ 0.1        │ 9            │
    ├────────────┼──────────────┤
    │ 1          │ 13           │
    ├────────────┼──────────────┤
    │ 2.5        │ 14           │
    ├────────────┼──────────────┤
    │ 10         │ 15           │
    ├────────────┼──────────────┤
    │ 25         │ 16           │
    ├────────────┼──────────────┤
    │ 50         │ 16           │
    ├────────────┼──────────────┤
    │ 75         │ 17           │
    ├────────────┼──────────────┤
    │ 90         │ 18           │
    ├────────────┼──────────────┤
    │ 97.5       │ 19           │
    ├────────────┼──────────────┤
    │ 99         │ 20           │
    ├────────────┼──────────────┤
    │ 99.9       │ 23           │
    ├────────────┼──────────────┤
    │ 99.99      │ 27           │
    ├────────────┼──────────────┤
    │ 99.999     │ 30           │
    └────────────┴──────────────┘

    90k requests in 15.02s, 217 MB read
    ```

    </div>

## Get all with caching

The same request on a table whose API settings say `enableCaching: true`. The first answer is kept in Redis, under a key made of who asks and what is asked ; the next requests are answered from Redis until the answer expires or something writes the table. [About this API](/v4/docs/features/automatic-caching.html).

### Get all with caching : public

No token : the API is public. Each answer : 2,418 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">18,195</span>
            <span class="am-bench-kpi__sub">275,330 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">5<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 5.0 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">8<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 916 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>18,357</b> · 2 : <b>18,033</b> req/s · spread 1.8 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.7 vCPU</b>, <b>113 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>50 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>99 %</b>, of which kernel (network, disk) <b>38 %</b> · memory used <b>824 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get all with caching, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.239:38246/api/schema/bench/mongodb/am_bench/customers_public_cached"
    Running 15s test @ http://192.168.133.239:38246/api/schema/bench/mongodb/am_bench/customers_public_cached
    100 connections
    5 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬──────────┬────────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev    │ Max    │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼──────────┼────────┤
    │ Latency │ 2 ms │ 5 ms │ 7 ms  │ 8 ms │ 5.03 ms │ 10.65 ms │ 916 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴──────────┴────────┘
    ┌───────────┬─────────┬─────────┬────────┬─────────┬──────────┬──────────┬────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%    │ 97.5%   │ Avg      │ Stdev    │ Min    │
    ├───────────┼─────────┼─────────┼────────┼─────────┼──────────┼──────────┼────────┤
    │ Req/Sec   │ 16,831  │ 16,831  │ 17,887 │ 23,695  │ 18,356.8 │ 1,748.38 │ 16,824 │
    ├───────────┼─────────┼─────────┼────────┼─────────┼──────────┼──────────┼────────┤
    │ Bytes/Sec │ 46.1 MB │ 46.1 MB │ 49 MB  │ 64.8 MB │ 50.2 MB  │ 4.78 MB  │ 46 MB  │
    └───────────┴─────────┴─────────┴────────┴─────────┴──────────┴──────────┴────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 0            │
    ├────────────┼──────────────┤
    │ 0.1        │ 1            │
    ├────────────┼──────────────┤
    │ 1          │ 2            │
    ├────────────┼──────────────┤
    │ 2.5        │ 2            │
    ├────────────┼──────────────┤
    │ 10         │ 3            │
    ├────────────┼──────────────┤
    │ 25         │ 4            │
    ├────────────┼──────────────┤
    │ 50         │ 5            │
    ├────────────┼──────────────┤
    │ 75         │ 6            │
    ├────────────┼──────────────┤
    │ 90         │ 6            │
    ├────────────┼──────────────┤
    │ 97.5       │ 7            │
    ├────────────┼──────────────┤
    │ 99         │ 8            │
    ├────────────┼──────────────┤
    │ 99.9       │ 12           │
    ├────────────┼──────────────┤
    │ 99.99      │ 847          │
    ├────────────┼──────────────┤
    │ 99.999     │ 915          │
    └────────────┴──────────────┘

    275k requests in 15.02s, 754 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">17,836</span>
            <span class="am-bench-kpi__sub">268,807 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">5<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 5.1 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">8<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 21 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>17,923</b> · 2 : <b>17,750</b> req/s · spread 1 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.7 vCPU</b>, <b>109 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>50 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>99 %</b>, of which kernel (network, disk) <b>37 %</b> · memory used <b>994 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get all with caching, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.239:38246/api/schema/bench/postgres/am_bench/public.customers_public_cached"
    Running 15s test @ http://192.168.133.239:38246/api/schema/bench/postgres/am_bench/public.customers_public_cached
    100 connections
    5 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼───────┤
    │ Latency │ 3 ms │ 5 ms │ 7 ms  │ 8 ms │ 5.08 ms │ 1.18 ms │ 21 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Req/Sec   │ 17,199  │ 17,199  │ 17,951  │ 18,703  │ 17,922.67 │ 405.27 │ 17,195  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Bytes/Sec │ 41.7 MB │ 41.7 MB │ 43.5 MB │ 45.4 MB │ 43.5 MB   │ 981 kB │ 41.7 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴───────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 1            │
    ├────────────┼──────────────┤
    │ 1          │ 2            │
    ├────────────┼──────────────┤
    │ 2.5        │ 3            │
    ├────────────┼──────────────┤
    │ 10         │ 4            │
    ├────────────┼──────────────┤
    │ 25         │ 4            │
    ├────────────┼──────────────┤
    │ 50         │ 5            │
    ├────────────┼──────────────┤
    │ 75         │ 6            │
    ├────────────┼──────────────┤
    │ 90         │ 6            │
    ├────────────┼──────────────┤
    │ 97.5       │ 7            │
    ├────────────┼──────────────┤
    │ 99         │ 8            │
    ├────────────┼──────────────┤
    │ 99.9       │ 10           │
    ├────────────┼──────────────┤
    │ 99.99      │ 18           │
    ├────────────┼──────────────┤
    │ 99.999     │ 20           │
    └────────────┴──────────────┘

    269k requests in 15.02s, 652 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">18,227</span>
            <span class="am-bench-kpi__sub">271,628 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">5<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 5.0 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">8<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 37 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>18,345</b> · 2 : <b>18,109</b> req/s · spread 1.3 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.7 vCPU</b>, <b>116 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>256 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>99 %</b>, of which kernel (network, disk) <b>38 %</b> · memory used <b>1643 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get all with caching, public · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.239:38246/api/schema/bench/mysql/am_bench/customers_public_cached"
    Running 15s test @ http://192.168.133.239:38246/api/schema/bench/mysql/am_bench/customers_public_cached
    100 connections
    5 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼───────┤
    │ Latency │ 3 ms │ 5 ms │ 7 ms  │ 8 ms │ 5.02 ms │ 1.19 ms │ 37 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Req/Sec   │ 17,535  │ 17,535  │ 18,095  │ 19,135  │ 18,109.34 │ 394.64 │ 17,521  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Bytes/Sec │ 42.5 MB │ 42.5 MB │ 43.9 MB │ 46.4 MB │ 43.9 MB   │ 962 kB │ 42.5 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴───────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 1            │
    ├────────────┼──────────────┤
    │ 1          │ 2            │
    ├────────────┼──────────────┤
    │ 2.5        │ 3            │
    ├────────────┼──────────────┤
    │ 10         │ 4            │
    ├────────────┼──────────────┤
    │ 25         │ 4            │
    ├────────────┼──────────────┤
    │ 50         │ 5            │
    ├────────────┼──────────────┤
    │ 75         │ 6            │
    ├────────────┼──────────────┤
    │ 90         │ 6            │
    ├────────────┼──────────────┤
    │ 97.5       │ 7            │
    ├────────────┼──────────────┤
    │ 99         │ 8            │
    ├────────────┼──────────────┤
    │ 99.9       │ 10           │
    ├────────────┼──────────────┤
    │ 99.99      │ 21           │
    ├────────────┼──────────────┤
    │ 99.999     │ 32           │
    └────────────┴──────────────┘

    272k requests in 15.02s, 659 MB read
    ```

    </div>

### Get all with caching : both tokens

With `x-am-authorization` and `x-am-user-authorization`, both checked on every request. Each answer : 2,418 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">14,144</span>
            <span class="am-bench-kpi__sub">211,670 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">7<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 6.6 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">10<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 26 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>14,112</b> · 2 : <b>14,176</b> req/s · spread 0.5 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.7 vCPU</b>, <b>112 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>50 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>30 %</b> · memory used <b>815 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get all with caching, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.239:38246/api/schema/bench/mongodb/am_bench/customers_cached"
    Running 15s test @ http://192.168.133.239:38246/api/schema/bench/mongodb/am_bench/customers_cached
    100 connections
    5 workers

    ┌─────────┬──────┬──────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 4 ms │ 7 ms │ 10 ms │ 10 ms │ 6.59 ms │ 1.51 ms │ 26 ms │
    └─────────┴──────┴──────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬────────┬────────┬─────────┬────────┬───────────┬─────────┬────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%     │ 97.5%  │ Avg       │ Stdev   │ Min    │
    ├───────────┼────────┼────────┼─────────┼────────┼───────────┼─────────┼────────┤
    │ Req/Sec   │ 13,519 │ 13,519 │ 14,119  │ 14,967 │ 14,111.74 │ 387.51  │ 13,519 │
    ├───────────┼────────┼────────┼─────────┼────────┼───────────┼─────────┼────────┤
    │ Bytes/Sec │ 37 MB  │ 37 MB  │ 38.6 MB │ 41 MB  │ 38.6 MB   │ 1.06 MB │ 37 MB  │
    └───────────┴────────┴────────┴─────────┴────────┴───────────┴─────────┴────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 2            │
    ├────────────┼──────────────┤
    │ 1          │ 3            │
    ├────────────┼──────────────┤
    │ 2.5        │ 4            │
    ├────────────┼──────────────┤
    │ 10         │ 5            │
    ├────────────┼──────────────┤
    │ 25         │ 6            │
    ├────────────┼──────────────┤
    │ 50         │ 7            │
    ├────────────┼──────────────┤
    │ 75         │ 8            │
    ├────────────┼──────────────┤
    │ 90         │ 8            │
    ├────────────┼──────────────┤
    │ 97.5       │ 10           │
    ├────────────┼──────────────┤
    │ 99         │ 10           │
    ├────────────┼──────────────┤
    │ 99.9       │ 13           │
    ├────────────┼──────────────┤
    │ 99.99      │ 21           │
    ├────────────┼──────────────┤
    │ 99.999     │ 26           │
    └────────────┴──────────────┘

    212k requests in 15.02s, 579 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">14,083</span>
            <span class="am-bench-kpi__sub">209,102 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">7<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 6.7 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">12<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 25 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>13,940</b> · 2 : <b>14,225</b> req/s · spread 2 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.7 vCPU</b>, <b>111 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>50 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>31 %</b> · memory used <b>999 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get all with caching, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.239:38246/api/schema/bench/postgres/am_bench/public.customers_cached"
    Running 15s test @ http://192.168.133.239:38246/api/schema/bench/postgres/am_bench/public.customers_cached
    100 connections
    5 workers

    ┌─────────┬──────┬──────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 4 ms │ 7 ms │ 10 ms │ 12 ms │ 6.67 ms │ 1.74 ms │ 25 ms │
    └─────────┴──────┴──────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Req/Sec   │ 12,431  │ 12,431  │ 14,207  │ 14,615  │ 13,940  │ 650.35  │ 12,431  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Bytes/Sec │ 30.2 MB │ 30.2 MB │ 34.5 MB │ 35.5 MB │ 33.8 MB │ 1.58 MB │ 30.2 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 2            │
    ├────────────┼──────────────┤
    │ 1          │ 3            │
    ├────────────┼──────────────┤
    │ 2.5        │ 4            │
    ├────────────┼──────────────┤
    │ 10         │ 5            │
    ├────────────┼──────────────┤
    │ 25         │ 6            │
    ├────────────┼──────────────┤
    │ 50         │ 7            │
    ├────────────┼──────────────┤
    │ 75         │ 8            │
    ├────────────┼──────────────┤
    │ 90         │ 9            │
    ├────────────┼──────────────┤
    │ 97.5       │ 10           │
    ├────────────┼──────────────┤
    │ 99         │ 12           │
    ├────────────┼──────────────┤
    │ 99.9       │ 18           │
    ├────────────┼──────────────┤
    │ 99.99      │ 22           │
    ├────────────┼──────────────┤
    │ 99.999     │ 24           │
    └────────────┴──────────────┘

    209k requests in 15.02s, 507 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">13,394</span>
            <span class="am-bench-kpi__sub">209,487 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">7<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 6.7 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">10<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 25 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>12,821</b> · 2 : <b>13,967</b> req/s · spread 8.6 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.7 vCPU</b>, <b>116 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>256 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>31 %</b> · memory used <b>1640 MB</b> of 3915 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get all with caching, both tokens · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.239:38246/api/schema/bench/mysql/am_bench/customers_cached"
    Running 15s test @ http://192.168.133.239:38246/api/schema/bench/mysql/am_bench/customers_cached
    100 connections
    5 workers

    ┌─────────┬──────┬──────┬───────┬───────┬─────────┬────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg     │ Stdev  │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼─────────┼────────┼───────┤
    │ Latency │ 4 ms │ 7 ms │ 10 ms │ 10 ms │ 6.66 ms │ 1.5 ms │ 25 ms │
    └─────────┴──────┴──────┴───────┴───────┴─────────┴────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼─────────┼─────────┤
    │ Req/Sec   │ 13,167  │ 13,167  │ 13,919  │ 14,871  │ 13,966.67 │ 480.06  │ 13,162  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼─────────┼─────────┤
    │ Bytes/Sec │ 31.9 MB │ 31.9 MB │ 33.8 MB │ 36.1 MB │ 33.9 MB   │ 1.17 MB │ 31.9 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴───────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 2            │
    ├────────────┼──────────────┤
    │ 1          │ 3            │
    ├────────────┼──────────────┤
    │ 2.5        │ 4            │
    ├────────────┼──────────────┤
    │ 10         │ 5            │
    ├────────────┼──────────────┤
    │ 25         │ 6            │
    ├────────────┼──────────────┤
    │ 50         │ 7            │
    ├────────────┼──────────────┤
    │ 75         │ 8            │
    ├────────────┼──────────────┤
    │ 90         │ 8            │
    ├────────────┼──────────────┤
    │ 97.5       │ 10           │
    ├────────────┼──────────────┤
    │ 99         │ 10           │
    ├────────────┼──────────────┤
    │ 99.9       │ 13           │
    ├────────────┼──────────────┤
    │ 99.99      │ 19           │
    ├────────────┼──────────────┤
    │ 99.999     │ 24           │
    └────────────┴──────────────┘

    210k requests in 15.02s, 508 MB read
    ```

    </div>

## Get all by stream

`GET …/<table>/stream` : the rows are sent while they are read from the database cursor, so a large table never sits whole in memory. [About this API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-get-all-by-stream-api.html).

### Get all by stream : public

No token : the API is public. Each answer : 2,477 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">4,548</span>
            <span class="am-bench-kpi__sub">68,050 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">21<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 21.5 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">39<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 104 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>4,538</b> · 2 : <b>4,559</b> req/s · spread 0.5 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.9 vCPU</b>, <b>117 MB</b> RSS · MongoDB <b>0.8 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>50 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>30 %</b> · memory used <b>840 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get all by stream, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.239:38246/api/schema/bench/mongodb/am_bench/customers_public/stream"
    Running 15s test @ http://192.168.133.239:38246/api/schema/bench/mongodb/am_bench/customers_public/stream
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬────────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max    │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼────────┤
    │ Latency │ 11 ms │ 21 ms │ 34 ms │ 39 ms │ 21.53 ms │ 6.26 ms │ 104 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴────────┘
    ┌───────────┬─────────┬─────────┬───────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%   │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼───────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 4,363   │ 4,363   │ 4,507 │ 4,687   │ 4,537.47 │ 93.8   │ 4,363   │
    ├───────────┼─────────┼─────────┼───────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 12.6 MB │ 12.6 MB │ 13 MB │ 13.5 MB │ 13.1 MB  │ 269 kB │ 12.6 MB │
    └───────────┴─────────┴─────────┴───────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 3            │
    ├────────────┼──────────────┤
    │ 0.01       │ 4            │
    ├────────────┼──────────────┤
    │ 0.1        │ 6            │
    ├────────────┼──────────────┤
    │ 1          │ 9            │
    ├────────────┼──────────────┤
    │ 2.5        │ 11           │
    ├────────────┼──────────────┤
    │ 10         │ 14           │
    ├────────────┼──────────────┤
    │ 25         │ 18           │
    ├────────────┼──────────────┤
    │ 50         │ 21           │
    ├────────────┼──────────────┤
    │ 75         │ 25           │
    ├────────────┼──────────────┤
    │ 90         │ 29           │
    ├────────────┼──────────────┤
    │ 97.5       │ 34           │
    ├────────────┼──────────────┤
    │ 99         │ 39           │
    ├────────────┼──────────────┤
    │ 99.9       │ 69           │
    ├────────────┼──────────────┤
    │ 99.99      │ 90           │
    ├────────────┼──────────────┤
    │ 99.999     │ 104          │
    └────────────┴──────────────┘

    68k requests in 15.02s, 196 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">5,866</span>
            <span class="am-bench-kpi__sub">87,861 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">17<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 16.6 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">20<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 31 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>5,858</b> · 2 : <b>5,873</b> req/s · spread 0.2 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.9 vCPU</b>, <b>118 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.6 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>50 MB</b> · whole server busy <b>97 %</b>, of which kernel (network, disk) <b>36 %</b> · memory used <b>1011 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get all by stream, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.239:38246/api/schema/bench/postgres/am_bench/public.customers_public/stream"
    Running 15s test @ http://192.168.133.239:38246/api/schema/bench/postgres/am_bench/public.customers_public/stream
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 14 ms │ 17 ms │ 19 ms │ 20 ms │ 16.57 ms │ 1.34 ms │ 31 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬───────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%   │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼───────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 5,671   │ 5,671   │ 5,839 │ 6,187   │ 5,858.27 │ 119.2  │ 5,669   │
    ├───────────┼─────────┼─────────┼───────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 14.6 MB │ 14.6 MB │ 15 MB │ 15.9 MB │ 15.1 MB  │ 306 kB │ 14.6 MB │
    └───────────┴─────────┴─────────┴───────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 3            │
    ├────────────┼──────────────┤
    │ 0.1        │ 8            │
    ├────────────┼──────────────┤
    │ 1          │ 13           │
    ├────────────┼──────────────┤
    │ 2.5        │ 14           │
    ├────────────┼──────────────┤
    │ 10         │ 15           │
    ├────────────┼──────────────┤
    │ 25         │ 16           │
    ├────────────┼──────────────┤
    │ 50         │ 17           │
    ├────────────┼──────────────┤
    │ 75         │ 17           │
    ├────────────┼──────────────┤
    │ 90         │ 18           │
    ├────────────┼──────────────┤
    │ 97.5       │ 19           │
    ├────────────┼──────────────┤
    │ 99         │ 20           │
    ├────────────┼──────────────┤
    │ 99.9       │ 23           │
    ├────────────┼──────────────┤
    │ 99.99      │ 28           │
    ├────────────┼──────────────┤
    │ 99.999     │ 31           │
    └────────────┴──────────────┘

    88k requests in 15.02s, 226 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">5,815</span>
            <span class="am-bench-kpi__sub">87,395 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">17<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 16.7 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">21<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 29 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>5,827</b> · 2 : <b>5,803</b> req/s · spread 0.4 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.1 vCPU</b>, <b>110 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.5 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>51 MB</b> · whole server busy <b>97 %</b>, of which kernel (network, disk) <b>37 %</b> · memory used <b>1385 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get all by stream, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.239:38246/api/schema/bench/mysql/am_bench/customers_public/stream"
    Running 15s test @ http://192.168.133.239:38246/api/schema/bench/mysql/am_bench/customers_public/stream
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 15 ms │ 17 ms │ 19 ms │ 21 ms │ 16.66 ms │ 1.33 ms │ 29 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Req/Sec   │ 5,659   │ 5,659   │ 5,795   │ 6,139   │ 5,826.8 │ 130.7  │ 5,656   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Bytes/Sec │ 14.6 MB │ 14.6 MB │ 14.9 MB │ 15.8 MB │ 15 MB   │ 338 kB │ 14.6 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 5            │
    ├────────────┼──────────────┤
    │ 0.01       │ 6            │
    ├────────────┼──────────────┤
    │ 0.1        │ 12           │
    ├────────────┼──────────────┤
    │ 1          │ 14           │
    ├────────────┼──────────────┤
    │ 2.5        │ 15           │
    ├────────────┼──────────────┤
    │ 10         │ 15           │
    ├────────────┼──────────────┤
    │ 25         │ 16           │
    ├────────────┼──────────────┤
    │ 50         │ 17           │
    ├────────────┼──────────────┤
    │ 75         │ 17           │
    ├────────────┼──────────────┤
    │ 90         │ 18           │
    ├────────────┼──────────────┤
    │ 97.5       │ 19           │
    ├────────────┼──────────────┤
    │ 99         │ 21           │
    ├────────────┼──────────────┤
    │ 99.9       │ 24           │
    ├────────────┼──────────────┤
    │ 99.99      │ 27           │
    ├────────────┼──────────────┤
    │ 99.999     │ 29           │
    └────────────┴──────────────┘

    87k requests in 15.02s, 225 MB read
    ```

    </div>

### Get all by stream : both tokens

With `x-am-authorization` and `x-am-user-authorization`, both checked on every request. Each answer : 2,577 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">4,297</span>
            <span class="am-bench-kpi__sub">64,395 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">23<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 22.8 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">39<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 83 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>4,294</b> · 2 : <b>4,300</b> req/s · spread 0.2 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.0 vCPU</b>, <b>118 MB</b> RSS · MongoDB <b>0.8 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>50 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>29 %</b> · memory used <b>844 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get all by stream, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.239:38246/api/schema/bench/mongodb/am_bench/customers/stream"
    Running 15s test @ http://192.168.133.239:38246/api/schema/bench/mongodb/am_bench/customers/stream
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 12 ms │ 23 ms │ 35 ms │ 39 ms │ 22.79 ms │ 5.95 ms │ 83 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 4,041   │ 4,041   │ 4,307   │ 4,459   │ 4,293.47 │ 115.19 │ 4,040   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 12.1 MB │ 12.1 MB │ 12.9 MB │ 13.3 MB │ 12.8 MB  │ 344 kB │ 12.1 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 2            │
    ├────────────┼──────────────┤
    │ 0.01       │ 4            │
    ├────────────┼──────────────┤
    │ 0.1        │ 6            │
    ├────────────┼──────────────┤
    │ 1          │ 10           │
    ├────────────┼──────────────┤
    │ 2.5        │ 12           │
    ├────────────┼──────────────┤
    │ 10         │ 16           │
    ├────────────┼──────────────┤
    │ 25         │ 19           │
    ├────────────┼──────────────┤
    │ 50         │ 23           │
    ├────────────┼──────────────┤
    │ 75         │ 26           │
    ├────────────┼──────────────┤
    │ 90         │ 30           │
    ├────────────┼──────────────┤
    │ 97.5       │ 35           │
    ├────────────┼──────────────┤
    │ 99         │ 39           │
    ├────────────┼──────────────┤
    │ 99.9       │ 51           │
    ├────────────┼──────────────┤
    │ 99.99      │ 75           │
    ├────────────┼──────────────┤
    │ 99.999     │ 83           │
    └────────────┴──────────────┘

    64k requests in 15.02s, 192 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">5,189</span>
            <span class="am-bench-kpi__sub">76,903 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">19<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 19.0 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">23<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 29 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>5,128</b> · 2 : <b>5,250</b> req/s · spread 2.4 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.0 vCPU</b>, <b>117 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.6 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>50 MB</b> · whole server busy <b>98 %</b>, of which kernel (network, disk) <b>35 %</b> · memory used <b>1029 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get all by stream, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.239:38246/api/schema/bench/postgres/am_bench/public.customers/stream"
    Running 15s test @ http://192.168.133.239:38246/api/schema/bench/postgres/am_bench/public.customers/stream
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬───────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg   │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼───────┼─────────┼───────┤
    │ Latency │ 17 ms │ 19 ms │ 22 ms │ 23 ms │ 19 ms │ 1.44 ms │ 29 ms │
    └─────────┴───────┴───────┴───────┴───────┴───────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬───────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5% │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼───────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 4,979   │ 4,979   │ 5,183   │ 5,243 │ 5,127.61 │ 94.82  │ 4,978   │
    ├───────────┼─────────┼─────────┼─────────┼───────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 13.3 MB │ 13.3 MB │ 13.9 MB │ 14 MB │ 13.7 MB  │ 253 kB │ 13.3 MB │
    └───────────┴─────────┴─────────┴─────────┴───────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 2            │
    ├────────────┼──────────────┤
    │ 0.01       │ 2            │
    ├────────────┼──────────────┤
    │ 0.1        │ 5            │
    ├────────────┼──────────────┤
    │ 1          │ 16           │
    ├────────────┼──────────────┤
    │ 2.5        │ 17           │
    ├────────────┼──────────────┤
    │ 10         │ 18           │
    ├────────────┼──────────────┤
    │ 25         │ 18           │
    ├────────────┼──────────────┤
    │ 50         │ 19           │
    ├────────────┼──────────────┤
    │ 75         │ 20           │
    ├────────────┼──────────────┤
    │ 90         │ 21           │
    ├────────────┼──────────────┤
    │ 97.5       │ 22           │
    ├────────────┼──────────────┤
    │ 99         │ 23           │
    ├────────────┼──────────────┤
    │ 99.9       │ 26           │
    ├────────────┼──────────────┤
    │ 99.99      │ 28           │
    ├────────────┼──────────────┤
    │ 99.999     │ 29           │
    └────────────┴──────────────┘

    77k requests in 15.02s, 206 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">5,317</span>
            <span class="am-bench-kpi__sub">80,903 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">18<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 18.0 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">22<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 29 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>5,240</b> · 2 : <b>5,394</b> req/s · spread 2.9 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.2 vCPU</b>, <b>117 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.5 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>256 MB</b> · whole server busy <b>98 %</b>, of which kernel (network, disk) <b>35 %</b> · memory used <b>1647 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get all by stream, both tokens · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.239:38246/api/schema/bench/mysql/am_bench/customers/stream"
    Running 15s test @ http://192.168.133.239:38246/api/schema/bench/mysql/am_bench/customers/stream
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 16 ms │ 18 ms │ 21 ms │ 22 ms │ 18.04 ms │ 1.41 ms │ 29 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 5,171   │ 5,171   │ 5,339   │ 5,579   │ 5,394.27 │ 129.12 │ 5,168   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 13.8 MB │ 13.8 MB │ 14.3 MB │ 14.9 MB │ 14.4 MB  │ 344 kB │ 13.8 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 2            │
    ├────────────┼──────────────┤
    │ 0.1        │ 7            │
    ├────────────┼──────────────┤
    │ 1          │ 15           │
    ├────────────┼──────────────┤
    │ 2.5        │ 16           │
    ├────────────┼──────────────┤
    │ 10         │ 17           │
    ├────────────┼──────────────┤
    │ 25         │ 17           │
    ├────────────┼──────────────┤
    │ 50         │ 18           │
    ├────────────┼──────────────┤
    │ 75         │ 19           │
    ├────────────┼──────────────┤
    │ 90         │ 20           │
    ├────────────┼──────────────┤
    │ 97.5       │ 21           │
    ├────────────┼──────────────┤
    │ 99         │ 22           │
    ├────────────┼──────────────┤
    │ 99.9       │ 25           │
    ├────────────┼──────────────┤
    │ 99.99      │ 28           │
    ├────────────┼──────────────┤
    │ 99.999     │ 29           │
    └────────────┴──────────────┘

    81k requests in 15.03s, 216 MB read
    ```

    </div>

## Custom API calling get all

A custom API written in TypeScript, `return await g.sys.db.getAll({ instance, database, collection })`. This code is *lean* : it only reads what it is handed and asks `g.sys` for a read, so API Maker runs it in the server itself, with QuickJS, on the thread which answers the request, and the request never leaves the server. Code which needs more (a package, the time of the machine, `g.shared`, …) runs in the sandbox of the account : see the next API. [About this API](/v4/docs/apis-all/custom-apis/user-created-custom-api.html).

```typescript title="The custom API (public : customers_public ; both tokens : customers)"
import * as T from 'types';
async function main(g: T.IAMGlobal) {
    return await g.sys.db.getAll({ instance: 'mongodb', database: 'am_bench', collection: 'customers_public' });
}
module.exports = main;
```

### Custom API calling get all : public

No token : the API is public. Each answer : 2,418 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">3,178</span>
            <span class="am-bench-kpi__sub">48,380 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">31<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 30.5 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">50<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 72 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>3,226</b> · 2 : <b>3,129</b> req/s · spread 3 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.2 vCPU</b>, <b>122 MB</b> RSS · MongoDB <b>0.6 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>50 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>23 %</b> · memory used <b>857 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · custom api calling get all, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.239:38246/api/custom-api/bench/bench_mongodb_public"
    Running 15s test @ http://192.168.133.239:38246/api/custom-api/bench/bench_mongodb_public
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 14 ms │ 31 ms │ 47 ms │ 50 ms │ 30.49 ms │ 8.11 ms │ 72 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 3,111   │ 3,111   │ 3,243   │ 3,319   │ 3,225.94 │ 62.58  │ 3,111   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 8.51 MB │ 8.51 MB │ 8.87 MB │ 9.08 MB │ 8.82 MB  │ 171 kB │ 8.51 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 4            │
    ├────────────┼──────────────┤
    │ 1          │ 10           │
    ├────────────┼──────────────┤
    │ 2.5        │ 14           │
    ├────────────┼──────────────┤
    │ 10         │ 20           │
    ├────────────┼──────────────┤
    │ 25         │ 25           │
    ├────────────┼──────────────┤
    │ 50         │ 31           │
    ├────────────┼──────────────┤
    │ 75         │ 36           │
    ├────────────┼──────────────┤
    │ 90         │ 41           │
    ├────────────┼──────────────┤
    │ 97.5       │ 47           │
    ├────────────┼──────────────┤
    │ 99         │ 50           │
    ├────────────┼──────────────┤
    │ 99.9       │ 58           │
    ├────────────┼──────────────┤
    │ 99.99      │ 64           │
    ├────────────┼──────────────┤
    │ 99.999     │ 72           │
    └────────────┴──────────────┘

    48k requests in 15.02s, 132 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">3,806</span>
            <span class="am-bench-kpi__sub">57,058 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">26<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 25.8 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">30<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 43 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>3,804</b> · 2 : <b>3,809</b> req/s · spread 0.1 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.3 vCPU</b>, <b>117 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.4 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>50 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>25 %</b> · memory used <b>1030 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · custom api calling get all, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.239:38246/api/custom-api/bench/bench_postgres_public"
    Running 15s test @ http://192.168.133.239:38246/api/custom-api/bench/bench_postgres_public
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 23 ms │ 26 ms │ 29 ms │ 30 ms │ 25.78 ms │ 1.74 ms │ 43 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬────────┬─────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%  │ Avg     │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼────────┼─────────┼────────┼─────────┤
    │ Req/Sec   │ 3,719   │ 3,719   │ 3,787   │ 3,919  │ 3,804.2 │ 57.46  │ 3,718   │
    ├───────────┼─────────┼─────────┼─────────┼────────┼─────────┼────────┼─────────┤
    │ Bytes/Sec │ 9.02 MB │ 9.02 MB │ 9.18 MB │ 9.5 MB │ 9.22 MB │ 139 kB │ 9.01 MB │
    └───────────┴─────────┴─────────┴─────────┴────────┴─────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 2            │
    ├────────────┼──────────────┤
    │ 0.01       │ 3            │
    ├────────────┼──────────────┤
    │ 0.1        │ 10           │
    ├────────────┼──────────────┤
    │ 1          │ 23           │
    ├────────────┼──────────────┤
    │ 2.5        │ 23           │
    ├────────────┼──────────────┤
    │ 10         │ 24           │
    ├────────────┼──────────────┤
    │ 25         │ 25           │
    ├────────────┼──────────────┤
    │ 50         │ 26           │
    ├────────────┼──────────────┤
    │ 75         │ 27           │
    ├────────────┼──────────────┤
    │ 90         │ 28           │
    ├────────────┼──────────────┤
    │ 97.5       │ 29           │
    ├────────────┼──────────────┤
    │ 99         │ 30           │
    ├────────────┼──────────────┤
    │ 99.9       │ 36           │
    ├────────────┼──────────────┤
    │ 99.99      │ 40           │
    ├────────────┼──────────────┤
    │ 99.999     │ 43           │
    └────────────┴──────────────┘

    57k requests in 15.02s, 138 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">4,090</span>
            <span class="am-bench-kpi__sub">61,892 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">24<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 23.7 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">28<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 36 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>4,127</b> · 2 : <b>4,052</b> req/s · spread 1.8 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.4 vCPU</b>, <b>116 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.3 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>51 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>27 %</b> · memory used <b>1392 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · custom api calling get all, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.239:38246/api/custom-api/bench/bench_mysql_public"
    Running 15s test @ http://192.168.133.239:38246/api/custom-api/bench/bench_mysql_public
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 21 ms │ 24 ms │ 27 ms │ 28 ms │ 23.73 ms │ 1.65 ms │ 36 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg   │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────┼────────┼─────────┤
    │ Req/Sec   │ 3,997   │ 3,997   │ 4,111   │ 4,311   │ 4,127 │ 91.56  │ 3,997   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────┼────────┼─────────┤
    │ Bytes/Sec │ 9.69 MB │ 9.69 MB │ 9.96 MB │ 10.4 MB │ 10 MB │ 221 kB │ 9.69 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴───────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 3            │
    ├────────────┼──────────────┤
    │ 0.01       │ 6            │
    ├────────────┼──────────────┤
    │ 0.1        │ 12           │
    ├────────────┼──────────────┤
    │ 1          │ 20           │
    ├────────────┼──────────────┤
    │ 2.5        │ 21           │
    ├────────────┼──────────────┤
    │ 10         │ 22           │
    ├────────────┼──────────────┤
    │ 25         │ 23           │
    ├────────────┼──────────────┤
    │ 50         │ 24           │
    ├────────────┼──────────────┤
    │ 75         │ 25           │
    ├────────────┼──────────────┤
    │ 90         │ 26           │
    ├────────────┼──────────────┤
    │ 97.5       │ 27           │
    ├────────────┼──────────────┤
    │ 99         │ 28           │
    ├────────────┼──────────────┤
    │ 99.9       │ 32           │
    ├────────────┼──────────────┤
    │ 99.99      │ 35           │
    ├────────────┼──────────────┤
    │ 99.999     │ 36           │
    └────────────┴──────────────┘

    62k requests in 15.02s, 150 MB read
    ```

    </div>

### Custom API calling get all : both tokens

With `x-am-authorization` and `x-am-user-authorization`, both checked on every request. Each answer : 2,418 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">2,957</span>
            <span class="am-bench-kpi__sub">44,841 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">33<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 32.9 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">54<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 89 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>2,990</b> · 2 : <b>2,924</b> req/s · spread 2.3 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.3 vCPU</b>, <b>123 MB</b> RSS · MongoDB <b>0.5 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>51 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>22 %</b> · memory used <b>872 MB</b> of 3915 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · custom api calling get all, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.239:38246/api/custom-api/bench/bench_mongodb_tokens"
    Running 15s test @ http://192.168.133.239:38246/api/custom-api/bench/bench_mongodb_tokens
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 15 ms │ 33 ms │ 50 ms │ 54 ms │ 32.94 ms │ 8.72 ms │ 89 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 2,921   │ 2,921   │ 2,989   │ 3,061   │ 2,990.07 │ 44.43  │ 2,920   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 7.99 MB │ 7.99 MB │ 8.18 MB │ 8.37 MB │ 8.18 MB  │ 121 kB │ 7.99 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 4            │
    ├────────────┼──────────────┤
    │ 1          │ 11           │
    ├────────────┼──────────────┤
    │ 2.5        │ 15           │
    ├────────────┼──────────────┤
    │ 10         │ 22           │
    ├────────────┼──────────────┤
    │ 25         │ 27           │
    ├────────────┼──────────────┤
    │ 50         │ 33           │
    ├────────────┼──────────────┤
    │ 75         │ 38           │
    ├────────────┼──────────────┤
    │ 90         │ 44           │
    ├────────────┼──────────────┤
    │ 97.5       │ 50           │
    ├────────────┼──────────────┤
    │ 99         │ 54           │
    ├────────────┼──────────────┤
    │ 99.9       │ 63           │
    ├────────────┼──────────────┤
    │ 99.99      │ 82           │
    ├────────────┼──────────────┤
    │ 99.999     │ 89           │
    └────────────┴──────────────┘

    45k requests in 15.02s, 123 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">3,461</span>
            <span class="am-bench-kpi__sub">52,752 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">28<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 27.9 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">32<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 44 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>3,517</b> · 2 : <b>3,404</b> req/s · spread 3.3 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.4 vCPU</b>, <b>118 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.4 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>51 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>23 %</b> · memory used <b>1032 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · custom api calling get all, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.239:38246/api/custom-api/bench/bench_postgres_tokens"
    Running 15s test @ http://192.168.133.239:38246/api/custom-api/bench/bench_postgres_tokens
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 25 ms │ 28 ms │ 31 ms │ 32 ms │ 27.93 ms │ 1.71 ms │ 44 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Req/Sec   │ 3,439   │ 3,439   │ 3,527   │ 3,565   │ 3,517.4 │ 36.26   │ 3,438   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Bytes/Sec │ 8.34 MB │ 8.34 MB │ 8.55 MB │ 8.64 MB │ 8.52 MB │ 88.9 kB │ 8.33 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 11           │
    ├────────────┼──────────────┤
    │ 0.01       │ 12           │
    ├────────────┼──────────────┤
    │ 0.1        │ 20           │
    ├────────────┼──────────────┤
    │ 1          │ 24           │
    ├────────────┼──────────────┤
    │ 2.5        │ 25           │
    ├────────────┼──────────────┤
    │ 10         │ 26           │
    ├────────────┼──────────────┤
    │ 25         │ 27           │
    ├────────────┼──────────────┤
    │ 50         │ 28           │
    ├────────────┼──────────────┤
    │ 75         │ 29           │
    ├────────────┼──────────────┤
    │ 90         │ 30           │
    ├────────────┼──────────────┤
    │ 97.5       │ 31           │
    ├────────────┼──────────────┤
    │ 99         │ 32           │
    ├────────────┼──────────────┤
    │ 99.9       │ 36           │
    ├────────────┼──────────────┤
    │ 99.99      │ 43           │
    ├────────────┼──────────────┤
    │ 99.999     │ 44           │
    └────────────┴──────────────┘

    53k requests in 15.02s, 128 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">3,666</span>
            <span class="am-bench-kpi__sub">55,253 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">27<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 26.6 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">31<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 41 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>3,648</b> · 2 : <b>3,684</b> req/s · spread 1 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.4 vCPU</b>, <b>119 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.3 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>256 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>24 %</b> · memory used <b>1635 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · custom api calling get all, both tokens · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.239:38246/api/custom-api/bench/bench_mysql_tokens"
    Running 15s test @ http://192.168.133.239:38246/api/custom-api/bench/bench_mysql_tokens
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 24 ms │ 27 ms │ 30 ms │ 31 ms │ 26.64 ms │ 1.66 ms │ 41 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 3,605   │ 3,605   │ 3,695   │ 3,779   │ 3,683.94 │ 46.06  │ 3,605   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 8.74 MB │ 8.74 MB │ 8.96 MB │ 9.16 MB │ 8.93 MB  │ 111 kB │ 8.74 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 17           │
    ├────────────┼──────────────┤
    │ 0.01       │ 19           │
    ├────────────┼──────────────┤
    │ 0.1        │ 22           │
    ├────────────┼──────────────┤
    │ 1          │ 23           │
    ├────────────┼──────────────┤
    │ 2.5        │ 24           │
    ├────────────┼──────────────┤
    │ 10         │ 25           │
    ├────────────┼──────────────┤
    │ 25         │ 26           │
    ├────────────┼──────────────┤
    │ 50         │ 27           │
    ├────────────┼──────────────┤
    │ 75         │ 28           │
    ├────────────┼──────────────┤
    │ 90         │ 29           │
    ├────────────┼──────────────┤
    │ 97.5       │ 30           │
    ├────────────┼──────────────┤
    │ 99         │ 31           │
    ├────────────┼──────────────┤
    │ 99.9       │ 35           │
    ├────────────┼──────────────┤
    │ 99.99      │ 38           │
    ├────────────┼──────────────┤
    │ 99.999     │ 41           │
    └────────────┴──────────────┘

    55k requests in 15.02s, 134 MB read
    ```

    </div>

## Custom API in the sandbox

The same custom API, with one line more : it reads `Date.now()`, the time of the machine, which lean code may not. So this code runs in a sandbox of the account (a container with Node.js 24) : the request goes from API Maker to a runner of the sandbox and back, and the rows are read from inside the sandbox by the core of API Maker loaded there. [About this API](/v4/docs/apis-all/custom-apis/user-created-custom-api.html).

```typescript title="The custom API which runs in the sandbox"
import * as T from 'types';
async function main(g: T.IAMGlobal) {
    const started = Date.now();       // the time of the machine : this code runs in the sandbox of the account
    return await g.sys.db.getAll({ instance: 'mongodb', database: 'am_bench', collection: 'customers_public' });
}
module.exports = main;
```

No token : the API is public. Each answer : 2,418 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">3,015</span>
            <span class="am-bench-kpi__sub">46,302 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">31<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 31.8 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">64<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 217 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>3,087</b> · 2 : <b>2,943</b> req/s · spread 4.8 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.5 vCPU</b>, <b>118 MB</b> RSS · MongoDB <b>0.6 vCPU</b> · sandboxes <b>0.9 vCPU</b>, <b>387 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>22 %</b> · memory used <b>1229 MB</b> of 3915 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · custom api in the sandbox, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.239:38246/api/custom-api/bench/bench_mongodb_sandbox"
    Running 15s test @ http://192.168.133.239:38246/api/custom-api/bench/bench_mongodb_sandbox
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬──────────┬────────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev    │ Max    │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼──────────┼────────┤
    │ Latency │ 12 ms │ 31 ms │ 55 ms │ 64 ms │ 31.83 ms │ 12.31 ms │ 217 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴──────────┴────────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 2,941   │ 2,941   │ 3,067   │ 3,279   │ 3,087.27 │ 88.44  │ 2,941   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 8.04 MB │ 8.04 MB │ 8.39 MB │ 8.97 MB │ 8.44 MB  │ 242 kB │ 8.04 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 2            │
    ├────────────┼──────────────┤
    │ 0.01       │ 3            │
    ├────────────┼──────────────┤
    │ 0.1        │ 5            │
    ├────────────┼──────────────┤
    │ 1          │ 9            │
    ├────────────┼──────────────┤
    │ 2.5        │ 12           │
    ├────────────┼──────────────┤
    │ 10         │ 18           │
    ├────────────┼──────────────┤
    │ 25         │ 24           │
    ├────────────┼──────────────┤
    │ 50         │ 31           │
    ├────────────┼──────────────┤
    │ 75         │ 39           │
    ├────────────┼──────────────┤
    │ 90         │ 46           │
    ├────────────┼──────────────┤
    │ 97.5       │ 55           │
    ├────────────┼──────────────┤
    │ 99         │ 64           │
    ├────────────┼──────────────┤
    │ 99.9       │ 135          │
    ├────────────┼──────────────┤
    │ 99.99      │ 170          │
    ├────────────┼──────────────┤
    │ 99.999     │ 217          │
    └────────────┴──────────────┘

    46k requests in 15.02s, 127 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">3,423</span>
            <span class="am-bench-kpi__sub">51,323 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">28<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 28.7 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">51<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 75 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>3,424</b> · 2 : <b>3,422</b> req/s · spread 0.1 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.5 vCPU</b>, <b>115 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.4 vCPU</b> · sandboxes <b>0.8 vCPU</b>, <b>219 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>26 %</b> · memory used <b>1285 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · custom api in the sandbox, public · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.239:38246/api/custom-api/bench/bench_postgres_sandbox"
    Running 15s test @ http://192.168.133.239:38246/api/custom-api/bench/bench_postgres_sandbox
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 14 ms │ 28 ms │ 47 ms │ 51 ms │ 28.71 ms │ 8.59 ms │ 75 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Req/Sec   │ 3,351   │ 3,351   │ 3,405   │ 3,511   │ 3,422.2 │ 47.84  │ 3,351   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Bytes/Sec │ 8.13 MB │ 8.13 MB │ 8.25 MB │ 8.51 MB │ 8.29 MB │ 115 kB │ 8.12 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 6            │
    ├────────────┼──────────────┤
    │ 0.1        │ 8            │
    ├────────────┼──────────────┤
    │ 1          │ 12           │
    ├────────────┼──────────────┤
    │ 2.5        │ 14           │
    ├────────────┼──────────────┤
    │ 10         │ 18           │
    ├────────────┼──────────────┤
    │ 25         │ 23           │
    ├────────────┼──────────────┤
    │ 50         │ 28           │
    ├────────────┼──────────────┤
    │ 75         │ 34           │
    ├────────────┼──────────────┤
    │ 90         │ 40           │
    ├────────────┼──────────────┤
    │ 97.5       │ 47           │
    ├────────────┼──────────────┤
    │ 99         │ 51           │
    ├────────────┼──────────────┤
    │ 99.9       │ 61           │
    ├────────────┼──────────────┤
    │ 99.99      │ 70           │
    ├────────────┼──────────────┤
    │ 99.999     │ 75           │
    └────────────┴──────────────┘

    51k requests in 15.02s, 124 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">3,834</span>
            <span class="am-bench-kpi__sub">58,137 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">25<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 25.3 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">46<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 80 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>3,876</b> · 2 : <b>3,792</b> req/s · spread 2.2 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.6 vCPU</b>, <b>112 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.3 vCPU</b> · sandboxes <b>0.8 vCPU</b>, <b>224 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>28 %</b> · memory used <b>1589 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · custom api in the sandbox, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.239:38246/api/custom-api/bench/bench_mysql_sandbox"
    Running 15s test @ http://192.168.133.239:38246/api/custom-api/bench/bench_mysql_sandbox
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 13 ms │ 25 ms │ 42 ms │ 46 ms │ 25.29 ms │ 7.57 ms │ 80 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%    │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 3,607   │ 3,607   │ 3,917  │ 4,013   │ 3,876.07 │ 122.27 │ 3,607   │
    ├───────────┼─────────┼─────────┼────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 8.75 MB │ 8.75 MB │ 9.5 MB │ 9.73 MB │ 9.4 MB   │ 296 kB │ 8.74 MB │
    └───────────┴─────────┴─────────┴────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 3            │
    ├────────────┼──────────────┤
    │ 0.01       │ 5            │
    ├────────────┼──────────────┤
    │ 0.1        │ 7            │
    ├────────────┼──────────────┤
    │ 1          │ 11           │
    ├────────────┼──────────────┤
    │ 2.5        │ 13           │
    ├────────────┼──────────────┤
    │ 10         │ 16           │
    ├────────────┼──────────────┤
    │ 25         │ 20           │
    ├────────────┼──────────────┤
    │ 50         │ 25           │
    ├────────────┼──────────────┤
    │ 75         │ 30           │
    ├────────────┼──────────────┤
    │ 90         │ 35           │
    ├────────────┼──────────────┤
    │ 97.5       │ 42           │
    ├────────────┼──────────────┤
    │ 99         │ 46           │
    ├────────────┼──────────────┤
    │ 99.9       │ 55           │
    ├────────────┼──────────────┤
    │ 99.99      │ 66           │
    ├────────────┼──────────────┤
    │ 99.999     │ 80           │
    └────────────┴──────────────┘

    58k requests in 15.02s, 141 MB read
    ```

    </div>

## Get all with a pre hook

Get all, with both tokens, on a table whose get all API has a pre hook written in TypeScript : before the API, the hook runs (lean code : in the server, with QuickJS), reads the signed-in person from `x-am-user-authorization` and keeps the rows of their country (`g.req.query.find`), the row scoping most applications need. Every row of the dataset is in India, as the person is, so the answer is the same ten rows. [About this API](/v4/docs/apis-all/hooks/preHook-api.html).

```typescript title="The pre hook of SCHEMA_GET_ALL on customers_pre_hook"
import * as T from 'types';

async function main(g: T.IAMGlobal) {
    if (!g.req.isApiRequestFromUser) return;
    const person = g.req.auth.authAMDB;               // the person, from x-am-user-authorization
    if (!person) throw [{ code: T.EStatusCode.UNAUTHORIZED, message: 'Sign in first.' }];
    const find = g.req.query.find ? (typeof g.req.query.find === 'string' ? JSON.parse(g.req.query.find) : g.req.query.find) : {};
    g.req.query.find = { $and: [find, { country: person.country }] };
}
module.exports = main;
```

With `x-am-authorization` and `x-am-user-authorization`, both checked on every request. Each answer : 2,418 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">3,339</span>
            <span class="am-bench-kpi__sub">49,908 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">29<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 29.5 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">50<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 107 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>3,328</b> · 2 : <b>3,350</b> req/s · spread 0.6 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.1 vCPU</b>, <b>121 MB</b> RSS · MongoDB <b>0.7 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>393 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>25 %</b> · memory used <b>1268 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get all with a pre hook, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.239:38246/api/schema/bench/mongodb/am_bench/customers_pre_hook"
    Running 15s test @ http://192.168.133.239:38246/api/schema/bench/mongodb/am_bench/customers_pre_hook
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬────────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max    │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼────────┤
    │ Latency │ 14 ms │ 29 ms │ 46 ms │ 50 ms │ 29.54 ms │ 8.29 ms │ 107 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴────────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Req/Sec   │ 3,207   │ 3,207   │ 3,329   │ 3,445   │ 3,327.8 │ 69.53  │ 3,206   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Bytes/Sec │ 8.77 MB │ 8.77 MB │ 9.11 MB │ 9.42 MB │ 9.1 MB  │ 189 kB │ 8.77 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 4            │
    ├────────────┼──────────────┤
    │ 1          │ 10           │
    ├────────────┼──────────────┤
    │ 2.5        │ 14           │
    ├────────────┼──────────────┤
    │ 10         │ 19           │
    ├────────────┼──────────────┤
    │ 25         │ 24           │
    ├────────────┼──────────────┤
    │ 50         │ 29           │
    ├────────────┼──────────────┤
    │ 75         │ 35           │
    ├────────────┼──────────────┤
    │ 90         │ 40           │
    ├────────────┼──────────────┤
    │ 97.5       │ 46           │
    ├────────────┼──────────────┤
    │ 99         │ 50           │
    ├────────────┼──────────────┤
    │ 99.9       │ 66           │
    ├────────────┼──────────────┤
    │ 99.99      │ 94           │
    ├────────────┼──────────────┤
    │ 99.999     │ 107          │
    └────────────┴──────────────┘

    50k requests in 15.02s, 136 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">3,884</span>
            <span class="am-bench-kpi__sub">58,349 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">25<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 25.2 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">31<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 39 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>3,890</b> · 2 : <b>3,878</b> req/s · spread 0.3 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.2 vCPU</b>, <b>115 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.5 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>214 MB</b> · whole server busy <b>99 %</b>, of which kernel (network, disk) <b>27 %</b> · memory used <b>1251 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get all with a pre hook, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.239:38246/api/schema/bench/postgres/am_bench/public.customers_pre_hook"
    Running 15s test @ http://192.168.133.239:38246/api/schema/bench/postgres/am_bench/public.customers_pre_hook
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 22 ms │ 25 ms │ 30 ms │ 31 ms │ 25.2 ms │ 2.19 ms │ 39 ms │
    └─────────┴───────┴───────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 3,511   │ 3,511   │ 3,967   │ 4,163   │ 3,890.27 │ 205.93 │ 3,511   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 8.51 MB │ 8.51 MB │ 9.62 MB │ 10.1 MB │ 9.43 MB  │ 499 kB │ 8.51 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 6            │
    ├────────────┼──────────────┤
    │ 0.01       │ 8            │
    ├────────────┼──────────────┤
    │ 0.1        │ 19           │
    ├────────────┼──────────────┤
    │ 1          │ 21           │
    ├────────────┼──────────────┤
    │ 2.5        │ 22           │
    ├────────────┼──────────────┤
    │ 10         │ 23           │
    ├────────────┼──────────────┤
    │ 25         │ 24           │
    ├────────────┼──────────────┤
    │ 50         │ 25           │
    ├────────────┼──────────────┤
    │ 75         │ 26           │
    ├────────────┼──────────────┤
    │ 90         │ 28           │
    ├────────────┼──────────────┤
    │ 97.5       │ 30           │
    ├────────────┼──────────────┤
    │ 99         │ 31           │
    ├────────────┼──────────────┤
    │ 99.9       │ 34           │
    ├────────────┼──────────────┤
    │ 99.99      │ 38           │
    ├────────────┼──────────────┤
    │ 99.999     │ 39           │
    └────────────┴──────────────┘

    58k requests in 15.02s, 141 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">4,389</span>
            <span class="am-bench-kpi__sub">65,180 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">22<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 22.5 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">27<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 37 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>4,346</b> · 2 : <b>4,433</b> req/s · spread 2 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.3 vCPU</b>, <b>114 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.4 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>225 MB</b> · whole server busy <b>99 %</b>, of which kernel (network, disk) <b>28 %</b> · memory used <b>1603 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get all with a pre hook, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.239:38246/api/schema/bench/mysql/am_bench/customers_pre_hook"
    Running 15s test @ http://192.168.133.239:38246/api/schema/bench/mysql/am_bench/customers_pre_hook
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 20 ms │ 22 ms │ 26 ms │ 27 ms │ 22.5 ms │ 1.53 ms │ 37 ms │
    └─────────┴───────┴───────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬────────┬────────┬─────────┬─────────┬──────────┬────────┬────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min    │
    ├───────────┼────────┼────────┼─────────┼─────────┼──────────┼────────┼────────┤
    │ Req/Sec   │ 4,085  │ 4,085  │ 4,347   │ 4,467   │ 4,345.94 │ 89.55  │ 4,085  │
    ├───────────┼────────┼────────┼─────────┼─────────┼──────────┼────────┼────────┤
    │ Bytes/Sec │ 9.9 MB │ 9.9 MB │ 10.5 MB │ 10.8 MB │ 10.5 MB  │ 216 kB │ 9.9 MB │
    └───────────┴────────┴────────┴─────────┴─────────┴──────────┴────────┴────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 6            │
    ├────────────┼──────────────┤
    │ 0.01       │ 12           │
    ├────────────┼──────────────┤
    │ 0.1        │ 18           │
    ├────────────┼──────────────┤
    │ 1          │ 19           │
    ├────────────┼──────────────┤
    │ 2.5        │ 20           │
    ├────────────┼──────────────┤
    │ 10         │ 21           │
    ├────────────┼──────────────┤
    │ 25         │ 22           │
    ├────────────┼──────────────┤
    │ 50         │ 22           │
    ├────────────┼──────────────┤
    │ 75         │ 23           │
    ├────────────┼──────────────┤
    │ 90         │ 24           │
    ├────────────┼──────────────┤
    │ 97.5       │ 26           │
    ├────────────┼──────────────┤
    │ 99         │ 27           │
    ├────────────┼──────────────┤
    │ 99.9       │ 30           │
    ├────────────┼──────────────┤
    │ 99.99      │ 36           │
    ├────────────┼──────────────┤
    │ 99.999     │ 37           │
    └────────────┴──────────────┘

    65k requests in 15.02s, 158 MB read
    ```

    </div>

## Get by id

One row by its primary key : `GET …/<table>/get-by-id/<id>`. [About this API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-get-by-id-api.html).

### Get by id : public

No token : the API is public. Each answer : 278 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">5,397</span>
            <span class="am-bench-kpi__sub">80,537 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">18<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 18.1 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">33<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 87 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>5,370</b> · 2 : <b>5,425</b> req/s · spread 1 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.9 vCPU</b>, <b>120 MB</b> RSS · MongoDB <b>0.8 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>392 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>32 %</b> · memory used <b>1224 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get by id, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.239:38246/api/schema/bench/mongodb/am_bench/customers_public/get-by-id/60ae2488c37cd955cc144161"
    Running 15s test @ http://192.168.133.239:38246/api/schema/bench/mongodb/am_bench/customers_public/get-by-id/60ae2488c37cd955cc144161
    100 connections
    5 workers

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 8 ms │ 18 ms │ 29 ms │ 33 ms │ 18.12 ms │ 5.45 ms │ 87 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Req/Sec   │ 5,155   │ 5,155   │ 5,363   │ 5,647   │ 5,369.74 │ 123.6   │ 5,153   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Bytes/Sec │ 3.06 MB │ 3.06 MB │ 3.19 MB │ 3.35 MB │ 3.19 MB  │ 73.5 kB │ 3.06 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 3            │
    ├────────────┼──────────────┤
    │ 1          │ 7            │
    ├────────────┼──────────────┤
    │ 2.5        │ 8            │
    ├────────────┼──────────────┤
    │ 10         │ 12           │
    ├────────────┼──────────────┤
    │ 25         │ 15           │
    ├────────────┼──────────────┤
    │ 50         │ 18           │
    ├────────────┼──────────────┤
    │ 75         │ 21           │
    ├────────────┼──────────────┤
    │ 90         │ 24           │
    ├────────────┼──────────────┤
    │ 97.5       │ 29           │
    ├────────────┼──────────────┤
    │ 99         │ 33           │
    ├────────────┼──────────────┤
    │ 99.9       │ 54           │
    ├────────────┼──────────────┤
    │ 99.99      │ 82           │
    ├────────────┼──────────────┤
    │ 99.999     │ 87           │
    └────────────┴──────────────┘

    81k requests in 15.02s, 47.8 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">6,325</span>
            <span class="am-bench-kpi__sub">95,917 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">15<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 15.1 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">19<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 26 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>6,395</b> · 2 : <b>6,254</b> req/s · spread 2.2 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.9 vCPU</b>, <b>114 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.7 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>213 MB</b> · whole server busy <b>97 %</b>, of which kernel (network, disk) <b>36 %</b> · memory used <b>1248 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get by id, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.239:38246/api/schema/bench/postgres/am_bench/public.customers_public/get-by-id/2"
    Running 15s test @ http://192.168.133.239:38246/api/schema/bench/postgres/am_bench/public.customers_public/get-by-id/2
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 13 ms │ 15 ms │ 18 ms │ 19 ms │ 15.14 ms │ 1.27 ms │ 26 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Req/Sec   │ 6,135   │ 6,135   │ 6,395   │ 6,611   │ 6,395.34 │ 127.22  │ 6,133   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Bytes/Sec │ 3.44 MB │ 3.44 MB │ 3.59 MB │ 3.71 MB │ 3.59 MB  │ 71.6 kB │ 3.44 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 3            │
    ├────────────┼──────────────┤
    │ 0.1        │ 9            │
    ├────────────┼──────────────┤
    │ 1          │ 12           │
    ├────────────┼──────────────┤
    │ 2.5        │ 13           │
    ├────────────┼──────────────┤
    │ 10         │ 14           │
    ├────────────┼──────────────┤
    │ 25         │ 14           │
    ├────────────┼──────────────┤
    │ 50         │ 15           │
    ├────────────┼──────────────┤
    │ 75         │ 16           │
    ├────────────┼──────────────┤
    │ 90         │ 17           │
    ├────────────┼──────────────┤
    │ 97.5       │ 18           │
    ├────────────┼──────────────┤
    │ 99         │ 19           │
    ├────────────┼──────────────┤
    │ 99.9       │ 22           │
    ├────────────┼──────────────┤
    │ 99.99      │ 25           │
    ├────────────┼──────────────┤
    │ 99.999     │ 26           │
    └────────────┴──────────────┘

    96k requests in 15.02s, 53.8 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">7,155</span>
            <span class="am-bench-kpi__sub">108,530 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">13<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 13.3 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">16<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 28 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>7,236</b> · 2 : <b>7,075</b> req/s · spread 2.2 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.0 vCPU</b>, <b>114 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.5 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>225 MB</b> · whole server busy <b>97 %</b>, of which kernel (network, disk) <b>40 %</b> · memory used <b>1598 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get by id, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.239:38246/api/schema/bench/mysql/am_bench/customers_public/get-by-id/2"
    Running 15s test @ http://192.168.133.239:38246/api/schema/bench/mysql/am_bench/customers_public/get-by-id/2
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev  │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼────────┼───────┤
    │ Latency │ 12 ms │ 13 ms │ 16 ms │ 16 ms │ 13.32 ms │ 1.1 ms │ 28 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Req/Sec   │ 6,939   │ 6,939   │ 7,255   │ 7,387   │ 7,235.6 │ 119.99  │ 6,939   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Bytes/Sec │ 3.89 MB │ 3.89 MB │ 4.07 MB │ 4.14 MB │ 4.06 MB │ 67.2 kB │ 3.89 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 2            │
    ├────────────┼──────────────┤
    │ 0.1        │ 9            │
    ├────────────┼──────────────┤
    │ 1          │ 11           │
    ├────────────┼──────────────┤
    │ 2.5        │ 12           │
    ├────────────┼──────────────┤
    │ 10         │ 12           │
    ├────────────┼──────────────┤
    │ 25         │ 13           │
    ├────────────┼──────────────┤
    │ 50         │ 13           │
    ├────────────┼──────────────┤
    │ 75         │ 14           │
    ├────────────┼──────────────┤
    │ 90         │ 15           │
    ├────────────┼──────────────┤
    │ 97.5       │ 16           │
    ├────────────┼──────────────┤
    │ 99         │ 16           │
    ├────────────┼──────────────┤
    │ 99.9       │ 19           │
    ├────────────┼──────────────┤
    │ 99.99      │ 25           │
    ├────────────┼──────────────┤
    │ 99.999     │ 28           │
    └────────────┴──────────────┘

    109k requests in 15.02s, 60.9 MB read
    ```

    </div>

### Get by id : both tokens

With `x-am-authorization` and `x-am-user-authorization`, both checked on every request. Each answer : 278 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">4,947</span>
            <span class="am-bench-kpi__sub">73,552 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">20<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 19.9 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">35<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 63 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>4,904</b> · 2 : <b>4,990</b> req/s · spread 1.7 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.0 vCPU</b>, <b>121 MB</b> RSS · MongoDB <b>0.7 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>392 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>31 %</b> · memory used <b>1234 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get by id, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.239:38246/api/schema/bench/mongodb/am_bench/customers/get-by-id/60ae2488c37cd955cc144161"
    Running 15s test @ http://192.168.133.239:38246/api/schema/bench/mongodb/am_bench/customers/get-by-id/60ae2488c37cd955cc144161
    100 connections
    5 workers

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 9 ms │ 20 ms │ 32 ms │ 35 ms │ 19.88 ms │ 5.61 ms │ 63 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 4,227   │ 4,227   │ 4,943   │ 5,115   │ 4,903.87 │ 203.33 │ 4,227   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 2.51 MB │ 2.51 MB │ 2.94 MB │ 3.04 MB │ 2.91 MB  │ 121 kB │ 2.51 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 4            │
    ├────────────┼──────────────┤
    │ 1          │ 7            │
    ├────────────┼──────────────┤
    │ 2.5        │ 9            │
    ├────────────┼──────────────┤
    │ 10         │ 13           │
    ├────────────┼──────────────┤
    │ 25         │ 16           │
    ├────────────┼──────────────┤
    │ 50         │ 20           │
    ├────────────┼──────────────┤
    │ 75         │ 23           │
    ├────────────┼──────────────┤
    │ 90         │ 27           │
    ├────────────┼──────────────┤
    │ 97.5       │ 32           │
    ├────────────┼──────────────┤
    │ 99         │ 35           │
    ├────────────┼──────────────┤
    │ 99.9       │ 44           │
    ├────────────┼──────────────┤
    │ 99.99      │ 55           │
    ├────────────┼──────────────┤
    │ 99.999     │ 63           │
    └────────────┴──────────────┘

    74k requests in 15.02s, 43.7 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">5,739</span>
            <span class="am-bench-kpi__sub">86,110 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">17<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 16.9 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">21<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 33 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>5,742</b> · 2 : <b>5,736</b> req/s · spread 0.1 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.0 vCPU</b>, <b>115 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.6 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>213 MB</b> · whole server busy <b>97 %</b>, of which kernel (network, disk) <b>33 %</b> · memory used <b>1258 MB</b> of 3915 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get by id, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.239:38246/api/schema/bench/postgres/am_bench/public.customers/get-by-id/2"
    Running 15s test @ http://192.168.133.239:38246/api/schema/bench/postgres/am_bench/public.customers/get-by-id/2
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 15 ms │ 17 ms │ 20 ms │ 21 ms │ 16.91 ms │ 1.39 ms │ 33 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Req/Sec   │ 5,475   │ 5,475   │ 5,791   │ 5,987   │ 5,741.47 │ 163.38  │ 5,473   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Bytes/Sec │ 3.07 MB │ 3.07 MB │ 3.25 MB │ 3.36 MB │ 3.22 MB  │ 91.7 kB │ 3.07 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 4            │
    ├────────────┼──────────────┤
    │ 0.1        │ 13           │
    ├────────────┼──────────────┤
    │ 1          │ 14           │
    ├────────────┼──────────────┤
    │ 2.5        │ 15           │
    ├────────────┼──────────────┤
    │ 10         │ 15           │
    ├────────────┼──────────────┤
    │ 25         │ 16           │
    ├────────────┼──────────────┤
    │ 50         │ 17           │
    ├────────────┼──────────────┤
    │ 75         │ 18           │
    ├────────────┼──────────────┤
    │ 90         │ 18           │
    ├────────────┼──────────────┤
    │ 97.5       │ 20           │
    ├────────────┼──────────────┤
    │ 99         │ 21           │
    ├────────────┼──────────────┤
    │ 99.9       │ 26           │
    ├────────────┼──────────────┤
    │ 99.99      │ 29           │
    ├────────────┼──────────────┤
    │ 99.999     │ 33           │
    └────────────┴──────────────┘

    86k requests in 15.02s, 48.3 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">6,551</span>
            <span class="am-bench-kpi__sub">96,599 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">15<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 15.0 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">19<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 28 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>6,440</b> · 2 : <b>6,661</b> req/s · spread 3.4 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.1 vCPU</b>, <b>115 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.5 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>225 MB</b> · whole server busy <b>97 %</b>, of which kernel (network, disk) <b>35 %</b> · memory used <b>1596 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get by id, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.239:38246/api/schema/bench/mysql/am_bench/customers/get-by-id/2"
    Running 15s test @ http://192.168.133.239:38246/api/schema/bench/mysql/am_bench/customers/get-by-id/2
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 13 ms │ 15 ms │ 18 ms │ 19 ms │ 15.03 ms │ 1.28 ms │ 28 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬────────┬────────┬─────────┬────────┬─────────┬─────────┬─────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%     │ 97.5%  │ Avg     │ Stdev   │ Min     │
    ├───────────┼────────┼────────┼─────────┼────────┼─────────┼─────────┼─────────┤
    │ Req/Sec   │ 6,051  │ 6,051  │ 6,463   │ 6,603  │ 6,440.4 │ 130.84  │ 6,051   │
    ├───────────┼────────┼────────┼─────────┼────────┼─────────┼─────────┼─────────┤
    │ Bytes/Sec │ 3.4 MB │ 3.4 MB │ 3.63 MB │ 3.7 MB │ 3.61 MB │ 73.3 kB │ 3.39 MB │
    └───────────┴────────┴────────┴─────────┴────────┴─────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 2            │
    ├────────────┼──────────────┤
    │ 0.1        │ 6            │
    ├────────────┼──────────────┤
    │ 1          │ 13           │
    ├────────────┼──────────────┤
    │ 2.5        │ 13           │
    ├────────────┼──────────────┤
    │ 10         │ 14           │
    ├────────────┼──────────────┤
    │ 25         │ 14           │
    ├────────────┼──────────────┤
    │ 50         │ 15           │
    ├────────────┼──────────────┤
    │ 75         │ 16           │
    ├────────────┼──────────────┤
    │ 90         │ 16           │
    ├────────────┼──────────────┤
    │ 97.5       │ 18           │
    ├────────────┼──────────────┤
    │ 99         │ 19           │
    ├────────────┼──────────────┤
    │ 99.9       │ 22           │
    ├────────────┼──────────────┤
    │ 99.99      │ 27           │
    ├────────────┼──────────────┤
    │ 99.999     │ 28           │
    └────────────┴──────────────┘

    97k requests in 15.02s, 54.2 MB read
    ```

    </div>

## Get by id with caching

One row by its primary key, on a table with `enableCaching: true` : answered from Redis after the first request. [About this API](/v4/docs/features/automatic-caching.html).

### Get by id with caching : public

No token : the API is public. Each answer : 278 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">18,970</span>
            <span class="am-bench-kpi__sub">279,999 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">5<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 4.9 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">8<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 36 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>18,666</b> · 2 : <b>19,274</b> req/s · spread 3.2 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.7 vCPU</b>, <b>120 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>265 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>99 %</b>, of which kernel (network, disk) <b>30 %</b> · memory used <b>1082 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get by id with caching, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.239:38246/api/schema/bench/mongodb/am_bench/customers_public_cached/get-by-id/60ae2488c37cd955cc144161"
    Running 15s test @ http://192.168.133.239:38246/api/schema/bench/mongodb/am_bench/customers_public_cached/get-by-id/60ae2488c37cd955cc144161
    100 connections
    5 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼───────┤
    │ Latency │ 3 ms │ 5 ms │ 7 ms  │ 8 ms │ 4.86 ms │ 1.33 ms │ 36 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬──────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev    │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼──────────┼─────────┤
    │ Req/Sec   │ 16,303  │ 16,303  │ 19,135  │ 20,911  │ 18,666.41 │ 1,576.32 │ 16,302  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼──────────┼─────────┤
    │ Bytes/Sec │ 9.72 MB │ 9.72 MB │ 11.4 MB │ 12.5 MB │ 11.1 MB   │ 939 kB   │ 9.72 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴───────────┴──────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 1            │
    ├────────────┼──────────────┤
    │ 1          │ 2            │
    ├────────────┼──────────────┤
    │ 2.5        │ 3            │
    ├────────────┼──────────────┤
    │ 10         │ 3            │
    ├────────────┼──────────────┤
    │ 25         │ 4            │
    ├────────────┼──────────────┤
    │ 50         │ 5            │
    ├────────────┼──────────────┤
    │ 75         │ 6            │
    ├────────────┼──────────────┤
    │ 90         │ 6            │
    ├────────────┼──────────────┤
    │ 97.5       │ 7            │
    ├────────────┼──────────────┤
    │ 99         │ 8            │
    ├────────────┼──────────────┤
    │ 99.9       │ 12           │
    ├────────────┼──────────────┤
    │ 99.99      │ 21           │
    ├────────────┼──────────────┤
    │ 99.999     │ 35           │
    └────────────┴──────────────┘

    280k requests in 15.02s, 167 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">19,622</span>
            <span class="am-bench-kpi__sub">293,227 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">5<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 4.6 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">7<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 21 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>19,694</b> · 2 : <b>19,549</b> req/s · spread 0.7 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.7 vCPU</b>, <b>115 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>212 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>99 %</b>, of which kernel (network, disk) <b>32 %</b> · memory used <b>1263 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get by id with caching, public · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.239:38246/api/schema/bench/postgres/am_bench/public.customers_public_cached/get-by-id/2"
    Running 15s test @ http://192.168.133.239:38246/api/schema/bench/postgres/am_bench/public.customers_public_cached/get-by-id/2
    100 connections
    5 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev  │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼────────┼───────┤
    │ Latency │ 3 ms │ 5 ms │ 7 ms  │ 7 ms │ 4.62 ms │ 1.1 ms │ 21 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴────────┴───────┘
    ┌───────────┬─────────┬─────────┬────────┬─────────┬───────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%    │ 97.5%   │ Avg       │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼────────┼─────────┼───────────┼────────┼─────────┤
    │ Req/Sec   │ 18,671  │ 18,671  │ 19,583 │ 20,367  │ 19,549.34 │ 565.89 │ 18,659  │
    ├───────────┼─────────┼─────────┼────────┼─────────┼───────────┼────────┼─────────┤
    │ Bytes/Sec │ 10.5 MB │ 10.5 MB │ 11 MB  │ 11.5 MB │ 11 MB     │ 319 kB │ 10.5 MB │
    └───────────┴─────────┴─────────┴────────┴─────────┴───────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 1            │
    ├────────────┼──────────────┤
    │ 1          │ 2            │
    ├────────────┼──────────────┤
    │ 2.5        │ 3            │
    ├────────────┼──────────────┤
    │ 10         │ 3            │
    ├────────────┼──────────────┤
    │ 25         │ 4            │
    ├────────────┼──────────────┤
    │ 50         │ 5            │
    ├────────────┼──────────────┤
    │ 75         │ 5            │
    ├────────────┼──────────────┤
    │ 90         │ 6            │
    ├────────────┼──────────────┤
    │ 97.5       │ 7            │
    ├────────────┼──────────────┤
    │ 99         │ 7            │
    ├────────────┼──────────────┤
    │ 99.9       │ 9            │
    ├────────────┼──────────────┤
    │ 99.99      │ 17           │
    ├────────────┼──────────────┤
    │ 99.999     │ 20           │
    └────────────┴──────────────┘

    293k requests in 15.02s, 165 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">19,858</span>
            <span class="am-bench-kpi__sub">299,686 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">4<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 4.5 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">7<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 25 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>19,737</b> · 2 : <b>19,979</b> req/s · spread 1.2 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.7 vCPU</b>, <b>113 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>225 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>99 %</b>, of which kernel (network, disk) <b>33 %</b> · memory used <b>1606 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get by id with caching, public · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.239:38246/api/schema/bench/mysql/am_bench/customers_public_cached/get-by-id/2"
    Running 15s test @ http://192.168.133.239:38246/api/schema/bench/mysql/am_bench/customers_public_cached/get-by-id/2
    100 connections
    5 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼───────┤
    │ Latency │ 3 ms │ 4 ms │ 7 ms  │ 7 ms │ 4.51 ms │ 1.11 ms │ 25 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 19,007  │ 19,007  │ 19,951  │ 20,591  │ 19,979.2 │ 440.33 │ 18,993  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 10.7 MB │ 10.7 MB │ 11.2 MB │ 11.6 MB │ 11.2 MB  │ 249 kB │ 10.7 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 1            │
    ├────────────┼──────────────┤
    │ 1          │ 2            │
    ├────────────┼──────────────┤
    │ 2.5        │ 3            │
    ├────────────┼──────────────┤
    │ 10         │ 3            │
    ├────────────┼──────────────┤
    │ 25         │ 4            │
    ├────────────┼──────────────┤
    │ 50         │ 4            │
    ├────────────┼──────────────┤
    │ 75         │ 5            │
    ├────────────┼──────────────┤
    │ 90         │ 6            │
    ├────────────┼──────────────┤
    │ 97.5       │ 7            │
    ├────────────┼──────────────┤
    │ 99         │ 7            │
    ├────────────┼──────────────┤
    │ 99.9       │ 10           │
    ├────────────┼──────────────┤
    │ 99.99      │ 19           │
    ├────────────┼──────────────┤
    │ 99.999     │ 21           │
    └────────────┴──────────────┘

    300k requests in 15.03s, 169 MB read
    ```

    </div>

### Get by id with caching : both tokens

With `x-am-authorization` and `x-am-user-authorization`, both checked on every request. Each answer : 278 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">14,695</span>
            <span class="am-bench-kpi__sub">225,961 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">6<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 6.1 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">10<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 45 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>15,064</b> · 2 : <b>14,326</b> req/s · spread 5 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.7 vCPU</b>, <b>118 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>265 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>29 %</b> · memory used <b>1072 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get by id with caching, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.239:38246/api/schema/bench/mongodb/am_bench/customers_cached/get-by-id/60ae2488c37cd955cc144161"
    Running 15s test @ http://192.168.133.239:38246/api/schema/bench/mongodb/am_bench/customers_cached/get-by-id/60ae2488c37cd955cc144161
    100 connections
    5 workers

    ┌─────────┬──────┬──────┬───────┬───────┬─────────┬────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg     │ Stdev  │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼─────────┼────────┼───────┤
    │ Latency │ 3 ms │ 6 ms │ 9 ms  │ 10 ms │ 6.14 ms │ 1.5 ms │ 45 ms │
    └─────────┴──────┴──────┴───────┴───────┴─────────┴────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Req/Sec   │ 13,879  │ 13,879  │ 15,183  │ 16,063  │ 15,063.74 │ 495.26 │ 13,875  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Bytes/Sec │ 8.27 MB │ 8.27 MB │ 9.05 MB │ 9.58 MB │ 8.98 MB   │ 296 kB │ 8.27 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴───────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 2            │
    ├────────────┼──────────────┤
    │ 1          │ 3            │
    ├────────────┼──────────────┤
    │ 2.5        │ 3            │
    ├────────────┼──────────────┤
    │ 10         │ 4            │
    ├────────────┼──────────────┤
    │ 25         │ 5            │
    ├────────────┼──────────────┤
    │ 50         │ 6            │
    ├────────────┼──────────────┤
    │ 75         │ 7            │
    ├────────────┼──────────────┤
    │ 90         │ 8            │
    ├────────────┼──────────────┤
    │ 97.5       │ 9            │
    ├────────────┼──────────────┤
    │ 99         │ 10           │
    ├────────────┼──────────────┤
    │ 99.9       │ 12           │
    ├────────────┼──────────────┤
    │ 99.99      │ 23           │
    ├────────────┼──────────────┤
    │ 99.999     │ 45           │
    └────────────┴──────────────┘

    226k requests in 15.02s, 135 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">14,989</span>
            <span class="am-bench-kpi__sub">227,593 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">6<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 6.1 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">10<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 22 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>15,173</b> · 2 : <b>14,806</b> req/s · spread 2.5 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.7 vCPU</b>, <b>114 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>213 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>28 %</b> · memory used <b>1245 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get by id with caching, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.239:38246/api/schema/bench/postgres/am_bench/public.customers_cached/get-by-id/2"
    Running 15s test @ http://192.168.133.239:38246/api/schema/bench/postgres/am_bench/public.customers_cached/get-by-id/2
    100 connections
    5 workers

    ┌─────────┬──────┬──────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 3 ms │ 6 ms │ 9 ms  │ 10 ms │ 6.09 ms │ 1.42 ms │ 22 ms │
    └─────────┴──────┴──────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Req/Sec   │ 14,487  │ 14,487  │ 15,199  │ 15,999  │ 15,173.07 │ 445.43 │ 14,480  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Bytes/Sec │ 8.16 MB │ 8.16 MB │ 8.56 MB │ 9.01 MB │ 8.54 MB   │ 252 kB │ 8.15 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴───────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 2            │
    ├────────────┼──────────────┤
    │ 1          │ 3            │
    ├────────────┼──────────────┤
    │ 2.5        │ 3            │
    ├────────────┼──────────────┤
    │ 10         │ 4            │
    ├────────────┼──────────────┤
    │ 25         │ 5            │
    ├────────────┼──────────────┤
    │ 50         │ 6            │
    ├────────────┼──────────────┤
    │ 75         │ 7            │
    ├────────────┼──────────────┤
    │ 90         │ 8            │
    ├────────────┼──────────────┤
    │ 97.5       │ 9            │
    ├────────────┼──────────────┤
    │ 99         │ 10           │
    ├────────────┼──────────────┤
    │ 99.9       │ 12           │
    ├────────────┼──────────────┤
    │ 99.99      │ 19           │
    ├────────────┼──────────────┤
    │ 99.999     │ 22           │
    └────────────┴──────────────┘

    228k requests in 15.02s, 128 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">15,385</span>
            <span class="am-bench-kpi__sub">228,326 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">6<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 6.1 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">9<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 24 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>15,223</b> · 2 : <b>15,548</b> req/s · spread 2.1 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.7 vCPU</b>, <b>113 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>225 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>29 %</b> · memory used <b>1587 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get by id with caching, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.239:38246/api/schema/bench/mysql/am_bench/customers_cached/get-by-id/2"
    Running 15s test @ http://192.168.133.239:38246/api/schema/bench/mysql/am_bench/customers_cached/get-by-id/2
    100 connections
    5 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼───────┤
    │ Latency │ 3 ms │ 6 ms │ 9 ms  │ 9 ms │ 6.07 ms │ 1.43 ms │ 24 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Req/Sec   │ 14,335  │ 14,335  │ 15,175  │ 16,031  │ 15,222.67 │ 469.2  │ 14,335  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Bytes/Sec │ 8.07 MB │ 8.07 MB │ 8.54 MB │ 9.03 MB │ 8.57 MB   │ 264 kB │ 8.07 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴───────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 2            │
    ├────────────┼──────────────┤
    │ 1          │ 3            │
    ├────────────┼──────────────┤
    │ 2.5        │ 3            │
    ├────────────┼──────────────┤
    │ 10         │ 4            │
    ├────────────┼──────────────┤
    │ 25         │ 5            │
    ├────────────┼──────────────┤
    │ 50         │ 6            │
    ├────────────┼──────────────┤
    │ 75         │ 7            │
    ├────────────┼──────────────┤
    │ 90         │ 8            │
    ├────────────┼──────────────┤
    │ 97.5       │ 9            │
    ├────────────┼──────────────┤
    │ 99         │ 9            │
    ├────────────┼──────────────┤
    │ 99.9       │ 12           │
    ├────────────┼──────────────┤
    │ 99.99      │ 19           │
    ├────────────┼──────────────┤
    │ 99.999     │ 22           │
    └────────────┴──────────────┘

    228k requests in 15.02s, 129 MB read
    ```

    </div>

## Insert one row

`POST …/<table>/save-single-or-multiple` with one row of 9 columns in the body : the schema checks and converts it, the database writes it, and the saved row is answered. [About this API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-save-single-or-multiple-api.html).

No token : the API is public. Each answer : 277 bytes (MongoDB), status 201.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">2,352</span>
            <span class="am-bench-kpi__sub">36,270 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">38<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 40.8 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">83<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 167 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>2,419</b> · 2 : <b>2,285</b> req/s · spread 5.7 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.6 vCPU</b>, <b>122 MB</b> RSS · MongoDB <b>1.1 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>264 MB</b> · whole server busy <b>99 %</b>, of which kernel (network, disk) <b>31 %</b> · memory used <b>1130 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · insert one row, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -m POST -b '{"customer_id":1,"first_name":"BENCH","last_name":"INSERT","phone":1123456789,"last_update":"2006-02-15T04:34:00.330Z","pincode":111111,"shipping_id":2,"dob":"2022-10-30T03:25:03.000Z","country":"India"}' -H "content-type: application/json" "http://192.168.133.239:38246/api/schema/bench/mongodb/am_bench/inserts_public/save-single-or-multiple"
    Running 15s test @ http://192.168.133.239:38246/api/schema/bench/mongodb/am_bench/inserts_public/save-single-or-multiple
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬──────────┬────────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev    │ Max    │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼──────────┼────────┤
    │ Latency │ 22 ms │ 38 ms │ 72 ms │ 83 ms │ 40.82 ms │ 13.21 ms │ 167 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴──────────┴────────┘
    ┌───────────┬────────┬────────┬─────────┬─────────┬─────────┬─────────┬────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%     │ 97.5%   │ Avg     │ Stdev   │ Min    │
    ├───────────┼────────┼────────┼─────────┼─────────┼─────────┼─────────┼────────┤
    │ Req/Sec   │ 2,175  │ 2,175  │ 2,387   │ 2,659   │ 2,418.6 │ 116.1   │ 2,174  │
    ├───────────┼────────┼────────┼─────────┼─────────┼─────────┼─────────┼────────┤
    │ Bytes/Sec │ 1.3 MB │ 1.3 MB │ 1.43 MB │ 1.59 MB │ 1.45 MB │ 69.5 kB │ 1.3 MB │
    └───────────┴────────┴────────┴─────────┴─────────┴─────────┴─────────┴────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 10           │
    ├────────────┼──────────────┤
    │ 0.01       │ 11           │
    ├────────────┼──────────────┤
    │ 0.1        │ 13           │
    ├────────────┼──────────────┤
    │ 1          │ 19           │
    ├────────────┼──────────────┤
    │ 2.5        │ 22           │
    ├────────────┼──────────────┤
    │ 10         │ 27           │
    ├────────────┼──────────────┤
    │ 25         │ 32           │
    ├────────────┼──────────────┤
    │ 50         │ 38           │
    ├────────────┼──────────────┤
    │ 75         │ 48           │
    ├────────────┼──────────────┤
    │ 90         │ 58           │
    ├────────────┼──────────────┤
    │ 97.5       │ 72           │
    ├────────────┼──────────────┤
    │ 99         │ 83           │
    ├────────────┼──────────────┤
    │ 99.9       │ 116          │
    ├────────────┼──────────────┤
    │ 99.99      │ 149          │
    ├────────────┼──────────────┤
    │ 99.999     │ 167          │
    └────────────┴──────────────┘

    36k requests in 15.02s, 21.7 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">3,021</span>
            <span class="am-bench-kpi__sub">45,251 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">33<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 32.6 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">38<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 49 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>3,017</b> · 2 : <b>3,024</b> req/s · spread 0.2 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.7 vCPU</b>, <b>116 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.8 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>213 MB</b> · whole server busy <b>95 %</b>, of which kernel (network, disk) <b>35 %</b> · memory used <b>1254 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · insert one row, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -m POST -b '{"first_name":"BENCH","last_name":"INSERT","phone":1123456789,"last_update":"2006-02-15T04:34:00.330Z","pincode":111111,"shipping_id":2,"dob":"2022-10-30T03:25:03.000Z","country":"India"}' -H "content-type: application/json" "http://192.168.133.239:38246/api/schema/bench/postgres/am_bench/public.inserts_public/save-single-or-multiple"
    Running 15s test @ http://192.168.133.239:38246/api/schema/bench/postgres/am_bench/public.inserts_public/save-single-or-multiple
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 29 ms │ 33 ms │ 37 ms │ 38 ms │ 32.63 ms │ 2.19 ms │ 49 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Req/Sec   │ 2,933   │ 2,933   │ 3,021   │ 3,113   │ 3,017.4 │ 45.29   │ 2,933   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Bytes/Sec │ 1.67 MB │ 1.67 MB │ 1.72 MB │ 1.77 MB │ 1.72 MB │ 25.7 kB │ 1.67 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 12           │
    ├────────────┼──────────────┤
    │ 0.01       │ 13           │
    ├────────────┼──────────────┤
    │ 0.1        │ 23           │
    ├────────────┼──────────────┤
    │ 1          │ 28           │
    ├────────────┼──────────────┤
    │ 2.5        │ 29           │
    ├────────────┼──────────────┤
    │ 10         │ 30           │
    ├────────────┼──────────────┤
    │ 25         │ 31           │
    ├────────────┼──────────────┤
    │ 50         │ 33           │
    ├────────────┼──────────────┤
    │ 75         │ 34           │
    ├────────────┼──────────────┤
    │ 90         │ 35           │
    ├────────────┼──────────────┤
    │ 97.5       │ 37           │
    ├────────────┼──────────────┤
    │ 99         │ 38           │
    ├────────────┼──────────────┤
    │ 99.9       │ 45           │
    ├────────────┼──────────────┤
    │ 99.99      │ 47           │
    ├────────────┼──────────────┤
    │ 99.999     │ 49           │
    └────────────┴──────────────┘

    45k requests in 15.02s, 25.7 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">2,371</span>
            <span class="am-bench-kpi__sub">36,182 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">41<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 40.9 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">49<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 59 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>2,329</b> · 2 : <b>2,413</b> req/s · spread 3.5 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.6 vCPU</b>, <b>115 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.7 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>225 MB</b> · whole server busy <b>91 %</b>, of which kernel (network, disk) <b>39 %</b> · memory used <b>1603 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · insert one row, public · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -m POST -b '{"first_name":"BENCH","last_name":"INSERT","phone":1123456789,"last_update":"2006-02-15T04:34:00.330Z","pincode":111111,"shipping_id":2,"dob":"2022-10-30T03:25:03.000Z","country":"India"}' -H "content-type: application/json" "http://192.168.133.239:38246/api/schema/bench/mysql/am_bench/inserts_public/save-single-or-multiple"
    Running 15s test @ http://192.168.133.239:38246/api/schema/bench/mysql/am_bench/inserts_public/save-single-or-multiple
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 34 ms │ 41 ms │ 47 ms │ 49 ms │ 40.92 ms │ 3.38 ms │ 59 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬────────┬────────┬─────────┬─────────┬──────────┬─────────┬────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min    │
    ├───────────┼────────┼────────┼─────────┼─────────┼──────────┼─────────┼────────┤
    │ Req/Sec   │ 2,281  │ 2,281  │ 2,421   │ 2,507   │ 2,412.87 │ 59.89   │ 2,281  │
    ├───────────┼────────┼────────┼─────────┼─────────┼──────────┼─────────┼────────┤
    │ Bytes/Sec │ 1.3 MB │ 1.3 MB │ 1.38 MB │ 1.43 MB │ 1.37 MB  │ 34.1 kB │ 1.3 MB │
    └───────────┴────────┴────────┴─────────┴─────────┴──────────┴─────────┴────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 3            │
    ├────────────┼──────────────┤
    │ 0.01       │ 8            │
    ├────────────┼──────────────┤
    │ 0.1        │ 23           │
    ├────────────┼──────────────┤
    │ 1          │ 31           │
    ├────────────┼──────────────┤
    │ 2.5        │ 34           │
    ├────────────┼──────────────┤
    │ 10         │ 37           │
    ├────────────┼──────────────┤
    │ 25         │ 39           │
    ├────────────┼──────────────┤
    │ 50         │ 41           │
    ├────────────┼──────────────┤
    │ 75         │ 43           │
    ├────────────┼──────────────┤
    │ 90         │ 45           │
    ├────────────┼──────────────┤
    │ 97.5       │ 47           │
    ├────────────┼──────────────┤
    │ 99         │ 49           │
    ├────────────┼──────────────┤
    │ 99.9       │ 53           │
    ├────────────┼──────────────┤
    │ 99.99      │ 57           │
    ├────────────┼──────────────┤
    │ 99.999     │ 59           │
    └────────────┴──────────────┘

    36k requests in 15.02s, 20.6 MB read
    ```

    </div>

## Custom API without a database

A public custom API whose code returns a small object and reads no database : what running code of the account costs, without a database. Lean code runs in the server itself, with QuickJS ; the same code with `Date.now()` in it runs in a sandbox of the account : the trip from API Maker to the runner in its container and back.

=== "In the server (lean code)"

    ```typescript title="The custom API"
    import * as T from 'types';
    async function main(g: T.IAMGlobal) {
        return { message: 'Hello from API Maker', time: 1 };
    }
    module.exports = main;
    ```

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">14,731</span>
            <span class="am-bench-kpi__sub">222,686 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">6<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 6.2 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">10<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 20 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>14,847</b> · 2 : <b>14,615</b> req/s · spread 1.6 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.0 vCPU</b>, <b>115 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>392 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>22 %</b> · memory used <b>1281 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · custom API without a database, in the server (lean code) · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.239:38246/api/custom-api/bench/bench_no_db"
    Running 15s test @ http://192.168.133.239:38246/api/custom-api/bench/bench_no_db
    100 connections
    5 workers

    ┌─────────┬──────┬──────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 3 ms │ 6 ms │ 9 ms  │ 10 ms │ 6.24 ms │ 1.89 ms │ 20 ms │
    └─────────┴──────┴──────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Req/Sec   │ 14,335  │ 14,335  │ 14,879  │ 15,063  │ 14,847.2 │ 173.26  │ 14,331  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Bytes/Sec │ 5.72 MB │ 5.72 MB │ 5.94 MB │ 6.01 MB │ 5.92 MB  │ 68.9 kB │ 5.72 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 0            │
    ├────────────┼──────────────┤
    │ 0.1        │ 0            │
    ├────────────┼──────────────┤
    │ 1          │ 0            │
    ├────────────┼──────────────┤
    │ 2.5        │ 3            │
    ├────────────┼──────────────┤
    │ 10         │ 4            │
    ├────────────┼──────────────┤
    │ 25         │ 5            │
    ├────────────┼──────────────┤
    │ 50         │ 6            │
    ├────────────┼──────────────┤
    │ 75         │ 8            │
    ├────────────┼──────────────┤
    │ 90         │ 9            │
    ├────────────┼──────────────┤
    │ 97.5       │ 9            │
    ├────────────┼──────────────┤
    │ 99         │ 10           │
    ├────────────┼──────────────┤
    │ 99.9       │ 14           │
    ├────────────┼──────────────┤
    │ 99.99      │ 18           │
    ├────────────┼──────────────┤
    │ 99.999     │ 20           │
    └────────────┴──────────────┘

    223k requests in 15.02s, 88.9 MB read
    ```

    </div>

=== "In the sandbox"

    ```typescript title="The custom API"
    import * as T from 'types';
    async function main(g: T.IAMGlobal) {
        return { message: 'Hello from the sandbox', time: Date.now() };
    }
    module.exports = main;
    ```

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">12,669</span>
            <span class="am-bench-kpi__sub">190,003 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">7<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 7.4 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">12<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 24 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>12,670</b> · 2 : <b>12,668</b> req/s · spread 0 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.4 vCPU</b>, <b>118 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · sandboxes <b>0.5 vCPU</b>, <b>392 MB</b> · whole server busy <b>99 %</b>, of which kernel (network, disk) <b>26 %</b> · memory used <b>1308 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · custom API without a database, in the sandbox · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.239:38246/api/custom-api/bench/bench_sandbox_no_db"
    Running 15s test @ http://192.168.133.239:38246/api/custom-api/bench/bench_sandbox_no_db
    100 connections
    5 workers

    ┌─────────┬──────┬──────┬───────┬───────┬────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg    │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼────────┼─────────┼───────┤
    │ Latency │ 4 ms │ 7 ms │ 11 ms │ 12 ms │ 7.4 ms │ 1.99 ms │ 24 ms │
    └─────────┴──────┴──────┴───────┴───────┴────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Req/Sec   │ 12,231  │ 12,231  │ 12,703  │ 13,159  │ 12,667.47 │ 258.15 │ 12,224  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Bytes/Sec │ 5.05 MB │ 5.05 MB │ 5.25 MB │ 5.44 MB │ 5.23 MB   │ 107 kB │ 5.05 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴───────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 2            │
    ├────────────┼──────────────┤
    │ 1          │ 3            │
    ├────────────┼──────────────┤
    │ 2.5        │ 4            │
    ├────────────┼──────────────┤
    │ 10         │ 5            │
    ├────────────┼──────────────┤
    │ 25         │ 6            │
    ├────────────┼──────────────┤
    │ 50         │ 7            │
    ├────────────┼──────────────┤
    │ 75         │ 9            │
    ├────────────┼──────────────┤
    │ 90         │ 10           │
    ├────────────┼──────────────┤
    │ 97.5       │ 11           │
    ├────────────┼──────────────┤
    │ 99         │ 12           │
    ├────────────┼──────────────┤
    │ 99.9       │ 15           │
    ├────────────┼──────────────┤
    │ 99.99      │ 20           │
    ├────────────┼──────────────┤
    │ 99.999     │ 24           │
    └────────────┴──────────────┘

    190k requests in 15.02s, 78.5 MB read
    ```

    </div>

## More connections

*Get all, public* and *Get by id with caching, public* on MongoDB, one run of 15 seconds for each number of connections. More clients at once wait longer for their answer, and the server keeps answering them all.

### Get all, public, by connections

<figure class="am-bench-chart" aria-label="Get all, public, MongoDB : requests per second by connections">
    <figcaption class="am-bench-chart__head"><strong>Get all, public, MongoDB : requests per second by connections</strong></figcaption>
    <div class="am-bench-row"><span class="am-bench-row__label">10 connections<small>p50 2 ms · p99 4 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:75.9%"></span><span class="am-bench-bar__value">4,202</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">50 connections<small>p50 10 ms · p99 20 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:83.3%"></span><span class="am-bench-bar__value">4,614</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">100 connections<small>p50 20 ms · p99 50 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:85.0%"></span><span class="am-bench-bar__value">4,707</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">250 connections<small>p50 57 ms · p99 75 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:78.2%"></span><span class="am-bench-bar__value">4,329</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">500 connections<small>p50 110 ms · p99 130 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:81.1%"></span><span class="am-bench-bar__value">4,494</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">1,000 connections<small>p50 221 ms · p99 245 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:81.0%"></span><span class="am-bench-bar__value">4,488</span></span></span></div>
</figure>

| Connections | Requests / second | p50 | p99 | Max | Errors | Server busy | API Maker RSS |
|--:|--:|--:|--:|--:|--:|--:|--:|
| 10 | **4,202** | 2 ms | 4 ms | 10 ms | 0 | 96 % | 114 MB |
| 50 | **4,614** | 10 ms | 20 ms | 44 ms | 0 | 100 % | 117 MB |
| 100 | **4,707** | 20 ms | 50 ms | 113 ms | 0 | 100 % | 121 MB |
| 250 | **4,329** | 57 ms | 75 ms | 137 ms | 0 | 100 % | 134 MB |
| 500 | **4,494** | 110 ms | 130 ms | 226 ms | 0 | 100 % | 148 MB |
| 1,000 | **4,488** | 221 ms | 245 ms | 319 ms | 0 | 100 % | 182 MB |

### Get by id with caching, public, by connections

<figure class="am-bench-chart" aria-label="Get by id with caching, public, MongoDB : requests per second by connections">
    <figcaption class="am-bench-chart__head"><strong>Get by id with caching, public, MongoDB : requests per second by connections</strong></figcaption>
    <div class="am-bench-row"><span class="am-bench-row__label">10 connections<small>p50 0 ms · p99 1 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:43.5%"></span><span class="am-bench-bar__value">10,987</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">50 connections<small>p50 2 ms · p99 4 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:71.3%"></span><span class="am-bench-bar__value">17,994</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">100 connections<small>p50 5 ms · p99 7 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:76.9%"></span><span class="am-bench-bar__value">19,413</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">250 connections<small>p50 11 ms · p99 17 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:85.0%"></span><span class="am-bench-bar__value">21,461</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">500 connections<small>p50 24 ms · p99 30 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:79.9%"></span><span class="am-bench-bar__value">20,182</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">1,000 connections<small>p50 55 ms · p99 63 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:70.9%"></span><span class="am-bench-bar__value">17,904</span></span></span></div>
</figure>

| Connections | Requests / second | p50 | p99 | Max | Errors | Server busy | API Maker RSS |
|--:|--:|--:|--:|--:|--:|--:|--:|
| 10 | **10,987** | 0 ms | 1 ms | 10 ms | 0 | 83 % | 120 MB |
| 50 | **17,994** | 2 ms | 4 ms | 19 ms | 0 | 98 % | 119 MB |
| 100 | **19,413** | 5 ms | 7 ms | 23 ms | 0 | 99 % | 121 MB |
| 250 | **21,461** | 11 ms | 17 ms | 44 ms | 0 | 100 % | 131 MB |
| 500 | **20,182** | 24 ms | 30 ms | 67 ms | 0 | 100 % | 146 MB |
| 1,000 | **17,904** | 55 ms | 63 ms | 143 ms | 0 | 100 % | 173 MB |

## Questions

### How many requests per second can API Maker serve on 2 shared vCPUs ?

On this 4 GB server, with the database on the same machine : 4,692 requests per second for a whole table of ten rows on MongoDB (PostgreSQL 5,577 · MySQL 6,660), 5,397 for one row by its id, and 18,970 when the answer is cached in Redis. A custom API in TypeScript which reads the table answers 3,178 requests per second when API Maker runs it itself (lean code), 3,015 when it runs in the sandbox of the account.

### How much memory does API Maker use ?

The API Maker process held 101 MB at rest and 125 MB at most under load on this server, in RAM. The rest of the memory went to the databases (MongoDB, Redis, PostgreSQL or MySQL), the sandboxes which run the code of the account, and Linux itself.

### Do the two tokens slow the APIs down ?

API Maker checks both tokens (x-am-authorization and x-am-user-authorization) and the groups of the API user on every request. Get all with both tokens answered 4,425 requests per second on MongoDB (public : 4,692), 5,290 requests per second on PostgreSQL (public : 5,577), 5,902 requests per second on MySQL (public : 6,660). The checks show most where the database does no work : a cached get all answered 14,144 requests per second with both tokens against 18,195 public on MongoDB.

### What does a pre hook cost ?

A pre hook runs code of the account before the API ; a lean hook like this one runs in the server itself, with QuickJS. Get all with a row scoping pre hook answered 3,339 requests per second on MongoDB, against 4,425 for the same API without the hook. On 2 vCPUs, the API, the hook and the database share the same 2 vCPUs.

### Can I run these benchmarks myself ?

Yes : [How API Maker is benchmarked](/v4/docs/benchmarks/methodology.html) gives the dataset, the settings of every API and the exact autocannon commands.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "How many requests per second can API Maker serve on 2 shared vCPUs ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "On this 4 GB server, with the database on the same machine : 4,692 requests per second for a whole table of ten rows on MongoDB (PostgreSQL 5,577 · MySQL 6,660), 5,397 for one row by its id, and 18,970 when the answer is cached in Redis. A custom API in TypeScript which reads the table answers 3,178 requests per second when API Maker runs it itself (lean code), 3,015 when it runs in the sandbox of the account."
      }
    },
    {
      "@type": "Question",
      "name": "How much memory does API Maker use ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "The API Maker process held 101 MB at rest and 125 MB at most under load on this server, in RAM. The rest of the memory went to the databases (MongoDB, Redis, PostgreSQL or MySQL), the sandboxes which run the code of the account, and Linux itself."
      }
    },
    {
      "@type": "Question",
      "name": "Do the two tokens slow the APIs down ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "API Maker checks both tokens (x-am-authorization and x-am-user-authorization) and the groups of the API user on every request. Get all with both tokens answered 4,425 requests per second on MongoDB (public : 4,692), 5,290 requests per second on PostgreSQL (public : 5,577), 5,902 requests per second on MySQL (public : 6,660). The checks show most where the database does no work : a cached get all answered 14,144 requests per second with both tokens against 18,195 public on MongoDB."
      }
    },
    {
      "@type": "Question",
      "name": "What does a pre hook cost ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "A pre hook runs code of the account before the API ; a lean hook like this one runs in the server itself, with QuickJS. Get all with a row scoping pre hook answered 3,339 requests per second on MongoDB, against 4,425 for the same API without the hook. On 2 vCPUs, the API, the hook and the database share the same 2 vCPUs."
      }
    },
    {
      "@type": "Question",
      "name": "Can I run these benchmarks myself ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes : the methodology page gives the dataset, the settings of every API and the exact autocannon commands."
      }
    }
  ]
}
</script>
