---
title: "API Maker benchmark : 2 vCPU, 4 GB RAM (Linode dedicated CPU)"
description: "API Maker on 2 dedicated vCPUs, 4 GB (Linode) : 3,712 req/s get all, 16,455 cached, on MongoDB, PostgreSQL and MySQL, with memory and autocannon output."
keywords: API Maker benchmark, 2 vCPU, 4 GB RAM, Linode dedicated CPU, requests per second, autocannon, MongoDB, PostgreSQL, MySQL, REST API performance, pre hook, caching, memory usage, Rust API server
---

<nav class="am-bench-switch" aria-label="Benchmark servers"><div class="am-bench-switch__row am-bench-switch__row--shared"><span class="am-bench-switch__group">Shared CPU</span><div class="am-bench-switch__items"><a class="am-bench-switch__item" href="/v4/docs/benchmarks/linode-shared-1-vcpu-1gb.html">1 vCPU<small>1 GB · $5</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/linode-shared-2-vcpu-4gb.html">2 vCPU<small>4 GB · $24</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/linode-shared-4-vcpu-8gb.html">4 vCPU<small>8 GB · $48</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/linode-shared-8-vcpu-32gb.html">8 vCPU<small>32 GB · $192</small></a></div></div><div class="am-bench-switch__row am-bench-switch__row--dedicated"><span class="am-bench-switch__group">Dedicated CPU</span><div class="am-bench-switch__items"><a class="am-bench-switch__item is-current" href="/v4/docs/benchmarks/linode-dedicated-2-vcpu-4gb.html" aria-current="page">2 vCPU<small>4 GB · $36</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/linode-dedicated-4-vcpu-8gb.html">4 vCPU<small>8 GB · $72</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/linode-dedicated-8-vcpu-16gb.html">8 vCPU<small>16 GB · $144</small></a></div></div><div class="am-bench-switch__row am-bench-switch__row--compare"><span class="am-bench-switch__group">Compare</span><div class="am-bench-switch__items"><a class="am-bench-switch__item am-bench-switch__item--all" href="/v4/docs/benchmarks/summary.html">All results<small>every server side by side</small></a></div></div></nav>

<div class="am-hero am-bench-hero">
    <div class="am-hero__eyebrow"><i></i> Benchmark · Linode (Akamai Cloud) · Dedicated CPU · 12 October 2026</div>
    <h1 class="am-hero__title">2 vCPU, 4 GB RAM : <span>3,712 to 5,418 requests per second</span> for a whole table.</h1>
    <p class="am-hero__lead">API Maker 4.0.0 on a Linode Dedicated 4 GB (g6-dedicated-2) : 2 dedicated vCPUs and 4 GB of RAM at $36 a month, its databases on the same machine. Every API was loaded for 15 seconds by autocannon from a second server, two times, on MongoDB, PostgreSQL and MySQL, public and with two tokens, while the server sampled the memory and CPU of every part each second.</p>
    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Get all · MongoDB</span>
            <span class="am-bench-kpi__value">3,712<small>req/s</small></span>
            <span class="am-bench-kpi__sub">PostgreSQL 4,782 · MySQL 5,418</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Get by id, cached</span>
            <span class="am-bench-kpi__value">16,455<small>req/s</small></span>
            <span class="am-bench-kpi__sub">answered from Redis · PostgreSQL 16,517 · MySQL 16,379</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Custom API · MongoDB</span>
            <span class="am-bench-kpi__value">2,591<small>req/s</small></span>
            <span class="am-bench-kpi__sub">TypeScript, lean : run in the server · in the sandbox 2,269</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">API Maker memory</span>
            <span class="am-bench-kpi__value">99<small>MB</small></span>
            <span class="am-bench-kpi__sub">at rest · 127 MB at most under load</span>
        </div>
    </div>
</div>

## The server

<div class="am-facts" markdown>

| | |
|---|---|
| Server | Linode (Akamai Cloud), Dedicated 4 GB (g6-dedicated-2), dedicated cpu, $36 / month |
| CPU | AMD EPYC 7642 48-Core Processor, 2 dedicated vCPUs (KVM)<br><small>KVM guest, 1 thread per core · L1d 128 KiB (2 instances) · L2 1 MiB (2 instances) · L3 32 MiB (2 instances) · BogoMIPS 4599.99</small> |
| Memory | 4 GB (3,915 MB usable), swap 4.3 GB (496 MB of Linode + 3.8 GB made by the installer) |
| Disk, region | 80 GB SSD, Mumbai, India (ap-west) |
| System | Ubuntu 24.04.4 LTS, Linux 6.8.0-134, Docker 29.9.0 |
| API Maker | 4.0.0 : release build of api_maker_be_rust 864bb64 (opt-level 3, fat LTO), installed by its installer (https://apimaker.dev/v4/install.sh), no reverse proxy |
| Settings | the defaults of the installer (lean code of the account runs in the server with QuickJS : sandbox.codeInServer), and the sandboxes kept running for the whole run (removeSandboxInactiveSinceMinutes 1440) |
| Databases | MongoDB 8.0.10 (the MongoDB of API Maker, a replica set of one member, in Docker) · Redis 7.0.5 (the Redis of API Maker, in Docker) · PostgreSQL 18.6 (official image postgres:18, max_connections 500) · MySQL 8.4.11 (official image mysql:8.4, max_connections 500) : all on the same server |
| Sandboxes | TypeScript on Node.js 24.21.0 (an image of 403 MB built by API Maker), 2 sandboxes of the account (its sandbox count), each opening up to 2 runners when it is busy (one per vCPU) |
| Load generator | Dedicated 16 GB (g6-dedicated-8) : AMD EPYC 7642 48-Core Processor, 8 dedicated vCPUs, Ubuntu 24.04.4 LTS, Node.js 24.21.0, autocannon 8.0.0 with 5 worker threads |
| Network | Private network of the same data centre, round trip 0.33 ms (ping) |
| Host | A strict anti-affinity placement group kept the three dedicated CPU servers (2, 4 and 8 vCPUs) on three different hosts. All seven servers were measured at the same time, each by a load generator of its own. |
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

<figure class="am-bench-chart" aria-label="Requests per second · 2 vCPU, 4 GB RAM, dedicated CPU">
    <figcaption class="am-bench-chart__head"><strong>Requests per second · 2 vCPU, 4 GB RAM, dedicated CPU</strong><span class="am-bench-chart__legend"><span><i class="am-bench-key am-bench-key--mongodb"></i>MongoDB</span><span><i class="am-bench-key am-bench-key--postgres"></i>PostgreSQL</span><span><i class="am-bench-key am-bench-key--mysql"></i>MySQL</span></span></figcaption>
    <div class="am-bench-row"><span class="am-bench-row__label">Get all<small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:19.1%"></span><span class="am-bench-bar__value">3,712</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:24.6%"></span><span class="am-bench-bar__value">4,782</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:27.9%"></span><span class="am-bench-bar__value">5,418</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get all<small>both tokens</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:18.3%"></span><span class="am-bench-bar__value">3,564</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:22.6%"></span><span class="am-bench-bar__value">4,384</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:25.4%"></span><span class="am-bench-bar__value">4,939</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get all with caching<small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:78.0%"></span><span class="am-bench-bar__value">15,152</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:76.6%"></span><span class="am-bench-bar__value">14,883</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:77.8%"></span><span class="am-bench-bar__value">15,123</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get all with caching<small>both tokens</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:60.5%"></span><span class="am-bench-bar__value">11,750</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:59.8%"></span><span class="am-bench-bar__value">11,615</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:59.8%"></span><span class="am-bench-bar__value">11,626</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get all by stream<small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:18.8%"></span><span class="am-bench-bar__value">3,661</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:24.9%"></span><span class="am-bench-bar__value">4,837</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:25.9%"></span><span class="am-bench-bar__value">5,034</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get all by stream<small>both tokens</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:17.8%"></span><span class="am-bench-bar__value">3,462</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:22.8%"></span><span class="am-bench-bar__value">4,427</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:23.3%"></span><span class="am-bench-bar__value">4,518</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Custom API calling get all <span class="am-bench-engine am-bench-engine--quickjs" tabindex="0" aria-label="QuickJS : in the server itself. This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest." data-am-tip-title="QuickJS : in the server itself" data-am-tip="This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest.">QuickJS</span><small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:13.3%"></span><span class="am-bench-bar__value">2,591</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:15.7%"></span><span class="am-bench-bar__value">3,059</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:17.3%"></span><span class="am-bench-bar__value">3,357</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Custom API calling get all <span class="am-bench-engine am-bench-engine--quickjs" tabindex="0" aria-label="QuickJS : in the server itself. This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest." data-am-tip-title="QuickJS : in the server itself" data-am-tip="This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest.">QuickJS</span><small>both tokens</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:12.5%"></span><span class="am-bench-bar__value">2,420</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:14.4%"></span><span class="am-bench-bar__value">2,801</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:15.7%"></span><span class="am-bench-bar__value">3,058</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Custom API in the sandbox <span class="am-bench-engine am-bench-engine--sandbox" tabindex="0" aria-label="Sandbox : a container of the account. This code runs in the sandbox of the account, a container with Node.js 24 : the request goes from API Maker to a runner of the sandbox and back. Code which needs more than lean code (a package, the time of the machine, g.shared) runs here." data-am-tip-title="Sandbox : a container of the account" data-am-tip="This code runs in the sandbox of the account, a container with Node.js 24 : the request goes from API Maker to a runner of the sandbox and back. Code which needs more than lean code (a package, the time of the machine, g.shared) runs here.">Sandbox</span><small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:11.7%"></span><span class="am-bench-bar__value">2,269</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:12.3%"></span><span class="am-bench-bar__value">2,389</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:14.0%"></span><span class="am-bench-bar__value">2,714</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get all with a pre hook <span class="am-bench-engine am-bench-engine--quickjs" tabindex="0" aria-label="QuickJS : in the server itself. This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest." data-am-tip-title="QuickJS : in the server itself" data-am-tip="This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest.">QuickJS</span><small>both tokens</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:14.0%"></span><span class="am-bench-bar__value">2,713</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:16.7%"></span><span class="am-bench-bar__value">3,246</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:18.1%"></span><span class="am-bench-bar__value">3,524</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get by id<small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:22.2%"></span><span class="am-bench-bar__value">4,323</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:26.2%"></span><span class="am-bench-bar__value">5,090</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:30.2%"></span><span class="am-bench-bar__value">5,874</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get by id<small>both tokens</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:20.8%"></span><span class="am-bench-bar__value">4,044</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:23.8%"></span><span class="am-bench-bar__value">4,626</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:27.3%"></span><span class="am-bench-bar__value">5,304</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get by id with caching<small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:84.7%"></span><span class="am-bench-bar__value">16,455</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:85.0%"></span><span class="am-bench-bar__value">16,517</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:84.3%"></span><span class="am-bench-bar__value">16,379</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get by id with caching<small>both tokens</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:64.6%"></span><span class="am-bench-bar__value">12,553</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:64.3%"></span><span class="am-bench-bar__value">12,500</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:64.4%"></span><span class="am-bench-bar__value">12,515</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Insert one row<small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:8.9%"></span><span class="am-bench-bar__value">1,735</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:12.0%"></span><span class="am-bench-bar__value">2,335</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:10.7%"></span><span class="am-bench-bar__value">2,081</span></span></span></div>
</figure>

| API | Access | MongoDB | PostgreSQL | MySQL |
|---|---|--:|--:|--:|
| [Get all](#get-all) | Public | **3,712** <small>p99 68 ms</small> | **4,782** <small>p99 24 ms</small> | **5,418** <small>p99 22 ms</small> |
| [Get all](#get-all) | Both tokens | **3,564** <small>p99 48 ms</small> | **4,384** <small>p99 27 ms</small> | **4,939** <small>p99 24 ms</small> |
| [Get all with caching](#get-all-with-caching) | Public | **15,152** <small>p99 10 ms</small> | **14,883** <small>p99 10 ms</small> | **15,123** <small>p99 9 ms</small> |
| [Get all with caching](#get-all-with-caching) | Both tokens | **11,750** <small>p99 12 ms</small> | **11,615** <small>p99 12 ms</small> | **11,626** <small>p99 13 ms</small> |
| [Get all by stream](#get-all-by-stream) | Public | **3,661** <small>p99 50 ms</small> | **4,837** <small>p99 25 ms</small> | **5,034** <small>p99 23 ms</small> |
| [Get all by stream](#get-all-by-stream) | Both tokens | **3,462** <small>p99 48 ms</small> | **4,427** <small>p99 26 ms</small> | **4,518** <small>p99 26 ms</small> |
| [Custom API calling get all](#custom-api-calling-get-all) <span class="am-bench-engine am-bench-engine--quickjs" tabindex="0" aria-label="QuickJS : in the server itself. This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest." data-am-tip-title="QuickJS : in the server itself" data-am-tip="This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest.">QuickJS</span> | Public | **2,591** <small>p99 62 ms</small> | **3,059** <small>p99 37 ms</small> | **3,357** <small>p99 35 ms</small> |
| [Custom API calling get all](#custom-api-calling-get-all) <span class="am-bench-engine am-bench-engine--quickjs" tabindex="0" aria-label="QuickJS : in the server itself. This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest." data-am-tip-title="QuickJS : in the server itself" data-am-tip="This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest.">QuickJS</span> | Both tokens | **2,420** <small>p99 67 ms</small> | **2,801** <small>p99 41 ms</small> | **3,058** <small>p99 38 ms</small> |
| [Custom API in the sandbox](#custom-api-in-the-sandbox) <span class="am-bench-engine am-bench-engine--sandbox" tabindex="0" aria-label="Sandbox : a container of the account. This code runs in the sandbox of the account, a container with Node.js 24 : the request goes from API Maker to a runner of the sandbox and back. Code which needs more than lean code (a package, the time of the machine, g.shared) runs here." data-am-tip-title="Sandbox : a container of the account" data-am-tip="This code runs in the sandbox of the account, a container with Node.js 24 : the request goes from API Maker to a runner of the sandbox and back. Code which needs more than lean code (a package, the time of the machine, g.shared) runs here.">Sandbox</span> | Public | **2,269** <small>p99 77 ms</small> | **2,389** <small>p99 72 ms</small> | **2,714** <small>p99 64 ms</small> |
| [Get all with a pre hook](#get-all-with-a-pre-hook) <span class="am-bench-engine am-bench-engine--quickjs" tabindex="0" aria-label="QuickJS : in the server itself. This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest." data-am-tip-title="QuickJS : in the server itself" data-am-tip="This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest.">QuickJS</span> | Both tokens | **2,713** <small>p99 61 ms</small> | **3,246** <small>p99 36 ms</small> | **3,524** <small>p99 59 ms</small> |
| [Get by id](#get-by-id) | Public | **4,323** <small>p99 42 ms</small> | **5,090** <small>p99 22 ms</small> | **5,874** <small>p99 20 ms</small> |
| [Get by id](#get-by-id) | Both tokens | **4,044** <small>p99 41 ms</small> | **4,626** <small>p99 40 ms</small> | **5,304** <small>p99 22 ms</small> |
| [Get by id with caching](#get-by-id-with-caching) | Public | **16,455** <small>p99 9 ms</small> | **16,517** <small>p99 9 ms</small> | **16,379** <small>p99 9 ms</small> |
| [Get by id with caching](#get-by-id-with-caching) | Both tokens | **12,553** <small>p99 12 ms</small> | **12,500** <small>p99 12 ms</small> | **12,515** <small>p99 12 ms</small> |
| [Insert one row](#insert-one-row) | Public | **1,735** <small>p99 99 ms</small> | **2,335** <small>p99 49 ms</small> | **2,081** <small>p99 54 ms</small> |
| [Custom API without a database](#custom-api-without-a-database) | Public | **10,790** <small>p99 13 ms</small> | | |
| [Custom API without a database, in the sandbox](#custom-api-without-a-database) | Public | **9,953** <small>p99 16 ms</small> | | |

<span class="am-pill am-pill--green">0 errors</span> Every one of the **10,989,400 requests** of these runs was answered with status 200 or 201 : no error, no timeout.

## Memory

What each part of the server held, in MB : at rest (the 60 seconds after API Maker and its sandboxes started, before any request) and under load. The bars show the second the whole server held the most memory while its database was loaded, out of the 3,915 MB of the server ; the table gives the most each part held on its own. API Maker is the resident memory of its process ; a container is counted the way `docker stats` counts it.


<div class="am-bench-stack-legend"><span><i class="am-bench-stack__seg--am"></i>API Maker</span><span><i class="am-bench-stack__seg--mongo"></i>MongoDB of API Maker</span><span><i class="am-bench-stack__seg--redis"></i>Redis</span><span><i class="am-bench-stack__seg--data"></i>PostgreSQL / MySQL</span><span><i class="am-bench-stack__seg--sandbox"></i>Sandboxes</span><span><i class="am-bench-stack__seg--os"></i>Linux, Docker, the rest</span><span><i class="am-bench-stack__seg--free"></i>Available</span></div>

<div class="am-bench-mem"><span class="am-bench-mem__name">MongoDB</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">at rest</span><div class="am-bench-stack" role="img" aria-label="MongoDB : 773 MB of 3915 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:2.5%" title="API Maker : 99 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:3.2%" title="MongoDB of API Maker : 125 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.1%" title="Redis : 3 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:1.3%" title="Sandboxes : 50 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:12.7%" title="Linux, Docker, the rest : 496 MB"></span></div><span class="am-bench-mem__when">under load</span><div class="am-bench-stack" role="img" aria-label="MongoDB : 1222 MB of 3915 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:3.2%" title="API Maker : 124 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:6.0%" title="MongoDB of API Maker : 233 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.1%" title="Redis : 3 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:8.1%" title="Sandboxes : 318 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:13.9%" title="Linux, Docker, the rest : 544 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">PostgreSQL</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">at rest</span><div class="am-bench-stack" role="img" aria-label="PostgreSQL : 1000 MB of 3915 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:2.5%" title="API Maker : 99 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:5.7%" title="MongoDB of API Maker : 224 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.1%" title="Redis : 3 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--data" style="width:1.1%" title="PostgreSQL : 41 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:1.3%" title="Sandboxes : 50 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:14.9%" title="Linux, Docker, the rest : 582 MB"></span></div><span class="am-bench-mem__when">under load</span><div class="am-bench-stack" role="img" aria-label="PostgreSQL : 1279 MB of 3915 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:3.0%" title="API Maker : 118 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:5.7%" title="MongoDB of API Maker : 224 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.1%" title="Redis : 3 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--data" style="width:3.6%" title="PostgreSQL : 140 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:6.1%" title="Sandboxes : 238 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:14.2%" title="Linux, Docker, the rest : 556 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">MySQL</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">at rest</span><div class="am-bench-stack" role="img" aria-label="MySQL : 1339 MB of 3915 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:2.5%" title="API Maker : 98 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:5.7%" title="MongoDB of API Maker : 224 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.1%" title="Redis : 3 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--data" style="width:10.8%" title="MySQL : 422 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:1.3%" title="Sandboxes : 50 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:13.8%" title="Linux, Docker, the rest : 542 MB"></span></div><span class="am-bench-mem__when">under load</span><div class="am-bench-stack" role="img" aria-label="MySQL : 1600 MB of 3915 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:3.0%" title="API Maker : 116 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:5.7%" title="MongoDB of API Maker : 224 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.1%" title="Redis : 3 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--data" style="width:12.6%" title="MySQL : 492 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:6.1%" title="Sandboxes : 238 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:13.5%" title="Linux, Docker, the rest : 527 MB"></span></div></div></div>

| Part | MongoDB<br><small>at rest → under load</small> | PostgreSQL<br><small>at rest → under load</small> | MySQL<br><small>at rest → under load</small> |
|---|--:|--:|--:|
| **API Maker** (process), in RAM | 99 → **127** | 99 → **120** | 98 → **124** |
| … and in swap | 0 → **0** | 0 → **0** | 0 → **0** |
| MongoDB of API Maker, in RAM | 125 → **234** | 224 → **224** | 224 → **224** |
| … and in swap | 0 → **0** | 0 → **0** | 0 → **0** |
| Redis, in RAM | 3 → **3** | 3 → **3** | 3 → **3** |
| Database under test, in RAM | MongoDB above | 41 → **140** | 422 → **492** |
| … and in swap | MongoDB above | 0 → **0** | 0 → **0** |
| Sandboxes (2 containers), in RAM | 50 → **323** | 50 → **239** | 50 → **238** |
| … and in swap | 0 → **0** | 0 → **0** | 0 → **0** |
| **Whole server**, RAM used | 773 → **1222** | 1000 → **1279** | 1339 → **1600** |
| Swap used | 0 → **0** | 0 → **0** | 0 → **0** |

## CPU

On 2 vCPUs, API Maker, the database and the sandboxes share the same 2 vCPUs : every request costs the work of all of them. During *get all, public*, the CPU was split this way (average of the 15 seconds, in vCPUs : 2.0 is the whole server ; a process counts its own kernel time) :

| | MongoDB | PostgreSQL | MySQL |
|---|--:|--:|--:|
| API Maker | 0.8 vCPU | 0.9 vCPU | 1.0 vCPU |
| The database | 0.8 vCPU | 0.7 vCPU | 0.6 vCPU |
| MongoDB of API Maker (when it is not the one tested) | – | 0.0 vCPU | 0.0 vCPU |
| Sandboxes (idle : no code runs in get all) | 0.0 vCPU | 0.0 vCPU | 0.0 vCPU |
| Whole server busy (of its 2 vCPUs) | 100 % | 98 % | 97 % |
| … of which kernel time (network, disk), counted in the lines above too | 35 % | 38 % | 41 % |

Steal time (CPU the hypervisor gave to other servers) was 0 % on average, 1 % at most. The load generator, sampled the same way, was never more than 17 % busy over its 8 cores : it was never the limit.

## Get all

The schema API of a table answers all its rows : `GET /api/schema/<user>/<instance>/<database>/<table>`. Every request reads the ten rows from the database, converts them with the schema of the table and sends them as JSON. [About this API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-get-all-api.html).

### Get all : public

No token : the API is public. Each answer : 2,418 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">3,712</span>
            <span class="am-bench-kpi__sub">54,188 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">26<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 27.2 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">68<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 218 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>3,812</b> · 2 : <b>3,613</b> req/s · spread 5.3 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.8 vCPU</b>, <b>123 MB</b> RSS · MongoDB <b>0.8 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>316 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>35 %</b> · memory used <b>1204 MB</b> of 3915 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get all, public · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.61:38246/api/schema/bench/mongodb/am_bench/customers_public"
    Running 15s test @ http://192.168.133.61:38246/api/schema/bench/mongodb/am_bench/customers_public
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬──────────┬────────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev    │ Max    │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼──────────┼────────┤
    │ Latency │ 13 ms │ 26 ms │ 52 ms │ 68 ms │ 27.16 ms │ 10.57 ms │ 218 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴──────────┴────────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 2,301   │ 2,301   │ 3,713   │ 3,791   │ 3,613.14 │ 357.77 │ 2,300   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 6.29 MB │ 6.29 MB │ 10.2 MB │ 10.4 MB │ 9.88 MB  │ 979 kB │ 6.29 MB │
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
    │ 0.1        │ 6            │
    ├────────────┼──────────────┤
    │ 1          │ 10           │
    ├────────────┼──────────────┤
    │ 2.5        │ 13           │
    ├────────────┼──────────────┤
    │ 10         │ 18           │
    ├────────────┼──────────────┤
    │ 25         │ 22           │
    ├────────────┼──────────────┤
    │ 50         │ 26           │
    ├────────────┼──────────────┤
    │ 75         │ 30           │
    ├────────────┼──────────────┤
    │ 90         │ 36           │
    ├────────────┼──────────────┤
    │ 97.5       │ 52           │
    ├────────────┼──────────────┤
    │ 99         │ 68           │
    ├────────────┼──────────────┤
    │ 99.9       │ 117          │
    ├────────────┼──────────────┤
    │ 99.99      │ 185          │
    ├────────────┼──────────────┤
    │ 99.999     │ 218          │
    └────────────┴──────────────┘

    54k requests in 15.02s, 148 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">4,782</span>
            <span class="am-bench-kpi__sub">71,844 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">20<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 20.4 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">24<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 30 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>4,790</b> · 2 : <b>4,773</b> req/s · spread 0.3 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.9 vCPU</b>, <b>107 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.7 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>50 MB</b> · whole server busy <b>98 %</b>, of which kernel (network, disk) <b>38 %</b> · memory used <b>979 MB</b> of 3915 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get all, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.61:38246/api/schema/bench/postgres/am_bench/public.customers_public"
    Running 15s test @ http://192.168.133.61:38246/api/schema/bench/postgres/am_bench/public.customers_public
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev  │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼────────┼───────┤
    │ Latency │ 18 ms │ 20 ms │ 23 ms │ 24 ms │ 20.38 ms │ 1.3 ms │ 30 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Req/Sec   │ 4,727   │ 4,727   │ 4,799   │ 4,855   │ 4,789.74 │ 33.04   │ 4,725   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Bytes/Sec │ 11.5 MB │ 11.5 MB │ 11.6 MB │ 11.8 MB │ 11.6 MB  │ 79.4 kB │ 11.5 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 6            │
    ├────────────┼──────────────┤
    │ 0.01       │ 8            │
    ├────────────┼──────────────┤
    │ 0.1        │ 12           │
    ├────────────┼──────────────┤
    │ 1          │ 18           │
    ├────────────┼──────────────┤
    │ 2.5        │ 18           │
    ├────────────┼──────────────┤
    │ 10         │ 19           │
    ├────────────┼──────────────┤
    │ 25         │ 20           │
    ├────────────┼──────────────┤
    │ 50         │ 20           │
    ├────────────┼──────────────┤
    │ 75         │ 21           │
    ├────────────┼──────────────┤
    │ 90         │ 22           │
    ├────────────┼──────────────┤
    │ 97.5       │ 23           │
    ├────────────┼──────────────┤
    │ 99         │ 24           │
    ├────────────┼──────────────┤
    │ 99.9       │ 27           │
    ├────────────┼──────────────┤
    │ 99.99      │ 29           │
    ├────────────┼──────────────┤
    │ 99.999     │ 30           │
    └────────────┴──────────────┘

    72k requests in 15.02s, 174 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">5,418</span>
            <span class="am-bench-kpi__sub">80,980 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">18<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 18.0 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">22<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 28 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>5,438</b> · 2 : <b>5,399</b> req/s · spread 0.7 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.0 vCPU</b>, <b>117 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.6 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>238 MB</b> · whole server busy <b>97 %</b>, of which kernel (network, disk) <b>41 %</b> · memory used <b>1599 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get all, public · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.61:38246/api/schema/bench/mysql/am_bench/customers_public"
    Running 15s test @ http://192.168.133.61:38246/api/schema/bench/mysql/am_bench/customers_public
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 16 ms │ 18 ms │ 21 ms │ 22 ms │ 18.02 ms │ 1.36 ms │ 28 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Req/Sec   │ 5,295   │ 5,295   │ 5,423   │ 5,491   │ 5,398.8 │ 56.22  │ 5,295   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Bytes/Sec │ 12.8 MB │ 12.8 MB │ 13.1 MB │ 13.3 MB │ 13.1 MB │ 136 kB │ 12.8 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 2            │
    ├────────────┼──────────────┤
    │ 0.1        │ 7            │
    ├────────────┼──────────────┤
    │ 1          │ 16           │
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
    │ 90         │ 19           │
    ├────────────┼──────────────┤
    │ 97.5       │ 21           │
    ├────────────┼──────────────┤
    │ 99         │ 22           │
    ├────────────┼──────────────┤
    │ 99.9       │ 25           │
    ├────────────┼──────────────┤
    │ 99.99      │ 27           │
    ├────────────┼──────────────┤
    │ 99.999     │ 28           │
    └────────────┴──────────────┘

    81k requests in 15.02s, 196 MB read
    ```

    </div>

### Get all : both tokens

With `x-am-authorization` and `x-am-user-authorization`, both checked on every request. Each answer : 2,418 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">3,564</span>
            <span class="am-bench-kpi__sub">53,764 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">27<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 27.4 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">48<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 133 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>3,585</b> · 2 : <b>3,544</b> req/s · spread 1.1 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.9 vCPU</b>, <b>114 MB</b> RSS · MongoDB <b>0.8 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>51 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>34 %</b> · memory used <b>830 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get all, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.61:38246/api/schema/bench/mongodb/am_bench/customers"
    Running 15s test @ http://192.168.133.61:38246/api/schema/bench/mongodb/am_bench/customers
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬────────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max    │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼────────┤
    │ Latency │ 13 ms │ 27 ms │ 44 ms │ 48 ms │ 27.39 ms │ 7.82 ms │ 133 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴────────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 3,495   │ 3,495   │ 3,591   │ 3,647   │ 3,584.74 │ 39.98  │ 3,495   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 9.56 MB │ 9.56 MB │ 9.82 MB │ 9.98 MB │ 9.8 MB   │ 110 kB │ 9.56 MB │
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
    │ 0.1        │ 4            │
    ├────────────┼──────────────┤
    │ 1          │ 10           │
    ├────────────┼──────────────┤
    │ 2.5        │ 13           │
    ├────────────┼──────────────┤
    │ 10         │ 18           │
    ├────────────┼──────────────┤
    │ 25         │ 23           │
    ├────────────┼──────────────┤
    │ 50         │ 27           │
    ├────────────┼──────────────┤
    │ 75         │ 32           │
    ├────────────┼──────────────┤
    │ 90         │ 37           │
    ├────────────┼──────────────┤
    │ 97.5       │ 44           │
    ├────────────┼──────────────┤
    │ 99         │ 48           │
    ├────────────┼──────────────┤
    │ 99.9       │ 66           │
    ├────────────┼──────────────┤
    │ 99.99      │ 123          │
    ├────────────┼──────────────┤
    │ 99.999     │ 133          │
    └────────────┴──────────────┘

    54k requests in 15.02s, 147 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">4,384</span>
            <span class="am-bench-kpi__sub">65,174 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">22<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 22.5 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">27<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 36 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>4,423</b> · 2 : <b>4,346</b> req/s · spread 1.8 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.0 vCPU</b>, <b>115 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.6 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>238 MB</b> · whole server busy <b>98 %</b>, of which kernel (network, disk) <b>35 %</b> · memory used <b>1266 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get all, both tokens · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.61:38246/api/schema/bench/postgres/am_bench/public.customers"
    Running 15s test @ http://192.168.133.61:38246/api/schema/bench/postgres/am_bench/public.customers
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 20 ms │ 22 ms │ 26 ms │ 27 ms │ 22.51 ms │ 1.47 ms │ 36 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Req/Sec   │ 4,303   │ 4,303   │ 4,339   │ 4,407   │ 4,345.47 │ 28.92   │ 4,302   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Bytes/Sec │ 10.4 MB │ 10.4 MB │ 10.5 MB │ 10.7 MB │ 10.5 MB  │ 69.7 kB │ 10.4 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 6            │
    ├────────────┼──────────────┤
    │ 0.01       │ 11           │
    ├────────────┼──────────────┤
    │ 0.1        │ 14           │
    ├────────────┼──────────────┤
    │ 1          │ 20           │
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
    │ 99.9       │ 31           │
    ├────────────┼──────────────┤
    │ 99.99      │ 35           │
    ├────────────┼──────────────┤
    │ 99.999     │ 36           │
    └────────────┴──────────────┘

    65k requests in 15.02s, 158 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">4,939</span>
            <span class="am-bench-kpi__sub">74,517 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">20<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 19.6 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">24<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 32 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>4,968</b> · 2 : <b>4,910</b> req/s · spread 1.2 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.0 vCPU</b>, <b>110 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.6 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>51 MB</b> · whole server busy <b>98 %</b>, of which kernel (network, disk) <b>39 %</b> · memory used <b>1358 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get all, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.61:38246/api/schema/bench/mysql/am_bench/customers"
    Running 15s test @ http://192.168.133.61:38246/api/schema/bench/mysql/am_bench/customers
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 18 ms │ 20 ms │ 23 ms │ 24 ms │ 19.62 ms │ 1.36 ms │ 32 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬───────┬───────┬─────────┬─────────┬──────────┬─────────┬─────────┐
    │ Stat      │ 1%    │ 2.5%  │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min     │
    ├───────────┼───────┼───────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Req/Sec   │ 4,931 │ 4,931 │ 4,971   │ 5,015   │ 4,968.14 │ 27.4    │ 4,929   │
    ├───────────┼───────┼───────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Bytes/Sec │ 12 MB │ 12 MB │ 12.1 MB │ 12.2 MB │ 12 MB    │ 66.3 kB │ 11.9 MB │
    └───────────┴───────┴───────┴─────────┴─────────┴──────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 2            │
    ├────────────┼──────────────┤
    │ 0.01       │ 6            │
    ├────────────┼──────────────┤
    │ 0.1        │ 14           │
    ├────────────┼──────────────┤
    │ 1          │ 17           │
    ├────────────┼──────────────┤
    │ 2.5        │ 18           │
    ├────────────┼──────────────┤
    │ 10         │ 18           │
    ├────────────┼──────────────┤
    │ 25         │ 19           │
    ├────────────┼──────────────┤
    │ 50         │ 20           │
    ├────────────┼──────────────┤
    │ 75         │ 20           │
    ├────────────┼──────────────┤
    │ 90         │ 21           │
    ├────────────┼──────────────┤
    │ 97.5       │ 23           │
    ├────────────┼──────────────┤
    │ 99         │ 24           │
    ├────────────┼──────────────┤
    │ 99.9       │ 27           │
    ├────────────┼──────────────┤
    │ 99.99      │ 31           │
    ├────────────┼──────────────┤
    │ 99.999     │ 32           │
    └────────────┴──────────────┘

    75k requests in 15.02s, 181 MB read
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
            <span class="am-bench-kpi__value">15,152</span>
            <span class="am-bench-kpi__sub">227,064 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">6<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 6.1 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">10<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 19 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>15,140</b> · 2 : <b>15,165</b> req/s · spread 0.2 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.6 vCPU</b>, <b>114 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>51 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>45 %</b> · memory used <b>827 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get all with caching, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.61:38246/api/schema/bench/mongodb/am_bench/customers_public_cached"
    Running 15s test @ http://192.168.133.61:38246/api/schema/bench/mongodb/am_bench/customers_public_cached
    100 connections
    5 workers

    ┌─────────┬──────┬──────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 3 ms │ 6 ms │ 9 ms  │ 10 ms │ 6.11 ms │ 1.43 ms │ 19 ms │
    └─────────┴──────┴──────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Req/Sec   │ 14,775  │ 14,775  │ 15,151  │ 15,591  │ 15,139.47 │ 236.2  │ 14,769  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Bytes/Sec │ 40.4 MB │ 40.4 MB │ 41.5 MB │ 42.7 MB │ 41.4 MB   │ 645 kB │ 40.4 MB │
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
    │ 99.9       │ 13           │
    ├────────────┼──────────────┤
    │ 99.99      │ 16           │
    ├────────────┼──────────────┤
    │ 99.999     │ 18           │
    └────────────┴──────────────┘

    227k requests in 15.02s, 621 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">14,883</span>
            <span class="am-bench-kpi__sub">225,090 requests in 15 s</span>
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

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>15,007</b> · 2 : <b>14,759</b> req/s · spread 1.7 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.6 vCPU</b>, <b>108 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>51 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>99 %</b>, of which kernel (network, disk) <b>45 %</b> · memory used <b>968 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get all with caching, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.61:38246/api/schema/bench/postgres/am_bench/public.customers_public_cached"
    Running 15s test @ http://192.168.133.61:38246/api/schema/bench/postgres/am_bench/public.customers_public_cached
    100 connections
    5 workers

    ┌─────────┬──────┬──────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 3 ms │ 6 ms │ 9 ms  │ 10 ms │ 6.16 ms │ 1.44 ms │ 20 ms │
    └─────────┴──────┴──────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Req/Sec   │ 14,743  │ 14,743  │ 15,023  │ 15,207  │ 15,006.67 │ 115.74 │ 14,739  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Bytes/Sec │ 35.8 MB │ 35.8 MB │ 36.4 MB │ 36.9 MB │ 36.4 MB   │ 283 kB │ 35.8 MB │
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
    │ 99.9       │ 13           │
    ├────────────┼──────────────┤
    │ 99.99      │ 16           │
    ├────────────┼──────────────┤
    │ 99.999     │ 20           │
    └────────────┴──────────────┘

    225k requests in 15.02s, 546 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">15,123</span>
            <span class="am-bench-kpi__sub">230,004 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">6<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 6.0 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">9<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 19 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>15,335</b> · 2 : <b>14,911</b> req/s · spread 2.8 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.6 vCPU</b>, <b>111 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>51 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>45 %</b> · memory used <b>1342 MB</b> of 3915 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get all with caching, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.61:38246/api/schema/bench/mysql/am_bench/customers_public_cached"
    Running 15s test @ http://192.168.133.61:38246/api/schema/bench/mysql/am_bench/customers_public_cached
    100 connections
    5 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼───────┤
    │ Latency │ 3 ms │ 6 ms │ 9 ms  │ 9 ms │ 6.02 ms │ 1.39 ms │ 19 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Req/Sec   │ 15,015  │ 15,015  │ 15,343  │ 15,767  │ 15,334.67 │ 236.99 │ 15,008  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Bytes/Sec │ 36.4 MB │ 36.4 MB │ 37.2 MB │ 38.3 MB │ 37.2 MB   │ 577 kB │ 36.4 MB │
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
    │ 99.99      │ 16           │
    ├────────────┼──────────────┤
    │ 99.999     │ 19           │
    └────────────┴──────────────┘

    230k requests in 15.01s, 558 MB read
    ```

    </div>

### Get all with caching : both tokens

With `x-am-authorization` and `x-am-user-authorization`, both checked on every request. Each answer : 2,418 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">11,750</span>
            <span class="am-bench-kpi__sub">177,173 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">8<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 8.0 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">12<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 26 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>11,812</b> · 2 : <b>11,689</b> req/s · spread 1 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.7 vCPU</b>, <b>113 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>51 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>37 %</b> · memory used <b>817 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get all with caching, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.61:38246/api/schema/bench/mongodb/am_bench/customers_cached"
    Running 15s test @ http://192.168.133.61:38246/api/schema/bench/mongodb/am_bench/customers_cached
    100 connections
    5 workers

    ┌─────────┬──────┬──────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 4 ms │ 8 ms │ 11 ms │ 12 ms │ 7.97 ms │ 1.79 ms │ 26 ms │
    └─────────┴──────┴──────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Req/Sec   │ 11,463  │ 11,463  │ 11,799  │ 12,159  │ 11,812  │ 196.46 │ 11,459  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Bytes/Sec │ 31.4 MB │ 31.4 MB │ 32.3 MB │ 33.3 MB │ 32.3 MB │ 537 kB │ 31.4 MB │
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
    │ 0.1        │ 2            │
    ├────────────┼──────────────┤
    │ 1          │ 4            │
    ├────────────┼──────────────┤
    │ 2.5        │ 4            │
    ├────────────┼──────────────┤
    │ 10         │ 6            │
    ├────────────┼──────────────┤
    │ 25         │ 7            │
    ├────────────┼──────────────┤
    │ 50         │ 8            │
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
    │ 99.99      │ 22           │
    ├────────────┼──────────────┤
    │ 99.999     │ 24           │
    └────────────┴──────────────┘

    177k requests in 15.02s, 485 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">11,615</span>
            <span class="am-bench-kpi__sub">176,511 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">8<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 8.0 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">12<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 23 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>11,768</b> · 2 : <b>11,462</b> req/s · spread 2.6 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.7 vCPU</b>, <b>108 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>51 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>38 %</b> · memory used <b>967 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get all with caching, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.61:38246/api/schema/bench/postgres/am_bench/public.customers_cached"
    Running 15s test @ http://192.168.133.61:38246/api/schema/bench/postgres/am_bench/public.customers_cached
    100 connections
    5 workers

    ┌─────────┬──────┬──────┬───────┬───────┬──────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg  │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼──────┼─────────┼───────┤
    │ Latency │ 4 ms │ 8 ms │ 11 ms │ 12 ms │ 8 ms │ 1.78 ms │ 23 ms │
    └─────────┴──────┴──────┴───────┴───────┴──────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬────────┬───────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%  │ Avg       │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼────────┼───────────┼────────┼─────────┤
    │ Req/Sec   │ 11,575  │ 11,575  │ 11,783  │ 11,967 │ 11,768.27 │ 104.63 │ 11,569  │
    ├───────────┼─────────┼─────────┼─────────┼────────┼───────────┼────────┼─────────┤
    │ Bytes/Sec │ 28.1 MB │ 28.1 MB │ 28.6 MB │ 29 MB  │ 28.5 MB   │ 257 kB │ 28.1 MB │
    └───────────┴─────────┴─────────┴─────────┴────────┴───────────┴────────┴─────────┘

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
    │ 1          │ 4            │
    ├────────────┼──────────────┤
    │ 2.5        │ 4            │
    ├────────────┼──────────────┤
    │ 10         │ 6            │
    ├────────────┼──────────────┤
    │ 25         │ 7            │
    ├────────────┼──────────────┤
    │ 50         │ 8            │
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
    │ 99.999     │ 22           │
    └────────────┴──────────────┘

    177k requests in 15.02s, 428 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">11,626</span>
            <span class="am-bench-kpi__sub">171,499 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">8<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 8.3 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">13<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 21 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>11,817</b> · 2 : <b>11,434</b> req/s · spread 3.3 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.7 vCPU</b>, <b>117 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>238 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>38 %</b> · memory used <b>1593 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get all with caching, both tokens · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.61:38246/api/schema/bench/mysql/am_bench/customers_cached"
    Running 15s test @ http://192.168.133.61:38246/api/schema/bench/mysql/am_bench/customers_cached
    100 connections
    5 workers

    ┌─────────┬──────┬──────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 5 ms │ 8 ms │ 12 ms │ 13 ms │ 8.25 ms │ 1.87 ms │ 21 ms │
    └─────────┴──────┴──────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 11,279  │ 11,279  │ 11,407  │ 11,687  │ 11,434.4 │ 104.65 │ 11,273  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 27.4 MB │ 27.4 MB │ 27.7 MB │ 28.3 MB │ 27.7 MB  │ 254 kB │ 27.3 MB │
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
    │ 0.1        │ 2            │
    ├────────────┼──────────────┤
    │ 1          │ 4            │
    ├────────────┼──────────────┤
    │ 2.5        │ 5            │
    ├────────────┼──────────────┤
    │ 10         │ 6            │
    ├────────────┼──────────────┤
    │ 25         │ 7            │
    ├────────────┼──────────────┤
    │ 50         │ 8            │
    ├────────────┼──────────────┤
    │ 75         │ 9            │
    ├────────────┼──────────────┤
    │ 90         │ 11           │
    ├────────────┼──────────────┤
    │ 97.5       │ 12           │
    ├────────────┼──────────────┤
    │ 99         │ 13           │
    ├────────────┼──────────────┤
    │ 99.9       │ 16           │
    ├────────────┼──────────────┤
    │ 99.99      │ 19           │
    ├────────────┼──────────────┤
    │ 99.999     │ 21           │
    └────────────┴──────────────┘

    172k requests in 15.02s, 416 MB read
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
            <span class="am-bench-kpi__value">3,661</span>
            <span class="am-bench-kpi__sub">54,760 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">26<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 26.9 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">50<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 209 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>3,670</b> · 2 : <b>3,651</b> req/s · spread 0.5 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.9 vCPU</b>, <b>122 MB</b> RSS · MongoDB <b>0.8 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>316 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>31 %</b> · memory used <b>1209 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get all by stream, public · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.61:38246/api/schema/bench/mongodb/am_bench/customers_public/stream"
    Running 15s test @ http://192.168.133.61:38246/api/schema/bench/mongodb/am_bench/customers_public/stream
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬────────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max    │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼────────┤
    │ Latency │ 13 ms │ 26 ms │ 43 ms │ 50 ms │ 26.88 ms │ 8.22 ms │ 209 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴────────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 3,589   │ 3,589   │ 3,651   │ 3,709   │ 3,651.14 │ 38.65  │ 3,589   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 10.4 MB │ 10.4 MB │ 10.5 MB │ 10.7 MB │ 10.5 MB  │ 111 kB │ 10.4 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 4            │
    ├────────────┼──────────────┤
    │ 0.01       │ 5            │
    ├────────────┼──────────────┤
    │ 0.1        │ 7            │
    ├────────────┼──────────────┤
    │ 1          │ 11           │
    ├────────────┼──────────────┤
    │ 2.5        │ 13           │
    ├────────────┼──────────────┤
    │ 10         │ 18           │
    ├────────────┼──────────────┤
    │ 25         │ 22           │
    ├────────────┼──────────────┤
    │ 50         │ 26           │
    ├────────────┼──────────────┤
    │ 75         │ 31           │
    ├────────────┼──────────────┤
    │ 90         │ 36           │
    ├────────────┼──────────────┤
    │ 97.5       │ 43           │
    ├────────────┼──────────────┤
    │ 99         │ 50           │
    ├────────────┼──────────────┤
    │ 99.9       │ 86           │
    ├────────────┼──────────────┤
    │ 99.99      │ 152          │
    ├────────────┼──────────────┤
    │ 99.999     │ 209          │
    └────────────┴──────────────┘

    55k requests in 15.02s, 158 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">4,837</span>
            <span class="am-bench-kpi__sub">72,185 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">20<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 20.3 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">25<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 31 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>4,861</b> · 2 : <b>4,813</b> req/s · spread 1 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.9 vCPU</b>, <b>118 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.7 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>238 MB</b> · whole server busy <b>98 %</b>, of which kernel (network, disk) <b>38 %</b> · memory used <b>1278 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get all by stream, public · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.61:38246/api/schema/bench/postgres/am_bench/public.customers_public/stream"
    Running 15s test @ http://192.168.133.61:38246/api/schema/bench/postgres/am_bench/public.customers_public/stream
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 18 ms │ 20 ms │ 23 ms │ 25 ms │ 20.28 ms │ 1.34 ms │ 31 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Req/Sec   │ 4,747   │ 4,747   │ 4,815   │ 4,839   │ 4,812.94 │ 22.65   │ 4,744   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Bytes/Sec │ 12.2 MB │ 12.2 MB │ 12.4 MB │ 12.5 MB │ 12.4 MB  │ 58.6 kB │ 12.2 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 3            │
    ├────────────┼──────────────┤
    │ 0.01       │ 7            │
    ├────────────┼──────────────┤
    │ 0.1        │ 14           │
    ├────────────┼──────────────┤
    │ 1          │ 18           │
    ├────────────┼──────────────┤
    │ 2.5        │ 18           │
    ├────────────┼──────────────┤
    │ 10         │ 19           │
    ├────────────┼──────────────┤
    │ 25         │ 19           │
    ├────────────┼──────────────┤
    │ 50         │ 20           │
    ├────────────┼──────────────┤
    │ 75         │ 21           │
    ├────────────┼──────────────┤
    │ 90         │ 22           │
    ├────────────┼──────────────┤
    │ 97.5       │ 23           │
    ├────────────┼──────────────┤
    │ 99         │ 25           │
    ├────────────┼──────────────┤
    │ 99.9       │ 28           │
    ├────────────┼──────────────┤
    │ 99.99      │ 30           │
    ├────────────┼──────────────┤
    │ 99.999     │ 31           │
    └────────────┴──────────────┘

    72k requests in 15.02s, 186 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">5,034</span>
            <span class="am-bench-kpi__sub">76,176 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">19<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 19.2 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">23<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 30 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>5,079</b> · 2 : <b>4,988</b> req/s · spread 1.8 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.0 vCPU</b>, <b>118 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.6 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>51 MB</b> · whole server busy <b>98 %</b>, of which kernel (network, disk) <b>40 %</b> · memory used <b>1346 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get all by stream, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.61:38246/api/schema/bench/mysql/am_bench/customers_public/stream"
    Running 15s test @ http://192.168.133.61:38246/api/schema/bench/mysql/am_bench/customers_public/stream
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev  │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼────────┼───────┤
    │ Latency │ 17 ms │ 19 ms │ 22 ms │ 23 ms │ 19.19 ms │ 1.4 ms │ 30 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Req/Sec   │ 4,995   │ 4,995   │ 5,087   │ 5,127   │ 5,078.8 │ 35.79   │ 4,994   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Bytes/Sec │ 12.9 MB │ 12.9 MB │ 13.1 MB │ 13.2 MB │ 13.1 MB │ 92.6 kB │ 12.8 MB │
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
    │ 0.1        │ 5            │
    ├────────────┼──────────────┤
    │ 1          │ 17           │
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
    │ 99.9       │ 25           │
    ├────────────┼──────────────┤
    │ 99.99      │ 28           │
    ├────────────┼──────────────┤
    │ 99.999     │ 30           │
    └────────────┴──────────────┘

    76k requests in 15.02s, 196 MB read
    ```

    </div>

### Get all by stream : both tokens

With `x-am-authorization` and `x-am-user-authorization`, both checked on every request. Each answer : 2,577 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">3,462</span>
            <span class="am-bench-kpi__sub">51,150 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">29<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 28.8 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">48<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 75 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>3,514</b> · 2 : <b>3,411</b> req/s · spread 3 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.0 vCPU</b>, <b>122 MB</b> RSS · MongoDB <b>0.7 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>316 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>30 %</b> · memory used <b>1210 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get all by stream, both tokens · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.61:38246/api/schema/bench/mongodb/am_bench/customers/stream"
    Running 15s test @ http://192.168.133.61:38246/api/schema/bench/mongodb/am_bench/customers/stream
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 15 ms │ 29 ms │ 44 ms │ 48 ms │ 28.81 ms │ 7.41 ms │ 75 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬────────┬────────┬─────────┬─────────┬─────────┬────────┬─────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%     │ 97.5%   │ Avg     │ Stdev  │ Min     │
    ├───────────┼────────┼────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Req/Sec   │ 3,315  │ 3,315  │ 3,419   │ 3,469   │ 3,410.6 │ 43.35  │ 3,314   │
    ├───────────┼────────┼────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Bytes/Sec │ 9.9 MB │ 9.9 MB │ 10.2 MB │ 10.4 MB │ 10.2 MB │ 129 kB │ 9.89 MB │
    └───────────┴────────┴────────┴─────────┴─────────┴─────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 2            │
    ├────────────┼──────────────┤
    │ 0.01       │ 3            │
    ├────────────┼──────────────┤
    │ 0.1        │ 6            │
    ├────────────┼──────────────┤
    │ 1          │ 12           │
    ├────────────┼──────────────┤
    │ 2.5        │ 15           │
    ├────────────┼──────────────┤
    │ 10         │ 20           │
    ├────────────┼──────────────┤
    │ 25         │ 24           │
    ├────────────┼──────────────┤
    │ 50         │ 29           │
    ├────────────┼──────────────┤
    │ 75         │ 33           │
    ├────────────┼──────────────┤
    │ 90         │ 38           │
    ├────────────┼──────────────┤
    │ 97.5       │ 44           │
    ├────────────┼──────────────┤
    │ 99         │ 48           │
    ├────────────┼──────────────┤
    │ 99.9       │ 59           │
    ├────────────┼──────────────┤
    │ 99.99      │ 66           │
    ├────────────┼──────────────┤
    │ 99.999     │ 75           │
    └────────────┴──────────────┘

    51k requests in 15.02s, 153 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">4,427</span>
            <span class="am-bench-kpi__sub">66,706 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">22<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 22.0 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">26<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 36 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>4,448</b> · 2 : <b>4,407</b> req/s · spread 0.9 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.0 vCPU</b>, <b>113 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.6 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>51 MB</b> · whole server busy <b>98 %</b>, of which kernel (network, disk) <b>37 %</b> · memory used <b>974 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get all by stream, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.61:38246/api/schema/bench/postgres/am_bench/public.customers/stream"
    Running 15s test @ http://192.168.133.61:38246/api/schema/bench/postgres/am_bench/public.customers/stream
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 20 ms │ 22 ms │ 25 ms │ 26 ms │ 21.98 ms │ 1.45 ms │ 36 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Req/Sec   │ 4,395   │ 4,395   │ 4,443   │ 4,519   │ 4,447.61 │ 33.31   │ 4,393   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Bytes/Sec │ 11.7 MB │ 11.7 MB │ 11.9 MB │ 12.1 MB │ 11.9 MB  │ 90.5 kB │ 11.7 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 7            │
    ├────────────┼──────────────┤
    │ 0.01       │ 7            │
    ├────────────┼──────────────┤
    │ 0.1        │ 13           │
    ├────────────┼──────────────┤
    │ 1          │ 19           │
    ├────────────┼──────────────┤
    │ 2.5        │ 20           │
    ├────────────┼──────────────┤
    │ 10         │ 20           │
    ├────────────┼──────────────┤
    │ 25         │ 21           │
    ├────────────┼──────────────┤
    │ 50         │ 22           │
    ├────────────┼──────────────┤
    │ 75         │ 23           │
    ├────────────┼──────────────┤
    │ 90         │ 24           │
    ├────────────┼──────────────┤
    │ 97.5       │ 25           │
    ├────────────┼──────────────┤
    │ 99         │ 26           │
    ├────────────┼──────────────┤
    │ 99.9       │ 30           │
    ├────────────┼──────────────┤
    │ 99.99      │ 34           │
    ├────────────┼──────────────┤
    │ 99.999     │ 36           │
    └────────────┴──────────────┘

    67k requests in 15.02s, 178 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">4,518</span>
            <span class="am-bench-kpi__sub">68,274 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">21<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 21.5 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">26<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 33 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>4,552</b> · 2 : <b>4,484</b> req/s · spread 1.5 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.1 vCPU</b>, <b>119 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.5 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>51 MB</b> · whole server busy <b>98 %</b>, of which kernel (network, disk) <b>37 %</b> · memory used <b>1348 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get all by stream, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.61:38246/api/schema/bench/mysql/am_bench/customers/stream"
    Running 15s test @ http://192.168.133.61:38246/api/schema/bench/mysql/am_bench/customers/stream
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 19 ms │ 21 ms │ 25 ms │ 26 ms │ 21.46 ms │ 1.42 ms │ 33 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 4,447   │ 4,447   │ 4,559   │ 4,623   │ 4,552.14 │ 41.75  │ 4,447   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 11.9 MB │ 11.9 MB │ 12.2 MB │ 12.4 MB │ 12.2 MB  │ 111 kB │ 11.9 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 3            │
    ├────────────┼──────────────┤
    │ 0.01       │ 7            │
    ├────────────┼──────────────┤
    │ 0.1        │ 16           │
    ├────────────┼──────────────┤
    │ 1          │ 19           │
    ├────────────┼──────────────┤
    │ 2.5        │ 19           │
    ├────────────┼──────────────┤
    │ 10         │ 20           │
    ├────────────┼──────────────┤
    │ 25         │ 21           │
    ├────────────┼──────────────┤
    │ 50         │ 21           │
    ├────────────┼──────────────┤
    │ 75         │ 22           │
    ├────────────┼──────────────┤
    │ 90         │ 23           │
    ├────────────┼──────────────┤
    │ 97.5       │ 25           │
    ├────────────┼──────────────┤
    │ 99         │ 26           │
    ├────────────┼──────────────┤
    │ 99.9       │ 29           │
    ├────────────┼──────────────┤
    │ 99.99      │ 32           │
    ├────────────┼──────────────┤
    │ 99.999     │ 33           │
    └────────────┴──────────────┘

    68k requests in 15.02s, 182 MB read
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
            <span class="am-bench-kpi__value">2,591</span>
            <span class="am-bench-kpi__sub">39,207 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">38<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 37.7 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">62<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 86 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>2,614</b> · 2 : <b>2,569</b> req/s · spread 1.8 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.2 vCPU</b>, <b>124 MB</b> RSS · MongoDB <b>0.6 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>51 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>25 %</b> · memory used <b>885 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · custom api calling get all, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.61:38246/api/custom-api/bench/bench_mongodb_public"
    Running 15s test @ http://192.168.133.61:38246/api/custom-api/bench/bench_mongodb_public
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬──────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev    │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼──────────┼───────┤
    │ Latency │ 18 ms │ 38 ms │ 58 ms │ 62 ms │ 37.71 ms │ 10.14 ms │ 86 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴──────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Req/Sec   │ 2,563   │ 2,563   │ 2,617   │ 2,635   │ 2,614.34 │ 17.56   │ 2,563   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Bytes/Sec │ 7.01 MB │ 7.01 MB │ 7.16 MB │ 7.21 MB │ 7.15 MB  │ 47.4 kB │ 7.01 MB │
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
    │ 0.1        │ 5            │
    ├────────────┼──────────────┤
    │ 1          │ 13           │
    ├────────────┼──────────────┤
    │ 2.5        │ 18           │
    ├────────────┼──────────────┤
    │ 10         │ 25           │
    ├────────────┼──────────────┤
    │ 25         │ 31           │
    ├────────────┼──────────────┤
    │ 50         │ 38           │
    ├────────────┼──────────────┤
    │ 75         │ 44           │
    ├────────────┼──────────────┤
    │ 90         │ 50           │
    ├────────────┼──────────────┤
    │ 97.5       │ 58           │
    ├────────────┼──────────────┤
    │ 99         │ 62           │
    ├────────────┼──────────────┤
    │ 99.9       │ 72           │
    ├────────────┼──────────────┤
    │ 99.99      │ 81           │
    ├────────────┼──────────────┤
    │ 99.999     │ 86           │
    └────────────┴──────────────┘

    39k requests in 15.02s, 107 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">3,059</span>
            <span class="am-bench-kpi__sub">46,099 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">32<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 32.0 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">37<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 46 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>3,074</b> · 2 : <b>3,044</b> req/s · spread 1 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.3 vCPU</b>, <b>118 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.4 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>51 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>25 %</b> · memory used <b>986 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · custom api calling get all, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.61:38246/api/custom-api/bench/bench_postgres_public"
    Running 15s test @ http://192.168.133.61:38246/api/custom-api/bench/bench_postgres_public
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 29 ms │ 32 ms │ 36 ms │ 37 ms │ 32.02 ms │ 1.87 ms │ 46 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Req/Sec   │ 3,031   │ 3,031   │ 3,073   │ 3,107   │ 3,073.54 │ 23.21   │ 3,031   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Bytes/Sec │ 7.35 MB │ 7.35 MB │ 7.45 MB │ 7.53 MB │ 7.45 MB  │ 56.4 kB │ 7.35 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴─────────┴─────────┘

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
    │ 1          │ 28           │
    ├────────────┼──────────────┤
    │ 2.5        │ 29           │
    ├────────────┼──────────────┤
    │ 10         │ 30           │
    ├────────────┼──────────────┤
    │ 25         │ 31           │
    ├────────────┼──────────────┤
    │ 50         │ 32           │
    ├────────────┼──────────────┤
    │ 75         │ 33           │
    ├────────────┼──────────────┤
    │ 90         │ 34           │
    ├────────────┼──────────────┤
    │ 97.5       │ 36           │
    ├────────────┼──────────────┤
    │ 99         │ 37           │
    ├────────────┼──────────────┤
    │ 99.9       │ 41           │
    ├────────────┼──────────────┤
    │ 99.99      │ 45           │
    ├────────────┼──────────────┤
    │ 99.999     │ 46           │
    └────────────┴──────────────┘

    46k requests in 15.02s, 112 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">3,357</span>
            <span class="am-bench-kpi__sub">49,816 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">30<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 29.6 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">35<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 45 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>3,393</b> · 2 : <b>3,321</b> req/s · spread 2.1 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.3 vCPU</b>, <b>120 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.4 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>238 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>27 %</b> · memory used <b>1588 MB</b> of 3915 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · custom api calling get all, public · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.61:38246/api/custom-api/bench/bench_mysql_public"
    Running 15s test @ http://192.168.133.61:38246/api/custom-api/bench/bench_mysql_public
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 26 ms │ 30 ms │ 33 ms │ 35 ms │ 29.6 ms │ 1.89 ms │ 45 ms │
    └─────────┴───────┴───────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Req/Sec   │ 3,229   │ 3,229   │ 3,317   │ 3,393   │ 3,321.4 │ 41.2    │ 3,228   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Bytes/Sec │ 7.83 MB │ 7.83 MB │ 8.04 MB │ 8.22 MB │ 8.05 MB │ 99.6 kB │ 7.82 MB │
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
    │ 0.1        │ 16           │
    ├────────────┼──────────────┤
    │ 1          │ 26           │
    ├────────────┼──────────────┤
    │ 2.5        │ 26           │
    ├────────────┼──────────────┤
    │ 10         │ 27           │
    ├────────────┼──────────────┤
    │ 25         │ 28           │
    ├────────────┼──────────────┤
    │ 50         │ 30           │
    ├────────────┼──────────────┤
    │ 75         │ 31           │
    ├────────────┼──────────────┤
    │ 90         │ 32           │
    ├────────────┼──────────────┤
    │ 97.5       │ 33           │
    ├────────────┼──────────────┤
    │ 99         │ 35           │
    ├────────────┼──────────────┤
    │ 99.9       │ 38           │
    ├────────────┼──────────────┤
    │ 99.99      │ 42           │
    ├────────────┼──────────────┤
    │ 99.999     │ 45           │
    └────────────┴──────────────┘

    50k requests in 15.02s, 121 MB read
    ```

    </div>

### Custom API calling get all : both tokens

With `x-am-authorization` and `x-am-user-authorization`, both checked on every request. Each answer : 2,418 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">2,420</span>
            <span class="am-bench-kpi__sub">36,267 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">41<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 40.8 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">67<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 89 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>2,418</b> · 2 : <b>2,422</b> req/s · spread 0.1 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.3 vCPU</b>, <b>124 MB</b> RSS · MongoDB <b>0.5 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>51 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>25 %</b> · memory used <b>879 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · custom api calling get all, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.61:38246/api/custom-api/bench/bench_mongodb_tokens"
    Running 15s test @ http://192.168.133.61:38246/api/custom-api/bench/bench_mongodb_tokens
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬──────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev    │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼──────────┼───────┤
    │ Latency │ 19 ms │ 41 ms │ 62 ms │ 67 ms │ 40.81 ms │ 10.68 ms │ 89 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴──────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Req/Sec   │ 2,361   │ 2,361   │ 2,419   │ 2,457   │ 2,418.2 │ 24.77   │ 2,361   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Bytes/Sec │ 6.46 MB │ 6.46 MB │ 6.62 MB │ 6.72 MB │ 6.61 MB │ 67.3 kB │ 6.46 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 6            │
    ├────────────┼──────────────┤
    │ 1          │ 14           │
    ├────────────┼──────────────┤
    │ 2.5        │ 19           │
    ├────────────┼──────────────┤
    │ 10         │ 27           │
    ├────────────┼──────────────┤
    │ 25         │ 34           │
    ├────────────┼──────────────┤
    │ 50         │ 41           │
    ├────────────┼──────────────┤
    │ 75         │ 48           │
    ├────────────┼──────────────┤
    │ 90         │ 54           │
    ├────────────┼──────────────┤
    │ 97.5       │ 62           │
    ├────────────┼──────────────┤
    │ 99         │ 67           │
    ├────────────┼──────────────┤
    │ 99.9       │ 76           │
    ├────────────┼──────────────┤
    │ 99.99      │ 86           │
    ├────────────┼──────────────┤
    │ 99.999     │ 89           │
    └────────────┴──────────────┘

    36k requests in 15.02s, 99.2 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">2,801</span>
            <span class="am-bench-kpi__sub">42,514 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">35<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 34.8 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">41<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 50 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>2,835</b> · 2 : <b>2,768</b> req/s · spread 2.4 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.3 vCPU</b>, <b>118 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.4 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>51 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>24 %</b> · memory used <b>988 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · custom api calling get all, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.61:38246/api/custom-api/bench/bench_postgres_tokens"
    Running 15s test @ http://192.168.133.61:38246/api/custom-api/bench/bench_postgres_tokens
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 31 ms │ 35 ms │ 39 ms │ 41 ms │ 34.76 ms │ 2.11 ms │ 50 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬───────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼───────┼─────────┤
    │ Req/Sec   │ 2,789   │ 2,789   │ 2,837   │ 2,871   │ 2,835   │ 19.26 │ 2,788   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼───────┼─────────┤
    │ Bytes/Sec │ 6.76 MB │ 6.76 MB │ 6.88 MB │ 6.96 MB │ 6.87 MB │ 47 kB │ 6.76 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴───────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 5            │
    ├────────────┼──────────────┤
    │ 0.01       │ 7            │
    ├────────────┼──────────────┤
    │ 0.1        │ 22           │
    ├────────────┼──────────────┤
    │ 1          │ 31           │
    ├────────────┼──────────────┤
    │ 2.5        │ 31           │
    ├────────────┼──────────────┤
    │ 10         │ 33           │
    ├────────────┼──────────────┤
    │ 25         │ 34           │
    ├────────────┼──────────────┤
    │ 50         │ 35           │
    ├────────────┼──────────────┤
    │ 75         │ 36           │
    ├────────────┼──────────────┤
    │ 90         │ 37           │
    ├────────────┼──────────────┤
    │ 97.5       │ 39           │
    ├────────────┼──────────────┤
    │ 99         │ 41           │
    ├────────────┼──────────────┤
    │ 99.9       │ 45           │
    ├────────────┼──────────────┤
    │ 99.99      │ 49           │
    ├────────────┼──────────────┤
    │ 99.999     │ 50           │
    └────────────┴──────────────┘

    43k requests in 15.02s, 103 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">3,058</span>
            <span class="am-bench-kpi__sub">46,537 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">32<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 31.7 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">38<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 57 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>3,103</b> · 2 : <b>3,014</b> req/s · spread 2.9 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.4 vCPU</b>, <b>119 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.4 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>51 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>25 %</b> · memory used <b>1350 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · custom api calling get all, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.61:38246/api/custom-api/bench/bench_mysql_tokens"
    Running 15s test @ http://192.168.133.61:38246/api/custom-api/bench/bench_mysql_tokens
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 28 ms │ 32 ms │ 36 ms │ 38 ms │ 31.71 ms │ 2.23 ms │ 57 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Req/Sec   │ 3,063   │ 3,063   │ 3,101   │ 3,147   │ 3,102.87 │ 24.98   │ 3,063   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Bytes/Sec │ 7.43 MB │ 7.43 MB │ 7.52 MB │ 7.63 MB │ 7.52 MB  │ 60.7 kB │ 7.42 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 2            │
    ├────────────┼──────────────┤
    │ 0.01       │ 3            │
    ├────────────┼──────────────┤
    │ 0.1        │ 7            │
    ├────────────┼──────────────┤
    │ 1          │ 28           │
    ├────────────┼──────────────┤
    │ 2.5        │ 28           │
    ├────────────┼──────────────┤
    │ 10         │ 29           │
    ├────────────┼──────────────┤
    │ 25         │ 31           │
    ├────────────┼──────────────┤
    │ 50         │ 32           │
    ├────────────┼──────────────┤
    │ 75         │ 33           │
    ├────────────┼──────────────┤
    │ 90         │ 34           │
    ├────────────┼──────────────┤
    │ 97.5       │ 36           │
    ├────────────┼──────────────┤
    │ 99         │ 38           │
    ├────────────┼──────────────┤
    │ 99.9       │ 42           │
    ├────────────┼──────────────┤
    │ 99.99      │ 53           │
    ├────────────┼──────────────┤
    │ 99.999     │ 57           │
    └────────────┴──────────────┘

    47k requests in 15.02s, 113 MB read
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
            <span class="am-bench-kpi__value">2,269</span>
            <span class="am-bench-kpi__sub">34,163 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">42<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 43.4 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">77<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 128 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>2,261</b> · 2 : <b>2,278</b> req/s · spread 0.8 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.5 vCPU</b>, <b>121 MB</b> RSS · MongoDB <b>0.5 vCPU</b> · sandboxes <b>0.9 vCPU</b>, <b>300 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>22 %</b> · memory used <b>1189 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · custom api in the sandbox, public · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.61:38246/api/custom-api/bench/bench_mongodb_sandbox"
    Running 15s test @ http://192.168.133.61:38246/api/custom-api/bench/bench_mongodb_sandbox
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬──────────┬────────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev    │ Max    │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼──────────┼────────┤
    │ Latency │ 21 ms │ 42 ms │ 71 ms │ 77 ms │ 43.35 ms │ 12.89 ms │ 128 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴──────────┴────────┘
    ┌───────────┬────────┬────────┬─────────┬─────────┬──────────┬─────────┬────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min    │
    ├───────────┼────────┼────────┼─────────┼─────────┼──────────┼─────────┼────────┤
    │ Req/Sec   │ 2,229  │ 2,229  │ 2,273   │ 2,331   │ 2,277.94 │ 29.92   │ 2,229  │
    ├───────────┼────────┼────────┼─────────┼─────────┼──────────┼─────────┼────────┤
    │ Bytes/Sec │ 6.1 MB │ 6.1 MB │ 6.22 MB │ 6.38 MB │ 6.23 MB  │ 81.9 kB │ 6.1 MB │
    └───────────┴────────┴────────┴─────────┴─────────┴──────────┴─────────┴────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 3            │
    ├────────────┼──────────────┤
    │ 0.01       │ 5            │
    ├────────────┼──────────────┤
    │ 0.1        │ 11           │
    ├────────────┼──────────────┤
    │ 1          │ 18           │
    ├────────────┼──────────────┤
    │ 2.5        │ 21           │
    ├────────────┼──────────────┤
    │ 10         │ 28           │
    ├────────────┼──────────────┤
    │ 25         │ 34           │
    ├────────────┼──────────────┤
    │ 50         │ 42           │
    ├────────────┼──────────────┤
    │ 75         │ 51           │
    ├────────────┼──────────────┤
    │ 90         │ 60           │
    ├────────────┼──────────────┤
    │ 97.5       │ 71           │
    ├────────────┼──────────────┤
    │ 99         │ 77           │
    ├────────────┼──────────────┤
    │ 99.9       │ 106          │
    ├────────────┼──────────────┤
    │ 99.99      │ 123          │
    ├────────────┼──────────────┤
    │ 99.999     │ 128          │
    └────────────┴──────────────┘

    34k requests in 15.02s, 93.4 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">2,389</span>
            <span class="am-bench-kpi__sub">35,955 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">40<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 41.2 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">72<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 97 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>2,398</b> · 2 : <b>2,381</b> req/s · spread 0.7 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.5 vCPU</b>, <b>112 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.4 vCPU</b> · sandboxes <b>0.8 vCPU</b>, <b>218 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>26 %</b> · memory used <b>1223 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · custom api in the sandbox, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.61:38246/api/custom-api/bench/bench_postgres_sandbox"
    Running 15s test @ http://192.168.133.61:38246/api/custom-api/bench/bench_postgres_sandbox
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬──────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev    │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼──────────┼───────┤
    │ Latency │ 21 ms │ 40 ms │ 66 ms │ 72 ms │ 41.17 ms │ 11.69 ms │ 97 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴──────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 2,325   │ 2,325   │ 2,401   │ 2,459   │ 2,397.67 │ 41.82  │ 2,325   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 5.64 MB │ 5.64 MB │ 5.82 MB │ 5.96 MB │ 5.81 MB  │ 102 kB │ 5.64 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 7            │
    ├────────────┼──────────────┤
    │ 0.01       │ 8            │
    ├────────────┼──────────────┤
    │ 0.1        │ 13           │
    ├────────────┼──────────────┤
    │ 1          │ 18           │
    ├────────────┼──────────────┤
    │ 2.5        │ 21           │
    ├────────────┼──────────────┤
    │ 10         │ 27           │
    ├────────────┼──────────────┤
    │ 25         │ 33           │
    ├────────────┼──────────────┤
    │ 50         │ 40           │
    ├────────────┼──────────────┤
    │ 75         │ 49           │
    ├────────────┼──────────────┤
    │ 90         │ 57           │
    ├────────────┼──────────────┤
    │ 97.5       │ 66           │
    ├────────────┼──────────────┤
    │ 99         │ 72           │
    ├────────────┼──────────────┤
    │ 99.9       │ 84           │
    ├────────────┼──────────────┤
    │ 99.99      │ 93           │
    ├────────────┼──────────────┤
    │ 99.999     │ 97           │
    └────────────┴──────────────┘

    36k requests in 15.02s, 87.2 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">2,714</span>
            <span class="am-bench-kpi__sub">40,795 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">35<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 36.3 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">64<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 87 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>2,708</b> · 2 : <b>2,720</b> req/s · spread 0.4 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.6 vCPU</b>, <b>116 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.3 vCPU</b> · sandboxes <b>0.9 vCPU</b>, <b>226 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>28 %</b> · memory used <b>1582 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · custom api in the sandbox, public · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.61:38246/api/custom-api/bench/bench_mysql_sandbox"
    Running 15s test @ http://192.168.133.61:38246/api/custom-api/bench/bench_mysql_sandbox
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬──────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev    │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼──────────┼───────┤
    │ Latency │ 18 ms │ 35 ms │ 59 ms │ 64 ms │ 36.26 ms │ 10.52 ms │ 87 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴──────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 2,605   │ 2,605   │ 2,737   │ 2,783   │ 2,719.94 │ 53.23  │ 2,605   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 6.32 MB │ 6.32 MB │ 6.64 MB │ 6.75 MB │ 6.59 MB  │ 129 kB │ 6.31 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 6            │
    ├────────────┼──────────────┤
    │ 0.01       │ 7            │
    ├────────────┼──────────────┤
    │ 0.1        │ 11           │
    ├────────────┼──────────────┤
    │ 1          │ 16           │
    ├────────────┼──────────────┤
    │ 2.5        │ 18           │
    ├────────────┼──────────────┤
    │ 10         │ 23           │
    ├────────────┼──────────────┤
    │ 25         │ 29           │
    ├────────────┼──────────────┤
    │ 50         │ 35           │
    ├────────────┼──────────────┤
    │ 75         │ 43           │
    ├────────────┼──────────────┤
    │ 90         │ 50           │
    ├────────────┼──────────────┤
    │ 97.5       │ 59           │
    ├────────────┼──────────────┤
    │ 99         │ 64           │
    ├────────────┼──────────────┤
    │ 99.9       │ 75           │
    ├────────────┼──────────────┤
    │ 99.99      │ 85           │
    ├────────────┼──────────────┤
    │ 99.999     │ 87           │
    └────────────┴──────────────┘

    41k requests in 15.02s, 98.9 MB read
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
            <span class="am-bench-kpi__value">2,713</span>
            <span class="am-bench-kpi__sub">40,651 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">36<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 36.4 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">61<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 101 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>2,711</b> · 2 : <b>2,716</b> req/s · spread 0.2 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.1 vCPU</b>, <b>122 MB</b> RSS · MongoDB <b>0.7 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>323 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>27 %</b> · memory used <b>1185 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get all with a pre hook, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.61:38246/api/schema/bench/mongodb/am_bench/customers_pre_hook"
    Running 15s test @ http://192.168.133.61:38246/api/schema/bench/mongodb/am_bench/customers_pre_hook
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬──────────┬────────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev    │ Max    │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼──────────┼────────┤
    │ Latency │ 17 ms │ 36 ms │ 57 ms │ 61 ms │ 36.36 ms │ 10.06 ms │ 101 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴──────────┴────────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 2,619   │ 2,619   │ 2,723   │ 2,755   │ 2,710.47 │ 43.1   │ 2,619   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 7.16 MB │ 7.16 MB │ 7.45 MB │ 7.54 MB │ 7.41 MB  │ 118 kB │ 7.16 MB │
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
    │ 0.1        │ 6            │
    ├────────────┼──────────────┤
    │ 1          │ 13           │
    ├────────────┼──────────────┤
    │ 2.5        │ 17           │
    ├────────────┼──────────────┤
    │ 10         │ 24           │
    ├────────────┼──────────────┤
    │ 25         │ 30           │
    ├────────────┼──────────────┤
    │ 50         │ 36           │
    ├────────────┼──────────────┤
    │ 75         │ 43           │
    ├────────────┼──────────────┤
    │ 90         │ 49           │
    ├────────────┼──────────────┤
    │ 97.5       │ 57           │
    ├────────────┼──────────────┤
    │ 99         │ 61           │
    ├────────────┼──────────────┤
    │ 99.9       │ 72           │
    ├────────────┼──────────────┤
    │ 99.99      │ 87           │
    ├────────────┼──────────────┤
    │ 99.999     │ 101          │
    └────────────┴──────────────┘

    41k requests in 15.02s, 111 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">3,246</span>
            <span class="am-bench-kpi__sub">48,540 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">30<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 30.4 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">36<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 49 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>3,256</b> · 2 : <b>3,237</b> req/s · spread 0.6 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.2 vCPU</b>, <b>114 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.5 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>217 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>26 %</b> · memory used <b>1239 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get all with a pre hook, both tokens · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.61:38246/api/schema/bench/postgres/am_bench/public.customers_pre_hook"
    Running 15s test @ http://192.168.133.61:38246/api/schema/bench/postgres/am_bench/public.customers_pre_hook
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 27 ms │ 30 ms │ 34 ms │ 36 ms │ 30.39 ms │ 1.81 ms │ 49 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Req/Sec   │ 3,181   │ 3,181   │ 3,253   │ 3,285   │ 3,236.6 │ 30.64   │ 3,181   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Bytes/Sec │ 7.71 MB │ 7.71 MB │ 7.88 MB │ 7.96 MB │ 7.84 MB │ 73.8 kB │ 7.71 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 13           │
    ├────────────┼──────────────┤
    │ 0.01       │ 16           │
    ├────────────┼──────────────┤
    │ 0.1        │ 23           │
    ├────────────┼──────────────┤
    │ 1          │ 27           │
    ├────────────┼──────────────┤
    │ 2.5        │ 27           │
    ├────────────┼──────────────┤
    │ 10         │ 28           │
    ├────────────┼──────────────┤
    │ 25         │ 29           │
    ├────────────┼──────────────┤
    │ 50         │ 30           │
    ├────────────┼──────────────┤
    │ 75         │ 31           │
    ├────────────┼──────────────┤
    │ 90         │ 32           │
    ├────────────┼──────────────┤
    │ 97.5       │ 34           │
    ├────────────┼──────────────┤
    │ 99         │ 36           │
    ├────────────┼──────────────┤
    │ 99.9       │ 42           │
    ├────────────┼──────────────┤
    │ 99.99      │ 45           │
    ├────────────┼──────────────┤
    │ 99.999     │ 49           │
    └────────────┴──────────────┘

    49k requests in 15.02s, 118 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">3,524</span>
            <span class="am-bench-kpi__sub">52,154 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">27<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 28.3 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">59<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 73 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>3,478</b> · 2 : <b>3,569</b> req/s · spread 2.6 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.2 vCPU</b>, <b>117 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.4 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>216 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>29 %</b> · memory used <b>1573 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get all with a pre hook, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.61:38246/api/schema/bench/mysql/am_bench/customers_pre_hook"
    Running 15s test @ http://192.168.133.61:38246/api/schema/bench/mysql/am_bench/customers_pre_hook
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev  │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼────────┼───────┤
    │ Latency │ 25 ms │ 27 ms │ 48 ms │ 59 ms │ 28.25 ms │ 5.4 ms │ 73 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 2,097   │ 2,097   │ 3,579   │ 3,641   │ 3,477.67 │ 371.55 │ 2,096   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 5.08 MB │ 5.08 MB │ 8.68 MB │ 8.83 MB │ 8.43 MB  │ 901 kB │ 5.08 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 3            │
    ├────────────┼──────────────┤
    │ 0.1        │ 5            │
    ├────────────┼──────────────┤
    │ 1          │ 24           │
    ├────────────┼──────────────┤
    │ 2.5        │ 25           │
    ├────────────┼──────────────┤
    │ 10         │ 26           │
    ├────────────┼──────────────┤
    │ 25         │ 26           │
    ├────────────┼──────────────┤
    │ 50         │ 27           │
    ├────────────┼──────────────┤
    │ 75         │ 28           │
    ├────────────┼──────────────┤
    │ 90         │ 30           │
    ├────────────┼──────────────┤
    │ 97.5       │ 48           │
    ├────────────┼──────────────┤
    │ 99         │ 59           │
    ├────────────┼──────────────┤
    │ 99.9       │ 67           │
    ├────────────┼──────────────┤
    │ 99.99      │ 70           │
    ├────────────┼──────────────┤
    │ 99.999     │ 73           │
    └────────────┴──────────────┘

    52k requests in 15.02s, 126 MB read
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
            <span class="am-bench-kpi__value">4,323</span>
            <span class="am-bench-kpi__sub">65,098 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">22<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 22.5 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">42<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 109 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>4,340</b> · 2 : <b>4,306</b> req/s · spread 0.8 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.9 vCPU</b>, <b>122 MB</b> RSS · MongoDB <b>0.8 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>322 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>34 %</b> · memory used <b>1167 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get by id, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.61:38246/api/schema/bench/mongodb/am_bench/customers_public/get-by-id/60ae2488c37cd955cc144161"
    Running 15s test @ http://192.168.133.61:38246/api/schema/bench/mongodb/am_bench/customers_public/get-by-id/60ae2488c37cd955cc144161
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬────────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max    │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼────────┤
    │ Latency │ 10 ms │ 22 ms │ 36 ms │ 42 ms │ 22.54 ms │ 6.99 ms │ 109 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴────────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev   │ Min    │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┤
    │ Req/Sec   │ 4,219   │ 4,219   │ 4,343   │ 4,423   │ 4,340.4 │ 53.96   │ 4,217  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┤
    │ Bytes/Sec │ 2.51 MB │ 2.51 MB │ 2.58 MB │ 2.63 MB │ 2.58 MB │ 32.3 kB │ 2.5 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴────────┘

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
    │ 1          │ 8            │
    ├────────────┼──────────────┤
    │ 2.5        │ 10           │
    ├────────────┼──────────────┤
    │ 10         │ 15           │
    ├────────────┼──────────────┤
    │ 25         │ 18           │
    ├────────────┼──────────────┤
    │ 50         │ 22           │
    ├────────────┼──────────────┤
    │ 75         │ 26           │
    ├────────────┼──────────────┤
    │ 90         │ 30           │
    ├────────────┼──────────────┤
    │ 97.5       │ 36           │
    ├────────────┼──────────────┤
    │ 99         │ 42           │
    ├────────────┼──────────────┤
    │ 99.9       │ 76           │
    ├────────────┼──────────────┤
    │ 99.99      │ 101          │
    ├────────────┼──────────────┤
    │ 99.999     │ 109          │
    └────────────┴──────────────┘

    65k requests in 15.02s, 38.7 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">5,090</span>
            <span class="am-bench-kpi__sub">78,172 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">19<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 18.7 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">22<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 30 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>5,212</b> · 2 : <b>4,968</b> req/s · spread 4.8 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.8 vCPU</b>, <b>113 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.8 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>218 MB</b> · whole server busy <b>98 %</b>, of which kernel (network, disk) <b>37 %</b> · memory used <b>1222 MB</b> of 3915 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get by id, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.61:38246/api/schema/bench/postgres/am_bench/public.customers_public/get-by-id/2"
    Running 15s test @ http://192.168.133.61:38246/api/schema/bench/postgres/am_bench/public.customers_public/get-by-id/2
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 17 ms │ 19 ms │ 21 ms │ 22 ms │ 18.69 ms │ 1.27 ms │ 30 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Req/Sec   │ 5,131   │ 5,131   │ 5,215   │ 5,319   │ 5,211.87 │ 42.51   │ 5,130   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Bytes/Sec │ 2.88 MB │ 2.88 MB │ 2.92 MB │ 2.99 MB │ 2.92 MB  │ 24.2 kB │ 2.88 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 5            │
    ├────────────┼──────────────┤
    │ 0.01       │ 6            │
    ├────────────┼──────────────┤
    │ 0.1        │ 8            │
    ├────────────┼──────────────┤
    │ 1          │ 16           │
    ├────────────┼──────────────┤
    │ 2.5        │ 17           │
    ├────────────┼──────────────┤
    │ 10         │ 17           │
    ├────────────┼──────────────┤
    │ 25         │ 18           │
    ├────────────┼──────────────┤
    │ 50         │ 19           │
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
    │ 99.999     │ 30           │
    └────────────┴──────────────┘

    78k requests in 15.02s, 43.9 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">5,874</span>
            <span class="am-bench-kpi__sub">88,481 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">16<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 16.4 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">20<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 28 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>5,849</b> · 2 : <b>5,899</b> req/s · spread 0.9 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.0 vCPU</b>, <b>117 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.6 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>216 MB</b> · whole server busy <b>98 %</b>, of which kernel (network, disk) <b>41 %</b> · memory used <b>1576 MB</b> of 3915 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get by id, public · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.61:38246/api/schema/bench/mysql/am_bench/customers_public/get-by-id/2"
    Running 15s test @ http://192.168.133.61:38246/api/schema/bench/mysql/am_bench/customers_public/get-by-id/2
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 15 ms │ 16 ms │ 19 ms │ 20 ms │ 16.45 ms │ 1.18 ms │ 28 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬────────┬─────────┬──────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%    │ 97.5%   │ Avg      │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼────────┼─────────┼──────────┼─────────┼─────────┤
    │ Req/Sec   │ 5,819   │ 5,819   │ 5,887  │ 5,995   │ 5,899.34 │ 44.27   │ 5,818   │
    ├───────────┼─────────┼─────────┼────────┼─────────┼──────────┼─────────┼─────────┤
    │ Bytes/Sec │ 3.26 MB │ 3.26 MB │ 3.3 MB │ 3.36 MB │ 3.31 MB  │ 24.7 kB │ 3.26 MB │
    └───────────┴─────────┴─────────┴────────┴─────────┴──────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 3            │
    ├────────────┼──────────────┤
    │ 0.1        │ 11           │
    ├────────────┼──────────────┤
    │ 1          │ 14           │
    ├────────────┼──────────────┤
    │ 2.5        │ 15           │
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
    │ 99.9       │ 24           │
    ├────────────┼──────────────┤
    │ 99.99      │ 27           │
    ├────────────┼──────────────┤
    │ 99.999     │ 28           │
    └────────────┴──────────────┘

    89k requests in 15.02s, 49.6 MB read
    ```

    </div>

### Get by id : both tokens

With `x-am-authorization` and `x-am-user-authorization`, both checked on every request. Each answer : 278 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">4,044</span>
            <span class="am-bench-kpi__sub">60,933 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">24<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 24.1 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">41<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 85 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>4,025</b> · 2 : <b>4,063</b> req/s · spread 0.9 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.0 vCPU</b>, <b>123 MB</b> RSS · MongoDB <b>0.7 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>213 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>32 %</b> · memory used <b>1116 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get by id, both tokens · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.61:38246/api/schema/bench/mongodb/am_bench/customers/get-by-id/60ae2488c37cd955cc144161"
    Running 15s test @ http://192.168.133.61:38246/api/schema/bench/mongodb/am_bench/customers/get-by-id/60ae2488c37cd955cc144161
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev  │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼────────┼───────┤
    │ Latency │ 11 ms │ 24 ms │ 38 ms │ 41 ms │ 24.11 ms │ 6.7 ms │ 85 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬───────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼───────┼─────────┤
    │ Req/Sec   │ 3,969   │ 3,969   │ 4,055   │ 4,143   │ 4,062.67 │ 40.37 │ 3,969   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼───────┼─────────┤
    │ Bytes/Sec │ 2.36 MB │ 2.36 MB │ 2.41 MB │ 2.46 MB │ 2.41 MB  │ 24 kB │ 2.36 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴───────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 3            │
    ├────────────┼──────────────┤
    │ 1          │ 8            │
    ├────────────┼──────────────┤
    │ 2.5        │ 11           │
    ├────────────┼──────────────┤
    │ 10         │ 16           │
    ├────────────┼──────────────┤
    │ 25         │ 20           │
    ├────────────┼──────────────┤
    │ 50         │ 24           │
    ├────────────┼──────────────┤
    │ 75         │ 28           │
    ├────────────┼──────────────┤
    │ 90         │ 32           │
    ├────────────┼──────────────┤
    │ 97.5       │ 38           │
    ├────────────┼──────────────┤
    │ 99         │ 41           │
    ├────────────┼──────────────┤
    │ 99.9       │ 49           │
    ├────────────┼──────────────┤
    │ 99.99      │ 75           │
    ├────────────┼──────────────┤
    │ 99.999     │ 85           │
    └────────────┴──────────────┘

    61k requests in 15.02s, 36.2 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">4,626</span>
            <span class="am-bench-kpi__sub">69,317 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">20<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 21.1 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">40<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 59 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>4,622</b> · 2 : <b>4,631</b> req/s · spread 0.2 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.9 vCPU</b>, <b>114 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.7 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>218 MB</b> · whole server busy <b>98 %</b>, of which kernel (network, disk) <b>34 %</b> · memory used <b>1231 MB</b> of 3915 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get by id, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.61:38246/api/schema/bench/postgres/am_bench/public.customers/get-by-id/2"
    Running 15s test @ http://192.168.133.61:38246/api/schema/bench/postgres/am_bench/public.customers/get-by-id/2
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 19 ms │ 20 ms │ 35 ms │ 40 ms │ 21.13 ms │ 3.63 ms │ 59 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 3,083   │ 3,083   │ 4,767   │ 4,799   │ 4,621.54 │ 420.84 │ 3,083   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 1.73 MB │ 1.73 MB │ 2.67 MB │ 2.69 MB │ 2.59 MB  │ 236 kB │ 1.73 MB │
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
    │ 0.1        │ 14           │
    ├────────────┼──────────────┤
    │ 1          │ 18           │
    ├────────────┼──────────────┤
    │ 2.5        │ 19           │
    ├────────────┼──────────────┤
    │ 10         │ 19           │
    ├────────────┼──────────────┤
    │ 25         │ 20           │
    ├────────────┼──────────────┤
    │ 50         │ 20           │
    ├────────────┼──────────────┤
    │ 75         │ 21           │
    ├────────────┼──────────────┤
    │ 90         │ 22           │
    ├────────────┼──────────────┤
    │ 97.5       │ 35           │
    ├────────────┼──────────────┤
    │ 99         │ 40           │
    ├────────────┼──────────────┤
    │ 99.9       │ 51           │
    ├────────────┼──────────────┤
    │ 99.99      │ 56           │
    ├────────────┼──────────────┤
    │ 99.999     │ 59           │
    └────────────┴──────────────┘

    69k requests in 15.02s, 38.9 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">5,304</span>
            <span class="am-bench-kpi__sub">79,346 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">18<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 18.4 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">22<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 31 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>5,290</b> · 2 : <b>5,318</b> req/s · spread 0.5 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.0 vCPU</b>, <b>116 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.6 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>216 MB</b> · whole server busy <b>98 %</b>, of which kernel (network, disk) <b>36 %</b> · memory used <b>1561 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get by id, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.61:38246/api/schema/bench/mysql/am_bench/customers/get-by-id/2"
    Running 15s test @ http://192.168.133.61:38246/api/schema/bench/mysql/am_bench/customers/get-by-id/2
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 16 ms │ 18 ms │ 21 ms │ 22 ms │ 18.4 ms │ 1.26 ms │ 31 ms │
    └─────────┴───────┴───────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Req/Sec   │ 5,211   │ 5,211   │ 5,291   │ 5,359   │ 5,290   │ 45.96   │ 5,211   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Bytes/Sec │ 2.92 MB │ 2.92 MB │ 2.97 MB │ 3.01 MB │ 2.97 MB │ 25.5 kB │ 2.92 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 3            │
    ├────────────┼──────────────┤
    │ 0.01       │ 3            │
    ├────────────┼──────────────┤
    │ 0.1        │ 13           │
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
    │ 99.9       │ 26           │
    ├────────────┼──────────────┤
    │ 99.99      │ 29           │
    ├────────────┼──────────────┤
    │ 99.999     │ 31           │
    └────────────┴──────────────┘

    79k requests in 15.02s, 44.5 MB read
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
            <span class="am-bench-kpi__value">16,455</span>
            <span class="am-bench-kpi__sub">245,386 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">6<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 5.6 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">9<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 20 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>16,358</b> · 2 : <b>16,552</b> req/s · spread 1.2 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.6 vCPU</b>, <b>120 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>215 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>99 %</b>, of which kernel (network, disk) <b>41 %</b> · memory used <b>1074 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get by id with caching, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.61:38246/api/schema/bench/mongodb/am_bench/customers_public_cached/get-by-id/60ae2488c37cd955cc144161"
    Running 15s test @ http://192.168.133.61:38246/api/schema/bench/mongodb/am_bench/customers_public_cached/get-by-id/60ae2488c37cd955cc144161
    100 connections
    5 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼───────┤
    │ Latency │ 3 ms │ 6 ms │ 8 ms  │ 9 ms │ 5.62 ms │ 1.33 ms │ 20 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 15,855  │ 15,855  │ 16,335  │ 16,895  │ 16,358.4 │ 276.79 │ 15,854  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 9.45 MB │ 9.45 MB │ 9.74 MB │ 10.1 MB │ 9.75 MB  │ 164 kB │ 9.45 MB │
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
    │ 75         │ 6            │
    ├────────────┼──────────────┤
    │ 90         │ 7            │
    ├────────────┼──────────────┤
    │ 97.5       │ 8            │
    ├────────────┼──────────────┤
    │ 99         │ 9            │
    ├────────────┼──────────────┤
    │ 99.9       │ 11           │
    ├────────────┼──────────────┤
    │ 99.99      │ 15           │
    ├────────────┼──────────────┤
    │ 99.999     │ 18           │
    └────────────┴──────────────┘

    245k requests in 15.02s, 146 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">16,517</span>
            <span class="am-bench-kpi__sub">249,145 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">5<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 5.5 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">9<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 19 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>16,610</b> · 2 : <b>16,423</b> req/s · spread 1.1 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.6 vCPU</b>, <b>113 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>218 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>99 %</b>, of which kernel (network, disk) <b>41 %</b> · memory used <b>1243 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get by id with caching, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.61:38246/api/schema/bench/postgres/am_bench/public.customers_public_cached/get-by-id/2"
    Running 15s test @ http://192.168.133.61:38246/api/schema/bench/postgres/am_bench/public.customers_public_cached/get-by-id/2
    100 connections
    5 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼───────┤
    │ Latency │ 3 ms │ 5 ms │ 8 ms  │ 9 ms │ 5.52 ms │ 1.29 ms │ 19 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬────────┬───────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%  │ Avg       │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼────────┼───────────┼────────┼─────────┤
    │ Req/Sec   │ 16,151  │ 16,151  │ 16,607  │ 16,879 │ 16,610.41 │ 184.37 │ 16,151  │
    ├───────────┼─────────┼─────────┼─────────┼────────┼───────────┼────────┼─────────┤
    │ Bytes/Sec │ 9.09 MB │ 9.09 MB │ 9.35 MB │ 9.5 MB │ 9.35 MB   │ 105 kB │ 9.09 MB │
    └───────────┴─────────┴─────────┴─────────┴────────┴───────────┴────────┴─────────┘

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
    │ 1          │ 3            │
    ├────────────┼──────────────┤
    │ 2.5        │ 3            │
    ├────────────┼──────────────┤
    │ 10         │ 4            │
    ├────────────┼──────────────┤
    │ 25         │ 5            │
    ├────────────┼──────────────┤
    │ 50         │ 5            │
    ├────────────┼──────────────┤
    │ 75         │ 6            │
    ├────────────┼──────────────┤
    │ 90         │ 7            │
    ├────────────┼──────────────┤
    │ 97.5       │ 8            │
    ├────────────┼──────────────┤
    │ 99         │ 9            │
    ├────────────┼──────────────┤
    │ 99.9       │ 10           │
    ├────────────┼──────────────┤
    │ 99.99      │ 15           │
    ├────────────┼──────────────┤
    │ 99.999     │ 17           │
    └────────────┴──────────────┘

    249k requests in 15.02s, 140 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">16,379</span>
            <span class="am-bench-kpi__sub">250,574 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">5<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 5.5 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">9<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 21 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>16,705</b> · 2 : <b>16,053</b> req/s · spread 4 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.6 vCPU</b>, <b>116 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>216 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>41 %</b> · memory used <b>1564 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get by id with caching, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.61:38246/api/schema/bench/mysql/am_bench/customers_public_cached/get-by-id/2"
    Running 15s test @ http://192.168.133.61:38246/api/schema/bench/mysql/am_bench/customers_public_cached/get-by-id/2
    100 connections
    5 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼───────┤
    │ Latency │ 3 ms │ 5 ms │ 8 ms  │ 9 ms │ 5.49 ms │ 1.32 ms │ 21 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 16,207  │ 16,207  │ 16,671  │ 17,695  │ 16,704.8 │ 387.29 │ 16,200  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 9.13 MB │ 9.13 MB │ 9.39 MB │ 9.96 MB │ 9.4 MB   │ 218 kB │ 9.12 MB │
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
    │ 1          │ 3            │
    ├────────────┼──────────────┤
    │ 2.5        │ 3            │
    ├────────────┼──────────────┤
    │ 10         │ 4            │
    ├────────────┼──────────────┤
    │ 25         │ 5            │
    ├────────────┼──────────────┤
    │ 50         │ 5            │
    ├────────────┼──────────────┤
    │ 75         │ 6            │
    ├────────────┼──────────────┤
    │ 90         │ 7            │
    ├────────────┼──────────────┤
    │ 97.5       │ 8            │
    ├────────────┼──────────────┤
    │ 99         │ 9            │
    ├────────────┼──────────────┤
    │ 99.9       │ 12           │
    ├────────────┼──────────────┤
    │ 99.99      │ 18           │
    ├────────────┼──────────────┤
    │ 99.999     │ 21           │
    └────────────┴──────────────┘

    251k requests in 15.01s, 141 MB read
    ```

    </div>

### Get by id with caching : both tokens

With `x-am-authorization` and `x-am-user-authorization`, both checked on every request. Each answer : 278 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">12,553</span>
            <span class="am-bench-kpi__sub">186,441 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">8<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 7.5 ms</span>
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

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>12,430</b> · 2 : <b>12,675</b> req/s · spread 2 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.7 vCPU</b>, <b>118 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>215 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>34 %</b> · memory used <b>1042 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get by id with caching, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.61:38246/api/schema/bench/mongodb/am_bench/customers_cached/get-by-id/60ae2488c37cd955cc144161"
    Running 15s test @ http://192.168.133.61:38246/api/schema/bench/mongodb/am_bench/customers_cached/get-by-id/60ae2488c37cd955cc144161
    100 connections
    5 workers

    ┌─────────┬──────┬──────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 4 ms │ 8 ms │ 11 ms │ 12 ms │ 7.55 ms │ 1.77 ms │ 24 ms │
    └─────────┴──────┴──────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬────────┬─────────┬───────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%    │ 97.5%   │ Avg       │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼────────┼─────────┼───────────┼─────────┼─────────┤
    │ Req/Sec   │ 12,063  │ 12,063  │ 12,407 │ 12,647  │ 12,430.14 │ 133.66  │ 12,056  │
    ├───────────┼─────────┼─────────┼────────┼─────────┼───────────┼─────────┼─────────┤
    │ Bytes/Sec │ 7.19 MB │ 7.19 MB │ 7.4 MB │ 7.54 MB │ 7.41 MB   │ 79.6 kB │ 7.19 MB │
    └───────────┴─────────┴─────────┴────────┴─────────┴───────────┴─────────┴─────────┘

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
    │ 50         │ 8            │
    ├────────────┼──────────────┤
    │ 75         │ 9            │
    ├────────────┼──────────────┤
    │ 90         │ 10           │
    ├────────────┼──────────────┤
    │ 97.5       │ 11           │
    ├────────────┼──────────────┤
    │ 99         │ 12           │
    ├────────────┼──────────────┤
    │ 99.9       │ 14           │
    ├────────────┼──────────────┤
    │ 99.99      │ 19           │
    ├────────────┼──────────────┤
    │ 99.999     │ 23           │
    └────────────┴──────────────┘

    187k requests in 15.02s, 111 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">12,500</span>
            <span class="am-bench-kpi__sub">189,138 requests in 15 s</span>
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

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>12,610</b> · 2 : <b>12,390</b> req/s · spread 1.8 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.7 vCPU</b>, <b>113 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>218 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>34 %</b> · memory used <b>1246 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get by id with caching, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.61:38246/api/schema/bench/postgres/am_bench/public.customers_cached/get-by-id/2"
    Running 15s test @ http://192.168.133.61:38246/api/schema/bench/postgres/am_bench/public.customers_cached/get-by-id/2
    100 connections
    5 workers

    ┌─────────┬──────┬──────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 4 ms │ 7 ms │ 11 ms │ 12 ms │ 7.43 ms │ 1.72 ms │ 24 ms │
    └─────────┴──────┴──────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min    │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼────────┤
    │ Req/Sec   │ 12,263  │ 12,263  │ 12,639  │ 13,119  │ 12,610.4 │ 250.87 │ 12,260 │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼────────┤
    │ Bytes/Sec │ 6.91 MB │ 6.91 MB │ 7.11 MB │ 7.39 MB │ 7.1 MB   │ 141 kB │ 6.9 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴────────┘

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
    │ 99.999     │ 23           │
    └────────────┴──────────────┘

    189k requests in 15.02s, 106 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">12,515</span>
            <span class="am-bench-kpi__sub">189,084 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">7<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 7.4 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">12<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 23 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>12,606</b> · 2 : <b>12,423</b> req/s · spread 1.5 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.7 vCPU</b>, <b>116 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>216 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>34 %</b> · memory used <b>1565 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get by id with caching, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.61:38246/api/schema/bench/mysql/am_bench/customers_cached/get-by-id/2"
    Running 15s test @ http://192.168.133.61:38246/api/schema/bench/mysql/am_bench/customers_cached/get-by-id/2
    100 connections
    5 workers

    ┌─────────┬──────┬──────┬───────┬───────┬─────────┬────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg     │ Stdev  │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼─────────┼────────┼───────┤
    │ Latency │ 4 ms │ 7 ms │ 11 ms │ 12 ms │ 7.44 ms │ 1.7 ms │ 23 ms │
    └─────────┴──────┴──────┴───────┴───────┴─────────┴────────┴───────┘
    ┌───────────┬─────────┬─────────┬────────┬─────────┬───────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%    │ 97.5%   │ Avg       │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼────────┼─────────┼───────────┼─────────┼─────────┤
    │ Req/Sec   │ 12,407  │ 12,407  │ 12,615 │ 12,847  │ 12,606.14 │ 130     │ 12,406  │
    ├───────────┼─────────┼─────────┼────────┼─────────┼───────────┼─────────┼─────────┤
    │ Bytes/Sec │ 6.99 MB │ 6.99 MB │ 7.1 MB │ 7.23 MB │ 7.1 MB    │ 72.8 kB │ 6.98 MB │
    └───────────┴─────────┴─────────┴────────┴─────────┴───────────┴─────────┴─────────┘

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
    │ 90         │ 10           │
    ├────────────┼──────────────┤
    │ 97.5       │ 11           │
    ├────────────┼──────────────┤
    │ 99         │ 12           │
    ├────────────┼──────────────┤
    │ 99.9       │ 14           │
    ├────────────┼──────────────┤
    │ 99.99      │ 19           │
    ├────────────┼──────────────┤
    │ 99.999     │ 22           │
    └────────────┴──────────────┘

    189k requests in 15.02s, 106 MB read
    ```

    </div>

## Insert one row

`POST …/<table>/save-single-or-multiple` with one row of 9 columns in the body : the schema checks and converts it, the database writes it, and the saved row is answered. [About this API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-save-single-or-multiple-api.html).

No token : the API is public. Each answer : 277 bytes (MongoDB), status 201.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">1,735</span>
            <span class="am-bench-kpi__sub">25,621 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">58<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 58.0 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">99<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 222 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>1,708</b> · 2 : <b>1,762</b> req/s · spread 3.1 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.7 vCPU</b>, <b>123 MB</b> RSS · MongoDB <b>1.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>214 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>32 %</b> · memory used <b>1099 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · insert one row, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -m POST -b '{"customer_id":1,"first_name":"BENCH","last_name":"INSERT","phone":1123456789,"last_update":"2006-02-15T04:34:00.330Z","pincode":111111,"shipping_id":2,"dob":"2022-10-30T03:25:03.000Z","country":"India"}' -H "content-type: application/json" "http://192.168.133.61:38246/api/schema/bench/mongodb/am_bench/inserts_public/save-single-or-multiple"
    Running 15s test @ http://192.168.133.61:38246/api/schema/bench/mongodb/am_bench/inserts_public/save-single-or-multiple
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬──────────┬────────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev    │ Max    │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼──────────┼────────┤
    │ Latency │ 37 ms │ 58 ms │ 83 ms │ 99 ms │ 57.95 ms │ 12.18 ms │ 222 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴──────────┴────────┘
    ┌───────────┬────────┬────────┬─────────┬─────────┬──────────┬─────────┬────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min    │
    ├───────────┼────────┼────────┼─────────┼─────────┼──────────┼─────────┼────────┤
    │ Req/Sec   │ 1,666  │ 1,666  │ 1,685   │ 1,797   │ 1,708.07 │ 43.32   │ 1,666  │
    ├───────────┼────────┼────────┼─────────┼─────────┼──────────┼─────────┼────────┤
    │ Bytes/Sec │ 996 kB │ 996 kB │ 1.01 MB │ 1.08 MB │ 1.02 MB  │ 25.9 kB │ 996 kB │
    └───────────┴────────┴────────┴─────────┴─────────┴──────────┴─────────┴────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 9            │
    ├────────────┼──────────────┤
    │ 0.01       │ 18           │
    ├────────────┼──────────────┤
    │ 0.1        │ 24           │
    ├────────────┼──────────────┤
    │ 1          │ 33           │
    ├────────────┼──────────────┤
    │ 2.5        │ 37           │
    ├────────────┼──────────────┤
    │ 10         │ 45           │
    ├────────────┼──────────────┤
    │ 25         │ 52           │
    ├────────────┼──────────────┤
    │ 50         │ 58           │
    ├────────────┼──────────────┤
    │ 75         │ 62           │
    ├────────────┼──────────────┤
    │ 90         │ 68           │
    ├────────────┼──────────────┤
    │ 97.5       │ 83           │
    ├────────────┼──────────────┤
    │ 99         │ 99           │
    ├────────────┼──────────────┤
    │ 99.9       │ 164          │
    ├────────────┼──────────────┤
    │ 99.99      │ 192          │
    ├────────────┼──────────────┤
    │ 99.999     │ 222          │
    └────────────┴──────────────┘

    26k requests in 15.02s, 15.3 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">2,335</span>
            <span class="am-bench-kpi__sub">35,428 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">42<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 41.8 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">49<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 55 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>2,362</b> · 2 : <b>2,308</b> req/s · spread 2.3 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.7 vCPU</b>, <b>114 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.8 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>218 MB</b> · whole server busy <b>97 %</b>, of which kernel (network, disk) <b>37 %</b> · memory used <b>1232 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · insert one row, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -m POST -b '{"first_name":"BENCH","last_name":"INSERT","phone":1123456789,"last_update":"2006-02-15T04:34:00.330Z","pincode":111111,"shipping_id":2,"dob":"2022-10-30T03:25:03.000Z","country":"India"}' -H "content-type: application/json" "http://192.168.133.61:38246/api/schema/bench/postgres/am_bench/public.inserts_public/save-single-or-multiple"
    Running 15s test @ http://192.168.133.61:38246/api/schema/bench/postgres/am_bench/public.inserts_public/save-single-or-multiple
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 39 ms │ 42 ms │ 47 ms │ 49 ms │ 41.8 ms │ 2.61 ms │ 55 ms │
    └─────────┴───────┴───────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬───────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼───────┼─────────┤
    │ Req/Sec   │ 2,267   │ 2,267   │ 2,371   │ 2,409   │ 2,362.34 │ 36.92 │ 2,266   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼───────┼─────────┤
    │ Bytes/Sec │ 1.29 MB │ 1.29 MB │ 1.35 MB │ 1.37 MB │ 1.34 MB  │ 21 kB │ 1.29 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴───────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 3            │
    ├────────────┼──────────────┤
    │ 0.01       │ 4            │
    ├────────────┼──────────────┤
    │ 0.1        │ 8            │
    ├────────────┼──────────────┤
    │ 1          │ 38           │
    ├────────────┼──────────────┤
    │ 2.5        │ 39           │
    ├────────────┼──────────────┤
    │ 10         │ 40           │
    ├────────────┼──────────────┤
    │ 25         │ 41           │
    ├────────────┼──────────────┤
    │ 50         │ 42           │
    ├────────────┼──────────────┤
    │ 75         │ 43           │
    ├────────────┼──────────────┤
    │ 90         │ 44           │
    ├────────────┼──────────────┤
    │ 97.5       │ 47           │
    ├────────────┼──────────────┤
    │ 99         │ 49           │
    ├────────────┼──────────────┤
    │ 99.9       │ 53           │
    ├────────────┼──────────────┤
    │ 99.99      │ 55           │
    ├────────────┼──────────────┤
    │ 99.999     │ 55           │
    └────────────┴──────────────┘

    36k requests in 15.01s, 20.2 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">2,081</span>
            <span class="am-bench-kpi__sub">30,894 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">48<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 48.0 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">54<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 63 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>2,060</b> · 2 : <b>2,102</b> req/s · spread 2 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.6 vCPU</b>, <b>117 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.7 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>216 MB</b> · whole server busy <b>93 %</b>, of which kernel (network, disk) <b>42 %</b> · memory used <b>1558 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · insert one row, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l -m POST -b '{"first_name":"BENCH","last_name":"INSERT","phone":1123456789,"last_update":"2006-02-15T04:34:00.330Z","pincode":111111,"shipping_id":2,"dob":"2022-10-30T03:25:03.000Z","country":"India"}' -H "content-type: application/json" "http://192.168.133.61:38246/api/schema/bench/mysql/am_bench/inserts_public/save-single-or-multiple"
    Running 15s test @ http://192.168.133.61:38246/api/schema/bench/mysql/am_bench/inserts_public/save-single-or-multiple
    100 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬───────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg   │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼───────┼─────────┼───────┤
    │ Latency │ 44 ms │ 48 ms │ 53 ms │ 54 ms │ 48 ms │ 2.96 ms │ 63 ms │
    └─────────┴───────┴───────┴───────┴───────┴───────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬────────┬─────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%  │ Avg     │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼────────┼─────────┼─────────┼─────────┤
    │ Req/Sec   │ 2,032   │ 2,032   │ 2,061   │ 2,105  │ 2,060   │ 20.66   │ 2,032   │
    ├───────────┼─────────┼─────────┼─────────┼────────┼─────────┼─────────┼─────────┤
    │ Bytes/Sec │ 1.16 MB │ 1.16 MB │ 1.17 MB │ 1.2 MB │ 1.17 MB │ 11.7 kB │ 1.16 MB │
    └───────────┴─────────┴─────────┴─────────┴────────┴─────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 75

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 6            │
    ├────────────┼──────────────┤
    │ 0.01       │ 6            │
    ├────────────┼──────────────┤
    │ 0.1        │ 9            │
    ├────────────┼──────────────┤
    │ 1          │ 43           │
    ├────────────┼──────────────┤
    │ 2.5        │ 44           │
    ├────────────┼──────────────┤
    │ 10         │ 45           │
    ├────────────┼──────────────┤
    │ 25         │ 47           │
    ├────────────┼──────────────┤
    │ 50         │ 48           │
    ├────────────┼──────────────┤
    │ 75         │ 49           │
    ├────────────┼──────────────┤
    │ 90         │ 51           │
    ├────────────┼──────────────┤
    │ 97.5       │ 53           │
    ├────────────┼──────────────┤
    │ 99         │ 54           │
    ├────────────┼──────────────┤
    │ 99.9       │ 58           │
    ├────────────┼──────────────┤
    │ 99.99      │ 61           │
    ├────────────┼──────────────┤
    │ 99.999     │ 63           │
    └────────────┴──────────────┘

    31k requests in 15.02s, 17.6 MB read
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
            <span class="am-bench-kpi__value">10,790</span>
            <span class="am-bench-kpi__sub">162,138 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">9<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 8.8 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">13<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 22 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>10,810</b> · 2 : <b>10,771</b> req/s · spread 0.4 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.0 vCPU</b>, <b>116 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>315 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>25 %</b> · memory used <b>1187 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · custom API without a database, in the server (lean code) · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.61:38246/api/custom-api/bench/bench_no_db"
    Running 15s test @ http://192.168.133.61:38246/api/custom-api/bench/bench_no_db
    100 connections
    5 workers

    ┌─────────┬──────┬──────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 4 ms │ 9 ms │ 13 ms │ 13 ms │ 8.75 ms │ 2.56 ms │ 22 ms │
    └─────────┴──────┴──────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼─────────┼─────────┤
    │ Req/Sec   │ 10,607  │ 10,607  │ 10,815  │ 11,071  │ 10,809.87 │ 94.05   │ 10,603  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼─────────┼─────────┤
    │ Bytes/Sec │ 4.23 MB │ 4.23 MB │ 4.32 MB │ 4.42 MB │ 4.31 MB   │ 38.4 kB │ 4.23 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴───────────┴─────────┴─────────┘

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
    │ 2.5        │ 4            │
    ├────────────┼──────────────┤
    │ 10         │ 6            │
    ├────────────┼──────────────┤
    │ 25         │ 7            │
    ├────────────┼──────────────┤
    │ 50         │ 9            │
    ├────────────┼──────────────┤
    │ 75         │ 11           │
    ├────────────┼──────────────┤
    │ 90         │ 12           │
    ├────────────┼──────────────┤
    │ 97.5       │ 13           │
    ├────────────┼──────────────┤
    │ 99         │ 13           │
    ├────────────┼──────────────┤
    │ 99.9       │ 16           │
    ├────────────┼──────────────┤
    │ 99.99      │ 19           │
    ├────────────┼──────────────┤
    │ 99.999     │ 22           │
    └────────────┴──────────────┘

    162k requests in 15.02s, 64.7 MB read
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
            <span class="am-bench-kpi__value">9,953</span>
            <span class="am-bench-kpi__sub">149,055 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">10<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 9.6 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">16<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 25 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>9,968</b> · 2 : <b>9,938</b> req/s · spread 0.3 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.3 vCPU</b>, <b>120 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · sandboxes <b>0.6 vCPU</b>, <b>314 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>28 %</b> · memory used <b>1197 MB</b> of 3916 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · custom API without a database, in the sandbox · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 5 -l "http://192.168.133.61:38246/api/custom-api/bench/bench_sandbox_no_db"
    Running 15s test @ http://192.168.133.61:38246/api/custom-api/bench/bench_sandbox_no_db
    100 connections
    5 workers

    ┌─────────┬──────┬───────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 5 ms │ 10 ms │ 15 ms │ 16 ms │ 9.56 ms │ 2.54 ms │ 25 ms │
    └─────────┴──────┴───────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Req/Sec   │ 9,647   │ 9,647   │ 9,951   │ 10,103  │ 9,937.87 │ 126.75  │ 9,647   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Bytes/Sec │ 3.99 MB │ 3.99 MB │ 4.11 MB │ 4.17 MB │ 4.1 MB   │ 51.4 kB │ 3.98 MB │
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
    │ 0.1        │ 2            │
    ├────────────┼──────────────┤
    │ 1          │ 4            │
    ├────────────┼──────────────┤
    │ 2.5        │ 5            │
    ├────────────┼──────────────┤
    │ 10         │ 6            │
    ├────────────┼──────────────┤
    │ 25         │ 8            │
    ├────────────┼──────────────┤
    │ 50         │ 10           │
    ├────────────┼──────────────┤
    │ 75         │ 11           │
    ├────────────┼──────────────┤
    │ 90         │ 13           │
    ├────────────┼──────────────┤
    │ 97.5       │ 15           │
    ├────────────┼──────────────┤
    │ 99         │ 16           │
    ├────────────┼──────────────┤
    │ 99.9       │ 19           │
    ├────────────┼──────────────┤
    │ 99.99      │ 23           │
    ├────────────┼──────────────┤
    │ 99.999     │ 24           │
    └────────────┴──────────────┘

    149k requests in 15.02s, 61.6 MB read
    ```

    </div>

## More connections

*Get all, public* and *Get by id with caching, public* on MongoDB, one run of 15 seconds for each number of connections. More clients at once wait longer for their answer, and the server keeps answering them all.

### Get all, public, by connections

<figure class="am-bench-chart" aria-label="Get all, public, MongoDB : requests per second by connections">
    <figcaption class="am-bench-chart__head"><strong>Get all, public, MongoDB : requests per second by connections</strong></figcaption>
    <div class="am-bench-row"><span class="am-bench-row__label">10 connections<small>p50 2 ms · p99 5 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:82.1%"></span><span class="am-bench-bar__value">3,698</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">50 connections<small>p50 12 ms · p99 24 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:85.0%"></span><span class="am-bench-bar__value">3,830</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">100 connections<small>p50 25 ms · p99 67 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:83.7%"></span><span class="am-bench-bar__value">3,769</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">250 connections<small>p50 69 ms · p99 128 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:77.3%"></span><span class="am-bench-bar__value">3,483</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">500 connections<small>p50 139 ms · p99 163 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:79.4%"></span><span class="am-bench-bar__value">3,578</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">1,000 connections<small>p50 277 ms · p99 309 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:79.3%"></span><span class="am-bench-bar__value">3,572</span></span></span></div>
</figure>

| Connections | Requests / second | p50 | p99 | Max | Errors | Server busy | API Maker RSS |
|--:|--:|--:|--:|--:|--:|--:|--:|
| 10 | **3,698** | 2 ms | 5 ms | 12 ms | 0 | 97 % | 115 MB |
| 50 | **3,830** | 12 ms | 24 ms | 81 ms | 0 | 100 % | 118 MB |
| 100 | **3,769** | 25 ms | 67 ms | 206 ms | 0 | 100 % | 122 MB |
| 250 | **3,483** | 69 ms | 128 ms | 194 ms | 0 | 100 % | 133 MB |
| 500 | **3,578** | 139 ms | 163 ms | 246 ms | 0 | 100 % | 148 MB |
| 1,000 | **3,572** | 277 ms | 309 ms | 399 ms | 0 | 100 % | 182 MB |

### Get by id with caching, public, by connections

<figure class="am-bench-chart" aria-label="Get by id with caching, public, MongoDB : requests per second by connections">
    <figcaption class="am-bench-chart__head"><strong>Get by id with caching, public, MongoDB : requests per second by connections</strong></figcaption>
    <div class="am-bench-row"><span class="am-bench-row__label">10 connections<small>p50 0 ms · p99 1 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:56.2%"></span><span class="am-bench-bar__value">11,206</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">50 connections<small>p50 3 ms · p99 5 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:79.0%"></span><span class="am-bench-bar__value">15,740</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">100 connections<small>p50 6 ms · p99 9 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:82.2%"></span><span class="am-bench-bar__value">16,389</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">250 connections<small>p50 14 ms · p99 20 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:85.0%"></span><span class="am-bench-bar__value">16,938</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">500 connections<small>p50 29 ms · p99 38 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:83.3%"></span><span class="am-bench-bar__value">16,599</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">1,000 connections<small>p50 72 ms · p99 83 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:68.6%"></span><span class="am-bench-bar__value">13,672</span></span></span></div>
</figure>

| Connections | Requests / second | p50 | p99 | Max | Errors | Server busy | API Maker RSS |
|--:|--:|--:|--:|--:|--:|--:|--:|
| 10 | **11,206** | 0 ms | 1 ms | 7 ms | 0 | 90 % | 120 MB |
| 50 | **15,740** | 3 ms | 5 ms | 12 ms | 0 | 99 % | 119 MB |
| 100 | **16,389** | 6 ms | 9 ms | 21 ms | 0 | 100 % | 121 MB |
| 250 | **16,938** | 14 ms | 20 ms | 45 ms | 0 | 100 % | 131 MB |
| 500 | **16,599** | 29 ms | 38 ms | 69 ms | 0 | 100 % | 146 MB |
| 1,000 | **13,672** | 72 ms | 83 ms | 156 ms | 0 | 100 % | 174 MB |

## Questions

### How many requests per second can API Maker serve on 2 dedicated vCPUs ?

On this 4 GB server, with the database on the same machine : 3,712 requests per second for a whole table of ten rows on MongoDB (PostgreSQL 4,782 · MySQL 5,418), 4,323 for one row by its id, and 16,455 when the answer is cached in Redis. A custom API in TypeScript which reads the table answers 2,591 requests per second when API Maker runs it itself (lean code), 2,269 when it runs in the sandbox of the account.

### How much memory does API Maker use ?

The API Maker process held 99 MB at rest and 127 MB at most under load on this server, in RAM. The rest of the memory went to the databases (MongoDB, Redis, PostgreSQL or MySQL), the sandboxes which run the code of the account, and Linux itself.

### Do the two tokens slow the APIs down ?

API Maker checks both tokens (x-am-authorization and x-am-user-authorization) and the groups of the API user on every request. Get all with both tokens answered 3,564 requests per second on MongoDB (public : 3,712), 4,384 requests per second on PostgreSQL (public : 4,782), 4,939 requests per second on MySQL (public : 5,418). The checks show most where the database does no work : a cached get all answered 11,750 requests per second with both tokens against 15,152 public on MongoDB.

### What does a pre hook cost ?

A pre hook runs code of the account before the API ; a lean hook like this one runs in the server itself, with QuickJS. Get all with a row scoping pre hook answered 2,713 requests per second on MongoDB, against 3,564 for the same API without the hook. On 2 vCPUs, the API, the hook and the database share the same 2 vCPUs.

### Can I run these benchmarks myself ?

Yes : [How API Maker is benchmarked](/v4/docs/benchmarks/methodology.html) gives the dataset, the settings of every API and the exact autocannon commands.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "How many requests per second can API Maker serve on 2 dedicated vCPUs ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "On this 4 GB server, with the database on the same machine : 3,712 requests per second for a whole table of ten rows on MongoDB (PostgreSQL 4,782 · MySQL 5,418), 4,323 for one row by its id, and 16,455 when the answer is cached in Redis. A custom API in TypeScript which reads the table answers 2,591 requests per second when API Maker runs it itself (lean code), 2,269 when it runs in the sandbox of the account."
      }
    },
    {
      "@type": "Question",
      "name": "How much memory does API Maker use ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "The API Maker process held 99 MB at rest and 127 MB at most under load on this server, in RAM. The rest of the memory went to the databases (MongoDB, Redis, PostgreSQL or MySQL), the sandboxes which run the code of the account, and Linux itself."
      }
    },
    {
      "@type": "Question",
      "name": "Do the two tokens slow the APIs down ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "API Maker checks both tokens (x-am-authorization and x-am-user-authorization) and the groups of the API user on every request. Get all with both tokens answered 3,564 requests per second on MongoDB (public : 3,712), 4,384 requests per second on PostgreSQL (public : 4,782), 4,939 requests per second on MySQL (public : 5,418). The checks show most where the database does no work : a cached get all answered 11,750 requests per second with both tokens against 15,152 public on MongoDB."
      }
    },
    {
      "@type": "Question",
      "name": "What does a pre hook cost ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "A pre hook runs code of the account before the API ; a lean hook like this one runs in the server itself, with QuickJS. Get all with a row scoping pre hook answered 2,713 requests per second on MongoDB, against 3,564 for the same API without the hook. On 2 vCPUs, the API, the hook and the database share the same 2 vCPUs."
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
