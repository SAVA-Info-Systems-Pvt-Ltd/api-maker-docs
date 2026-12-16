---
title: "API Maker benchmark : 4 vCPU, 8 GB RAM (Linode shared CPU)"
description: "API Maker on 4 shared vCPUs, 8 GB (Linode) : 7,423 req/s get all, 26,444 cached, on MongoDB, PostgreSQL and MySQL, with memory and autocannon output."
keywords: API Maker benchmark, 4 vCPU, 8 GB RAM, Linode shared CPU, requests per second, autocannon, MongoDB, PostgreSQL, MySQL, REST API performance, pre hook, caching, memory usage, Rust API server
---

<nav class="am-bench-switch" aria-label="Benchmark servers"><div class="am-bench-switch__row am-bench-switch__row--shared"><span class="am-bench-switch__group">Shared CPU</span><div class="am-bench-switch__items"><a class="am-bench-switch__item" href="/v4/docs/benchmarks/linode-shared-1-vcpu-1gb.html">1 vCPU<small>1 GB · $5</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/linode-shared-2-vcpu-4gb.html">2 vCPU<small>4 GB · $24</small></a><a class="am-bench-switch__item is-current" href="/v4/docs/benchmarks/linode-shared-4-vcpu-8gb.html" aria-current="page">4 vCPU<small>8 GB · $48</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/linode-shared-8-vcpu-32gb.html">8 vCPU<small>32 GB · $192</small></a></div></div><div class="am-bench-switch__row am-bench-switch__row--dedicated"><span class="am-bench-switch__group">Dedicated CPU</span><div class="am-bench-switch__items"><a class="am-bench-switch__item" href="/v4/docs/benchmarks/linode-dedicated-2-vcpu-4gb.html">2 vCPU<small>4 GB · $36</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/linode-dedicated-4-vcpu-8gb.html">4 vCPU<small>8 GB · $72</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/linode-dedicated-8-vcpu-16gb.html">8 vCPU<small>16 GB · $144</small></a></div></div><div class="am-bench-switch__row am-bench-switch__row--compare"><span class="am-bench-switch__group">Compare</span><div class="am-bench-switch__items"><a class="am-bench-switch__item am-bench-switch__item--all" href="/v4/docs/benchmarks/summary.html">All results<small>every server side by side</small></a></div></div></nav>

<div class="am-hero am-bench-hero">
    <div class="am-hero__eyebrow"><i></i> Benchmark · Linode (Akamai Cloud) · Shared CPU · 12 October 2026</div>
    <h1 class="am-hero__title">4 vCPU, 8 GB RAM : <span>7,423 to 9,375 requests per second</span> for a whole table.</h1>
    <p class="am-hero__lead">API Maker 4.0.0 on a Linode 8 GB (g6-standard-4) : 4 shared vCPUs and 8 GB of RAM at $48 a month, its databases on the same machine. Every API was loaded for 15 seconds by autocannon from a second server, two times, on MongoDB, PostgreSQL and MySQL, public and with two tokens, while the server sampled the memory and CPU of every part each second.</p>
    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Get all · MongoDB</span>
            <span class="am-bench-kpi__value">7,423<small>req/s</small></span>
            <span class="am-bench-kpi__sub">PostgreSQL 8,395 · MySQL 9,375</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Get by id, cached</span>
            <span class="am-bench-kpi__value">26,444<small>req/s</small></span>
            <span class="am-bench-kpi__sub">answered from Redis · PostgreSQL 26,617 · MySQL 27,185</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Custom API · MongoDB</span>
            <span class="am-bench-kpi__value">5,178<small>req/s</small></span>
            <span class="am-bench-kpi__sub">TypeScript, lean : run in the server · in the sandbox 4,649</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">API Maker memory</span>
            <span class="am-bench-kpi__value">109<small>MB</small></span>
            <span class="am-bench-kpi__sub">at rest · 142 MB at most under load</span>
        </div>
    </div>
</div>

## The server

<div class="am-facts" markdown>

| | |
|---|---|
| Server | Linode (Akamai Cloud), Linode 8 GB (g6-standard-4), shared cpu, $48 / month |
| CPU | AMD EPYC 7642 48-Core Processor, 4 shared vCPUs (KVM)<br><small>KVM guest, 1 thread per core · L1d 256 KiB (4 instances) · L2 2 MiB (4 instances) · L3 64 MiB (4 instances) · BogoMIPS 4599.99</small> |
| Memory | 8 GB (7,941 MB usable), swap 8.3 GB (496 MB of Linode + 7.8 GB made by the installer) |
| Disk, region | 160 GB SSD, Mumbai, India (ap-west) |
| System | Ubuntu 24.04.4 LTS, Linux 6.8.0-134, Docker 29.9.0 |
| API Maker | 4.0.0 : release build of api_maker_be_rust 864bb64 (opt-level 3, fat LTO), installed by its installer (https://apimaker.dev/v4/install.sh), no reverse proxy |
| Settings | the defaults of the installer (lean code of the account runs in the server with QuickJS : sandbox.codeInServer), and the sandboxes kept running for the whole run (removeSandboxInactiveSinceMinutes 1440) |
| Databases | MongoDB 8.0.10 (the MongoDB of API Maker, a replica set of one member, in Docker) · Redis 7.0.5 (the Redis of API Maker, in Docker) · PostgreSQL 18.6 (official image postgres:18, max_connections 500) · MySQL 8.4.11 (official image mysql:8.4, max_connections 500) : all on the same server |
| Sandboxes | TypeScript on Node.js 24.21.0 (an image of 403 MB built by API Maker), 2 sandboxes of the account (its sandbox count), each opening up to 4 runners when it is busy (one per vCPU) |
| Load generator | Dedicated 32 GB (g6-dedicated-16) : AMD EPYC 7713 64-Core Processor, 16 dedicated vCPUs, Ubuntu 24.04.4 LTS, Node.js 24.21.0, autocannon 8.0.0 with 10 worker threads |
| Network | Private network of the same data centre, round trip 0.42 ms (ping) |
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

<figure class="am-bench-chart" aria-label="Requests per second · 4 vCPU, 8 GB RAM, shared CPU">
    <figcaption class="am-bench-chart__head"><strong>Requests per second · 4 vCPU, 8 GB RAM, shared CPU</strong><span class="am-bench-chart__legend"><span><i class="am-bench-key am-bench-key--mongodb"></i>MongoDB</span><span><i class="am-bench-key am-bench-key--postgres"></i>PostgreSQL</span><span><i class="am-bench-key am-bench-key--mysql"></i>MySQL</span></span></figcaption>
    <div class="am-bench-row"><span class="am-bench-row__label">Get all<small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:23.2%"></span><span class="am-bench-bar__value">7,423</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:26.2%"></span><span class="am-bench-bar__value">8,395</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:29.3%"></span><span class="am-bench-bar__value">9,375</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get all<small>both tokens</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:22.0%"></span><span class="am-bench-bar__value">7,021</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:24.0%"></span><span class="am-bench-bar__value">7,680</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:26.1%"></span><span class="am-bench-bar__value">8,338</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get all with caching<small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:81.7%"></span><span class="am-bench-bar__value">26,115</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:82.6%"></span><span class="am-bench-bar__value">26,420</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:80.1%"></span><span class="am-bench-bar__value">25,630</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get all with caching<small>both tokens</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:64.3%"></span><span class="am-bench-bar__value">20,550</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:62.9%"></span><span class="am-bench-bar__value">20,113</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:64.9%"></span><span class="am-bench-bar__value">20,763</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get all by stream<small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:21.0%"></span><span class="am-bench-bar__value">6,724</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:25.7%"></span><span class="am-bench-bar__value">8,226</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:26.1%"></span><span class="am-bench-bar__value">8,355</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get all by stream<small>both tokens</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:21.1%"></span><span class="am-bench-bar__value">6,737</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:23.4%"></span><span class="am-bench-bar__value">7,486</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:23.4%"></span><span class="am-bench-bar__value">7,469</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Custom API calling get all <span class="am-bench-engine am-bench-engine--quickjs" tabindex="0" aria-label="QuickJS : in the server itself. This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest." data-am-tip-title="QuickJS : in the server itself" data-am-tip="This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest.">QuickJS</span><small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:16.2%"></span><span class="am-bench-bar__value">5,178</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:17.7%"></span><span class="am-bench-bar__value">5,658</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:18.8%"></span><span class="am-bench-bar__value">6,016</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Custom API calling get all <span class="am-bench-engine am-bench-engine--quickjs" tabindex="0" aria-label="QuickJS : in the server itself. This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest." data-am-tip-title="QuickJS : in the server itself" data-am-tip="This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest.">QuickJS</span><small>both tokens</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:15.4%"></span><span class="am-bench-bar__value">4,910</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:16.1%"></span><span class="am-bench-bar__value">5,158</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:17.3%"></span><span class="am-bench-bar__value">5,536</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Custom API in the sandbox <span class="am-bench-engine am-bench-engine--sandbox" tabindex="0" aria-label="Sandbox : a container of the account. This code runs in the sandbox of the account, a container with Node.js 24 : the request goes from API Maker to a runner of the sandbox and back. Code which needs more than lean code (a package, the time of the machine, g.shared) runs here." data-am-tip-title="Sandbox : a container of the account" data-am-tip="This code runs in the sandbox of the account, a container with Node.js 24 : the request goes from API Maker to a runner of the sandbox and back. Code which needs more than lean code (a package, the time of the machine, g.shared) runs here.">Sandbox</span><small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:14.5%"></span><span class="am-bench-bar__value">4,649</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:16.0%"></span><span class="am-bench-bar__value">5,126</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:17.2%"></span><span class="am-bench-bar__value">5,486</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get all with a pre hook <span class="am-bench-engine am-bench-engine--quickjs" tabindex="0" aria-label="QuickJS : in the server itself. This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest." data-am-tip-title="QuickJS : in the server itself" data-am-tip="This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest.">QuickJS</span><small>both tokens</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:16.7%"></span><span class="am-bench-bar__value">5,327</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:19.2%"></span><span class="am-bench-bar__value">6,151</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:21.2%"></span><span class="am-bench-bar__value">6,768</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get by id<small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:25.3%"></span><span class="am-bench-bar__value">8,076</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:29.5%"></span><span class="am-bench-bar__value">9,446</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:30.9%"></span><span class="am-bench-bar__value">9,893</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get by id<small>both tokens</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:23.5%"></span><span class="am-bench-bar__value">7,513</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:25.7%"></span><span class="am-bench-bar__value">8,233</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:27.8%"></span><span class="am-bench-bar__value">8,892</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get by id with caching<small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:82.7%"></span><span class="am-bench-bar__value">26,444</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:83.2%"></span><span class="am-bench-bar__value">26,617</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:85.0%"></span><span class="am-bench-bar__value">27,185</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get by id with caching<small>both tokens</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:65.3%"></span><span class="am-bench-bar__value">20,887</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:66.4%"></span><span class="am-bench-bar__value">21,238</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:70.9%"></span><span class="am-bench-bar__value">22,684</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Insert one row<small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:10.0%"></span><span class="am-bench-bar__value">3,198</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:12.4%"></span><span class="am-bench-bar__value">3,969</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:9.9%"></span><span class="am-bench-bar__value">3,181</span></span></span></div>
</figure>

| API | Access | MongoDB | PostgreSQL | MySQL |
|---|---|--:|--:|--:|
| [Get all](#get-all) | Public | **7,423** <small>p99 28 ms</small> | **8,395** <small>p99 14 ms</small> | **9,375** <small>p99 12 ms</small> |
| [Get all](#get-all) | Both tokens | **7,021** <small>p99 28 ms</small> | **7,680** <small>p99 15 ms</small> | **8,338** <small>p99 17 ms</small> |
| [Get all with caching](#get-all-with-caching) | Public | **26,115** <small>p99 5 ms</small> | **26,420** <small>p99 5 ms</small> | **25,630** <small>p99 6 ms</small> |
| [Get all with caching](#get-all-with-caching) | Both tokens | **20,550** <small>p99 7 ms</small> | **20,113** <small>p99 8 ms</small> | **20,763** <small>p99 7 ms</small> |
| [Get all by stream](#get-all-by-stream) | Public | **6,724** <small>p99 33 ms</small> | **8,226** <small>p99 14 ms</small> | **8,355** <small>p99 14 ms</small> |
| [Get all by stream](#get-all-by-stream) | Both tokens | **6,737** <small>p99 29 ms</small> | **7,486** <small>p99 15 ms</small> | **7,469** <small>p99 15 ms</small> |
| [Custom API calling get all](#custom-api-calling-get-all) <span class="am-bench-engine am-bench-engine--quickjs" tabindex="0" aria-label="QuickJS : in the server itself. This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest." data-am-tip-title="QuickJS : in the server itself" data-am-tip="This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest.">QuickJS</span> | Public | **5,178** <small>p99 34 ms</small> | **5,658** <small>p99 20 ms</small> | **6,016** <small>p99 19 ms</small> |
| [Custom API calling get all](#custom-api-calling-get-all) <span class="am-bench-engine am-bench-engine--quickjs" tabindex="0" aria-label="QuickJS : in the server itself. This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest." data-am-tip-title="QuickJS : in the server itself" data-am-tip="This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest.">QuickJS</span> | Both tokens | **4,910** <small>p99 34 ms</small> | **5,158** <small>p99 22 ms</small> | **5,536** <small>p99 20 ms</small> |
| [Custom API in the sandbox](#custom-api-in-the-sandbox) <span class="am-bench-engine am-bench-engine--sandbox" tabindex="0" aria-label="Sandbox : a container of the account. This code runs in the sandbox of the account, a container with Node.js 24 : the request goes from API Maker to a runner of the sandbox and back. Code which needs more than lean code (a package, the time of the machine, g.shared) runs here." data-am-tip-title="Sandbox : a container of the account" data-am-tip="This code runs in the sandbox of the account, a container with Node.js 24 : the request goes from API Maker to a runner of the sandbox and back. Code which needs more than lean code (a package, the time of the machine, g.shared) runs here.">Sandbox</span> | Public | **4,649** <small>p99 42 ms</small> | **5,126** <small>p99 35 ms</small> | **5,486** <small>p99 33 ms</small> |
| [Get all with a pre hook](#get-all-with-a-pre-hook) <span class="am-bench-engine am-bench-engine--quickjs" tabindex="0" aria-label="QuickJS : in the server itself. This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest." data-am-tip-title="QuickJS : in the server itself" data-am-tip="This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest.">QuickJS</span> | Both tokens | **5,327** <small>p99 34 ms</small> | **6,151** <small>p99 18 ms</small> | **6,768** <small>p99 17 ms</small> |
| [Get by id](#get-by-id) | Public | **8,076** <small>p99 26 ms</small> | **9,446** <small>p99 12 ms</small> | **9,893** <small>p99 11 ms</small> |
| [Get by id](#get-by-id) | Both tokens | **7,513** <small>p99 23 ms</small> | **8,233** <small>p99 17 ms</small> | **8,892** <small>p99 13 ms</small> |
| [Get by id with caching](#get-by-id-with-caching) | Public | **26,444** <small>p99 5 ms</small> | **26,617** <small>p99 5 ms</small> | **27,185** <small>p99 5 ms</small> |
| [Get by id with caching](#get-by-id-with-caching) | Both tokens | **20,887** <small>p99 7 ms</small> | **21,238** <small>p99 7 ms</small> | **22,684** <small>p99 6 ms</small> |
| [Insert one row](#insert-one-row) | Public | **3,198** <small>p99 63 ms</small> | **3,969** <small>p99 28 ms</small> | **3,181** <small>p99 35 ms</small> |
| [Custom API without a database](#custom-api-without-a-database) | Public | **26,046** <small>p99 6 ms</small> | | |
| [Custom API without a database, in the sandbox](#custom-api-without-a-database) | Public | **17,702** <small>p99 10 ms</small> | | |

<span class="am-pill am-pill--green">0 errors</span> Every one of the **19,370,117 requests** of these runs was answered with status 200 or 201 : no error, no timeout.

## Memory

What each part of the server held, in MB : at rest (the 60 seconds after API Maker and its sandboxes started, before any request) and under load. The bars show the second the whole server held the most memory while its database was loaded, out of the 7,941 MB of the server ; the table gives the most each part held on its own. API Maker is the resident memory of its process ; a container is counted the way `docker stats` counts it.


<div class="am-bench-stack-legend"><span><i class="am-bench-stack__seg--am"></i>API Maker</span><span><i class="am-bench-stack__seg--mongo"></i>MongoDB of API Maker</span><span><i class="am-bench-stack__seg--redis"></i>Redis</span><span><i class="am-bench-stack__seg--data"></i>PostgreSQL / MySQL</span><span><i class="am-bench-stack__seg--sandbox"></i>Sandboxes</span><span><i class="am-bench-stack__seg--os"></i>Linux, Docker, the rest</span><span><i class="am-bench-stack__seg--free"></i>Available</span></div>

<div class="am-bench-mem"><span class="am-bench-mem__name">MongoDB</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">at rest</span><div class="am-bench-stack" role="img" aria-label="MongoDB : 872 MB of 7941 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:1.4%" title="API Maker : 109 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:1.6%" title="MongoDB of API Maker : 125 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.0%" title="Redis : 3 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:0.7%" title="Sandboxes : 55 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:7.3%" title="Linux, Docker, the rest : 581 MB"></span></div><span class="am-bench-mem__when">under load</span><div class="am-bench-stack" role="img" aria-label="MongoDB : 1593 MB of 7941 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:1.7%" title="API Maker : 134 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:3.6%" title="MongoDB of API Maker : 284 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.0%" title="Redis : 3 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:7.3%" title="Sandboxes : 582 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:7.4%" title="Linux, Docker, the rest : 591 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">PostgreSQL</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">at rest</span><div class="am-bench-stack" role="img" aria-label="PostgreSQL : 1081 MB of 7941 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:1.3%" title="API Maker : 103 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:3.5%" title="MongoDB of API Maker : 276 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.0%" title="Redis : 3 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--data" style="width:0.5%" title="PostgreSQL : 38 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:0.7%" title="Sandboxes : 55 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:7.6%" title="Linux, Docker, the rest : 606 MB"></span></div><span class="am-bench-mem__when">under load</span><div class="am-bench-stack" role="img" aria-label="PostgreSQL : 1761 MB of 7941 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:1.5%" title="API Maker : 122 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:3.5%" title="MongoDB of API Maker : 276 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.0%" title="Redis : 3 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--data" style="width:2.7%" title="PostgreSQL : 211 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:6.8%" title="Sandboxes : 543 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:7.6%" title="Linux, Docker, the rest : 606 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">MySQL</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">at rest</span><div class="am-bench-stack" role="img" aria-label="MySQL : 1462 MB of 7941 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:1.3%" title="API Maker : 107 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:3.5%" title="MongoDB of API Maker : 275 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.0%" title="Redis : 3 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--data" style="width:5.3%" title="MySQL : 421 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:0.7%" title="Sandboxes : 55 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:7.6%" title="Linux, Docker, the rest : 601 MB"></span></div><span class="am-bench-mem__when">under load</span><div class="am-bench-stack" role="img" aria-label="MySQL : 2048 MB of 7941 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:1.7%" title="API Maker : 136 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:3.5%" title="MongoDB of API Maker : 276 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.0%" title="Redis : 3 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--data" style="width:6.4%" title="MySQL : 506 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:6.5%" title="Sandboxes : 518 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:7.7%" title="Linux, Docker, the rest : 609 MB"></span></div></div></div>

| Part | MongoDB<br><small>at rest → under load</small> | PostgreSQL<br><small>at rest → under load</small> | MySQL<br><small>at rest → under load</small> |
|---|--:|--:|--:|
| **API Maker** (process), in RAM | 109 → **135** | 103 → **135** | 107 → **142** |
| … and in swap | 0 → **0** | 0 → **0** | 0 → **0** |
| MongoDB of API Maker, in RAM | 125 → **290** | 276 → **276** | 275 → **276** |
| … and in swap | 0 → **0** | 0 → **0** | 0 → **0** |
| Redis, in RAM | 3 → **4** | 3 → **4** | 3 → **4** |
| Database under test, in RAM | MongoDB above | 38 → **211** | 421 → **507** |
| … and in swap | MongoDB above | 0 → **0** | 0 → **0** |
| Sandboxes (2 containers), in RAM | 55 → **602** | 55 → **545** | 55 → **520** |
| … and in swap | 0 → **0** | 0 → **0** | 0 → **0** |
| **Whole server**, RAM used | 872 → **1593** | 1081 → **1761** | 1462 → **2048** |
| Swap used | 0 → **0** | 0 → **0** | 0 → **0** |

## CPU

On 4 vCPUs, API Maker, the database and the sandboxes share the same 4 vCPUs : every request costs the work of all of them. During *get all, public*, the CPU was split this way (average of the 15 seconds, in vCPUs : 4.0 is the whole server ; a process counts its own kernel time) :

| | MongoDB | PostgreSQL | MySQL |
|---|--:|--:|--:|
| API Maker | 1.6 vCPU | 1.9 vCPU | 2.0 vCPU |
| The database | 1.8 vCPU | 1.0 vCPU | 0.9 vCPU |
| MongoDB of API Maker (when it is not the one tested) | – | 0.0 vCPU | 0.0 vCPU |
| Sandboxes (idle : no code runs in get all) | 0.0 vCPU | 0.0 vCPU | 0.0 vCPU |
| Whole server busy (of its 4 vCPUs) | 99 % | 90 % | 91 % |
| … of which kernel time (network, disk), counted in the lines above too | 31 % | 35 % | 36 % |

Steal time (CPU the hypervisor gave to other servers) was 0 % on average, 0 % at most. The load generator, sampled the same way, was never more than 21 % busy over its 16 cores : it was never the limit.

## Get all

The schema API of a table answers all its rows : `GET /api/schema/<user>/<instance>/<database>/<table>`. Every request reads the ten rows from the database, converts them with the schema of the table and sends them as JSON. [About this API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-get-all-api.html).

### Get all : public

No token : the API is public. Each answer : 2,418 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">7,423</span>
            <span class="am-bench-kpi__sub">119,615 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">11<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 12.0 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">28<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 68 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>7,974</b> · 2 : <b>6,873</b> req/s · spread 14.8 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.6 vCPU</b>, <b>123 MB</b> RSS · MongoDB <b>1.8 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>55 MB</b> · whole server busy <b>99 %</b>, of which kernel (network, disk) <b>31 %</b> · memory used <b>902 MB</b> of 7942 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get all, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.150:38246/api/schema/bench/mongodb/am_bench/customers_public"
    Running 15s test @ http://192.168.133.150:38246/api/schema/bench/mongodb/am_bench/customers_public
    100 connections
    10 workers

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 5 ms │ 11 ms │ 23 ms │ 28 ms │ 12.04 ms │ 4.76 ms │ 68 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 7,259   │ 7,259   │ 7,907   │ 8,847   │ 7,973.87 │ 547.28 │ 7,258   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 19.9 MB │ 19.9 MB │ 21.6 MB │ 24.2 MB │ 21.8 MB  │ 1.5 MB │ 19.9 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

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
    │ 10         │ 7            │
    ├────────────┼──────────────┤
    │ 25         │ 9            │
    ├────────────┼──────────────┤
    │ 50         │ 11           │
    ├────────────┼──────────────┤
    │ 75         │ 14           │
    ├────────────┼──────────────┤
    │ 90         │ 17           │
    ├────────────┼──────────────┤
    │ 97.5       │ 23           │
    ├────────────┼──────────────┤
    │ 99         │ 28           │
    ├────────────┼──────────────┤
    │ 99.9       │ 44           │
    ├────────────┼──────────────┤
    │ 99.99      │ 55           │
    ├────────────┼──────────────┤
    │ 99.999     │ 66           │
    └────────────┴──────────────┘

    120k requests in 15.02s, 327 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">8,395</span>
            <span class="am-bench-kpi__sub">127,345 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">11<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 11.3 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">14<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 20 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>8,489</b> · 2 : <b>8,300</b> req/s · spread 2.3 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.9 vCPU</b>, <b>115 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>1.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>55 MB</b> · whole server busy <b>90 %</b>, of which kernel (network, disk) <b>35 %</b> · memory used <b>1093 MB</b> of 7942 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get all, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.150:38246/api/schema/bench/postgres/am_bench/public.customers_public"
    Running 15s test @ http://192.168.133.150:38246/api/schema/bench/postgres/am_bench/public.customers_public
    100 connections
    10 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 10 ms │ 11 ms │ 13 ms │ 14 ms │ 11.28 ms │ 1.02 ms │ 20 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 8,279   │ 8,279   │ 8,471   │ 8,815   │ 8,489.34 │ 135.82 │ 8,276   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 20.1 MB │ 20.1 MB │ 20.5 MB │ 21.4 MB │ 20.6 MB  │ 330 kB │ 20.1 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 1            │
    ├────────────┼──────────────┤
    │ 1          │ 9            │
    ├────────────┼──────────────┤
    │ 2.5        │ 10           │
    ├────────────┼──────────────┤
    │ 10         │ 10           │
    ├────────────┼──────────────┤
    │ 25         │ 11           │
    ├────────────┼──────────────┤
    │ 50         │ 11           │
    ├────────────┼──────────────┤
    │ 75         │ 12           │
    ├────────────┼──────────────┤
    │ 90         │ 12           │
    ├────────────┼──────────────┤
    │ 97.5       │ 13           │
    ├────────────┼──────────────┤
    │ 99         │ 14           │
    ├────────────┼──────────────┤
    │ 99.9       │ 15           │
    ├────────────┼──────────────┤
    │ 99.99      │ 19           │
    ├────────────┼──────────────┤
    │ 99.999     │ 20           │
    └────────────┴──────────────┘

    127k requests in 15.02s, 309 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">9,375</span>
            <span class="am-bench-kpi__sub">140,877 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">10<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 10.2 ms</span>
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

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>9,393</b> · 2 : <b>9,358</b> req/s · spread 0.4 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.0 vCPU</b>, <b>117 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.9 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>55 MB</b> · whole server busy <b>91 %</b>, of which kernel (network, disk) <b>36 %</b> · memory used <b>1472 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get all, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.150:38246/api/schema/bench/mysql/am_bench/customers_public"
    Running 15s test @ http://192.168.133.150:38246/api/schema/bench/mysql/am_bench/customers_public
    100 connections
    10 workers

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 9 ms │ 10 ms │ 12 ms │ 12 ms │ 10.15 ms │ 0.93 ms │ 23 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Req/Sec   │ 9,223   │ 9,223   │ 9,407   │ 9,615   │ 9,392.8 │ 85.71  │ 9,218   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Bytes/Sec │ 22.3 MB │ 22.3 MB │ 22.8 MB │ 23.3 MB │ 22.8 MB │ 209 kB │ 22.3 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 1            │
    ├────────────┼──────────────┤
    │ 1          │ 9            │
    ├────────────┼──────────────┤
    │ 2.5        │ 9            │
    ├────────────┼──────────────┤
    │ 10         │ 9            │
    ├────────────┼──────────────┤
    │ 25         │ 10           │
    ├────────────┼──────────────┤
    │ 50         │ 10           │
    ├────────────┼──────────────┤
    │ 75         │ 11           │
    ├────────────┼──────────────┤
    │ 90         │ 11           │
    ├────────────┼──────────────┤
    │ 97.5       │ 12           │
    ├────────────┼──────────────┤
    │ 99         │ 12           │
    ├────────────┼──────────────┤
    │ 99.9       │ 14           │
    ├────────────┼──────────────┤
    │ 99.99      │ 19           │
    ├────────────┼──────────────┤
    │ 99.999     │ 22           │
    └────────────┴──────────────┘

    141k requests in 15.02s, 341 MB read
    ```

    </div>

### Get all : both tokens

With `x-am-authorization` and `x-am-user-authorization`, both checked on every request. Each answer : 2,418 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">7,021</span>
            <span class="am-bench-kpi__sub">102,801 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">14<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 14.1 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">28<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 66 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>7,187</b> · 2 : <b>6,854</b> req/s · spread 4.7 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.9 vCPU</b>, <b>131 MB</b> RSS · MongoDB <b>1.5 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>582 MB</b> · whole server busy <b>99 %</b>, of which kernel (network, disk) <b>29 %</b> · memory used <b>1576 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get all, both tokens · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.150:38246/api/schema/bench/mongodb/am_bench/customers"
    Running 15s test @ http://192.168.133.150:38246/api/schema/bench/mongodb/am_bench/customers
    100 connections
    10 workers

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 6 ms │ 14 ms │ 25 ms │ 28 ms │ 14.09 ms │ 4.74 ms │ 66 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Req/Sec   │ 6,679   │ 6,679   │ 6,895   │ 7,035   │ 6,854   │ 126.08 │ 6,676   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Bytes/Sec │ 18.3 MB │ 18.3 MB │ 18.9 MB │ 19.3 MB │ 18.7 MB │ 346 kB │ 18.3 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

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
    │ 2.5        │ 6            │
    ├────────────┼──────────────┤
    │ 10         │ 9            │
    ├────────────┼──────────────┤
    │ 25         │ 11           │
    ├────────────┼──────────────┤
    │ 50         │ 14           │
    ├────────────┼──────────────┤
    │ 75         │ 17           │
    ├────────────┼──────────────┤
    │ 90         │ 20           │
    ├────────────┼──────────────┤
    │ 97.5       │ 25           │
    ├────────────┼──────────────┤
    │ 99         │ 28           │
    ├────────────┼──────────────┤
    │ 99.9       │ 41           │
    ├────────────┼──────────────┤
    │ 99.99      │ 53           │
    ├────────────┼──────────────┤
    │ 99.999     │ 64           │
    └────────────┴──────────────┘

    103k requests in 15.01s, 281 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">7,680</span>
            <span class="am-bench-kpi__sub">117,913 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">12<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 12.2 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">15<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 24 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>7,862</b> · 2 : <b>7,498</b> req/s · spread 4.7 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.1 vCPU</b>, <b>117 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.9 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>55 MB</b> · whole server busy <b>91 %</b>, of which kernel (network, disk) <b>33 %</b> · memory used <b>1097 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get all, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.150:38246/api/schema/bench/postgres/am_bench/public.customers"
    Running 15s test @ http://192.168.133.150:38246/api/schema/bench/postgres/am_bench/public.customers
    100 connections
    10 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 11 ms │ 12 ms │ 14 ms │ 15 ms │ 12.22 ms │ 1.08 ms │ 24 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 7,575   │ 7,575   │ 7,915   │ 8,043   │ 7,861.47 │ 155.08 │ 7,572   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 18.4 MB │ 18.4 MB │ 19.2 MB │ 19.5 MB │ 19.1 MB  │ 375 kB │ 18.4 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 1            │
    ├────────────┼──────────────┤
    │ 1          │ 10           │
    ├────────────┼──────────────┤
    │ 2.5        │ 11           │
    ├────────────┼──────────────┤
    │ 10         │ 11           │
    ├────────────┼──────────────┤
    │ 25         │ 12           │
    ├────────────┼──────────────┤
    │ 50         │ 12           │
    ├────────────┼──────────────┤
    │ 75         │ 13           │
    ├────────────┼──────────────┤
    │ 90         │ 13           │
    ├────────────┼──────────────┤
    │ 97.5       │ 14           │
    ├────────────┼──────────────┤
    │ 99         │ 15           │
    ├────────────┼──────────────┤
    │ 99.9       │ 16           │
    ├────────────┼──────────────┤
    │ 99.99      │ 21           │
    ├────────────┼──────────────┤
    │ 99.999     │ 22           │
    └────────────┴──────────────┘

    118k requests in 15.02s, 286 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">8,338</span>
            <span class="am-bench-kpi__sub">122,715 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">12<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 11.7 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">17<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 25 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>8,181</b> · 2 : <b>8,494</b> req/s · spread 3.8 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.2 vCPU</b>, <b>121 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.8 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>55 MB</b> · whole server busy <b>93 %</b>, of which kernel (network, disk) <b>34 %</b> · memory used <b>1480 MB</b> of 7942 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get all, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.150:38246/api/schema/bench/mysql/am_bench/customers"
    Running 15s test @ http://192.168.133.150:38246/api/schema/bench/mysql/am_bench/customers
    100 connections
    10 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 10 ms │ 12 ms │ 15 ms │ 17 ms │ 11.73 ms │ 1.34 ms │ 25 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬───────┬───────┬─────────┬─────────┬──────────┬────────┬───────┐
    │ Stat      │ 1%    │ 2.5%  │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min   │
    ├───────────┼───────┼───────┼─────────┼─────────┼──────────┼────────┼───────┤
    │ Req/Sec   │ 7,431 │ 7,431 │ 8,223   │ 8,551   │ 8,181.07 │ 269.14 │ 7,431 │
    ├───────────┼───────┼───────┼─────────┼─────────┼──────────┼────────┼───────┤
    │ Bytes/Sec │ 18 MB │ 18 MB │ 19.9 MB │ 20.7 MB │ 19.8 MB  │ 653 kB │ 18 MB │
    └───────────┴───────┴───────┴─────────┴─────────┴──────────┴────────┴───────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 2            │
    ├────────────┼──────────────┤
    │ 1          │ 10           │
    ├────────────┼──────────────┤
    │ 2.5        │ 10           │
    ├────────────┼──────────────┤
    │ 10         │ 11           │
    ├────────────┼──────────────┤
    │ 25         │ 11           │
    ├────────────┼──────────────┤
    │ 50         │ 12           │
    ├────────────┼──────────────┤
    │ 75         │ 12           │
    ├────────────┼──────────────┤
    │ 90         │ 13           │
    ├────────────┼──────────────┤
    │ 97.5       │ 15           │
    ├────────────┼──────────────┤
    │ 99         │ 17           │
    ├────────────┼──────────────┤
    │ 99.9       │ 21           │
    ├────────────┼──────────────┤
    │ 99.99      │ 24           │
    ├────────────┼──────────────┤
    │ 99.999     │ 25           │
    └────────────┴──────────────┘

    123k requests in 15.01s, 297 MB read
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
            <span class="am-bench-kpi__value">26,115</span>
            <span class="am-bench-kpi__sub">399,054 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">3<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 3.3 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">5<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 17 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>26,609</b> · 2 : <b>25,621</b> req/s · spread 3.8 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.4 vCPU</b>, <b>123 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>55 MB</b> · Redis <b>0.2 vCPU</b> · whole server busy <b>96 %</b>, of which kernel (network, disk) <b>31 %</b> · memory used <b>905 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get all with caching, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.150:38246/api/schema/bench/mongodb/am_bench/customers_public_cached"
    Running 15s test @ http://192.168.133.150:38246/api/schema/bench/mongodb/am_bench/customers_public_cached
    100 connections
    10 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼───────┤
    │ Latency │ 2 ms │ 3 ms │ 5 ms  │ 5 ms │ 3.26 ms │ 0.86 ms │ 17 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼─────────┼─────────┤
    │ Req/Sec   │ 25,871  │ 25,871  │ 26,719  │ 27,519  │ 26,608.54 │ 467.76  │ 25,856  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼─────────┼─────────┤
    │ Bytes/Sec │ 70.8 MB │ 70.8 MB │ 73.1 MB │ 75.3 MB │ 72.8 MB   │ 1.29 MB │ 70.8 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴───────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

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
    │ 10         │ 2            │
    ├────────────┼──────────────┤
    │ 25         │ 3            │
    ├────────────┼──────────────┤
    │ 50         │ 3            │
    ├────────────┼──────────────┤
    │ 75         │ 4            │
    ├────────────┼──────────────┤
    │ 90         │ 4            │
    ├────────────┼──────────────┤
    │ 97.5       │ 5            │
    ├────────────┼──────────────┤
    │ 99         │ 5            │
    ├────────────┼──────────────┤
    │ 99.9       │ 7            │
    ├────────────┼──────────────┤
    │ 99.99      │ 12           │
    ├────────────┼──────────────┤
    │ 99.999     │ 16           │
    └────────────┴──────────────┘

    399k requests in 15.01s, 1.09 GB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">26,420</span>
            <span class="am-bench-kpi__sub">415,119 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">3<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 3.1 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">5<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 14 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>27,674</b> · 2 : <b>25,166</b> req/s · spread 9.5 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.3 vCPU</b>, <b>116 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>55 MB</b> · Redis <b>0.2 vCPU</b> · whole server busy <b>95 %</b>, of which kernel (network, disk) <b>32 %</b> · memory used <b>1087 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get all with caching, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.150:38246/api/schema/bench/postgres/am_bench/public.customers_public_cached"
    Running 15s test @ http://192.168.133.150:38246/api/schema/bench/postgres/am_bench/public.customers_public_cached
    100 connections
    10 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼───────┤
    │ Latency │ 2 ms │ 3 ms │ 5 ms  │ 5 ms │ 3.12 ms │ 0.84 ms │ 14 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬────────┬─────────┬───────────┬──────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%    │ 97.5%   │ Avg       │ Stdev    │ Min     │
    ├───────────┼─────────┼─────────┼────────┼─────────┼───────────┼──────────┼─────────┤
    │ Req/Sec   │ 26,431  │ 26,431  │ 27,183 │ 29,935  │ 27,674.14 │ 1,244.91 │ 26,420  │
    ├───────────┼─────────┼─────────┼────────┼─────────┼───────────┼──────────┼─────────┤
    │ Bytes/Sec │ 64.1 MB │ 64.1 MB │ 66 MB  │ 72.6 MB │ 67.1 MB   │ 3.02 MB  │ 64.1 MB │
    └───────────┴─────────┴─────────┴────────┴─────────┴───────────┴──────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 0            │
    ├────────────┼──────────────┤
    │ 0.1        │ 1            │
    ├────────────┼──────────────┤
    │ 1          │ 1            │
    ├────────────┼──────────────┤
    │ 2.5        │ 2            │
    ├────────────┼──────────────┤
    │ 10         │ 2            │
    ├────────────┼──────────────┤
    │ 25         │ 3            │
    ├────────────┼──────────────┤
    │ 50         │ 3            │
    ├────────────┼──────────────┤
    │ 75         │ 4            │
    ├────────────┼──────────────┤
    │ 90         │ 4            │
    ├────────────┼──────────────┤
    │ 97.5       │ 5            │
    ├────────────┼──────────────┤
    │ 99         │ 5            │
    ├────────────┼──────────────┤
    │ 99.9       │ 6            │
    ├────────────┼──────────────┤
    │ 99.99      │ 11           │
    ├────────────┼──────────────┤
    │ 99.999     │ 13           │
    └────────────┴──────────────┘

    415k requests in 15.01s, 1.01 GB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">25,630</span>
            <span class="am-bench-kpi__sub">382,667 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">3<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 3.4 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">6<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 19 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>25,749</b> · 2 : <b>25,511</b> req/s · spread 0.9 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.4 vCPU</b>, <b>129 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>518 MB</b> · Redis <b>0.2 vCPU</b> · whole server busy <b>95 %</b>, of which kernel (network, disk) <b>29 %</b> · memory used <b>2038 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get all with caching, public · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.150:38246/api/schema/bench/mysql/am_bench/customers_public_cached"
    Running 15s test @ http://192.168.133.150:38246/api/schema/bench/mysql/am_bench/customers_public_cached
    100 connections
    10 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev  │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼────────┼───────┤
    │ Latency │ 2 ms │ 3 ms │ 5 ms  │ 6 ms │ 3.42 ms │ 0.9 ms │ 19 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼─────────┼─────────┤
    │ Req/Sec   │ 24,463  │ 24,463  │ 25,247  │ 27,663  │ 25,510.94 │ 908.48  │ 24,452  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼─────────┼─────────┤
    │ Bytes/Sec │ 59.3 MB │ 59.3 MB │ 61.2 MB │ 67.1 MB │ 61.9 MB   │ 2.21 MB │ 59.3 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴───────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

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
    │ 10         │ 2            │
    ├────────────┼──────────────┤
    │ 25         │ 3            │
    ├────────────┼──────────────┤
    │ 50         │ 3            │
    ├────────────┼──────────────┤
    │ 75         │ 4            │
    ├────────────┼──────────────┤
    │ 90         │ 4            │
    ├────────────┼──────────────┤
    │ 97.5       │ 5            │
    ├────────────┼──────────────┤
    │ 99         │ 6            │
    ├────────────┼──────────────┤
    │ 99.9       │ 7            │
    ├────────────┼──────────────┤
    │ 99.99      │ 13           │
    ├────────────┼──────────────┤
    │ 99.999     │ 15           │
    └────────────┴──────────────┘

    383k requests in 15.01s, 928 MB read
    ```

    </div>

### Get all with caching : both tokens

With `x-am-authorization` and `x-am-user-authorization`, both checked on every request. Each answer : 2,418 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">20,550</span>
            <span class="am-bench-kpi__sub">304,157 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">4<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 4.4 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">7<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 20 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>20,277</b> · 2 : <b>20,823</b> req/s · spread 2.7 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.5 vCPU</b>, <b>121 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>55 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>98 %</b>, of which kernel (network, disk) <b>27 %</b> · memory used <b>897 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get all with caching, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.150:38246/api/schema/bench/mongodb/am_bench/customers_cached"
    Running 15s test @ http://192.168.133.150:38246/api/schema/bench/mongodb/am_bench/customers_cached
    100 connections
    10 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼───────┤
    │ Latency │ 2 ms │ 4 ms │ 7 ms  │ 7 ms │ 4.43 ms │ 1.09 ms │ 20 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 19,647  │ 19,647  │ 20,287  │ 21,135  │ 20,276.8 │ 352.55 │ 19,642  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 53.8 MB │ 53.8 MB │ 55.5 MB │ 57.9 MB │ 55.5 MB  │ 970 kB │ 53.8 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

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
    │ 99.9       │ 8            │
    ├────────────┼──────────────┤
    │ 99.99      │ 13           │
    ├────────────┼──────────────┤
    │ 99.999     │ 17           │
    └────────────┴──────────────┘

    304k requests in 15.02s, 832 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">20,113</span>
            <span class="am-bench-kpi__sub">305,142 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">4<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 4.4 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">8<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 18 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>20,341</b> · 2 : <b>19,885</b> req/s · spread 2.3 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.5 vCPU</b>, <b>116 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>55 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>97 %</b>, of which kernel (network, disk) <b>26 %</b> · memory used <b>1087 MB</b> of 7942 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get all with caching, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.150:38246/api/schema/bench/postgres/am_bench/public.customers_cached"
    Running 15s test @ http://192.168.133.150:38246/api/schema/bench/postgres/am_bench/public.customers_cached
    100 connections
    10 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev  │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼────────┼───────┤
    │ Latency │ 2 ms │ 4 ms │ 7 ms  │ 8 ms │ 4.42 ms │ 1.2 ms │ 18 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬──────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev    │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼──────────┼─────────┤
    │ Req/Sec   │ 16,623  │ 16,623  │ 20,351  │ 21,871  │ 20,340.8 │ 1,196.44 │ 16,617  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼──────────┼─────────┤
    │ Bytes/Sec │ 40.3 MB │ 40.3 MB │ 49.4 MB │ 53.1 MB │ 49.4 MB  │ 2.9 MB   │ 40.3 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴──────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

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
    │ 50         │ 4            │
    ├────────────┼──────────────┤
    │ 75         │ 5            │
    ├────────────┼──────────────┤
    │ 90         │ 6            │
    ├────────────┼──────────────┤
    │ 97.5       │ 7            │
    ├────────────┼──────────────┤
    │ 99         │ 8            │
    ├────────────┼──────────────┤
    │ 99.9       │ 12           │
    ├────────────┼──────────────┤
    │ 99.99      │ 15           │
    ├────────────┼──────────────┤
    │ 99.999     │ 17           │
    └────────────┴──────────────┘

    305k requests in 15.01s, 740 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">20,763</span>
            <span class="am-bench-kpi__sub">322,649 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">4<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 4.2 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">7<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 17 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>21,511</b> · 2 : <b>20,016</b> req/s · spread 7.2 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.5 vCPU</b>, <b>119 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>55 MB</b> · Redis <b>0.2 vCPU</b> · whole server busy <b>97 %</b>, of which kernel (network, disk) <b>26 %</b> · memory used <b>1468 MB</b> of 7942 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get all with caching, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.150:38246/api/schema/bench/mysql/am_bench/customers_cached"
    Running 15s test @ http://192.168.133.150:38246/api/schema/bench/mysql/am_bench/customers_cached
    100 connections
    10 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼───────┤
    │ Latency │ 2 ms │ 4 ms │ 6 ms  │ 7 ms │ 4.15 ms │ 1.04 ms │ 17 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Req/Sec   │ 19,903  │ 19,903  │ 21,679  │ 22,143  │ 21,510.94 │ 534.75 │ 19,895  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Bytes/Sec │ 48.3 MB │ 48.3 MB │ 52.6 MB │ 53.7 MB │ 52.2 MB   │ 1.3 MB │ 48.3 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴───────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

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
    │ 25         │ 3            │
    ├────────────┼──────────────┤
    │ 50         │ 4            │
    ├────────────┼──────────────┤
    │ 75         │ 5            │
    ├────────────┼──────────────┤
    │ 90         │ 5            │
    ├────────────┼──────────────┤
    │ 97.5       │ 6            │
    ├────────────┼──────────────┤
    │ 99         │ 7            │
    ├────────────┼──────────────┤
    │ 99.9       │ 8            │
    ├────────────┼──────────────┤
    │ 99.99      │ 13           │
    ├────────────┼──────────────┤
    │ 99.999     │ 17           │
    └────────────┴──────────────┘

    323k requests in 15.01s, 783 MB read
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
            <span class="am-bench-kpi__value">6,724</span>
            <span class="am-bench-kpi__sub">99,530 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">14<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 14.6 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">33<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 76 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>6,636</b> · 2 : <b>6,812</b> req/s · spread 2.6 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.8 vCPU</b>, <b>128 MB</b> RSS · MongoDB <b>1.7 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>55 MB</b> · whole server busy <b>99 %</b>, of which kernel (network, disk) <b>29 %</b> · memory used <b>918 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get all by stream, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.150:38246/api/schema/bench/mongodb/am_bench/customers_public/stream"
    Running 15s test @ http://192.168.133.150:38246/api/schema/bench/mongodb/am_bench/customers_public/stream
    100 connections
    10 workers

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 6 ms │ 14 ms │ 27 ms │ 33 ms │ 14.57 ms │ 5.57 ms │ 76 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 6,459   │ 6,459   │ 6,655   │ 6,895   │ 6,635.87 │ 101.56 │ 6,457   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 18.6 MB │ 18.6 MB │ 19.2 MB │ 19.9 MB │ 19.1 MB  │ 294 kB │ 18.6 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 2            │
    ├────────────┼──────────────┤
    │ 1          │ 5            │
    ├────────────┼──────────────┤
    │ 2.5        │ 6            │
    ├────────────┼──────────────┤
    │ 10         │ 9            │
    ├────────────┼──────────────┤
    │ 25         │ 11           │
    ├────────────┼──────────────┤
    │ 50         │ 14           │
    ├────────────┼──────────────┤
    │ 75         │ 17           │
    ├────────────┼──────────────┤
    │ 90         │ 21           │
    ├────────────┼──────────────┤
    │ 97.5       │ 27           │
    ├────────────┼──────────────┤
    │ 99         │ 33           │
    ├────────────┼──────────────┤
    │ 99.9       │ 53           │
    ├────────────┼──────────────┤
    │ 99.99      │ 64           │
    ├────────────┼──────────────┤
    │ 99.999     │ 76           │
    └────────────┴──────────────┘

    100k requests in 15.02s, 287 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">8,226</span>
            <span class="am-bench-kpi__sub">124,693 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">12<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 11.5 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">14<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 24 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>8,313</b> · 2 : <b>8,138</b> req/s · spread 2.1 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.0 vCPU</b>, <b>130 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>1.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>55 MB</b> · whole server busy <b>91 %</b>, of which kernel (network, disk) <b>34 %</b> · memory used <b>1102 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get all by stream, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.150:38246/api/schema/bench/postgres/am_bench/public.customers_public/stream"
    Running 15s test @ http://192.168.133.150:38246/api/schema/bench/postgres/am_bench/public.customers_public/stream
    100 connections
    10 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 10 ms │ 12 ms │ 13 ms │ 14 ms │ 11.53 ms │ 1.03 ms │ 24 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 8,035   │ 8,035   │ 8,319   │ 8,511   │ 8,313.21 │ 103.55 │ 8,032   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 20.7 MB │ 20.7 MB │ 21.4 MB │ 21.9 MB │ 21.4 MB  │ 266 kB │ 20.7 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 1            │
    ├────────────┼──────────────┤
    │ 1          │ 10           │
    ├────────────┼──────────────┤
    │ 2.5        │ 10           │
    ├────────────┼──────────────┤
    │ 10         │ 11           │
    ├────────────┼──────────────┤
    │ 25         │ 11           │
    ├────────────┼──────────────┤
    │ 50         │ 12           │
    ├────────────┼──────────────┤
    │ 75         │ 12           │
    ├────────────┼──────────────┤
    │ 90         │ 13           │
    ├────────────┼──────────────┤
    │ 97.5       │ 13           │
    ├────────────┼──────────────┤
    │ 99         │ 14           │
    ├────────────┼──────────────┤
    │ 99.9       │ 15           │
    ├────────────┼──────────────┤
    │ 99.99      │ 21           │
    ├────────────┼──────────────┤
    │ 99.999     │ 23           │
    └────────────┴──────────────┘

    125k requests in 15.01s, 321 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">8,355</span>
            <span class="am-bench-kpi__sub">120,464 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">12<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 11.9 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">14<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 23 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>8,678</b> · 2 : <b>8,032</b> req/s · spread 7.7 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.2 vCPU</b>, <b>137 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.7 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>518 MB</b> · whole server busy <b>91 %</b>, of which kernel (network, disk) <b>32 %</b> · memory used <b>2048 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get all by stream, public · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.150:38246/api/schema/bench/mysql/am_bench/customers_public/stream"
    Running 15s test @ http://192.168.133.150:38246/api/schema/bench/mysql/am_bench/customers_public/stream
    100 connections
    10 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev  │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼────────┼───────┤
    │ Latency │ 10 ms │ 12 ms │ 14 ms │ 14 ms │ 11.95 ms │ 1.1 ms │ 23 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 7,915   │ 7,915   │ 8,015   │ 8,263   │ 8,031.47 │ 89.27  │ 7,912   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 20.4 MB │ 20.4 MB │ 20.6 MB │ 21.3 MB │ 20.7 MB  │ 230 kB │ 20.4 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 1            │
    ├────────────┼──────────────┤
    │ 1          │ 10           │
    ├────────────┼──────────────┤
    │ 2.5        │ 10           │
    ├────────────┼──────────────┤
    │ 10         │ 11           │
    ├────────────┼──────────────┤
    │ 25         │ 11           │
    ├────────────┼──────────────┤
    │ 50         │ 12           │
    ├────────────┼──────────────┤
    │ 75         │ 13           │
    ├────────────┼──────────────┤
    │ 90         │ 13           │
    ├────────────┼──────────────┤
    │ 97.5       │ 14           │
    ├────────────┼──────────────┤
    │ 99         │ 14           │
    ├────────────┼──────────────┤
    │ 99.9       │ 16           │
    ├────────────┼──────────────┤
    │ 99.99      │ 20           │
    ├────────────┼──────────────┤
    │ 99.999     │ 22           │
    └────────────┴──────────────┘

    121k requests in 15.02s, 310 MB read
    ```

    </div>

### Get all by stream : both tokens

With `x-am-authorization` and `x-am-user-authorization`, both checked on every request. Each answer : 2,577 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">6,737</span>
            <span class="am-bench-kpi__sub">99,542 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">14<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 14.6 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">29<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 64 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>6,838</b> · 2 : <b>6,637</b> req/s · spread 3 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.0 vCPU</b>, <b>135 MB</b> RSS · MongoDB <b>1.5 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>582 MB</b> · whole server busy <b>99 %</b>, of which kernel (network, disk) <b>26 %</b> · memory used <b>1593 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get all by stream, both tokens · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.150:38246/api/schema/bench/mongodb/am_bench/customers/stream"
    Running 15s test @ http://192.168.133.150:38246/api/schema/bench/mongodb/am_bench/customers/stream
    100 connections
    10 workers

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 7 ms │ 14 ms │ 25 ms │ 29 ms │ 14.57 ms │ 4.73 ms │ 64 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 6,515   │ 6,515   │ 6,611   │ 6,823   │ 6,636.94 │ 85.48  │ 6,512   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 19.4 MB │ 19.4 MB │ 19.7 MB │ 20.4 MB │ 19.8 MB  │ 257 kB │ 19.4 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 3            │
    ├────────────┼──────────────┤
    │ 1          │ 5            │
    ├────────────┼──────────────┤
    │ 2.5        │ 7            │
    ├────────────┼──────────────┤
    │ 10         │ 9            │
    ├────────────┼──────────────┤
    │ 25         │ 11           │
    ├────────────┼──────────────┤
    │ 50         │ 14           │
    ├────────────┼──────────────┤
    │ 75         │ 17           │
    ├────────────┼──────────────┤
    │ 90         │ 20           │
    ├────────────┼──────────────┤
    │ 97.5       │ 25           │
    ├────────────┼──────────────┤
    │ 99         │ 29           │
    ├────────────┼──────────────┤
    │ 99.9       │ 39           │
    ├────────────┼──────────────┤
    │ 99.99      │ 52           │
    ├────────────┼──────────────┤
    │ 99.999     │ 64           │
    └────────────┴──────────────┘

    100k requests in 15.02s, 297 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">7,486</span>
            <span class="am-bench-kpi__sub">113,375 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">13<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 12.7 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">15<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 24 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>7,559</b> · 2 : <b>7,412</b> req/s · spread 2 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.2 vCPU</b>, <b>129 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.9 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>55 MB</b> · whole server busy <b>93 %</b>, of which kernel (network, disk) <b>31 %</b> · memory used <b>1103 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get all by stream, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.150:38246/api/schema/bench/postgres/am_bench/public.customers/stream"
    Running 15s test @ http://192.168.133.150:38246/api/schema/bench/postgres/am_bench/public.customers/stream
    100 connections
    10 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev  │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼────────┼───────┤
    │ Latency │ 11 ms │ 13 ms │ 15 ms │ 15 ms │ 12.73 ms │ 1.1 ms │ 24 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 7,403   │ 7,403   │ 7,587   │ 7,675   │ 7,558.54 │ 82.88  │ 7,402   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 19.8 MB │ 19.8 MB │ 20.3 MB │ 20.5 MB │ 20.2 MB  │ 222 kB │ 19.8 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 3            │
    ├────────────┼──────────────┤
    │ 1          │ 11           │
    ├────────────┼──────────────┤
    │ 2.5        │ 11           │
    ├────────────┼──────────────┤
    │ 10         │ 12           │
    ├────────────┼──────────────┤
    │ 25         │ 12           │
    ├────────────┼──────────────┤
    │ 50         │ 13           │
    ├────────────┼──────────────┤
    │ 75         │ 13           │
    ├────────────┼──────────────┤
    │ 90         │ 14           │
    ├────────────┼──────────────┤
    │ 97.5       │ 15           │
    ├────────────┼──────────────┤
    │ 99         │ 15           │
    ├────────────┼──────────────┤
    │ 99.9       │ 17           │
    ├────────────┼──────────────┤
    │ 99.99      │ 23           │
    ├────────────┼──────────────┤
    │ 99.999     │ 24           │
    └────────────┴──────────────┘

    113k requests in 15.02s, 303 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">7,469</span>
            <span class="am-bench-kpi__sub">113,289 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">13<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 12.7 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">15<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 24 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>7,553</b> · 2 : <b>7,386</b> req/s · spread 2.2 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.4 vCPU</b>, <b>134 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.7 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>55 MB</b> · whole server busy <b>94 %</b>, of which kernel (network, disk) <b>32 %</b> · memory used <b>1482 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get all by stream, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.150:38246/api/schema/bench/mysql/am_bench/customers/stream"
    Running 15s test @ http://192.168.133.150:38246/api/schema/bench/mysql/am_bench/customers/stream
    100 connections
    10 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 11 ms │ 13 ms │ 15 ms │ 15 ms │ 12.74 ms │ 1.11 ms │ 24 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬───────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%   │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼───────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 7,311   │ 7,311   │ 7,471 │ 8,035   │ 7,552.67 │ 214.25 │ 7,308   │
    ├───────────┼─────────┼─────────┼───────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 19.5 MB │ 19.5 MB │ 20 MB │ 21.5 MB │ 20.2 MB  │ 574 kB │ 19.5 MB │
    └───────────┴─────────┴─────────┴───────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 2            │
    ├────────────┼──────────────┤
    │ 1          │ 11           │
    ├────────────┼──────────────┤
    │ 2.5        │ 11           │
    ├────────────┼──────────────┤
    │ 10         │ 12           │
    ├────────────┼──────────────┤
    │ 25         │ 12           │
    ├────────────┼──────────────┤
    │ 50         │ 13           │
    ├────────────┼──────────────┤
    │ 75         │ 13           │
    ├────────────┼──────────────┤
    │ 90         │ 14           │
    ├────────────┼──────────────┤
    │ 97.5       │ 15           │
    ├────────────┼──────────────┤
    │ 99         │ 15           │
    ├────────────┼──────────────┤
    │ 99.9       │ 17           │
    ├────────────┼──────────────┤
    │ 99.99      │ 22           │
    ├────────────┼──────────────┤
    │ 99.999     │ 24           │
    └────────────┴──────────────┘

    113k requests in 15.01s, 303 MB read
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
            <span class="am-bench-kpi__value">5,178</span>
            <span class="am-bench-kpi__sub">75,384 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">19<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 19.4 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">34<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 54 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>5,330</b> · 2 : <b>5,026</b> req/s · spread 5.9 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.3 vCPU</b>, <b>132 MB</b> RSS · MongoDB <b>1.2 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>582 MB</b> · whole server busy <b>99 %</b>, of which kernel (network, disk) <b>23 %</b> · memory used <b>1571 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · custom api calling get all, public · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.150:38246/api/custom-api/bench/bench_mongodb_public"
    Running 15s test @ http://192.168.133.150:38246/api/custom-api/bench/bench_mongodb_public
    100 connections
    10 workers

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 9 ms │ 19 ms │ 31 ms │ 34 ms │ 19.39 ms │ 5.63 ms │ 54 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬───────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5% │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼───────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 4,935   │ 4,935   │ 5,027   │ 5,115 │ 5,026.27 │ 49.95  │ 4,933   │
    ├───────────┼─────────┼─────────┼─────────┼───────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 13.5 MB │ 13.5 MB │ 13.7 MB │ 14 MB │ 13.7 MB  │ 138 kB │ 13.5 MB │
    └───────────┴─────────┴─────────┴─────────┴───────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 2            │
    ├────────────┼──────────────┤
    │ 1          │ 7            │
    ├────────────┼──────────────┤
    │ 2.5        │ 9            │
    ├────────────┼──────────────┤
    │ 10         │ 12           │
    ├────────────┼──────────────┤
    │ 25         │ 16           │
    ├────────────┼──────────────┤
    │ 50         │ 19           │
    ├────────────┼──────────────┤
    │ 75         │ 23           │
    ├────────────┼──────────────┤
    │ 90         │ 27           │
    ├────────────┼──────────────┤
    │ 97.5       │ 31           │
    ├────────────┼──────────────┤
    │ 99         │ 34           │
    ├────────────┼──────────────┤
    │ 99.9       │ 41           │
    ├────────────┼──────────────┤
    │ 99.99      │ 49           │
    ├────────────┼──────────────┤
    │ 99.999     │ 54           │
    └────────────┴──────────────┘

    75k requests in 15.01s, 206 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">5,658</span>
            <span class="am-bench-kpi__sub">85,337 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">17<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 17.1 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">20<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 29 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>5,690</b> · 2 : <b>5,626</b> req/s · spread 1.1 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.7 vCPU</b>, <b>122 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.7 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>55 MB</b> · whole server busy <b>97 %</b>, of which kernel (network, disk) <b>25 %</b> · memory used <b>1099 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · custom api calling get all, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.150:38246/api/custom-api/bench/bench_postgres_public"
    Running 15s test @ http://192.168.133.150:38246/api/custom-api/bench/bench_postgres_public
    100 connections
    10 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev  │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼────────┼───────┤
    │ Latency │ 15 ms │ 17 ms │ 19 ms │ 20 ms │ 17.07 ms │ 1.2 ms │ 29 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬───────┬──────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5% │ Avg      │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼───────┼──────────┼─────────┼─────────┤
    │ Req/Sec   │ 5,619   │ 5,619   │ 5,695   │ 5,763 │ 5,689.74 │ 40.89   │ 5,618   │
    ├───────────┼─────────┼─────────┼─────────┼───────┼──────────┼─────────┼─────────┤
    │ Bytes/Sec │ 13.6 MB │ 13.6 MB │ 13.8 MB │ 14 MB │ 13.8 MB  │ 98.9 kB │ 13.6 MB │
    └───────────┴─────────┴─────────┴─────────┴───────┴──────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 2            │
    ├────────────┼──────────────┤
    │ 0.1        │ 8            │
    ├────────────┼──────────────┤
    │ 1          │ 15           │
    ├────────────┼──────────────┤
    │ 2.5        │ 15           │
    ├────────────┼──────────────┤
    │ 10         │ 16           │
    ├────────────┼──────────────┤
    │ 25         │ 16           │
    ├────────────┼──────────────┤
    │ 50         │ 17           │
    ├────────────┼──────────────┤
    │ 75         │ 18           │
    ├────────────┼──────────────┤
    │ 90         │ 18           │
    ├────────────┼──────────────┤
    │ 97.5       │ 19           │
    ├────────────┼──────────────┤
    │ 99         │ 20           │
    ├────────────┼──────────────┤
    │ 99.9       │ 22           │
    ├────────────┼──────────────┤
    │ 99.99      │ 26           │
    ├────────────┼──────────────┤
    │ 99.999     │ 29           │
    └────────────┴──────────────┘

    85k requests in 15.02s, 207 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">6,016</span>
            <span class="am-bench-kpi__sub">90,945 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">16<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 16.0 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">19<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 27 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>6,063</b> · 2 : <b>5,968</b> req/s · spread 1.6 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.7 vCPU</b>, <b>127 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.6 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>55 MB</b> · whole server busy <b>97 %</b>, of which kernel (network, disk) <b>26 %</b> · memory used <b>1478 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · custom api calling get all, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.150:38246/api/custom-api/bench/bench_mysql_public"
    Running 15s test @ http://192.168.133.150:38246/api/custom-api/bench/bench_mysql_public
    100 connections
    10 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 14 ms │ 16 ms │ 18 ms │ 19 ms │ 15.99 ms │ 1.24 ms │ 27 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 5,939   │ 5,939   │ 6,067   │ 6,155   │ 6,063.34 │ 56.19  │ 5,938   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 14.4 MB │ 14.4 MB │ 14.7 MB │ 14.9 MB │ 14.7 MB  │ 136 kB │ 14.4 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 2            │
    ├────────────┼──────────────┤
    │ 1          │ 14           │
    ├────────────┼──────────────┤
    │ 2.5        │ 14           │
    ├────────────┼──────────────┤
    │ 10         │ 15           │
    ├────────────┼──────────────┤
    │ 25         │ 15           │
    ├────────────┼──────────────┤
    │ 50         │ 16           │
    ├────────────┼──────────────┤
    │ 75         │ 17           │
    ├────────────┼──────────────┤
    │ 90         │ 17           │
    ├────────────┼──────────────┤
    │ 97.5       │ 18           │
    ├────────────┼──────────────┤
    │ 99         │ 19           │
    ├────────────┼──────────────┤
    │ 99.9       │ 20           │
    ├────────────┼──────────────┤
    │ 99.99      │ 24           │
    ├────────────┼──────────────┤
    │ 99.999     │ 27           │
    └────────────┴──────────────┘

    91k requests in 15.02s, 220 MB read
    ```

    </div>

### Custom API calling get all : both tokens

With `x-am-authorization` and `x-am-user-authorization`, both checked on every request. Each answer : 2,418 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">4,910</span>
            <span class="am-bench-kpi__sub">74,827 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">19<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 19.5 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">34<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 50 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>4,989</b> · 2 : <b>4,831</b> req/s · spread 3.2 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.5 vCPU</b>, <b>130 MB</b> RSS · MongoDB <b>1.1 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>55 MB</b> · whole server busy <b>99 %</b>, of which kernel (network, disk) <b>21 %</b> · memory used <b>946 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · custom api calling get all, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.150:38246/api/custom-api/bench/bench_mongodb_tokens"
    Running 15s test @ http://192.168.133.150:38246/api/custom-api/bench/bench_mongodb_tokens
    100 connections
    10 workers

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 9 ms │ 19 ms │ 32 ms │ 34 ms │ 19.54 ms │ 5.75 ms │ 50 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬───────┬───────┬─────────┬─────────┬─────────┬────────┬───────┐
    │ Stat      │ 1%    │ 2.5%  │ 50%     │ 97.5%   │ Avg     │ Stdev  │ Min   │
    ├───────────┼───────┼───────┼─────────┼─────────┼─────────┼────────┼───────┤
    │ Req/Sec   │ 4,755 │ 4,755 │ 4,859   │ 5,407   │ 4,989.2 │ 221.79 │ 4,755 │
    ├───────────┼───────┼───────┼─────────┼─────────┼─────────┼────────┼───────┤
    │ Bytes/Sec │ 13 MB │ 13 MB │ 13.3 MB │ 14.8 MB │ 13.6 MB │ 606 kB │ 13 MB │
    └───────────┴───────┴───────┴─────────┴─────────┴─────────┴────────┴───────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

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
    │ 2.5        │ 9            │
    ├────────────┼──────────────┤
    │ 10         │ 12           │
    ├────────────┼──────────────┤
    │ 25         │ 16           │
    ├────────────┼──────────────┤
    │ 50         │ 19           │
    ├────────────┼──────────────┤
    │ 75         │ 23           │
    ├────────────┼──────────────┤
    │ 90         │ 27           │
    ├────────────┼──────────────┤
    │ 97.5       │ 32           │
    ├────────────┼──────────────┤
    │ 99         │ 34           │
    ├────────────┼──────────────┤
    │ 99.9       │ 40           │
    ├────────────┼──────────────┤
    │ 99.99      │ 48           │
    ├────────────┼──────────────┤
    │ 99.999     │ 50           │
    └────────────┴──────────────┘

    75k requests in 15.02s, 205 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">5,158</span>
            <span class="am-bench-kpi__sub">77,441 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">19<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 18.9 ms</span>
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

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>5,163</b> · 2 : <b>5,153</b> req/s · spread 0.2 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.8 vCPU</b>, <b>123 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.6 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>55 MB</b> · whole server busy <b>96 %</b>, of which kernel (network, disk) <b>23 %</b> · memory used <b>1100 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · custom api calling get all, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.150:38246/api/custom-api/bench/bench_postgres_tokens"
    Running 15s test @ http://192.168.133.150:38246/api/custom-api/bench/bench_postgres_tokens
    100 connections
    10 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 17 ms │ 19 ms │ 22 ms │ 22 ms │ 18.87 ms │ 1.54 ms │ 30 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 5,075   │ 5,075   │ 5,183   │ 5,239   │ 5,163.34 │ 53.02  │ 5,074   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 12.3 MB │ 12.3 MB │ 12.6 MB │ 12.7 MB │ 12.5 MB  │ 129 kB │ 12.3 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 3            │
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
    │ 75         │ 20           │
    ├────────────┼──────────────┤
    │ 90         │ 20           │
    ├────────────┼──────────────┤
    │ 97.5       │ 22           │
    ├────────────┼──────────────┤
    │ 99         │ 22           │
    ├────────────┼──────────────┤
    │ 99.9       │ 24           │
    ├────────────┼──────────────┤
    │ 99.99      │ 28           │
    ├────────────┼──────────────┤
    │ 99.999     │ 30           │
    └────────────┴──────────────┘

    78k requests in 15.01s, 188 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">5,536</span>
            <span class="am-bench-kpi__sub">83,494 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">17<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 17.5 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">20<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 26 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>5,504</b> · 2 : <b>5,567</b> req/s · spread 1.1 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.9 vCPU</b>, <b>131 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.6 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>518 MB</b> · whole server busy <b>98 %</b>, of which kernel (network, disk) <b>24 %</b> · memory used <b>2025 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · custom api calling get all, both tokens · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.150:38246/api/custom-api/bench/bench_mysql_tokens"
    Running 15s test @ http://192.168.133.150:38246/api/custom-api/bench/bench_mysql_tokens
    100 connections
    10 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 16 ms │ 17 ms │ 20 ms │ 20 ms │ 17.46 ms │ 1.34 ms │ 26 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Req/Sec   │ 5,451   │ 5,451   │ 5,571   │ 5,663   │ 5,566.8 │ 59.1   │ 5,450   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Bytes/Sec │ 13.2 MB │ 13.2 MB │ 13.5 MB │ 13.7 MB │ 13.5 MB │ 143 kB │ 13.2 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 2            │
    ├────────────┼──────────────┤
    │ 1          │ 15           │
    ├────────────┼──────────────┤
    │ 2.5        │ 16           │
    ├────────────┼──────────────┤
    │ 10         │ 16           │
    ├────────────┼──────────────┤
    │ 25         │ 17           │
    ├────────────┼──────────────┤
    │ 50         │ 17           │
    ├────────────┼──────────────┤
    │ 75         │ 18           │
    ├────────────┼──────────────┤
    │ 90         │ 19           │
    ├────────────┼──────────────┤
    │ 97.5       │ 20           │
    ├────────────┼──────────────┤
    │ 99         │ 20           │
    ├────────────┼──────────────┤
    │ 99.9       │ 23           │
    ├────────────┼──────────────┤
    │ 99.99      │ 25           │
    ├────────────┼──────────────┤
    │ 99.999     │ 26           │
    └────────────┴──────────────┘

    84k requests in 15.02s, 202 MB read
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
            <span class="am-bench-kpi__value">4,649</span>
            <span class="am-bench-kpi__sub">69,667 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">20<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 21.0 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">42<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 112 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>4,645</b> · 2 : <b>4,653</b> req/s · spread 0.2 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.0 vCPU</b>, <b>125 MB</b> RSS · MongoDB <b>1.1 vCPU</b> · sandboxes <b>1.8 vCPU</b>, <b>577 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>21 %</b> · memory used <b>1465 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · custom api in the sandbox, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.150:38246/api/custom-api/bench/bench_mongodb_sandbox"
    Running 15s test @ http://192.168.133.150:38246/api/custom-api/bench/bench_mongodb_sandbox
    100 connections
    10 workers

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬─────────┬────────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max    │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼─────────┼────────┤
    │ Latency │ 9 ms │ 20 ms │ 38 ms │ 42 ms │ 21.02 ms │ 7.81 ms │ 112 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴─────────┴────────┘
    ┌───────────┬─────────┬─────────┬─────────┬───────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5% │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼───────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 4,499   │ 4,499   │ 4,667   │ 4,751 │ 4,644.94 │ 67.42  │ 4,496   │
    ├───────────┼─────────┼─────────┼─────────┼───────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 12.3 MB │ 12.3 MB │ 12.8 MB │ 13 MB │ 12.7 MB  │ 185 kB │ 12.3 MB │
    └───────────┴─────────┴─────────┴─────────┴───────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 2            │
    ├────────────┼──────────────┤
    │ 0.01       │ 2            │
    ├────────────┼──────────────┤
    │ 0.1        │ 4            │
    ├────────────┼──────────────┤
    │ 1          │ 7            │
    ├────────────┼──────────────┤
    │ 2.5        │ 9            │
    ├────────────┼──────────────┤
    │ 10         │ 12           │
    ├────────────┼──────────────┤
    │ 25         │ 15           │
    ├────────────┼──────────────┤
    │ 50         │ 20           │
    ├────────────┼──────────────┤
    │ 75         │ 26           │
    ├────────────┼──────────────┤
    │ 90         │ 31           │
    ├────────────┼──────────────┤
    │ 97.5       │ 38           │
    ├────────────┼──────────────┤
    │ 99         │ 42           │
    ├────────────┼──────────────┤
    │ 99.9       │ 65           │
    ├────────────┼──────────────┤
    │ 99.99      │ 93           │
    ├────────────┼──────────────┤
    │ 99.999     │ 112          │
    └────────────┴──────────────┘

    70k requests in 15.02s, 191 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">5,126</span>
            <span class="am-bench-kpi__sub">77,048 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">19<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 19.0 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">35<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 52 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>5,137</b> · 2 : <b>5,115</b> req/s · spread 0.4 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.1 vCPU</b>, <b>120 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.7 vCPU</b> · sandboxes <b>1.7 vCPU</b>, <b>538 MB</b> · whole server busy <b>99 %</b>, of which kernel (network, disk) <b>25 %</b> · memory used <b>1730 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · custom api in the sandbox, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.150:38246/api/custom-api/bench/bench_postgres_sandbox"
    Running 15s test @ http://192.168.133.150:38246/api/custom-api/bench/bench_postgres_sandbox
    100 connections
    10 workers

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 8 ms │ 19 ms │ 32 ms │ 35 ms │ 18.97 ms │ 6.42 ms │ 52 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 5,023   │ 5,023   │ 5,123   │ 5,287   │ 5,136.94 │ 74.19  │ 5,020   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 12.2 MB │ 12.2 MB │ 12.4 MB │ 12.8 MB │ 12.5 MB  │ 181 kB │ 12.2 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 2            │
    ├────────────┼──────────────┤
    │ 0.01       │ 2            │
    ├────────────┼──────────────┤
    │ 0.1        │ 4            │
    ├────────────┼──────────────┤
    │ 1          │ 7            │
    ├────────────┼──────────────┤
    │ 2.5        │ 8            │
    ├────────────┼──────────────┤
    │ 10         │ 11           │
    ├────────────┼──────────────┤
    │ 25         │ 14           │
    ├────────────┼──────────────┤
    │ 50         │ 19           │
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
    │ 99.99      │ 50           │
    ├────────────┼──────────────┤
    │ 99.999     │ 52           │
    └────────────┴──────────────┘

    77k requests in 15.02s, 187 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">5,486</span>
            <span class="am-bench-kpi__sub">82,434 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">17<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 17.7 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">33<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 53 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>5,496</b> · 2 : <b>5,475</b> req/s · spread 0.4 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.2 vCPU</b>, <b>125 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.6 vCPU</b> · sandboxes <b>1.7 vCPU</b>, <b>503 MB</b> · whole server busy <b>99 %</b>, of which kernel (network, disk) <b>27 %</b> · memory used <b>1991 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · custom api in the sandbox, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.150:38246/api/custom-api/bench/bench_mysql_sandbox"
    Running 15s test @ http://192.168.133.150:38246/api/custom-api/bench/bench_mysql_sandbox
    100 connections
    10 workers

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 7 ms │ 17 ms │ 30 ms │ 33 ms │ 17.69 ms │ 6.01 ms │ 53 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 5,335   │ 5,335   │ 5,519   │ 5,619   │ 5,496.14 │ 78.93  │ 5,335   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 12.9 MB │ 12.9 MB │ 13.4 MB │ 13.6 MB │ 13.3 MB  │ 192 kB │ 12.9 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 2            │
    ├────────────┼──────────────┤
    │ 0.01       │ 2            │
    ├────────────┼──────────────┤
    │ 0.1        │ 4            │
    ├────────────┼──────────────┤
    │ 1          │ 6            │
    ├────────────┼──────────────┤
    │ 2.5        │ 7            │
    ├────────────┼──────────────┤
    │ 10         │ 10           │
    ├────────────┼──────────────┤
    │ 25         │ 13           │
    ├────────────┼──────────────┤
    │ 50         │ 17           │
    ├────────────┼──────────────┤
    │ 75         │ 22           │
    ├────────────┼──────────────┤
    │ 90         │ 26           │
    ├────────────┼──────────────┤
    │ 97.5       │ 30           │
    ├────────────┼──────────────┤
    │ 99         │ 33           │
    ├────────────┼──────────────┤
    │ 99.9       │ 39           │
    ├────────────┼──────────────┤
    │ 99.99      │ 46           │
    ├────────────┼──────────────┤
    │ 99.999     │ 53           │
    └────────────┴──────────────┘

    83k requests in 15.01s, 200 MB read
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
            <span class="am-bench-kpi__value">5,327</span>
            <span class="am-bench-kpi__sub">80,031 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">18<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 18.2 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">34<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 66 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>5,336</b> · 2 : <b>5,318</b> req/s · spread 0.3 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.1 vCPU</b>, <b>128 MB</b> RSS · MongoDB <b>1.4 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>601 MB</b> · whole server busy <b>99 %</b>, of which kernel (network, disk) <b>24 %</b> · memory used <b>1507 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get all with a pre hook, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.150:38246/api/schema/bench/mongodb/am_bench/customers_pre_hook"
    Running 15s test @ http://192.168.133.150:38246/api/schema/bench/mongodb/am_bench/customers_pre_hook
    100 connections
    10 workers

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 9 ms │ 18 ms │ 30 ms │ 34 ms │ 18.24 ms │ 5.58 ms │ 66 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 5,151   │ 5,151   │ 5,251   │ 5,715   │ 5,336.14 │ 171.74 │ 5,150   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 14.1 MB │ 14.1 MB │ 14.4 MB │ 15.6 MB │ 14.6 MB  │ 471 kB │ 14.1 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 2            │
    ├────────────┼──────────────┤
    │ 0.1        │ 3            │
    ├────────────┼──────────────┤
    │ 1          │ 7            │
    ├────────────┼──────────────┤
    │ 2.5        │ 9            │
    ├────────────┼──────────────┤
    │ 10         │ 12           │
    ├────────────┼──────────────┤
    │ 25         │ 14           │
    ├────────────┼──────────────┤
    │ 50         │ 18           │
    ├────────────┼──────────────┤
    │ 75         │ 22           │
    ├────────────┼──────────────┤
    │ 90         │ 25           │
    ├────────────┼──────────────┤
    │ 97.5       │ 30           │
    ├────────────┼──────────────┤
    │ 99         │ 34           │
    ├────────────┼──────────────┤
    │ 99.9       │ 45           │
    ├────────────┼──────────────┤
    │ 99.99      │ 58           │
    ├────────────┼──────────────┤
    │ 99.999     │ 66           │
    └────────────┴──────────────┘

    80k requests in 15.01s, 219 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">6,151</span>
            <span class="am-bench-kpi__sub">93,295 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">16<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 15.6 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">18<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 25 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>6,220</b> · 2 : <b>6,082</b> req/s · spread 2.3 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.4 vCPU</b>, <b>121 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.8 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>545 MB</b> · whole server busy <b>95 %</b>, of which kernel (network, disk) <b>27 %</b> · memory used <b>1737 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get all with a pre hook, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.150:38246/api/schema/bench/postgres/am_bench/public.customers_pre_hook"
    Running 15s test @ http://192.168.133.150:38246/api/schema/bench/postgres/am_bench/public.customers_pre_hook
    100 connections
    10 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 14 ms │ 16 ms │ 18 ms │ 18 ms │ 15.58 ms │ 1.33 ms │ 25 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 6,103   │ 6,103   │ 6,231   │ 6,335   │ 6,220.14 │ 66.15  │ 6,100   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 14.8 MB │ 14.8 MB │ 15.1 MB │ 15.4 MB │ 15.1 MB  │ 161 kB │ 14.8 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 2            │
    ├────────────┼──────────────┤
    │ 1          │ 13           │
    ├────────────┼──────────────┤
    │ 2.5        │ 14           │
    ├────────────┼──────────────┤
    │ 10         │ 14           │
    ├────────────┼──────────────┤
    │ 25         │ 15           │
    ├────────────┼──────────────┤
    │ 50         │ 16           │
    ├────────────┼──────────────┤
    │ 75         │ 16           │
    ├────────────┼──────────────┤
    │ 90         │ 17           │
    ├────────────┼──────────────┤
    │ 97.5       │ 18           │
    ├────────────┼──────────────┤
    │ 99         │ 18           │
    ├────────────┼──────────────┤
    │ 99.9       │ 20           │
    ├────────────┼──────────────┤
    │ 99.99      │ 23           │
    ├────────────┼──────────────┤
    │ 99.999     │ 25           │
    └────────────┴──────────────┘

    93k requests in 15.02s, 226 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">6,768</span>
            <span class="am-bench-kpi__sub">104,649 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">14<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 13.8 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">17<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 29 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>6,977</b> · 2 : <b>6,559</b> req/s · spread 6.2 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.5 vCPU</b>, <b>126 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.7 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>503 MB</b> · whole server busy <b>95 %</b>, of which kernel (network, disk) <b>27 %</b> · memory used <b>1985 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get all with a pre hook, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.150:38246/api/schema/bench/mysql/am_bench/customers_pre_hook"
    Running 15s test @ http://192.168.133.150:38246/api/schema/bench/mysql/am_bench/customers_pre_hook
    100 connections
    10 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev  │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼────────┼───────┤
    │ Latency │ 12 ms │ 14 ms │ 16 ms │ 17 ms │ 13.83 ms │ 1.2 ms │ 29 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬───────┬─────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5% │ Avg     │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼───────┼─────────┼────────┼─────────┤
    │ Req/Sec   │ 6,783   │ 6,783   │ 6,887   │ 7,415 │ 6,977.2 │ 189.32 │ 6,783   │
    ├───────────┼─────────┼─────────┼─────────┼───────┼─────────┼────────┼─────────┤
    │ Bytes/Sec │ 16.4 MB │ 16.4 MB │ 16.7 MB │ 18 MB │ 16.9 MB │ 460 kB │ 16.4 MB │
    └───────────┴─────────┴─────────┴─────────┴───────┴─────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 2            │
    ├────────────┼──────────────┤
    │ 0.01       │ 2            │
    ├────────────┼──────────────┤
    │ 0.1        │ 6            │
    ├────────────┼──────────────┤
    │ 1          │ 12           │
    ├────────────┼──────────────┤
    │ 2.5        │ 12           │
    ├────────────┼──────────────┤
    │ 10         │ 13           │
    ├────────────┼──────────────┤
    │ 25         │ 13           │
    ├────────────┼──────────────┤
    │ 50         │ 14           │
    ├────────────┼──────────────┤
    │ 75         │ 14           │
    ├────────────┼──────────────┤
    │ 90         │ 15           │
    ├────────────┼──────────────┤
    │ 97.5       │ 16           │
    ├────────────┼──────────────┤
    │ 99         │ 17           │
    ├────────────┼──────────────┤
    │ 99.9       │ 20           │
    ├────────────┼──────────────┤
    │ 99.99      │ 26           │
    ├────────────┼──────────────┤
    │ 99.999     │ 28           │
    └────────────┴──────────────┘

    105k requests in 15.01s, 254 MB read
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
            <span class="am-bench-kpi__value">8,076</span>
            <span class="am-bench-kpi__sub">120,738 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">11<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 11.9 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">26<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 79 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>8,104</b> · 2 : <b>8,049</b> req/s · spread 0.7 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.8 vCPU</b>, <b>131 MB</b> RSS · MongoDB <b>1.6 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>477 MB</b> · whole server busy <b>99 %</b>, of which kernel (network, disk) <b>30 %</b> · memory used <b>1456 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get by id, public · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.150:38246/api/schema/bench/mongodb/am_bench/customers_public/get-by-id/60ae2488c37cd955cc144161"
    Running 15s test @ http://192.168.133.150:38246/api/schema/bench/mongodb/am_bench/customers_public/get-by-id/60ae2488c37cd955cc144161
    100 connections
    10 workers

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 5 ms │ 11 ms │ 22 ms │ 26 ms │ 11.92 ms │ 4.38 ms │ 79 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Req/Sec   │ 7,523   │ 7,523   │ 8,163   │ 8,599   │ 8,049.2 │ 272.58 │ 7,522   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Bytes/Sec │ 4.47 MB │ 4.47 MB │ 4.85 MB │ 5.11 MB │ 4.78 MB │ 162 kB │ 4.47 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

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
    │ 10         │ 7            │
    ├────────────┼──────────────┤
    │ 25         │ 9            │
    ├────────────┼──────────────┤
    │ 50         │ 11           │
    ├────────────┼──────────────┤
    │ 75         │ 14           │
    ├────────────┼──────────────┤
    │ 90         │ 17           │
    ├────────────┼──────────────┤
    │ 97.5       │ 22           │
    ├────────────┼──────────────┤
    │ 99         │ 26           │
    ├────────────┼──────────────┤
    │ 99.9       │ 40           │
    ├────────────┼──────────────┤
    │ 99.99      │ 51           │
    ├────────────┼──────────────┤
    │ 99.999     │ 77           │
    └────────────┴──────────────┘

    121k requests in 15.01s, 71.7 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">9,446</span>
            <span class="am-bench-kpi__sub">145,024 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">10<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 9.8 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">12<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 22 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>9,669</b> · 2 : <b>9,222</b> req/s · spread 4.7 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.8 vCPU</b>, <b>122 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>1.1 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>545 MB</b> · whole server busy <b>90 %</b>, of which kernel (network, disk) <b>35 %</b> · memory used <b>1728 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get by id, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.150:38246/api/schema/bench/postgres/am_bench/public.customers_public/get-by-id/2"
    Running 15s test @ http://192.168.133.150:38246/api/schema/bench/postgres/am_bench/public.customers_public/get-by-id/2
    100 connections
    10 workers

    ┌─────────┬──────┬───────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 9 ms │ 10 ms │ 12 ms │ 12 ms │ 9.84 ms │ 0.99 ms │ 22 ms │
    └─────────┴──────┴───────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 9,167   │ 9,167   │ 9,863   │ 10,223  │ 9,669.07 │ 331.94 │ 9,167   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 5.14 MB │ 5.14 MB │ 5.53 MB │ 5.73 MB │ 5.42 MB  │ 186 kB │ 5.14 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 1            │
    ├────────────┼──────────────┤
    │ 1          │ 8            │
    ├────────────┼──────────────┤
    │ 2.5        │ 9            │
    ├────────────┼──────────────┤
    │ 10         │ 9            │
    ├────────────┼──────────────┤
    │ 25         │ 9            │
    ├────────────┼──────────────┤
    │ 50         │ 10           │
    ├────────────┼──────────────┤
    │ 75         │ 10           │
    ├────────────┼──────────────┤
    │ 90         │ 11           │
    ├────────────┼──────────────┤
    │ 97.5       │ 12           │
    ├────────────┼──────────────┤
    │ 99         │ 12           │
    ├────────────┼──────────────┤
    │ 99.9       │ 14           │
    ├────────────┼──────────────┤
    │ 99.99      │ 17           │
    ├────────────┼──────────────┤
    │ 99.999     │ 21           │
    └────────────┴──────────────┘

    145k requests in 15.02s, 81.4 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">9,893</span>
            <span class="am-bench-kpi__sub">153,601 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">9<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 9.3 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">11<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 20 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>10,240</b> · 2 : <b>9,545</b> req/s · spread 7 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.0 vCPU</b>, <b>127 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.9 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>502 MB</b> · whole server busy <b>90 %</b>, of which kernel (network, disk) <b>35 %</b> · memory used <b>1982 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get by id, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.150:38246/api/schema/bench/mysql/am_bench/customers_public/get-by-id/2"
    Running 15s test @ http://192.168.133.150:38246/api/schema/bench/mysql/am_bench/customers_public/get-by-id/2
    100 connections
    10 workers

    ┌─────────┬──────┬──────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 8 ms │ 9 ms │ 11 ms │ 11 ms │ 9.27 ms │ 0.86 ms │ 20 ms │
    └─────────┴──────┴──────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼─────────┼─────────┤
    │ Req/Sec   │ 10,079  │ 10,079  │ 10,263  │ 10,407  │ 10,239.74 │ 81.37   │ 10,075  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼─────────┼─────────┤
    │ Bytes/Sec │ 5.65 MB │ 5.65 MB │ 5.76 MB │ 5.84 MB │ 5.75 MB   │ 46.4 kB │ 5.65 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴───────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 0            │
    ├────────────┼──────────────┤
    │ 0.1        │ 2            │
    ├────────────┼──────────────┤
    │ 1          │ 8            │
    ├────────────┼──────────────┤
    │ 2.5        │ 8            │
    ├────────────┼──────────────┤
    │ 10         │ 8            │
    ├────────────┼──────────────┤
    │ 25         │ 9            │
    ├────────────┼──────────────┤
    │ 50         │ 9            │
    ├────────────┼──────────────┤
    │ 75         │ 10           │
    ├────────────┼──────────────┤
    │ 90         │ 10           │
    ├────────────┼──────────────┤
    │ 97.5       │ 11           │
    ├────────────┼──────────────┤
    │ 99         │ 11           │
    ├────────────┼──────────────┤
    │ 99.9       │ 12           │
    ├────────────┼──────────────┤
    │ 99.99      │ 18           │
    ├────────────┼──────────────┤
    │ 99.999     │ 20           │
    └────────────┴──────────────┘

    154k requests in 15.01s, 86.2 MB read
    ```

    </div>

### Get by id : both tokens

With `x-am-authorization` and `x-am-user-authorization`, both checked on every request. Each answer : 278 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">7,513</span>
            <span class="am-bench-kpi__sub">114,593 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">12<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 12.6 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">23<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 46 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>7,640</b> · 2 : <b>7,386</b> req/s · spread 3.4 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.1 vCPU</b>, <b>130 MB</b> RSS · MongoDB <b>1.3 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>477 MB</b> · whole server busy <b>99 %</b>, of which kernel (network, disk) <b>28 %</b> · memory used <b>1378 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get by id, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.150:38246/api/schema/bench/mongodb/am_bench/customers/get-by-id/60ae2488c37cd955cc144161"
    Running 15s test @ http://192.168.133.150:38246/api/schema/bench/mongodb/am_bench/customers/get-by-id/60ae2488c37cd955cc144161
    100 connections
    10 workers

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 6 ms │ 12 ms │ 21 ms │ 23 ms │ 12.59 ms │ 3.95 ms │ 46 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Req/Sec   │ 7,455   │ 7,455   │ 7,635   │ 7,811   │ 7,640.14 │ 97.01   │ 7,454   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Bytes/Sec │ 4.43 MB │ 4.43 MB │ 4.53 MB │ 4.64 MB │ 4.54 MB  │ 57.7 kB │ 4.43 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 2            │
    ├────────────┼──────────────┤
    │ 1          │ 5            │
    ├────────────┼──────────────┤
    │ 2.5        │ 6            │
    ├────────────┼──────────────┤
    │ 10         │ 8            │
    ├────────────┼──────────────┤
    │ 25         │ 10           │
    ├────────────┼──────────────┤
    │ 50         │ 12           │
    ├────────────┼──────────────┤
    │ 75         │ 15           │
    ├────────────┼──────────────┤
    │ 90         │ 18           │
    ├────────────┼──────────────┤
    │ 97.5       │ 21           │
    ├────────────┼──────────────┤
    │ 99         │ 23           │
    ├────────────┼──────────────┤
    │ 99.9       │ 32           │
    ├────────────┼──────────────┤
    │ 99.99      │ 41           │
    ├────────────┼──────────────┤
    │ 99.999     │ 45           │
    └────────────┴──────────────┘

    115k requests in 15.01s, 68.1 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">8,233</span>
            <span class="am-bench-kpi__sub">123,892 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">11<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 11.6 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">17<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 25 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>8,260</b> · 2 : <b>8,206</b> req/s · spread 0.7 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.9 vCPU</b>, <b>122 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>1.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>445 MB</b> · whole server busy <b>92 %</b>, of which kernel (network, disk) <b>33 %</b> · memory used <b>1643 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get by id, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.150:38246/api/schema/bench/postgres/am_bench/public.customers/get-by-id/2"
    Running 15s test @ http://192.168.133.150:38246/api/schema/bench/postgres/am_bench/public.customers/get-by-id/2
    100 connections
    10 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev  │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼────────┼───────┤
    │ Latency │ 10 ms │ 11 ms │ 15 ms │ 17 ms │ 11.61 ms │ 1.4 ms │ 25 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 6,731   │ 6,731   │ 8,263   │ 8,815   │ 8,260.27 │ 470.44 │ 6,731   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 3.78 MB │ 3.78 MB │ 4.63 MB │ 4.95 MB │ 4.63 MB  │ 264 kB │ 3.78 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 2            │
    ├────────────┼──────────────┤
    │ 1          │ 9            │
    ├────────────┼──────────────┤
    │ 2.5        │ 10           │
    ├────────────┼──────────────┤
    │ 10         │ 10           │
    ├────────────┼──────────────┤
    │ 25         │ 11           │
    ├────────────┼──────────────┤
    │ 50         │ 11           │
    ├────────────┼──────────────┤
    │ 75         │ 12           │
    ├────────────┼──────────────┤
    │ 90         │ 13           │
    ├────────────┼──────────────┤
    │ 97.5       │ 15           │
    ├────────────┼──────────────┤
    │ 99         │ 17           │
    ├────────────┼──────────────┤
    │ 99.9       │ 21           │
    ├────────────┼──────────────┤
    │ 99.99      │ 23           │
    ├────────────┼──────────────┤
    │ 99.999     │ 25           │
    └────────────┴──────────────┘

    124k requests in 15.02s, 69.5 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">8,892</span>
            <span class="am-bench-kpi__sub">137,132 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">10<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 10.4 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">13<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 24 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>9,142</b> · 2 : <b>8,641</b> req/s · spread 5.6 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.2 vCPU</b>, <b>127 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.8 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>502 MB</b> · whole server busy <b>92 %</b>, of which kernel (network, disk) <b>33 %</b> · memory used <b>1982 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get by id, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.150:38246/api/schema/bench/mysql/am_bench/customers/get-by-id/2"
    Running 15s test @ http://192.168.133.150:38246/api/schema/bench/mysql/am_bench/customers/get-by-id/2
    100 connections
    10 workers

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 9 ms │ 10 ms │ 12 ms │ 13 ms │ 10.44 ms │ 0.95 ms │ 24 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬────────┬──────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%  │ Avg      │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼────────┼──────────┼─────────┼─────────┤
    │ Req/Sec   │ 8,951   │ 8,951   │ 9,167   │ 9,271  │ 9,142.14 │ 91.01   │ 8,946   │
    ├───────────┼─────────┼─────────┼─────────┼────────┼──────────┼─────────┼─────────┤
    │ Bytes/Sec │ 5.02 MB │ 5.02 MB │ 5.14 MB │ 5.2 MB │ 5.13 MB  │ 50.9 kB │ 5.02 MB │
    └───────────┴─────────┴─────────┴─────────┴────────┴──────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 0            │
    ├────────────┼──────────────┤
    │ 0.1        │ 1            │
    ├────────────┼──────────────┤
    │ 1          │ 9            │
    ├────────────┼──────────────┤
    │ 2.5        │ 9            │
    ├────────────┼──────────────┤
    │ 10         │ 10           │
    ├────────────┼──────────────┤
    │ 25         │ 10           │
    ├────────────┼──────────────┤
    │ 50         │ 10           │
    ├────────────┼──────────────┤
    │ 75         │ 11           │
    ├────────────┼──────────────┤
    │ 90         │ 11           │
    ├────────────┼──────────────┤
    │ 97.5       │ 12           │
    ├────────────┼──────────────┤
    │ 99         │ 13           │
    ├────────────┼──────────────┤
    │ 99.9       │ 14           │
    ├────────────┼──────────────┤
    │ 99.99      │ 19           │
    ├────────────┼──────────────┤
    │ 99.999     │ 22           │
    └────────────┴──────────────┘

    137k requests in 15.01s, 76.9 MB read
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
            <span class="am-bench-kpi__value">26,444</span>
            <span class="am-bench-kpi__sub">400,693 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">3<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 3.2 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">5<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 15 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>26,714</b> · 2 : <b>26,174</b> req/s · spread 2 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.4 vCPU</b>, <b>126 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>477 MB</b> · Redis <b>0.2 vCPU</b> · whole server busy <b>95 %</b>, of which kernel (network, disk) <b>26 %</b> · memory used <b>1377 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get by id with caching, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.150:38246/api/schema/bench/mongodb/am_bench/customers_public_cached/get-by-id/60ae2488c37cd955cc144161"
    Running 15s test @ http://192.168.133.150:38246/api/schema/bench/mongodb/am_bench/customers_public_cached/get-by-id/60ae2488c37cd955cc144161
    100 connections
    10 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼───────┤
    │ Latency │ 2 ms │ 3 ms │ 5 ms  │ 5 ms │ 3.24 ms │ 0.87 ms │ 15 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬────────┬───────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%  │ Avg       │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼────────┼───────────┼────────┼─────────┤
    │ Req/Sec   │ 26,255  │ 26,255  │ 26,687  │ 28,527 │ 26,714.14 │ 523.24 │ 26,252  │
    ├───────────┼─────────┼─────────┼─────────┼────────┼───────────┼────────┼─────────┤
    │ Bytes/Sec │ 15.6 MB │ 15.6 MB │ 15.9 MB │ 17 MB  │ 15.9 MB   │ 313 kB │ 15.6 MB │
    └───────────┴─────────┴─────────┴─────────┴────────┴───────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 0            │
    ├────────────┼──────────────┤
    │ 0.1        │ 1            │
    ├────────────┼──────────────┤
    │ 1          │ 1            │
    ├────────────┼──────────────┤
    │ 2.5        │ 2            │
    ├────────────┼──────────────┤
    │ 10         │ 2            │
    ├────────────┼──────────────┤
    │ 25         │ 3            │
    ├────────────┼──────────────┤
    │ 50         │ 3            │
    ├────────────┼──────────────┤
    │ 75         │ 4            │
    ├────────────┼──────────────┤
    │ 90         │ 4            │
    ├────────────┼──────────────┤
    │ 97.5       │ 5            │
    ├────────────┼──────────────┤
    │ 99         │ 5            │
    ├────────────┼──────────────┤
    │ 99.9       │ 7            │
    ├────────────┼──────────────┤
    │ 99.99      │ 12           │
    ├────────────┼──────────────┤
    │ 99.999     │ 15           │
    └────────────┴──────────────┘

    401k requests in 15.01s, 239 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">26,617</span>
            <span class="am-bench-kpi__sub">399,693 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">3<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 3.3 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">5<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 15 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>26,651</b> · 2 : <b>26,582</b> req/s · spread 0.3 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.4 vCPU</b>, <b>121 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>445 MB</b> · Redis <b>0.2 vCPU</b> · whole server busy <b>95 %</b>, of which kernel (network, disk) <b>28 %</b> · memory used <b>1642 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get by id with caching, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.150:38246/api/schema/bench/postgres/am_bench/public.customers_public_cached/get-by-id/2"
    Running 15s test @ http://192.168.133.150:38246/api/schema/bench/postgres/am_bench/public.customers_public_cached/get-by-id/2
    100 connections
    10 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼───────┤
    │ Latency │ 2 ms │ 3 ms │ 5 ms  │ 5 ms │ 3.25 ms │ 0.87 ms │ 15 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%    │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 25,327  │ 25,327  │ 26,607 │ 27,759  │ 26,651.2 │ 571.73 │ 25,312  │
    ├───────────┼─────────┼─────────┼────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 14.3 MB │ 14.3 MB │ 15 MB  │ 15.6 MB │ 15 MB    │ 323 kB │ 14.3 MB │
    └───────────┴─────────┴─────────┴────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 0            │
    ├────────────┼──────────────┤
    │ 0.1        │ 1            │
    ├────────────┼──────────────┤
    │ 1          │ 1            │
    ├────────────┼──────────────┤
    │ 2.5        │ 2            │
    ├────────────┼──────────────┤
    │ 10         │ 2            │
    ├────────────┼──────────────┤
    │ 25         │ 3            │
    ├────────────┼──────────────┤
    │ 50         │ 3            │
    ├────────────┼──────────────┤
    │ 75         │ 4            │
    ├────────────┼──────────────┤
    │ 90         │ 4            │
    ├────────────┼──────────────┤
    │ 97.5       │ 5            │
    ├────────────┼──────────────┤
    │ 99         │ 5            │
    ├────────────┼──────────────┤
    │ 99.9       │ 7            │
    ├────────────┼──────────────┤
    │ 99.99      │ 12           │
    ├────────────┼──────────────┤
    │ 99.999     │ 15           │
    └────────────┴──────────────┘

    400k requests in 15.01s, 225 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">27,185</span>
            <span class="am-bench-kpi__sub">416,448 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">3<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 3.1 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">5<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 17 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>27,764</b> · 2 : <b>26,606</b> req/s · spread 4.3 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.4 vCPU</b>, <b>125 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>502 MB</b> · Redis <b>0.2 vCPU</b> · whole server busy <b>95 %</b>, of which kernel (network, disk) <b>26 %</b> · memory used <b>1984 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get by id with caching, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.150:38246/api/schema/bench/mysql/am_bench/customers_public_cached/get-by-id/2"
    Running 15s test @ http://192.168.133.150:38246/api/schema/bench/mysql/am_bench/customers_public_cached/get-by-id/2
    100 connections
    10 workers

    ┌─────────┬──────┬──────┬───────┬──────┬────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg    │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼────────┼─────────┼───────┤
    │ Latency │ 2 ms │ 3 ms │ 5 ms  │ 5 ms │ 3.1 ms │ 0.88 ms │ 17 ms │
    └─────────┴──────┴──────┴───────┴──────┴────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬──────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev    │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼──────────┼─────────┤
    │ Req/Sec   │ 26,319  │ 26,319  │ 26,959  │ 32,575  │ 27,763.74 │ 1,993.71 │ 26,319  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼──────────┼─────────┤
    │ Bytes/Sec │ 14.8 MB │ 14.8 MB │ 15.2 MB │ 18.4 MB │ 15.6 MB   │ 1.12 MB  │ 14.8 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴───────────┴──────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 0            │
    ├────────────┼──────────────┤
    │ 0.1        │ 1            │
    ├────────────┼──────────────┤
    │ 1          │ 1            │
    ├────────────┼──────────────┤
    │ 2.5        │ 2            │
    ├────────────┼──────────────┤
    │ 10         │ 2            │
    ├────────────┼──────────────┤
    │ 25         │ 3            │
    ├────────────┼──────────────┤
    │ 50         │ 3            │
    ├────────────┼──────────────┤
    │ 75         │ 4            │
    ├────────────┼──────────────┤
    │ 90         │ 4            │
    ├────────────┼──────────────┤
    │ 97.5       │ 5            │
    ├────────────┼──────────────┤
    │ 99         │ 5            │
    ├────────────┼──────────────┤
    │ 99.9       │ 6            │
    ├────────────┼──────────────┤
    │ 99.99      │ 12           │
    ├────────────┼──────────────┤
    │ 99.999     │ 15           │
    └────────────┴──────────────┘

    417k requests in 15.01s, 234 MB read
    ```

    </div>

### Get by id with caching : both tokens

With `x-am-authorization` and `x-am-user-authorization`, both checked on every request. Each answer : 278 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">20,887</span>
            <span class="am-bench-kpi__sub">313,831 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">4<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 4.3 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">7<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 18 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>20,852</b> · 2 : <b>20,922</b> req/s · spread 0.3 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.5 vCPU</b>, <b>127 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>477 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>97 %</b>, of which kernel (network, disk) <b>22 %</b> · memory used <b>1484 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get by id with caching, both tokens · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.150:38246/api/schema/bench/mongodb/am_bench/customers_cached/get-by-id/60ae2488c37cd955cc144161"
    Running 15s test @ http://192.168.133.150:38246/api/schema/bench/mongodb/am_bench/customers_cached/get-by-id/60ae2488c37cd955cc144161
    100 connections
    10 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼───────┤
    │ Latency │ 2 ms │ 4 ms │ 6 ms  │ 7 ms │ 4.28 ms │ 1.09 ms │ 18 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Req/Sec   │ 20,591  │ 20,591  │ 20,831  │ 21,599  │ 20,922.14 │ 294.96 │ 20,587  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Bytes/Sec │ 12.3 MB │ 12.3 MB │ 12.4 MB │ 12.9 MB │ 12.5 MB   │ 178 kB │ 12.3 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴───────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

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
    │ 50         │ 4            │
    ├────────────┼──────────────┤
    │ 75         │ 5            │
    ├────────────┼──────────────┤
    │ 90         │ 6            │
    ├────────────┼──────────────┤
    │ 97.5       │ 6            │
    ├────────────┼──────────────┤
    │ 99         │ 7            │
    ├────────────┼──────────────┤
    │ 99.9       │ 8            │
    ├────────────┼──────────────┤
    │ 99.99      │ 13           │
    ├────────────┼──────────────┤
    │ 99.999     │ 16           │
    └────────────┴──────────────┘

    314k requests in 15.01s, 187 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">21,238</span>
            <span class="am-bench-kpi__sub">316,378 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">4<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 4.2 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">7<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 17 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>21,093</b> · 2 : <b>21,383</b> req/s · spread 1.4 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.5 vCPU</b>, <b>120 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>445 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>97 %</b>, of which kernel (network, disk) <b>23 %</b> · memory used <b>1644 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get by id with caching, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.150:38246/api/schema/bench/postgres/am_bench/public.customers_cached/get-by-id/2"
    Running 15s test @ http://192.168.133.150:38246/api/schema/bench/postgres/am_bench/public.customers_cached/get-by-id/2
    100 connections
    10 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼───────┤
    │ Latency │ 2 ms │ 4 ms │ 6 ms  │ 7 ms │ 4.24 ms │ 1.07 ms │ 17 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Req/Sec   │ 20,879  │ 20,879  │ 21,055  │ 21,471  │ 21,092.8 │ 148.64  │ 20,864  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Bytes/Sec │ 11.7 MB │ 11.7 MB │ 11.9 MB │ 12.1 MB │ 11.9 MB  │ 85.5 kB │ 11.7 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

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
    │ 50         │ 4            │
    ├────────────┼──────────────┤
    │ 75         │ 5            │
    ├────────────┼──────────────┤
    │ 90         │ 6            │
    ├────────────┼──────────────┤
    │ 97.5       │ 6            │
    ├────────────┼──────────────┤
    │ 99         │ 7            │
    ├────────────┼──────────────┤
    │ 99.9       │ 8            │
    ├────────────┼──────────────┤
    │ 99.99      │ 14           │
    ├────────────┼──────────────┤
    │ 99.999     │ 16           │
    └────────────┴──────────────┘

    316k requests in 15.02s, 178 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">22,684</span>
            <span class="am-bench-kpi__sub">345,677 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">4<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 3.8 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">6<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 15 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>23,046</b> · 2 : <b>22,322</b> req/s · spread 3.2 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.5 vCPU</b>, <b>126 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>502 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>97 %</b>, of which kernel (network, disk) <b>23 %</b> · memory used <b>1984 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get by id with caching, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.150:38246/api/schema/bench/mysql/am_bench/customers_cached/get-by-id/2"
    Running 15s test @ http://192.168.133.150:38246/api/schema/bench/mysql/am_bench/customers_cached/get-by-id/2
    100 connections
    10 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬───────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼───────┼───────┤
    │ Latency │ 2 ms │ 4 ms │ 6 ms  │ 6 ms │ 3.84 ms │ 1 ms  │ 15 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴───────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Req/Sec   │ 22,255  │ 22,255  │ 22,895  │ 25,599  │ 23,045.87 │ 827.62 │ 22,254  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Bytes/Sec │ 12.5 MB │ 12.5 MB │ 12.9 MB │ 14.4 MB │ 13 MB     │ 466 kB │ 12.5 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴───────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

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
    │ 25         │ 3            │
    ├────────────┼──────────────┤
    │ 50         │ 4            │
    ├────────────┼──────────────┤
    │ 75         │ 4            │
    ├────────────┼──────────────┤
    │ 90         │ 5            │
    ├────────────┼──────────────┤
    │ 97.5       │ 6            │
    ├────────────┼──────────────┤
    │ 99         │ 6            │
    ├────────────┼──────────────┤
    │ 99.9       │ 8            │
    ├────────────┼──────────────┤
    │ 99.99      │ 12           │
    ├────────────┼──────────────┤
    │ 99.999     │ 15           │
    └────────────┴──────────────┘

    346k requests in 15.01s, 195 MB read
    ```

    </div>

## Insert one row

`POST …/<table>/save-single-or-multiple` with one row of 9 columns in the body : the schema checks and converts it, the database writes it, and the saved row is answered. [About this API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-save-single-or-multiple-api.html).

No token : the API is public. Each answer : 277 bytes (MongoDB), status 201.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">3,198</span>
            <span class="am-bench-kpi__sub">47,640 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">30<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 31.0 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">63<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 143 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>3,177</b> · 2 : <b>3,219</b> req/s · spread 1.3 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.3 vCPU</b>, <b>130 MB</b> RSS · MongoDB <b>2.1 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>476 MB</b> · whole server busy <b>96 %</b>, of which kernel (network, disk) <b>28 %</b> · memory used <b>1412 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · insert one row, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -m POST -b '{"customer_id":1,"first_name":"BENCH","last_name":"INSERT","phone":1123456789,"last_update":"2006-02-15T04:34:00.330Z","pincode":111111,"shipping_id":2,"dob":"2022-10-30T03:25:03.000Z","country":"India"}' -H "content-type: application/json" "http://192.168.133.150:38246/api/schema/bench/mongodb/am_bench/inserts_public/save-single-or-multiple"
    Running 15s test @ http://192.168.133.150:38246/api/schema/bench/mongodb/am_bench/inserts_public/save-single-or-multiple
    100 connections
    10 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬──────────┬────────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev    │ Max    │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼──────────┼────────┤
    │ Latency │ 15 ms │ 30 ms │ 53 ms │ 63 ms │ 30.96 ms │ 10.01 ms │ 143 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴──────────┴────────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Req/Sec   │ 3,063   │ 3,063   │ 3,163   │ 3,375   │ 3,176.47 │ 71.37   │ 3,062   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Bytes/Sec │ 1.83 MB │ 1.83 MB │ 1.89 MB │ 2.02 MB │ 1.9 MB   │ 42.6 kB │ 1.83 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 2            │
    ├────────────┼──────────────┤
    │ 0.01       │ 6            │
    ├────────────┼──────────────┤
    │ 0.1        │ 9            │
    ├────────────┼──────────────┤
    │ 1          │ 13           │
    ├────────────┼──────────────┤
    │ 2.5        │ 15           │
    ├────────────┼──────────────┤
    │ 10         │ 20           │
    ├────────────┼──────────────┤
    │ 25         │ 24           │
    ├────────────┼──────────────┤
    │ 50         │ 30           │
    ├────────────┼──────────────┤
    │ 75         │ 36           │
    ├────────────┼──────────────┤
    │ 90         │ 43           │
    ├────────────┼──────────────┤
    │ 97.5       │ 53           │
    ├────────────┼──────────────┤
    │ 99         │ 63           │
    ├────────────┼──────────────┤
    │ 99.9       │ 89           │
    ├────────────┼──────────────┤
    │ 99.99      │ 122          │
    ├────────────┼──────────────┤
    │ 99.999     │ 143          │
    └────────────┴──────────────┘

    48k requests in 15.02s, 28.5 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">3,969</span>
            <span class="am-bench-kpi__sub">60,055 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">24<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 24.5 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">28<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 34 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>4,004</b> · 2 : <b>3,935</b> req/s · spread 1.8 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.5 vCPU</b>, <b>123 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>1.4 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>444 MB</b> · whole server busy <b>91 %</b>, of which kernel (network, disk) <b>32 %</b> · memory used <b>1646 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · insert one row, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -m POST -b '{"first_name":"BENCH","last_name":"INSERT","phone":1123456789,"last_update":"2006-02-15T04:34:00.330Z","pincode":111111,"shipping_id":2,"dob":"2022-10-30T03:25:03.000Z","country":"India"}' -H "content-type: application/json" "http://192.168.133.150:38246/api/schema/bench/postgres/am_bench/public.inserts_public/save-single-or-multiple"
    Running 15s test @ http://192.168.133.150:38246/api/schema/bench/postgres/am_bench/public.inserts_public/save-single-or-multiple
    100 connections
    10 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 23 ms │ 24 ms │ 27 ms │ 28 ms │ 24.46 ms │ 1.51 ms │ 34 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Req/Sec   │ 3,883   │ 3,883   │ 4,009   │ 4,059   │ 4,004.07 │ 46.53   │ 3,883   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Bytes/Sec │ 2.21 MB │ 2.21 MB │ 2.28 MB │ 2.31 MB │ 2.28 MB  │ 26.4 kB │ 2.21 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 2            │
    ├────────────┼──────────────┤
    │ 0.01       │ 2            │
    ├────────────┼──────────────┤
    │ 0.1        │ 6            │
    ├────────────┼──────────────┤
    │ 1          │ 22           │
    ├────────────┼──────────────┤
    │ 2.5        │ 23           │
    ├────────────┼──────────────┤
    │ 10         │ 23           │
    ├────────────┼──────────────┤
    │ 25         │ 24           │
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
    │ 99.9       │ 31           │
    ├────────────┼──────────────┤
    │ 99.99      │ 33           │
    ├────────────┼──────────────┤
    │ 99.999     │ 34           │
    └────────────┴──────────────┘

    60k requests in 15.01s, 34.2 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">3,181</span>
            <span class="am-bench-kpi__sub">47,899 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">31<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 30.8 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">35<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 40 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>3,194</b> · 2 : <b>3,168</b> req/s · spread 0.8 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.3 vCPU</b>, <b>128 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>1.2 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>502 MB</b> · whole server busy <b>84 %</b>, of which kernel (network, disk) <b>33 %</b> · memory used <b>1989 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · insert one row, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -m POST -b '{"first_name":"BENCH","last_name":"INSERT","phone":1123456789,"last_update":"2006-02-15T04:34:00.330Z","pincode":111111,"shipping_id":2,"dob":"2022-10-30T03:25:03.000Z","country":"India"}' -H "content-type: application/json" "http://192.168.133.150:38246/api/schema/bench/mysql/am_bench/inserts_public/save-single-or-multiple"
    Running 15s test @ http://192.168.133.150:38246/api/schema/bench/mysql/am_bench/inserts_public/save-single-or-multiple
    100 connections
    10 workers

    ┌─────────┬───────┬───────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 28 ms │ 31 ms │ 34 ms │ 35 ms │ 30.8 ms │ 1.98 ms │ 40 ms │
    └─────────┴───────┴───────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Req/Sec   │ 3,065   │ 3,065   │ 3,199   │ 3,315   │ 3,193.8 │ 57.59   │ 3,064   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Bytes/Sec │ 1.74 MB │ 1.74 MB │ 1.82 MB │ 1.89 MB │ 1.82 MB │ 32.7 kB │ 1.74 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 2            │
    ├────────────┼──────────────┤
    │ 0.01       │ 3            │
    ├────────────┼──────────────┤
    │ 0.1        │ 5            │
    ├────────────┼──────────────┤
    │ 1          │ 28           │
    ├────────────┼──────────────┤
    │ 2.5        │ 28           │
    ├────────────┼──────────────┤
    │ 10         │ 29           │
    ├────────────┼──────────────┤
    │ 25         │ 30           │
    ├────────────┼──────────────┤
    │ 50         │ 31           │
    ├────────────┼──────────────┤
    │ 75         │ 32           │
    ├────────────┼──────────────┤
    │ 90         │ 33           │
    ├────────────┼──────────────┤
    │ 97.5       │ 34           │
    ├────────────┼──────────────┤
    │ 99         │ 35           │
    ├────────────┼──────────────┤
    │ 99.9       │ 37           │
    ├────────────┼──────────────┤
    │ 99.99      │ 38           │
    ├────────────┼──────────────┤
    │ 99.999     │ 40           │
    └────────────┴──────────────┘

    48k requests in 15.02s, 27.3 MB read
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
            <span class="am-bench-kpi__value">26,046</span>
            <span class="am-bench-kpi__sub">394,004 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">3<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 3.3 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">6<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 16 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>26,268</b> · 2 : <b>25,824</b> req/s · spread 1.7 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.9 vCPU</b>, <b>123 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>601 MB</b> · whole server busy <b>99 %</b>, of which kernel (network, disk) <b>23 %</b> · memory used <b>1578 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · custom API without a database, in the server (lean code) · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.150:38246/api/custom-api/bench/bench_no_db"
    Running 15s test @ http://192.168.133.150:38246/api/custom-api/bench/bench_no_db
    100 connections
    10 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼───────┤
    │ Latency │ 1 ms │ 3 ms │ 6 ms  │ 6 ms │ 3.31 ms │ 1.32 ms │ 16 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Req/Sec   │ 25,935  │ 25,935  │ 26,143  │ 27,055  │ 26,268.27 │ 311    │ 25,931  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Bytes/Sec │ 10.3 MB │ 10.3 MB │ 10.4 MB │ 10.8 MB │ 10.5 MB   │ 124 kB │ 10.3 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴───────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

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
    │ 2.5        │ 1            │
    ├────────────┼──────────────┤
    │ 10         │ 2            │
    ├────────────┼──────────────┤
    │ 25         │ 2            │
    ├────────────┼──────────────┤
    │ 50         │ 3            │
    ├────────────┼──────────────┤
    │ 75         │ 4            │
    ├────────────┼──────────────┤
    │ 90         │ 5            │
    ├────────────┼──────────────┤
    │ 97.5       │ 6            │
    ├────────────┼──────────────┤
    │ 99         │ 6            │
    ├────────────┼──────────────┤
    │ 99.9       │ 8            │
    ├────────────┼──────────────┤
    │ 99.99      │ 12           │
    ├────────────┼──────────────┤
    │ 99.999     │ 14           │
    └────────────┴──────────────┘

    394k requests in 15.01s, 157 MB read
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
            <span class="am-bench-kpi__value">17,702</span>
            <span class="am-bench-kpi__sub">265,205 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">5<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 5.2 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">10<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 17 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>17,723</b> · 2 : <b>17,681</b> req/s · spread 0.2 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.0 vCPU</b>, <b>125 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · sandboxes <b>0.9 vCPU</b>, <b>600 MB</b> · whole server busy <b>98 %</b>, of which kernel (network, disk) <b>21 %</b> · memory used <b>1594 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · custom API without a database, in the sandbox · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.150:38246/api/custom-api/bench/bench_sandbox_no_db"
    Running 15s test @ http://192.168.133.150:38246/api/custom-api/bench/bench_sandbox_no_db
    100 connections
    10 workers

    ┌─────────┬──────┬──────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 2 ms │ 5 ms │ 9 ms  │ 10 ms │ 5.16 ms │ 1.86 ms │ 17 ms │
    └─────────┴──────┴──────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼─────────┼─────────┤
    │ Req/Sec   │ 17,455  │ 17,455  │ 17,615  │ 18,127  │ 17,680.54 │ 177.97  │ 17,455  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼─────────┼─────────┤
    │ Bytes/Sec │ 7.21 MB │ 7.21 MB │ 7.27 MB │ 7.48 MB │ 7.3 MB    │ 73.2 kB │ 7.21 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴───────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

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
    │ 90         │ 8            │
    ├────────────┼──────────────┤
    │ 97.5       │ 9            │
    ├────────────┼──────────────┤
    │ 99         │ 10           │
    ├────────────┼──────────────┤
    │ 99.9       │ 12           │
    ├────────────┼──────────────┤
    │ 99.99      │ 15           │
    ├────────────┼──────────────┤
    │ 99.999     │ 17           │
    └────────────┴──────────────┘

    265k requests in 15.01s, 110 MB read
    ```

    </div>

## More connections

*Get all, public* and *Get by id with caching, public* on MongoDB, one run of 15 seconds for each number of connections. More clients at once wait longer for their answer, and the server keeps answering them all.

### Get all, public, by connections

<figure class="am-bench-chart" aria-label="Get all, public, MongoDB : requests per second by connections">
    <figcaption class="am-bench-chart__head"><strong>Get all, public, MongoDB : requests per second by connections</strong></figcaption>
    <div class="am-bench-row"><span class="am-bench-row__label">10 connections<small>p50 1 ms · p99 3 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:68.2%"></span><span class="am-bench-bar__value">5,580</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">50 connections<small>p50 6 ms · p99 16 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:83.3%"></span><span class="am-bench-bar__value">6,813</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">100 connections<small>p50 14 ms · p99 34 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:83.3%"></span><span class="am-bench-bar__value">6,814</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">250 connections<small>p50 35 ms · p99 56 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:85.0%"></span><span class="am-bench-bar__value">6,952</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">500 connections<small>p50 76 ms · p99 95 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:79.9%"></span><span class="am-bench-bar__value">6,538</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">1,000 connections<small>p50 152 ms · p99 174 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:79.8%"></span><span class="am-bench-bar__value">6,525</span></span></span></div>
</figure>

| Connections | Requests / second | p50 | p99 | Max | Errors | Server busy | API Maker RSS |
|--:|--:|--:|--:|--:|--:|--:|--:|
| 10 | **5,580** | 1 ms | 3 ms | 8 ms | 0 | 87 % | 123 MB |
| 50 | **6,813** | 6 ms | 16 ms | 34 ms | 0 | 98 % | 126 MB |
| 100 | **6,814** | 14 ms | 34 ms | 84 ms | 0 | 99 % | 131 MB |
| 250 | **6,952** | 35 ms | 56 ms | 96 ms | 0 | 99 % | 144 MB |
| 500 | **6,538** | 76 ms | 95 ms | 141 ms | 0 | 99 % | 157 MB |
| 1,000 | **6,525** | 152 ms | 174 ms | 224 ms | 0 | 99 % | 196 MB |

### Get by id with caching, public, by connections

<figure class="am-bench-chart" aria-label="Get by id with caching, public, MongoDB : requests per second by connections">
    <figcaption class="am-bench-chart__head"><strong>Get by id with caching, public, MongoDB : requests per second by connections</strong></figcaption>
    <div class="am-bench-row"><span class="am-bench-row__label">10 connections<small>p50 0 ms · p99 1 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:32.2%"></span><span class="am-bench-bar__value">11,584</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">50 connections<small>p50 1 ms · p99 3 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:69.3%"></span><span class="am-bench-bar__value">24,945</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">100 connections<small>p50 3 ms · p99 5 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:78.2%"></span><span class="am-bench-bar__value">28,147</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">250 connections<small>p50 8 ms · p99 12 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:85.0%"></span><span class="am-bench-bar__value">30,600</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">500 connections<small>p50 16 ms · p99 22 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:83.1%"></span><span class="am-bench-bar__value">29,908</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">1,000 connections<small>p50 36 ms · p99 46 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:75.1%"></span><span class="am-bench-bar__value">27,033</span></span></span></div>
</figure>

| Connections | Requests / second | p50 | p99 | Max | Errors | Server busy | API Maker RSS |
|--:|--:|--:|--:|--:|--:|--:|--:|
| 10 | **11,584** | 0 ms | 1 ms | 6 ms | 0 | 68 % | 131 MB |
| 50 | **24,945** | 1 ms | 3 ms | 10 ms | 0 | 91 % | 131 MB |
| 100 | **28,147** | 3 ms | 5 ms | 15 ms | 0 | 95 % | 134 MB |
| 250 | **30,600** | 8 ms | 12 ms | 31 ms | 0 | 97 % | 143 MB |
| 500 | **29,908** | 16 ms | 22 ms | 49 ms | 0 | 97 % | 157 MB |
| 1,000 | **27,033** | 36 ms | 46 ms | 101 ms | 0 | 97 % | 184 MB |

## Questions

### How many requests per second can API Maker serve on 4 shared vCPUs ?

On this 8 GB server, with the database on the same machine : 7,423 requests per second for a whole table of ten rows on MongoDB (PostgreSQL 8,395 · MySQL 9,375), 8,076 for one row by its id, and 26,444 when the answer is cached in Redis. A custom API in TypeScript which reads the table answers 5,178 requests per second when API Maker runs it itself (lean code), 4,649 when it runs in the sandbox of the account.

### How much memory does API Maker use ?

The API Maker process held 109 MB at rest and 142 MB at most under load on this server, in RAM. The rest of the memory went to the databases (MongoDB, Redis, PostgreSQL or MySQL), the sandboxes which run the code of the account, and Linux itself.

### Do the two tokens slow the APIs down ?

API Maker checks both tokens (x-am-authorization and x-am-user-authorization) and the groups of the API user on every request. Get all with both tokens answered 7,021 requests per second on MongoDB (public : 7,423), 7,680 requests per second on PostgreSQL (public : 8,395), 8,338 requests per second on MySQL (public : 9,375). The checks show most where the database does no work : a cached get all answered 20,550 requests per second with both tokens against 26,115 public on MongoDB.

### What does a pre hook cost ?

A pre hook runs code of the account before the API ; a lean hook like this one runs in the server itself, with QuickJS. Get all with a row scoping pre hook answered 5,327 requests per second on MongoDB, against 7,021 for the same API without the hook. On 4 vCPUs, the API, the hook and the database share the same 4 vCPUs.

### Can I run these benchmarks myself ?

Yes : [How API Maker is benchmarked](/v4/docs/benchmarks/methodology.html) gives the dataset, the settings of every API and the exact autocannon commands.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "How many requests per second can API Maker serve on 4 shared vCPUs ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "On this 8 GB server, with the database on the same machine : 7,423 requests per second for a whole table of ten rows on MongoDB (PostgreSQL 8,395 · MySQL 9,375), 8,076 for one row by its id, and 26,444 when the answer is cached in Redis. A custom API in TypeScript which reads the table answers 5,178 requests per second when API Maker runs it itself (lean code), 4,649 when it runs in the sandbox of the account."
      }
    },
    {
      "@type": "Question",
      "name": "How much memory does API Maker use ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "The API Maker process held 109 MB at rest and 142 MB at most under load on this server, in RAM. The rest of the memory went to the databases (MongoDB, Redis, PostgreSQL or MySQL), the sandboxes which run the code of the account, and Linux itself."
      }
    },
    {
      "@type": "Question",
      "name": "Do the two tokens slow the APIs down ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "API Maker checks both tokens (x-am-authorization and x-am-user-authorization) and the groups of the API user on every request. Get all with both tokens answered 7,021 requests per second on MongoDB (public : 7,423), 7,680 requests per second on PostgreSQL (public : 8,395), 8,338 requests per second on MySQL (public : 9,375). The checks show most where the database does no work : a cached get all answered 20,550 requests per second with both tokens against 26,115 public on MongoDB."
      }
    },
    {
      "@type": "Question",
      "name": "What does a pre hook cost ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "A pre hook runs code of the account before the API ; a lean hook like this one runs in the server itself, with QuickJS. Get all with a row scoping pre hook answered 5,327 requests per second on MongoDB, against 7,021 for the same API without the hook. On 4 vCPUs, the API, the hook and the database share the same 4 vCPUs."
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
