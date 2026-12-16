---
title: "API Maker benchmark : 4 vCPU, 8 GB RAM (Linode dedicated CPU)"
description: "API Maker on 4 dedicated vCPUs, 8 GB (Linode) : 7,614 req/s get all, 32,588 cached, on MongoDB, PostgreSQL and MySQL, with memory and autocannon output."
keywords: API Maker benchmark, 4 vCPU, 8 GB RAM, Linode dedicated CPU, requests per second, autocannon, MongoDB, PostgreSQL, MySQL, REST API performance, pre hook, caching, memory usage, Rust API server
---

<nav class="am-bench-switch" aria-label="Benchmark servers"><div class="am-bench-switch__row am-bench-switch__row--shared"><span class="am-bench-switch__group">Shared CPU</span><div class="am-bench-switch__items"><a class="am-bench-switch__item" href="/v4/docs/benchmarks/linode-shared-1-vcpu-1gb.html">1 vCPU<small>1 GB · $5</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/linode-shared-2-vcpu-4gb.html">2 vCPU<small>4 GB · $24</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/linode-shared-4-vcpu-8gb.html">4 vCPU<small>8 GB · $48</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/linode-shared-8-vcpu-32gb.html">8 vCPU<small>32 GB · $192</small></a></div></div><div class="am-bench-switch__row am-bench-switch__row--dedicated"><span class="am-bench-switch__group">Dedicated CPU</span><div class="am-bench-switch__items"><a class="am-bench-switch__item" href="/v4/docs/benchmarks/linode-dedicated-2-vcpu-4gb.html">2 vCPU<small>4 GB · $36</small></a><a class="am-bench-switch__item is-current" href="/v4/docs/benchmarks/linode-dedicated-4-vcpu-8gb.html" aria-current="page">4 vCPU<small>8 GB · $72</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/linode-dedicated-8-vcpu-16gb.html">8 vCPU<small>16 GB · $144</small></a></div></div><div class="am-bench-switch__row am-bench-switch__row--compare"><span class="am-bench-switch__group">Compare</span><div class="am-bench-switch__items"><a class="am-bench-switch__item am-bench-switch__item--all" href="/v4/docs/benchmarks/summary.html">All results<small>every server side by side</small></a></div></div></nav>

<div class="am-hero am-bench-hero">
    <div class="am-hero__eyebrow"><i></i> Benchmark · Linode (Akamai Cloud) · Dedicated CPU · 12 October 2026</div>
    <h1 class="am-hero__title">4 vCPU, 8 GB RAM : <span>7,614 to 10,000 requests per second</span> for a whole table.</h1>
    <p class="am-hero__lead">API Maker 4.0.0 on a Linode Dedicated 8 GB (g6-dedicated-4) : 4 dedicated vCPUs and 8 GB of RAM at $72 a month, its databases on the same machine. Every API was loaded for 15 seconds by autocannon from a second server, two times, on MongoDB, PostgreSQL and MySQL, public and with two tokens, while the server sampled the memory and CPU of every part each second.</p>
    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Get all · MongoDB</span>
            <span class="am-bench-kpi__value">7,614<small>req/s</small></span>
            <span class="am-bench-kpi__sub">PostgreSQL 8,912 · MySQL 10,000</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Get by id, cached</span>
            <span class="am-bench-kpi__value">32,588<small>req/s</small></span>
            <span class="am-bench-kpi__sub">answered from Redis · PostgreSQL 33,015 · MySQL 32,897</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Custom API · MongoDB</span>
            <span class="am-bench-kpi__value">5,228<small>req/s</small></span>
            <span class="am-bench-kpi__sub">TypeScript, lean : run in the server · in the sandbox 4,491</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">API Maker memory</span>
            <span class="am-bench-kpi__value">104<small>MB</small></span>
            <span class="am-bench-kpi__sub">at rest · 140 MB at most under load</span>
        </div>
    </div>
</div>

## The server

<div class="am-facts" markdown>

| | |
|---|---|
| Server | Linode (Akamai Cloud), Dedicated 8 GB (g6-dedicated-4), dedicated cpu, $72 / month |
| CPU | AMD EPYC 7642 48-Core Processor, 4 dedicated vCPUs (KVM)<br><small>KVM guest, 1 thread per core · L1d 256 KiB (4 instances) · L2 2 MiB (4 instances) · L3 64 MiB (4 instances) · BogoMIPS 4599.99</small> |
| Memory | 8 GB (7,941 MB usable), swap 8.3 GB (496 MB of Linode + 7.8 GB made by the installer) |
| Disk, region | 160 GB SSD, Mumbai, India (ap-west) |
| System | Ubuntu 24.04.4 LTS, Linux 6.8.0-134, Docker 29.9.0 |
| API Maker | 4.0.0 : release build of api_maker_be_rust 864bb64 (opt-level 3, fat LTO), installed by its installer (https://apimaker.dev/v4/install.sh), no reverse proxy |
| Settings | the defaults of the installer (lean code of the account runs in the server with QuickJS : sandbox.codeInServer), and the sandboxes kept running for the whole run (removeSandboxInactiveSinceMinutes 1440) |
| Databases | MongoDB 8.0.10 (the MongoDB of API Maker, a replica set of one member, in Docker) · Redis 7.0.5 (the Redis of API Maker, in Docker) · PostgreSQL 18.6 (official image postgres:18, max_connections 500) · MySQL 8.4.11 (official image mysql:8.4, max_connections 500) : all on the same server |
| Sandboxes | TypeScript on Node.js 24.21.0 (an image of 403 MB built by API Maker), 2 sandboxes of the account (its sandbox count), each opening up to 4 runners when it is busy (one per vCPU) |
| Load generator | Dedicated 32 GB (g6-dedicated-16) : AMD EPYC 7642 48-Core Processor, 16 dedicated vCPUs, Ubuntu 24.04.4 LTS, Node.js 24.21.0, autocannon 8.0.0 with 10 worker threads |
| Network | Private network of the same data centre, round trip 0.32 ms (ping) |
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

<figure class="am-bench-chart" aria-label="Requests per second · 4 vCPU, 8 GB RAM, dedicated CPU">
    <figcaption class="am-bench-chart__head"><strong>Requests per second · 4 vCPU, 8 GB RAM, dedicated CPU</strong><span class="am-bench-chart__legend"><span><i class="am-bench-key am-bench-key--mongodb"></i>MongoDB</span><span><i class="am-bench-key am-bench-key--postgres"></i>PostgreSQL</span><span><i class="am-bench-key am-bench-key--mysql"></i>MySQL</span></span></figcaption>
    <div class="am-bench-row"><span class="am-bench-row__label">Get all<small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:19.6%"></span><span class="am-bench-bar__value">7,614</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:22.9%"></span><span class="am-bench-bar__value">8,912</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:25.7%"></span><span class="am-bench-bar__value">10,000</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get all<small>both tokens</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:18.6%"></span><span class="am-bench-bar__value">7,220</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:21.2%"></span><span class="am-bench-bar__value">8,245</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:23.8%"></span><span class="am-bench-bar__value">9,236</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get all with caching<small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:76.6%"></span><span class="am-bench-bar__value">29,762</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:77.8%"></span><span class="am-bench-bar__value">30,205</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:77.8%"></span><span class="am-bench-bar__value">30,217</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get all with caching<small>both tokens</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:60.8%"></span><span class="am-bench-bar__value">23,619</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:62.3%"></span><span class="am-bench-bar__value">24,179</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:61.9%"></span><span class="am-bench-bar__value">24,025</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get all by stream<small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:18.9%"></span><span class="am-bench-bar__value">7,342</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:23.4%"></span><span class="am-bench-bar__value">9,098</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:24.4%"></span><span class="am-bench-bar__value">9,458</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get all by stream<small>both tokens</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:17.8%"></span><span class="am-bench-bar__value">6,933</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:21.9%"></span><span class="am-bench-bar__value">8,490</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:22.5%"></span><span class="am-bench-bar__value">8,733</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Custom API calling get all <span class="am-bench-engine am-bench-engine--quickjs" tabindex="0" aria-label="QuickJS : in the server itself. This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest." data-am-tip-title="QuickJS : in the server itself" data-am-tip="This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest.">QuickJS</span><small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:13.5%"></span><span class="am-bench-bar__value">5,228</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:15.2%"></span><span class="am-bench-bar__value">5,886</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:16.8%"></span><span class="am-bench-bar__value">6,513</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Custom API calling get all <span class="am-bench-engine am-bench-engine--quickjs" tabindex="0" aria-label="QuickJS : in the server itself. This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest." data-am-tip-title="QuickJS : in the server itself" data-am-tip="This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest.">QuickJS</span><small>both tokens</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:12.7%"></span><span class="am-bench-bar__value">4,933</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:14.0%"></span><span class="am-bench-bar__value">5,442</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:15.5%"></span><span class="am-bench-bar__value">6,032</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Custom API in the sandbox <span class="am-bench-engine am-bench-engine--sandbox" tabindex="0" aria-label="Sandbox : a container of the account. This code runs in the sandbox of the account, a container with Node.js 24 : the request goes from API Maker to a runner of the sandbox and back. Code which needs more than lean code (a package, the time of the machine, g.shared) runs here." data-am-tip-title="Sandbox : a container of the account" data-am-tip="This code runs in the sandbox of the account, a container with Node.js 24 : the request goes from API Maker to a runner of the sandbox and back. Code which needs more than lean code (a package, the time of the machine, g.shared) runs here.">Sandbox</span><small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:11.6%"></span><span class="am-bench-bar__value">4,491</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:12.0%"></span><span class="am-bench-bar__value">4,673</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:13.3%"></span><span class="am-bench-bar__value">5,174</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get all with a pre hook <span class="am-bench-engine am-bench-engine--quickjs" tabindex="0" aria-label="QuickJS : in the server itself. This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest." data-am-tip-title="QuickJS : in the server itself" data-am-tip="This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest.">QuickJS</span><small>both tokens</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:14.1%"></span><span class="am-bench-bar__value">5,460</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:16.2%"></span><span class="am-bench-bar__value">6,280</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:17.6%"></span><span class="am-bench-bar__value">6,820</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get by id<small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:22.6%"></span><span class="am-bench-bar__value">8,777</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:24.9%"></span><span class="am-bench-bar__value">9,655</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:27.4%"></span><span class="am-bench-bar__value">10,654</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get by id<small>both tokens</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:21.1%"></span><span class="am-bench-bar__value">8,182</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:22.6%"></span><span class="am-bench-bar__value">8,790</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:25.1%"></span><span class="am-bench-bar__value">9,758</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get by id with caching<small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:83.9%"></span><span class="am-bench-bar__value">32,588</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:85.0%"></span><span class="am-bench-bar__value">33,015</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:84.7%"></span><span class="am-bench-bar__value">32,897</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get by id with caching<small>both tokens</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:65.7%"></span><span class="am-bench-bar__value">25,516</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:66.6%"></span><span class="am-bench-bar__value">25,875</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:66.5%"></span><span class="am-bench-bar__value">25,837</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Insert one row<small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:9.2%"></span><span class="am-bench-bar__value">3,574</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:10.9%"></span><span class="am-bench-bar__value">4,236</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:8.9%"></span><span class="am-bench-bar__value">3,462</span></span></span></div>
</figure>

| API | Access | MongoDB | PostgreSQL | MySQL |
|---|---|--:|--:|--:|
| [Get all](#get-all) | Public | **7,614** <small>p99 28 ms</small> | **8,912** <small>p99 13 ms</small> | **10,000** <small>p99 11 ms</small> |
| [Get all](#get-all) | Both tokens | **7,220** <small>p99 27 ms</small> | **8,245** <small>p99 14 ms</small> | **9,236** <small>p99 12 ms</small> |
| [Get all with caching](#get-all-with-caching) | Public | **29,762** <small>p99 5 ms</small> | **30,205** <small>p99 5 ms</small> | **30,217** <small>p99 5 ms</small> |
| [Get all with caching](#get-all-with-caching) | Both tokens | **23,619** <small>p99 6 ms</small> | **24,179** <small>p99 6 ms</small> | **24,025** <small>p99 6 ms</small> |
| [Get all by stream](#get-all-by-stream) | Public | **7,342** <small>p99 27 ms</small> | **9,098** <small>p99 13 ms</small> | **9,458** <small>p99 12 ms</small> |
| [Get all by stream](#get-all-by-stream) | Both tokens | **6,933** <small>p99 26 ms</small> | **8,490** <small>p99 13 ms</small> | **8,733** <small>p99 13 ms</small> |
| [Custom API calling get all](#custom-api-calling-get-all) <span class="am-bench-engine am-bench-engine--quickjs" tabindex="0" aria-label="QuickJS : in the server itself. This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest." data-am-tip-title="QuickJS : in the server itself" data-am-tip="This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest.">QuickJS</span> | Public | **5,228** <small>p99 32 ms</small> | **5,886** <small>p99 19 ms</small> | **6,513** <small>p99 17 ms</small> |
| [Custom API calling get all](#custom-api-calling-get-all) <span class="am-bench-engine am-bench-engine--quickjs" tabindex="0" aria-label="QuickJS : in the server itself. This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest." data-am-tip-title="QuickJS : in the server itself" data-am-tip="This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest.">QuickJS</span> | Both tokens | **4,933** <small>p99 35 ms</small> | **5,442** <small>p99 21 ms</small> | **6,032** <small>p99 19 ms</small> |
| [Custom API in the sandbox](#custom-api-in-the-sandbox) <span class="am-bench-engine am-bench-engine--sandbox" tabindex="0" aria-label="Sandbox : a container of the account. This code runs in the sandbox of the account, a container with Node.js 24 : the request goes from API Maker to a runner of the sandbox and back. Code which needs more than lean code (a package, the time of the machine, g.shared) runs here." data-am-tip-title="Sandbox : a container of the account" data-am-tip="This code runs in the sandbox of the account, a container with Node.js 24 : the request goes from API Maker to a runner of the sandbox and back. Code which needs more than lean code (a package, the time of the machine, g.shared) runs here.">Sandbox</span> | Public | **4,491** <small>p99 41 ms</small> | **4,673** <small>p99 38 ms</small> | **5,174** <small>p99 35 ms</small> |
| [Get all with a pre hook](#get-all-with-a-pre-hook) <span class="am-bench-engine am-bench-engine--quickjs" tabindex="0" aria-label="QuickJS : in the server itself. This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest." data-am-tip-title="QuickJS : in the server itself" data-am-tip="This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest.">QuickJS</span> | Both tokens | **5,460** <small>p99 31 ms</small> | **6,280** <small>p99 18 ms</small> | **6,820** <small>p99 17 ms</small> |
| [Get by id](#get-by-id) | Public | **8,777** <small>p99 22 ms</small> | **9,655** <small>p99 12 ms</small> | **10,654** <small>p99 11 ms</small> |
| [Get by id](#get-by-id) | Both tokens | **8,182** <small>p99 22 ms</small> | **8,790** <small>p99 13 ms</small> | **9,758** <small>p99 12 ms</small> |
| [Get by id with caching](#get-by-id-with-caching) | Public | **32,588** <small>p99 4 ms</small> | **33,015** <small>p99 4 ms</small> | **32,897** <small>p99 4 ms</small> |
| [Get by id with caching](#get-by-id-with-caching) | Both tokens | **25,516** <small>p99 6 ms</small> | **25,875** <small>p99 5 ms</small> | **25,837** <small>p99 5 ms</small> |
| [Insert one row](#insert-one-row) | Public | **3,574** <small>p99 52 ms</small> | **4,236** <small>p99 28 ms</small> | **3,462** <small>p99 33 ms</small> |
| [Custom API without a database](#custom-api-without-a-database) | Public | **21,532** <small>p99 8 ms</small> | | |
| [Custom API without a database, in the sandbox](#custom-api-without-a-database) | Public | **18,562** <small>p99 10 ms</small> | | |

<span class="am-pill am-pill--green">0 errors</span> Every one of the **21,624,231 requests** of these runs was answered with status 200 or 201 : no error, no timeout.

## Memory

What each part of the server held, in MB : at rest (the 60 seconds after API Maker and its sandboxes started, before any request) and under load. The bars show the second the whole server held the most memory while its database was loaded, out of the 7,941 MB of the server ; the table gives the most each part held on its own. API Maker is the resident memory of its process ; a container is counted the way `docker stats` counts it.


<div class="am-bench-stack-legend"><span><i class="am-bench-stack__seg--am"></i>API Maker</span><span><i class="am-bench-stack__seg--mongo"></i>MongoDB of API Maker</span><span><i class="am-bench-stack__seg--redis"></i>Redis</span><span><i class="am-bench-stack__seg--data"></i>PostgreSQL / MySQL</span><span><i class="am-bench-stack__seg--sandbox"></i>Sandboxes</span><span><i class="am-bench-stack__seg--os"></i>Linux, Docker, the rest</span><span><i class="am-bench-stack__seg--free"></i>Available</span></div>

<div class="am-bench-mem"><span class="am-bench-mem__name">MongoDB</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">at rest</span><div class="am-bench-stack" role="img" aria-label="MongoDB : 872 MB of 7941 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:1.3%" title="API Maker : 104 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:1.6%" title="MongoDB of API Maker : 126 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.0%" title="Redis : 3 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:0.7%" title="Sandboxes : 55 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:7.4%" title="Linux, Docker, the rest : 585 MB"></span></div><span class="am-bench-mem__when">under load</span><div class="am-bench-stack" role="img" aria-label="MongoDB : 1561 MB of 7941 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:1.7%" title="API Maker : 132 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:3.8%" title="MongoDB of API Maker : 304 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.0%" title="Redis : 3 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:6.4%" title="Sandboxes : 511 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:7.7%" title="Linux, Docker, the rest : 611 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">PostgreSQL</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">at rest</span><div class="am-bench-stack" role="img" aria-label="PostgreSQL : 1079 MB of 7941 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:1.3%" title="API Maker : 105 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:3.7%" title="MongoDB of API Maker : 291 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.0%" title="Redis : 3 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--data" style="width:0.5%" title="PostgreSQL : 38 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:0.7%" title="Sandboxes : 55 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:7.4%" title="Linux, Docker, the rest : 588 MB"></span></div><span class="am-bench-mem__when">under load</span><div class="am-bench-stack" role="img" aria-label="PostgreSQL : 1723 MB of 7941 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:1.6%" title="API Maker : 124 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:3.7%" title="MongoDB of API Maker : 291 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.0%" title="Redis : 3 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--data" style="width:2.7%" title="PostgreSQL : 212 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:6.1%" title="Sandboxes : 481 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:7.7%" title="Linux, Docker, the rest : 613 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">MySQL</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">at rest</span><div class="am-bench-stack" role="img" aria-label="MySQL : 1457 MB of 7941 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:1.3%" title="API Maker : 106 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:3.7%" title="MongoDB of API Maker : 291 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.0%" title="Redis : 3 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--data" style="width:5.3%" title="MySQL : 421 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:0.7%" title="Sandboxes : 53 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:7.3%" title="Linux, Docker, the rest : 583 MB"></span></div><span class="am-bench-mem__when">under load</span><div class="am-bench-stack" role="img" aria-label="MySQL : 2024 MB of 7941 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:1.6%" title="API Maker : 124 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:3.7%" title="MongoDB of API Maker : 292 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.0%" title="Redis : 3 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--data" style="width:6.4%" title="MySQL : 505 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:6.4%" title="Sandboxes : 505 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:7.5%" title="Linux, Docker, the rest : 595 MB"></span></div></div></div>

| Part | MongoDB<br><small>at rest → under load</small> | PostgreSQL<br><small>at rest → under load</small> | MySQL<br><small>at rest → under load</small> |
|---|--:|--:|--:|
| **API Maker** (process), in RAM | 104 → **140** | 105 → **132** | 106 → **133** |
| … and in swap | 0 → **0** | 0 → **0** | 0 → **0** |
| MongoDB of API Maker, in RAM | 126 → **305** | 291 → **292** | 291 → **292** |
| … and in swap | 0 → **0** | 0 → **0** | 0 → **0** |
| Redis, in RAM | 3 → **4** | 3 → **4** | 3 → **4** |
| Database under test, in RAM | MongoDB above | 38 → **213** | 421 → **505** |
| … and in swap | MongoDB above | 0 → **0** | 0 → **0** |
| Sandboxes (2 containers), in RAM | 55 → **515** | 55 → **481** | 53 → **505** |
| … and in swap | 0 → **0** | 0 → **0** | 0 → **0** |
| **Whole server**, RAM used | 872 → **1561** | 1079 → **1723** | 1457 → **2024** |
| Swap used | 0 → **0** | 0 → **0** | 0 → **0** |

## CPU

On 4 vCPUs, API Maker, the database and the sandboxes share the same 4 vCPUs : every request costs the work of all of them. During *get all, public*, the CPU was split this way (average of the 15 seconds, in vCPUs : 4.0 is the whole server ; a process counts its own kernel time) :

| | MongoDB | PostgreSQL | MySQL |
|---|--:|--:|--:|
| API Maker | 1.7 vCPU | 1.7 vCPU | 1.7 vCPU |
| The database | 1.7 vCPU | 1.3 vCPU | 1.2 vCPU |
| MongoDB of API Maker (when it is not the one tested) | – | 0.0 vCPU | 0.0 vCPU |
| Sandboxes (idle : no code runs in get all) | 0.0 vCPU | 0.0 vCPU | 0.0 vCPU |
| Whole server busy (of its 4 vCPUs) | 99 % | 90 % | 90 % |
| … of which kernel time (network, disk), counted in the lines above too | 35 % | 35 % | 39 % |

Steal time (CPU the hypervisor gave to other servers) was 0 % on average, 0 % at most. The load generator, sampled the same way, was never more than 16 % busy over its 16 cores : it was never the limit.

## Get all

The schema API of a table answers all its rows : `GET /api/schema/<user>/<instance>/<database>/<table>`. Every request reads the ten rows from the database, converts them with the schema of the table and sends them as JSON. [About this API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-get-all-api.html).

### Get all : public

No token : the API is public. Each answer : 2,418 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">7,614</span>
            <span class="am-bench-kpi__sub">116,261 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">12<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 12.4 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">28<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 69 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>7,751</b> · 2 : <b>7,476</b> req/s · spread 3.6 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.7 vCPU</b>, <b>123 MB</b> RSS · MongoDB <b>1.7 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>55 MB</b> · whole server busy <b>99 %</b>, of which kernel (network, disk) <b>35 %</b> · memory used <b>916 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get all, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.123:38246/api/schema/bench/mongodb/am_bench/customers_public"
    Running 15s test @ http://192.168.133.123:38246/api/schema/bench/mongodb/am_bench/customers_public
    100 connections
    10 workers

    ┌─────────┬──────┬───────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 5 ms │ 12 ms │ 23 ms │ 28 ms │ 12.4 ms │ 4.72 ms │ 69 ms │
    └─────────┴──────┴───────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬───────┬───────┬─────────┬─────────┬──────────┬────────┬───────┐
    │ Stat      │ 1%    │ 2.5%  │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min   │
    ├───────────┼───────┼───────┼─────────┼─────────┼──────────┼────────┼───────┤
    │ Req/Sec   │ 7,687 │ 7,687 │ 7,743   │ 7,915   │ 7,751.07 │ 62.89  │ 7,684 │
    ├───────────┼───────┼───────┼─────────┼─────────┼──────────┼────────┼───────┤
    │ Bytes/Sec │ 21 MB │ 21 MB │ 21.2 MB │ 21.7 MB │ 21.2 MB  │ 174 kB │ 21 MB │
    └───────────┴───────┴───────┴─────────┴─────────┴──────────┴────────┴───────┘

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
    │ 50         │ 12           │
    ├────────────┼──────────────┤
    │ 75         │ 15           │
    ├────────────┼──────────────┤
    │ 90         │ 18           │
    ├────────────┼──────────────┤
    │ 97.5       │ 23           │
    ├────────────┼──────────────┤
    │ 99         │ 28           │
    ├────────────┼──────────────┤
    │ 99.9       │ 44           │
    ├────────────┼──────────────┤
    │ 99.99      │ 55           │
    ├────────────┼──────────────┤
    │ 99.999     │ 60           │
    └────────────┴──────────────┘

    116k requests in 15.01s, 318 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">8,912</span>
            <span class="am-bench-kpi__sub">134,114 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">11<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 10.7 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">13<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 18 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>8,941</b> · 2 : <b>8,883</b> req/s · spread 0.7 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.7 vCPU</b>, <b>116 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>1.3 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>55 MB</b> · whole server busy <b>90 %</b>, of which kernel (network, disk) <b>35 %</b> · memory used <b>1103 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get all, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.123:38246/api/schema/bench/postgres/am_bench/public.customers_public"
    Running 15s test @ http://192.168.133.123:38246/api/schema/bench/postgres/am_bench/public.customers_public
    100 connections
    10 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 10 ms │ 11 ms │ 12 ms │ 13 ms │ 10.68 ms │ 0.91 ms │ 18 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 8,823   │ 8,823   │ 8,935   │ 9,111   │ 8,941.07 │ 78.71  │ 8,822   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 21.4 MB │ 21.4 MB │ 21.7 MB │ 22.1 MB │ 21.7 MB  │ 190 kB │ 21.4 MB │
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
    │ 25         │ 10           │
    ├────────────┼──────────────┤
    │ 50         │ 11           │
    ├────────────┼──────────────┤
    │ 75         │ 11           │
    ├────────────┼──────────────┤
    │ 90         │ 12           │
    ├────────────┼──────────────┤
    │ 97.5       │ 12           │
    ├────────────┼──────────────┤
    │ 99         │ 13           │
    ├────────────┼──────────────┤
    │ 99.9       │ 15           │
    ├────────────┼──────────────┤
    │ 99.99      │ 17           │
    ├────────────┼──────────────┤
    │ 99.999     │ 18           │
    └────────────┴──────────────┘

    134k requests in 15.01s, 325 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">10,000</span>
            <span class="am-bench-kpi__sub">152,379 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">9<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 9.3 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">11<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 18 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>10,160</b> · 2 : <b>9,840</b> req/s · spread 3.2 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.7 vCPU</b>, <b>117 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>1.2 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>53 MB</b> · whole server busy <b>90 %</b>, of which kernel (network, disk) <b>39 %</b> · memory used <b>1480 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get all, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.123:38246/api/schema/bench/mysql/am_bench/customers_public"
    Running 15s test @ http://192.168.133.123:38246/api/schema/bench/mysql/am_bench/customers_public
    100 connections
    10 workers

    ┌─────────┬──────┬──────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 8 ms │ 9 ms │ 11 ms │ 11 ms │ 9.34 ms │ 0.78 ms │ 18 ms │
    └─────────┴──────┴──────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Req/Sec   │ 10,055  │ 10,055  │ 10,167  │ 10,495  │ 10,159.74 │ 105.77 │ 10,050  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Bytes/Sec │ 24.4 MB │ 24.4 MB │ 24.6 MB │ 25.4 MB │ 24.6 MB   │ 254 kB │ 24.4 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴───────────┴────────┴─────────┘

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
    │ 1          │ 8            │
    ├────────────┼──────────────┤
    │ 2.5        │ 8            │
    ├────────────┼──────────────┤
    │ 10         │ 9            │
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
    │ 99.9       │ 13           │
    ├────────────┼──────────────┤
    │ 99.99      │ 16           │
    ├────────────┼──────────────┤
    │ 99.999     │ 18           │
    └────────────┴──────────────┘

    152k requests in 15.01s, 369 MB read
    ```

    </div>

### Get all : both tokens

With `x-am-authorization` and `x-am-user-authorization`, both checked on every request. Each answer : 2,418 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">7,220</span>
            <span class="am-bench-kpi__sub">107,315 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">13<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 13.5 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">27<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 57 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>7,285</b> · 2 : <b>7,155</b> req/s · spread 1.8 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.9 vCPU</b>, <b>132 MB</b> RSS · MongoDB <b>1.5 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>510 MB</b> · whole server busy <b>99 %</b>, of which kernel (network, disk) <b>33 %</b> · memory used <b>1513 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get all, both tokens · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.123:38246/api/schema/bench/mongodb/am_bench/customers"
    Running 15s test @ http://192.168.133.123:38246/api/schema/bench/mongodb/am_bench/customers
    100 connections
    10 workers

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 6 ms │ 13 ms │ 23 ms │ 27 ms │ 13.48 ms │ 4.54 ms │ 57 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 7,035   │ 7,035   │ 7,147   │ 7,391   │ 7,155.07 │ 78.75  │ 7,033   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 19.3 MB │ 19.3 MB │ 19.5 MB │ 20.2 MB │ 19.6 MB  │ 216 kB │ 19.2 MB │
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
    │ 10         │ 8            │
    ├────────────┼──────────────┤
    │ 25         │ 10           │
    ├────────────┼──────────────┤
    │ 50         │ 13           │
    ├────────────┼──────────────┤
    │ 75         │ 16           │
    ├────────────┼──────────────┤
    │ 90         │ 19           │
    ├────────────┼──────────────┤
    │ 97.5       │ 23           │
    ├────────────┼──────────────┤
    │ 99         │ 27           │
    ├────────────┼──────────────┤
    │ 99.9       │ 40           │
    ├────────────┼──────────────┤
    │ 99.99      │ 51           │
    ├────────────┼──────────────┤
    │ 99.999     │ 56           │
    └────────────┴──────────────┘

    107k requests in 15.01s, 294 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">8,245</span>
            <span class="am-bench-kpi__sub">124,348 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">12<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 11.6 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">14<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 21 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>8,291</b> · 2 : <b>8,200</b> req/s · spread 1.1 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.9 vCPU</b>, <b>117 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>1.2 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>55 MB</b> · whole server busy <b>91 %</b>, of which kernel (network, disk) <b>34 %</b> · memory used <b>1105 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get all, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.123:38246/api/schema/bench/postgres/am_bench/public.customers"
    Running 15s test @ http://192.168.133.123:38246/api/schema/bench/postgres/am_bench/public.customers
    100 connections
    10 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 10 ms │ 12 ms │ 13 ms │ 14 ms │ 11.56 ms │ 0.99 ms │ 21 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬───────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%   │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼───────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 8,207   │ 8,207   │ 8,255 │ 8,567   │ 8,290.94 │ 101.99 │ 8,207   │
    ├───────────┼─────────┼─────────┼───────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 19.9 MB │ 19.9 MB │ 20 MB │ 20.8 MB │ 20.1 MB  │ 248 kB │ 19.9 MB │
    └───────────┴─────────┴─────────┴───────┴─────────┴──────────┴────────┴─────────┘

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
    │ 90         │ 12           │
    ├────────────┼──────────────┤
    │ 97.5       │ 13           │
    ├────────────┼──────────────┤
    │ 99         │ 14           │
    ├────────────┼──────────────┤
    │ 99.9       │ 16           │
    ├────────────┼──────────────┤
    │ 99.99      │ 18           │
    ├────────────┼──────────────┤
    │ 99.999     │ 21           │
    └────────────┴──────────────┘

    124k requests in 15.01s, 301 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">9,236</span>
            <span class="am-bench-kpi__sub">137,909 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">10<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 10.4 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">12<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 20 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>9,277</b> · 2 : <b>9,196</b> req/s · spread 0.9 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.0 vCPU</b>, <b>127 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>1.1 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>505 MB</b> · whole server busy <b>92 %</b>, of which kernel (network, disk) <b>37 %</b> · memory used <b>2018 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get all, both tokens · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.123:38246/api/schema/bench/mysql/am_bench/customers"
    Running 15s test @ http://192.168.133.123:38246/api/schema/bench/mysql/am_bench/customers
    100 connections
    10 workers

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 9 ms │ 10 ms │ 12 ms │ 12 ms │ 10.38 ms │ 0.85 ms │ 20 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 9,127   │ 9,127   │ 9,175   │ 9,423   │ 9,195.47 │ 74.34  │ 9,121   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 22.1 MB │ 22.1 MB │ 22.2 MB │ 22.8 MB │ 22.3 MB  │ 180 kB │ 22.1 MB │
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
    │ 99         │ 12           │
    ├────────────┼──────────────┤
    │ 99.9       │ 14           │
    ├────────────┼──────────────┤
    │ 99.99      │ 17           │
    ├────────────┼──────────────┤
    │ 99.999     │ 20           │
    └────────────┴──────────────┘

    138k requests in 15.01s, 334 MB read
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
            <span class="am-bench-kpi__value">29,762</span>
            <span class="am-bench-kpi__sub">450,257 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">3<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 2.8 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">5<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 16 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>30,018</b> · 2 : <b>29,507</b> req/s · spread 1.7 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.3 vCPU</b>, <b>123 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>55 MB</b> · Redis <b>0.2 vCPU</b> · whole server busy <b>95 %</b>, of which kernel (network, disk) <b>42 %</b> · memory used <b>901 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get all with caching, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.123:38246/api/schema/bench/mongodb/am_bench/customers_public_cached"
    Running 15s test @ http://192.168.133.123:38246/api/schema/bench/mongodb/am_bench/customers_public_cached
    100 connections
    10 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼───────┤
    │ Latency │ 1 ms │ 3 ms │ 4 ms  │ 5 ms │ 2.83 ms │ 0.81 ms │ 16 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 29,663  │ 29,663  │ 29,983  │ 30,479  │ 30,017.6 │ 240.24 │ 29,659  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 81.2 MB │ 81.2 MB │ 82.1 MB │ 83.4 MB │ 82.2 MB  │ 652 kB │ 81.2 MB │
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
    │ 1          │ 1            │
    ├────────────┼──────────────┤
    │ 2.5        │ 1            │
    ├────────────┼──────────────┤
    │ 10         │ 2            │
    ├────────────┼──────────────┤
    │ 25         │ 2            │
    ├────────────┼──────────────┤
    │ 50         │ 3            │
    ├────────────┼──────────────┤
    │ 75         │ 3            │
    ├────────────┼──────────────┤
    │ 90         │ 4            │
    ├────────────┼──────────────┤
    │ 97.5       │ 4            │
    ├────────────┼──────────────┤
    │ 99         │ 5            │
    ├────────────┼──────────────┤
    │ 99.9       │ 7            │
    ├────────────┼──────────────┤
    │ 99.99      │ 11           │
    ├────────────┼──────────────┤
    │ 99.999     │ 14           │
    └────────────┴──────────────┘

    450k requests in 15.01s, 1.23 GB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">30,205</span>
            <span class="am-bench-kpi__sub">455,735 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">3<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 2.8 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">5<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 13 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>30,384</b> · 2 : <b>30,026</b> req/s · spread 1.2 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.3 vCPU</b>, <b>118 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>55 MB</b> · Redis <b>0.2 vCPU</b> · whole server busy <b>95 %</b>, of which kernel (network, disk) <b>42 %</b> · memory used <b>1104 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get all with caching, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.123:38246/api/schema/bench/postgres/am_bench/public.customers_public_cached"
    Running 15s test @ http://192.168.133.123:38246/api/schema/bench/postgres/am_bench/public.customers_public_cached
    100 connections
    10 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼───────┤
    │ Latency │ 1 ms │ 3 ms │ 4 ms  │ 5 ms │ 2.79 ms │ 0.78 ms │ 13 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Req/Sec   │ 29,983  │ 29,983  │ 30,415  │ 31,199  │ 30,383.47 │ 290.71 │ 29,982  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Bytes/Sec │ 72.7 MB │ 72.7 MB │ 73.8 MB │ 75.7 MB │ 73.7 MB   │ 707 kB │ 72.7 MB │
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
    │ 1          │ 1            │
    ├────────────┼──────────────┤
    │ 2.5        │ 1            │
    ├────────────┼──────────────┤
    │ 10         │ 2            │
    ├────────────┼──────────────┤
    │ 25         │ 2            │
    ├────────────┼──────────────┤
    │ 50         │ 3            │
    ├────────────┼──────────────┤
    │ 75         │ 3            │
    ├────────────┼──────────────┤
    │ 90         │ 4            │
    ├────────────┼──────────────┤
    │ 97.5       │ 4            │
    ├────────────┼──────────────┤
    │ 99         │ 5            │
    ├────────────┼──────────────┤
    │ 99.9       │ 6            │
    ├────────────┼──────────────┤
    │ 99.99      │ 10           │
    ├────────────┼──────────────┤
    │ 99.999     │ 13           │
    └────────────┴──────────────┘

    456k requests in 15.01s, 1.11 GB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">30,217</span>
            <span class="am-bench-kpi__sub">458,018 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">3<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 2.8 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">5<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 212 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>30,535</b> · 2 : <b>29,898</b> req/s · spread 2.1 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.3 vCPU</b>, <b>118 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>53 MB</b> · Redis <b>0.2 vCPU</b> · whole server busy <b>95 %</b>, of which kernel (network, disk) <b>42 %</b> · memory used <b>1481 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get all with caching, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.123:38246/api/schema/bench/mysql/am_bench/customers_public_cached"
    Running 15s test @ http://192.168.133.123:38246/api/schema/bench/mysql/am_bench/customers_public_cached
    100 connections
    10 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬────────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max    │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼────────┤
    │ Latency │ 1 ms │ 3 ms │ 4 ms  │ 5 ms │ 2.78 ms │ 0.83 ms │ 212 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴────────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬────────┬────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev  │ Min    │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼────────┤
    │ Req/Sec   │ 30,111  │ 30,111  │ 30,575  │ 30,959  │ 30,534.94 │ 206.52 │ 30,106 │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼────────┤
    │ Bytes/Sec │ 73.1 MB │ 73.1 MB │ 74.2 MB │ 75.1 MB │ 74.1 MB   │ 500 kB │ 73 MB  │
    └───────────┴─────────┴─────────┴─────────┴─────────┴───────────┴────────┴────────┘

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
    │ 2.5        │ 1            │
    ├────────────┼──────────────┤
    │ 10         │ 2            │
    ├────────────┼──────────────┤
    │ 25         │ 2            │
    ├────────────┼──────────────┤
    │ 50         │ 3            │
    ├────────────┼──────────────┤
    │ 75         │ 3            │
    ├────────────┼──────────────┤
    │ 90         │ 4            │
    ├────────────┼──────────────┤
    │ 97.5       │ 4            │
    ├────────────┼──────────────┤
    │ 99         │ 5            │
    ├────────────┼──────────────┤
    │ 99.9       │ 6            │
    ├────────────┼──────────────┤
    │ 99.99      │ 10           │
    ├────────────┼──────────────┤
    │ 99.999     │ 11           │
    └────────────┴──────────────┘

    458k requests in 15.01s, 1.11 GB read
    ```

    </div>

### Get all with caching : both tokens

With `x-am-authorization` and `x-am-user-authorization`, both checked on every request. Each answer : 2,418 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">23,619</span>
            <span class="am-bench-kpi__sub">355,519 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">4<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 3.7 ms</span>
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

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>23,702</b> · 2 : <b>23,537</b> req/s · spread 0.7 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.4 vCPU</b>, <b>120 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>55 MB</b> · Redis <b>0.2 vCPU</b> · whole server busy <b>97 %</b>, of which kernel (network, disk) <b>35 %</b> · memory used <b>896 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get all with caching, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.123:38246/api/schema/bench/mongodb/am_bench/customers_cached"
    Running 15s test @ http://192.168.133.123:38246/api/schema/bench/mongodb/am_bench/customers_cached
    100 connections
    10 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼───────┤
    │ Latency │ 2 ms │ 4 ms │ 6 ms  │ 6 ms │ 3.72 ms │ 0.98 ms │ 15 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Req/Sec   │ 23,327  │ 23,327  │ 23,807  │ 24,159  │ 23,701.87 │ 218.52 │ 23,327  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Bytes/Sec │ 63.9 MB │ 63.9 MB │ 65.2 MB │ 66.1 MB │ 64.9 MB   │ 599 kB │ 63.8 MB │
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
    │ 99.9       │ 7            │
    ├────────────┼──────────────┤
    │ 99.99      │ 11           │
    ├────────────┼──────────────┤
    │ 99.999     │ 13           │
    └────────────┴──────────────┘

    356k requests in 15.01s, 973 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">24,179</span>
            <span class="am-bench-kpi__sub">365,574 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">4<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 3.6 ms</span>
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

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>24,373</b> · 2 : <b>23,985</b> req/s · spread 1.6 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.4 vCPU</b>, <b>118 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>55 MB</b> · Redis <b>0.2 vCPU</b> · whole server busy <b>97 %</b>, of which kernel (network, disk) <b>35 %</b> · memory used <b>1099 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get all with caching, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.123:38246/api/schema/bench/postgres/am_bench/public.customers_cached"
    Running 15s test @ http://192.168.133.123:38246/api/schema/bench/postgres/am_bench/public.customers_cached
    100 connections
    10 workers

    ┌─────────┬──────┬──────┬───────┬──────┬────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg    │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼────────┼─────────┼───────┤
    │ Latency │ 2 ms │ 4 ms │ 5 ms  │ 6 ms │ 3.6 ms │ 0.96 ms │ 15 ms │
    └─────────┴──────┴──────┴───────┴──────┴────────┴─────────┴───────┘
    ┌───────────┬────────┬────────┬─────────┬─────────┬──────────┬────────┬────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min    │
    ├───────────┼────────┼────────┼─────────┼─────────┼──────────┼────────┼────────┤
    │ Req/Sec   │ 23,919 │ 23,919 │ 24,287  │ 25,775  │ 24,372.8 │ 409.73 │ 23,908 │
    ├───────────┼────────┼────────┼─────────┼─────────┼──────────┼────────┼────────┤
    │ Bytes/Sec │ 58 MB  │ 58 MB  │ 58.9 MB │ 62.5 MB │ 59.1 MB  │ 991 kB │ 58 MB  │
    └───────────┴────────┴────────┴─────────┴─────────┴──────────┴────────┴────────┘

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
    │ 50         │ 4            │
    ├────────────┼──────────────┤
    │ 75         │ 4            │
    ├────────────┼──────────────┤
    │ 90         │ 5            │
    ├────────────┼──────────────┤
    │ 97.5       │ 5            │
    ├────────────┼──────────────┤
    │ 99         │ 6            │
    ├────────────┼──────────────┤
    │ 99.9       │ 7            │
    ├────────────┼──────────────┤
    │ 99.99      │ 11           │
    ├────────────┼──────────────┤
    │ 99.999     │ 13           │
    └────────────┴──────────────┘

    366k requests in 15.01s, 887 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">24,025</span>
            <span class="am-bench-kpi__sub">365,041 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">4<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 3.6 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">6<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 14 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>24,333</b> · 2 : <b>23,717</b> req/s · spread 2.6 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.4 vCPU</b>, <b>119 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>53 MB</b> · Redis <b>0.2 vCPU</b> · whole server busy <b>97 %</b>, of which kernel (network, disk) <b>35 %</b> · memory used <b>1483 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get all with caching, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.123:38246/api/schema/bench/mysql/am_bench/customers_cached"
    Running 15s test @ http://192.168.133.123:38246/api/schema/bench/mysql/am_bench/customers_cached
    100 connections
    10 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼───────┤
    │ Latency │ 2 ms │ 4 ms │ 5 ms  │ 6 ms │ 3.61 ms │ 0.95 ms │ 14 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Req/Sec   │ 23,967  │ 23,967  │ 24,255  │ 25,359  │ 24,333.34 │ 391.43 │ 23,966  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Bytes/Sec │ 58.2 MB │ 58.2 MB │ 58.9 MB │ 61.5 MB │ 59 MB     │ 951 kB │ 58.1 MB │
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
    │ 10         │ 2            │
    ├────────────┼──────────────┤
    │ 25         │ 3            │
    ├────────────┼──────────────┤
    │ 50         │ 4            │
    ├────────────┼──────────────┤
    │ 75         │ 4            │
    ├────────────┼──────────────┤
    │ 90         │ 5            │
    ├────────────┼──────────────┤
    │ 97.5       │ 5            │
    ├────────────┼──────────────┤
    │ 99         │ 6            │
    ├────────────┼──────────────┤
    │ 99.9       │ 7            │
    ├────────────┼──────────────┤
    │ 99.99      │ 10           │
    ├────────────┼──────────────┤
    │ 99.999     │ 13           │
    └────────────┴──────────────┘

    365k requests in 15.01s, 886 MB read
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
            <span class="am-bench-kpi__value">7,342</span>
            <span class="am-bench-kpi__sub">111,227 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">13<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 13.0 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">27<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 79 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>7,415</b> · 2 : <b>7,269</b> req/s · spread 2 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.8 vCPU</b>, <b>129 MB</b> RSS · MongoDB <b>1.6 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>55 MB</b> · whole server busy <b>99 %</b>, of which kernel (network, disk) <b>32 %</b> · memory used <b>923 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get all by stream, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.123:38246/api/schema/bench/mongodb/am_bench/customers_public/stream"
    Running 15s test @ http://192.168.133.123:38246/api/schema/bench/mongodb/am_bench/customers_public/stream
    100 connections
    10 workers

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev  │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼────────┼───────┤
    │ Latency │ 5 ms │ 13 ms │ 23 ms │ 27 ms │ 12.99 ms │ 4.6 ms │ 79 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 7,319   │ 7,319   │ 7,407   │ 7,547   │ 7,415.34 │ 61.24  │ 7,319   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 21.1 MB │ 21.1 MB │ 21.3 MB │ 21.8 MB │ 21.4 MB  │ 176 kB │ 21.1 MB │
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
    │ 1          │ 4            │
    ├────────────┼──────────────┤
    │ 2.5        │ 5            │
    ├────────────┼──────────────┤
    │ 10         │ 8            │
    ├────────────┼──────────────┤
    │ 25         │ 10           │
    ├────────────┼──────────────┤
    │ 50         │ 13           │
    ├────────────┼──────────────┤
    │ 75         │ 15           │
    ├────────────┼──────────────┤
    │ 90         │ 18           │
    ├────────────┼──────────────┤
    │ 97.5       │ 23           │
    ├────────────┼──────────────┤
    │ 99         │ 27           │
    ├────────────┼──────────────┤
    │ 99.9       │ 43           │
    ├────────────┼──────────────┤
    │ 99.99      │ 59           │
    ├────────────┼──────────────┤
    │ 99.999     │ 77           │
    └────────────┴──────────────┘

    111k requests in 15.01s, 321 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">9,098</span>
            <span class="am-bench-kpi__sub">136,731 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">10<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 10.5 ms</span>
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

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>9,116</b> · 2 : <b>9,079</b> req/s · spread 0.4 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.7 vCPU</b>, <b>131 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>1.3 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>55 MB</b> · whole server busy <b>90 %</b>, of which kernel (network, disk) <b>36 %</b> · memory used <b>1126 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get all by stream, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.123:38246/api/schema/bench/postgres/am_bench/public.customers_public/stream"
    Running 15s test @ http://192.168.133.123:38246/api/schema/bench/postgres/am_bench/public.customers_public/stream
    100 connections
    10 workers

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 9 ms │ 10 ms │ 12 ms │ 13 ms │ 10.47 ms │ 0.87 ms │ 22 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Req/Sec   │ 8,991   │ 8,991   │ 9,119   │ 9,279   │ 9,116   │ 75.22  │ 8,985   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Bytes/Sec │ 23.1 MB │ 23.1 MB │ 23.5 MB │ 23.9 MB │ 23.5 MB │ 192 kB │ 23.1 MB │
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
    │ 99.99      │ 17           │
    ├────────────┼──────────────┤
    │ 99.999     │ 21           │
    └────────────┴──────────────┘

    137k requests in 15.01s, 352 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">9,458</span>
            <span class="am-bench-kpi__sub">144,777 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">10<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 9.9 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">12<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 20 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>9,653</b> · 2 : <b>9,264</b> req/s · spread 4.1 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.9 vCPU</b>, <b>124 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>1.1 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>53 MB</b> · whole server busy <b>92 %</b>, of which kernel (network, disk) <b>38 %</b> · memory used <b>1489 MB</b> of 7942 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get all by stream, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.123:38246/api/schema/bench/mysql/am_bench/customers_public/stream"
    Running 15s test @ http://192.168.133.123:38246/api/schema/bench/mysql/am_bench/customers_public/stream
    100 connections
    10 workers

    ┌─────────┬──────┬───────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 9 ms │ 10 ms │ 11 ms │ 12 ms │ 9.86 ms │ 0.81 ms │ 20 ms │
    └─────────┴──────┴───────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 9,543   │ 9,543   │ 9,647   │ 9,839   │ 9,652.54 │ 76.6   │ 9,538   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 24.5 MB │ 24.5 MB │ 24.8 MB │ 25.3 MB │ 24.8 MB  │ 199 kB │ 24.5 MB │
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
    │ 1          │ 9            │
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
    │ 97.5       │ 11           │
    ├────────────┼──────────────┤
    │ 99         │ 12           │
    ├────────────┼──────────────┤
    │ 99.9       │ 13           │
    ├────────────┼──────────────┤
    │ 99.99      │ 16           │
    ├────────────┼──────────────┤
    │ 99.999     │ 20           │
    └────────────┴──────────────┘

    145k requests in 15.01s, 372 MB read
    ```

    </div>

### Get all by stream : both tokens

With `x-am-authorization` and `x-am-user-authorization`, both checked on every request. Each answer : 2,577 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">6,933</span>
            <span class="am-bench-kpi__sub">104,966 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">13<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 13.8 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">26<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 55 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>6,998</b> · 2 : <b>6,867</b> req/s · spread 1.9 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.0 vCPU</b>, <b>129 MB</b> RSS · MongoDB <b>1.5 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>55 MB</b> · whole server busy <b>99 %</b>, of which kernel (network, disk) <b>30 %</b> · memory used <b>936 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get all by stream, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.123:38246/api/schema/bench/mongodb/am_bench/customers/stream"
    Running 15s test @ http://192.168.133.123:38246/api/schema/bench/mongodb/am_bench/customers/stream
    100 connections
    10 workers

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 6 ms │ 13 ms │ 23 ms │ 26 ms │ 13.79 ms │ 4.41 ms │ 55 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 6,927   │ 6,927   │ 6,983   │ 7,159   │ 6,998.27 │ 60.89  │ 6,926   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 20.7 MB │ 20.7 MB │ 20.8 MB │ 21.4 MB │ 20.9 MB  │ 182 kB │ 20.7 MB │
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
    │ 50         │ 13           │
    ├────────────┼──────────────┤
    │ 75         │ 16           │
    ├────────────┼──────────────┤
    │ 90         │ 19           │
    ├────────────┼──────────────┤
    │ 97.5       │ 23           │
    ├────────────┼──────────────┤
    │ 99         │ 26           │
    ├────────────┼──────────────┤
    │ 99.9       │ 39           │
    ├────────────┼──────────────┤
    │ 99.99      │ 48           │
    ├────────────┼──────────────┤
    │ 99.999     │ 50           │
    └────────────┴──────────────┘

    105k requests in 15.01s, 313 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">8,490</span>
            <span class="am-bench-kpi__sub">127,901 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">11<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 11.2 ms</span>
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

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>8,527</b> · 2 : <b>8,454</b> req/s · spread 0.9 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.9 vCPU</b>, <b>125 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>1.2 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>55 MB</b> · whole server busy <b>93 %</b>, of which kernel (network, disk) <b>34 %</b> · memory used <b>1126 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get all by stream, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.123:38246/api/schema/bench/postgres/am_bench/public.customers/stream"
    Running 15s test @ http://192.168.133.123:38246/api/schema/bench/postgres/am_bench/public.customers/stream
    100 connections
    10 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 10 ms │ 11 ms │ 13 ms │ 13 ms │ 11.23 ms │ 0.88 ms │ 21 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 8,439   │ 8,439   │ 8,519   │ 8,727   │ 8,527.21 │ 66.28  │ 8,437   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 22.6 MB │ 22.6 MB │ 22.8 MB │ 23.3 MB │ 22.8 MB  │ 177 kB │ 22.6 MB │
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
    │ 1          │ 10           │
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
    │ 99         │ 13           │
    ├────────────┼──────────────┤
    │ 99.9       │ 15           │
    ├────────────┼──────────────┤
    │ 99.99      │ 18           │
    ├────────────┼──────────────┤
    │ 99.999     │ 20           │
    └────────────┴──────────────┘

    128k requests in 15.01s, 342 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">8,733</span>
            <span class="am-bench-kpi__sub">129,622 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">11<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 11.1 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">13<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 23 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>8,824</b> · 2 : <b>8,642</b> req/s · spread 2.1 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.1 vCPU</b>, <b>130 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>1.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>505 MB</b> · whole server busy <b>93 %</b>, of which kernel (network, disk) <b>35 %</b> · memory used <b>2014 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get all by stream, both tokens · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.123:38246/api/schema/bench/mysql/am_bench/customers/stream"
    Running 15s test @ http://192.168.133.123:38246/api/schema/bench/mysql/am_bench/customers/stream
    100 connections
    10 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev  │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼────────┼───────┤
    │ Latency │ 10 ms │ 11 ms │ 13 ms │ 13 ms │ 11.07 ms │ 0.9 ms │ 23 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 8,583   │ 8,583   │ 8,631   │ 8,759   │ 8,641.87 │ 52.87  │ 8,579   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 22.9 MB │ 22.9 MB │ 23.1 MB │ 23.4 MB │ 23.1 MB  │ 143 kB │ 22.9 MB │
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
    │ 10         │ 10           │
    ├────────────┼──────────────┤
    │ 25         │ 11           │
    ├────────────┼──────────────┤
    │ 50         │ 11           │
    ├────────────┼──────────────┤
    │ 75         │ 11           │
    ├────────────┼──────────────┤
    │ 90         │ 12           │
    ├────────────┼──────────────┤
    │ 97.5       │ 13           │
    ├────────────┼──────────────┤
    │ 99         │ 13           │
    ├────────────┼──────────────┤
    │ 99.9       │ 15           │
    ├────────────┼──────────────┤
    │ 99.99      │ 19           │
    ├────────────┼──────────────┤
    │ 99.999     │ 22           │
    └────────────┴──────────────┘

    130k requests in 15.01s, 346 MB read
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
            <span class="am-bench-kpi__value">5,228</span>
            <span class="am-bench-kpi__sub">78,614 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">18<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 18.6 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">32<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 60 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>5,242</b> · 2 : <b>5,214</b> req/s · spread 0.5 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.4 vCPU</b>, <b>131 MB</b> RSS · MongoDB <b>1.2 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>55 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>25 %</b> · memory used <b>950 MB</b> of 7942 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · custom api calling get all, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.123:38246/api/custom-api/bench/bench_mongodb_public"
    Running 15s test @ http://192.168.133.123:38246/api/custom-api/bench/bench_mongodb_public
    100 connections
    10 workers

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 9 ms │ 18 ms │ 30 ms │ 32 ms │ 18.58 ms │ 5.46 ms │ 60 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 5,179   │ 5,179   │ 5,239   │ 5,379   │ 5,241.47 │ 51.25  │ 5,178   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 14.2 MB │ 14.2 MB │ 14.3 MB │ 14.7 MB │ 14.3 MB  │ 141 kB │ 14.2 MB │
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
    │ 1          │ 7            │
    ├────────────┼──────────────┤
    │ 2.5        │ 9            │
    ├────────────┼──────────────┤
    │ 10         │ 12           │
    ├────────────┼──────────────┤
    │ 25         │ 15           │
    ├────────────┼──────────────┤
    │ 50         │ 18           │
    ├────────────┼──────────────┤
    │ 75         │ 22           │
    ├────────────┼──────────────┤
    │ 90         │ 26           │
    ├────────────┼──────────────┤
    │ 97.5       │ 30           │
    ├────────────┼──────────────┤
    │ 99         │ 32           │
    ├────────────┼──────────────┤
    │ 99.9       │ 39           │
    ├────────────┼──────────────┤
    │ 99.99      │ 50           │
    ├────────────┼──────────────┤
    │ 99.999     │ 60           │
    └────────────┴──────────────┘

    79k requests in 15.01s, 215 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">5,886</span>
            <span class="am-bench-kpi__sub">88,531 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">16<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 16.4 ms</span>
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

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>5,902</b> · 2 : <b>5,869</b> req/s · spread 0.6 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.5 vCPU</b>, <b>122 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.9 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>55 MB</b> · whole server busy <b>96 %</b>, of which kernel (network, disk) <b>25 %</b> · memory used <b>1129 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · custom api calling get all, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.123:38246/api/custom-api/bench/bench_postgres_public"
    Running 15s test @ http://192.168.133.123:38246/api/custom-api/bench/bench_postgres_public
    100 connections
    10 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 15 ms │ 16 ms │ 19 ms │ 19 ms │ 16.44 ms │ 1.31 ms │ 27 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬───────┬───────┬─────────┬─────────┬──────────┬────────┬───────┐
    │ Stat      │ 1%    │ 2.5%  │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min   │
    ├───────────┼───────┼───────┼─────────┼─────────┼──────────┼────────┼───────┤
    │ Req/Sec   │ 5,791 │ 5,791 │ 5,895   │ 6,087   │ 5,902.27 │ 63.61  │ 5,789 │
    ├───────────┼───────┼───────┼─────────┼─────────┼──────────┼────────┼───────┤
    │ Bytes/Sec │ 14 MB │ 14 MB │ 14.3 MB │ 14.8 MB │ 14.3 MB  │ 156 kB │ 14 MB │
    └───────────┴───────┴───────┴─────────┴─────────┴──────────┴────────┴───────┘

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
    │ 99         │ 19           │
    ├────────────┼──────────────┤
    │ 99.9       │ 22           │
    ├────────────┼──────────────┤
    │ 99.99      │ 24           │
    ├────────────┼──────────────┤
    │ 99.999     │ 27           │
    └────────────┴──────────────┘

    89k requests in 15.02s, 215 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">6,513</span>
            <span class="am-bench-kpi__sub">98,309 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">15<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 14.8 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">17<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 23 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>6,554</b> · 2 : <b>6,472</b> req/s · spread 1.3 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.6 vCPU</b>, <b>125 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.7 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>53 MB</b> · whole server busy <b>96 %</b>, of which kernel (network, disk) <b>27 %</b> · memory used <b>1493 MB</b> of 7942 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · custom api calling get all, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.123:38246/api/custom-api/bench/bench_mysql_public"
    Running 15s test @ http://192.168.133.123:38246/api/custom-api/bench/bench_mysql_public
    100 connections
    10 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 13 ms │ 15 ms │ 17 ms │ 17 ms │ 14.76 ms │ 1.12 ms │ 23 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 6,503   │ 6,503   │ 6,543   │ 6,671   │ 6,554.27 │ 44.27  │ 6,500   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 15.8 MB │ 15.8 MB │ 15.9 MB │ 16.2 MB │ 15.9 MB  │ 107 kB │ 15.8 MB │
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
    │ 75         │ 15           │
    ├────────────┼──────────────┤
    │ 90         │ 16           │
    ├────────────┼──────────────┤
    │ 97.5       │ 17           │
    ├────────────┼──────────────┤
    │ 99         │ 17           │
    ├────────────┼──────────────┤
    │ 99.9       │ 19           │
    ├────────────┼──────────────┤
    │ 99.99      │ 22           │
    ├────────────┼──────────────┤
    │ 99.999     │ 23           │
    └────────────┴──────────────┘

    98k requests in 15.01s, 238 MB read
    ```

    </div>

### Custom API calling get all : both tokens

With `x-am-authorization` and `x-am-user-authorization`, both checked on every request. Each answer : 2,418 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">4,933</span>
            <span class="am-bench-kpi__sub">73,535 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">20<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 19.9 ms</span>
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

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>4,963</b> · 2 : <b>4,903</b> req/s · spread 1.2 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.5 vCPU</b>, <b>133 MB</b> RSS · MongoDB <b>1.1 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>511 MB</b> · whole server busy <b>99 %</b>, of which kernel (network, disk) <b>23 %</b> · memory used <b>1543 MB</b> of 7942 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · custom api calling get all, both tokens · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.123:38246/api/custom-api/bench/bench_mongodb_tokens"
    Running 15s test @ http://192.168.133.123:38246/api/custom-api/bench/bench_mongodb_tokens
    100 connections
    10 workers

    ┌─────────┬──────┬───────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 9 ms │ 20 ms │ 32 ms │ 35 ms │ 19.9 ms │ 5.72 ms │ 52 ms │
    └─────────┴──────┴───────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Req/Sec   │ 4,871   │ 4,871   │ 4,891   │ 4,979   │ 4,902.8 │ 33.06   │ 4,869   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Bytes/Sec │ 13.3 MB │ 13.3 MB │ 13.4 MB │ 13.6 MB │ 13.4 MB │ 91.4 kB │ 13.3 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┘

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
    │ 99.9       │ 41           │
    ├────────────┼──────────────┤
    │ 99.99      │ 47           │
    ├────────────┼──────────────┤
    │ 99.999     │ 52           │
    └────────────┴──────────────┘

    74k requests in 15.01s, 201 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">5,442</span>
            <span class="am-bench-kpi__sub">82,083 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">18<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 17.8 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">21<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 27 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>5,473</b> · 2 : <b>5,411</b> req/s · spread 1.1 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.6 vCPU</b>, <b>123 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.8 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>55 MB</b> · whole server busy <b>97 %</b>, of which kernel (network, disk) <b>25 %</b> · memory used <b>1122 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · custom api calling get all, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.123:38246/api/custom-api/bench/bench_postgres_tokens"
    Running 15s test @ http://192.168.133.123:38246/api/custom-api/bench/bench_postgres_tokens
    100 connections
    10 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 16 ms │ 18 ms │ 20 ms │ 21 ms │ 17.77 ms │ 1.32 ms │ 27 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Req/Sec   │ 5,431   │ 5,431   │ 5,463   │ 5,575   │ 5,472.67 │ 40      │ 5,430   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Bytes/Sec │ 13.2 MB │ 13.2 MB │ 13.2 MB │ 13.5 MB │ 13.3 MB  │ 96.6 kB │ 13.2 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴─────────┴─────────┘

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
    │ 2.5        │ 16           │
    ├────────────┼──────────────┤
    │ 10         │ 17           │
    ├────────────┼──────────────┤
    │ 25         │ 17           │
    ├────────────┼──────────────┤
    │ 50         │ 18           │
    ├────────────┼──────────────┤
    │ 75         │ 18           │
    ├────────────┼──────────────┤
    │ 90         │ 19           │
    ├────────────┼──────────────┤
    │ 97.5       │ 20           │
    ├────────────┼──────────────┤
    │ 99         │ 21           │
    ├────────────┼──────────────┤
    │ 99.9       │ 22           │
    ├────────────┼──────────────┤
    │ 99.99      │ 25           │
    ├────────────┼──────────────┤
    │ 99.999     │ 27           │
    └────────────┴──────────────┘

    82k requests in 15.02s, 199 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">6,032</span>
            <span class="am-bench-kpi__sub">90,466 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">16<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 16.1 ms</span>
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

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>6,031</b> · 2 : <b>6,034</b> req/s · spread 0 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.7 vCPU</b>, <b>128 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.7 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>53 MB</b> · whole server busy <b>97 %</b>, of which kernel (network, disk) <b>26 %</b> · memory used <b>1489 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · custom api calling get all, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.123:38246/api/custom-api/bench/bench_mysql_tokens"
    Running 15s test @ http://192.168.133.123:38246/api/custom-api/bench/bench_mysql_tokens
    100 connections
    10 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 14 ms │ 16 ms │ 18 ms │ 19 ms │ 16.08 ms │ 1.22 ms │ 26 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬───────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5% │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼───────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 5,971   │ 5,971   │ 6,019   │ 6,199 │ 6,031.34 │ 48.75  │ 5,971   │
    ├───────────┼─────────┼─────────┼─────────┼───────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 14.5 MB │ 14.5 MB │ 14.6 MB │ 15 MB │ 14.6 MB  │ 117 kB │ 14.5 MB │
    └───────────┴─────────┴─────────┴─────────┴───────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 3            │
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
    │ 99.9       │ 21           │
    ├────────────┼──────────────┤
    │ 99.99      │ 24           │
    ├────────────┼──────────────┤
    │ 99.999     │ 26           │
    └────────────┴──────────────┘

    91k requests in 15.01s, 219 MB read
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
            <span class="am-bench-kpi__value">4,491</span>
            <span class="am-bench-kpi__sub">67,027 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">21<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 21.9 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">41<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 79 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>4,469</b> · 2 : <b>4,512</b> req/s · spread 1 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.0 vCPU</b>, <b>127 MB</b> RSS · MongoDB <b>1.0 vCPU</b> · sandboxes <b>1.9 vCPU</b>, <b>501 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>21 %</b> · memory used <b>1388 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · custom api in the sandbox, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.123:38246/api/custom-api/bench/bench_mongodb_sandbox"
    Running 15s test @ http://192.168.133.123:38246/api/custom-api/bench/bench_mongodb_sandbox
    100 connections
    10 workers

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 9 ms │ 21 ms │ 37 ms │ 41 ms │ 21.87 ms │ 7.45 ms │ 79 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Req/Sec   │ 4,335   │ 4,335   │ 4,487   │ 4,539   │ 4,469.2 │ 49.45  │ 4,332   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Bytes/Sec │ 11.9 MB │ 11.9 MB │ 12.3 MB │ 12.4 MB │ 12.2 MB │ 136 kB │ 11.8 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 2            │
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
    │ 50         │ 21           │
    ├────────────┼──────────────┤
    │ 75         │ 27           │
    ├────────────┼──────────────┤
    │ 90         │ 32           │
    ├────────────┼──────────────┤
    │ 97.5       │ 37           │
    ├────────────┼──────────────┤
    │ 99         │ 41           │
    ├────────────┼──────────────┤
    │ 99.9       │ 51           │
    ├────────────┼──────────────┤
    │ 99.99      │ 70           │
    ├────────────┼──────────────┤
    │ 99.999     │ 79           │
    └────────────┴──────────────┘

    67k requests in 15.01s, 183 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">4,673</span>
            <span class="am-bench-kpi__sub">70,427 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">21<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 20.8 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">38<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 62 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>4,651</b> · 2 : <b>4,696</b> req/s · spread 1 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.0 vCPU</b>, <b>121 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.8 vCPU</b> · sandboxes <b>1.8 vCPU</b>, <b>481 MB</b> · whole server busy <b>99 %</b>, of which kernel (network, disk) <b>26 %</b> · memory used <b>1693 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · custom api in the sandbox, public · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.123:38246/api/custom-api/bench/bench_postgres_sandbox"
    Running 15s test @ http://192.168.133.123:38246/api/custom-api/bench/bench_postgres_sandbox
    100 connections
    10 workers

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 9 ms │ 21 ms │ 35 ms │ 38 ms │ 20.79 ms │ 6.81 ms │ 62 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 4,627   │ 4,627   │ 4,683   │ 4,815   │ 4,695.61 │ 46.03  │ 4,627   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 11.2 MB │ 11.2 MB │ 11.4 MB │ 11.7 MB │ 11.4 MB  │ 111 kB │ 11.2 MB │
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
    │ 0.1        │ 4            │
    ├────────────┼──────────────┤
    │ 1          │ 7            │
    ├────────────┼──────────────┤
    │ 2.5        │ 9            │
    ├────────────┼──────────────┤
    │ 10         │ 12           │
    ├────────────┼──────────────┤
    │ 25         │ 16           │
    ├────────────┼──────────────┤
    │ 50         │ 21           │
    ├────────────┼──────────────┤
    │ 75         │ 25           │
    ├────────────┼──────────────┤
    │ 90         │ 30           │
    ├────────────┼──────────────┤
    │ 97.5       │ 35           │
    ├────────────┼──────────────┤
    │ 99         │ 38           │
    ├────────────┼──────────────┤
    │ 99.9       │ 45           │
    ├────────────┼──────────────┤
    │ 99.99      │ 52           │
    ├────────────┼──────────────┤
    │ 99.999     │ 62           │
    └────────────┴──────────────┘

    71k requests in 15.01s, 171 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">5,174</span>
            <span class="am-bench-kpi__sub">77,268 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">19<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 18.9 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">35<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 53 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>5,152</b> · 2 : <b>5,196</b> req/s · spread 0.9 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.1 vCPU</b>, <b>122 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.6 vCPU</b> · sandboxes <b>1.8 vCPU</b>, <b>486 MB</b> · whole server busy <b>99 %</b>, of which kernel (network, disk) <b>28 %</b> · memory used <b>1977 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · custom api in the sandbox, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.123:38246/api/custom-api/bench/bench_mysql_sandbox"
    Running 15s test @ http://192.168.133.123:38246/api/custom-api/bench/bench_mysql_sandbox
    100 connections
    10 workers

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 8 ms │ 19 ms │ 32 ms │ 35 ms │ 18.91 ms │ 6.33 ms │ 53 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 4,919   │ 4,919   │ 5,175   │ 5,259   │ 5,151.87 │ 88.29  │ 4,918   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 11.9 MB │ 11.9 MB │ 12.5 MB │ 12.7 MB │ 12.5 MB  │ 213 kB │ 11.9 MB │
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
    │ 1          │ 6            │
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
    │ 99.9       │ 42           │
    ├────────────┼──────────────┤
    │ 99.99      │ 49           │
    ├────────────┼──────────────┤
    │ 99.999     │ 53           │
    └────────────┴──────────────┘

    77k requests in 15.01s, 187 MB read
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
            <span class="am-bench-kpi__value">5,460</span>
            <span class="am-bench-kpi__sub">81,990 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">18<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 17.8 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">31<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 66 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>5,466</b> · 2 : <b>5,453</b> req/s · spread 0.2 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.2 vCPU</b>, <b>130 MB</b> RSS · MongoDB <b>1.3 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>506 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>26 %</b> · memory used <b>1407 MB</b> of 7942 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get all with a pre hook, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.123:38246/api/schema/bench/mongodb/am_bench/customers_pre_hook"
    Running 15s test @ http://192.168.133.123:38246/api/schema/bench/mongodb/am_bench/customers_pre_hook
    100 connections
    10 workers

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 8 ms │ 18 ms │ 29 ms │ 31 ms │ 17.79 ms │ 5.32 ms │ 66 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 5,407   │ 5,407   │ 5,455   │ 5,619   │ 5,466.27 │ 54.35  │ 5,405   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 14.8 MB │ 14.8 MB │ 14.9 MB │ 15.4 MB │ 14.9 MB  │ 148 kB │ 14.8 MB │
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
    │ 1          │ 6            │
    ├────────────┼──────────────┤
    │ 2.5        │ 8            │
    ├────────────┼──────────────┤
    │ 10         │ 11           │
    ├────────────┼──────────────┤
    │ 25         │ 14           │
    ├────────────┼──────────────┤
    │ 50         │ 18           │
    ├────────────┼──────────────┤
    │ 75         │ 21           │
    ├────────────┼──────────────┤
    │ 90         │ 25           │
    ├────────────┼──────────────┤
    │ 97.5       │ 29           │
    ├────────────┼──────────────┤
    │ 99         │ 31           │
    ├────────────┼──────────────┤
    │ 99.9       │ 40           │
    ├────────────┼──────────────┤
    │ 99.99      │ 53           │
    ├────────────┼──────────────┤
    │ 99.999     │ 66           │
    └────────────┴──────────────┘

    82k requests in 15.01s, 224 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">6,280</span>
            <span class="am-bench-kpi__sub">94,601 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">15<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 15.4 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">18<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 26 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>6,307</b> · 2 : <b>6,253</b> req/s · spread 0.9 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.3 vCPU</b>, <b>120 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>1.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>470 MB</b> · whole server busy <b>96 %</b>, of which kernel (network, disk) <b>27 %</b> · memory used <b>1657 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get all with a pre hook, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.123:38246/api/schema/bench/postgres/am_bench/public.customers_pre_hook"
    Running 15s test @ http://192.168.133.123:38246/api/schema/bench/postgres/am_bench/public.customers_pre_hook
    100 connections
    10 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 14 ms │ 15 ms │ 17 ms │ 18 ms │ 15.36 ms │ 1.23 ms │ 26 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 6,247   │ 6,247   │ 6,295   │ 6,419   │ 6,307.34 │ 47.19  │ 6,247   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 15.1 MB │ 15.1 MB │ 15.3 MB │ 15.6 MB │ 15.3 MB  │ 115 kB │ 15.1 MB │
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
    │ 1          │ 13           │
    ├────────────┼──────────────┤
    │ 2.5        │ 14           │
    ├────────────┼──────────────┤
    │ 10         │ 14           │
    ├────────────┼──────────────┤
    │ 25         │ 15           │
    ├────────────┼──────────────┤
    │ 50         │ 15           │
    ├────────────┼──────────────┤
    │ 75         │ 16           │
    ├────────────┼──────────────┤
    │ 90         │ 17           │
    ├────────────┼──────────────┤
    │ 97.5       │ 17           │
    ├────────────┼──────────────┤
    │ 99         │ 18           │
    ├────────────┼──────────────┤
    │ 99.9       │ 20           │
    ├────────────┼──────────────┤
    │ 99.99      │ 23           │
    ├────────────┼──────────────┤
    │ 99.999     │ 26           │
    └────────────┴──────────────┘

    95k requests in 15.01s, 229 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">6,820</span>
            <span class="am-bench-kpi__sub">102,790 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">14<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 14.1 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">17<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 23 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>6,786</b> · 2 : <b>6,853</b> req/s · spread 1 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.4 vCPU</b>, <b>127 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.9 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>493 MB</b> · whole server busy <b>95 %</b>, of which kernel (network, disk) <b>29 %</b> · memory used <b>2016 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get all with a pre hook, both tokens · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.123:38246/api/schema/bench/mysql/am_bench/customers_pre_hook"
    Running 15s test @ http://192.168.133.123:38246/api/schema/bench/mysql/am_bench/customers_pre_hook
    100 connections
    10 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 13 ms │ 14 ms │ 16 ms │ 17 ms │ 14.09 ms │ 1.03 ms │ 23 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Req/Sec   │ 6,791   │ 6,791   │ 6,859   │ 6,927   │ 6,853.2 │ 40.59   │ 6,788   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Bytes/Sec │ 16.5 MB │ 16.5 MB │ 16.6 MB │ 16.8 MB │ 16.6 MB │ 99.5 kB │ 16.5 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 2            │
    ├────────────┼──────────────┤
    │ 0.1        │ 5            │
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
    │ 90         │ 15           │
    ├────────────┼──────────────┤
    │ 97.5       │ 16           │
    ├────────────┼──────────────┤
    │ 99         │ 17           │
    ├────────────┼──────────────┤
    │ 99.9       │ 18           │
    ├────────────┼──────────────┤
    │ 99.99      │ 21           │
    ├────────────┼──────────────┤
    │ 99.999     │ 22           │
    └────────────┴──────────────┘

    103k requests in 15.02s, 249 MB read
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
            <span class="am-bench-kpi__value">8,777</span>
            <span class="am-bench-kpi__sub">131,470 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">11<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 10.9 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">22<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 56 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>8,764</b> · 2 : <b>8,790</b> req/s · spread 0.3 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.8 vCPU</b>, <b>131 MB</b> RSS · MongoDB <b>1.6 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>505 MB</b> · whole server busy <b>99 %</b>, of which kernel (network, disk) <b>34 %</b> · memory used <b>1390 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get by id, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.123:38246/api/schema/bench/mongodb/am_bench/customers_public/get-by-id/60ae2488c37cd955cc144161"
    Running 15s test @ http://192.168.133.123:38246/api/schema/bench/mongodb/am_bench/customers_public/get-by-id/60ae2488c37cd955cc144161
    100 connections
    10 workers

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 5 ms │ 11 ms │ 19 ms │ 22 ms │ 10.91 ms │ 3.86 ms │ 56 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬────────┬─────────┬─────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%    │ 97.5%   │ Avg     │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼────────┼─────────┼─────────┼─────────┼─────────┤
    │ Req/Sec   │ 8,655   │ 8,655   │ 8,751  │ 8,967   │ 8,764   │ 86.51   │ 8,655   │
    ├───────────┼─────────┼─────────┼────────┼─────────┼─────────┼─────────┼─────────┤
    │ Bytes/Sec │ 5.14 MB │ 5.14 MB │ 5.2 MB │ 5.33 MB │ 5.21 MB │ 51.1 kB │ 5.14 MB │
    └───────────┴─────────┴─────────┴────────┴─────────┴─────────┴─────────┴─────────┘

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
    │ 1          │ 3            │
    ├────────────┼──────────────┤
    │ 2.5        │ 5            │
    ├────────────┼──────────────┤
    │ 10         │ 6            │
    ├────────────┼──────────────┤
    │ 25         │ 8            │
    ├────────────┼──────────────┤
    │ 50         │ 11           │
    ├────────────┼──────────────┤
    │ 75         │ 13           │
    ├────────────┼──────────────┤
    │ 90         │ 16           │
    ├────────────┼──────────────┤
    │ 97.5       │ 19           │
    ├────────────┼──────────────┤
    │ 99         │ 22           │
    ├────────────┼──────────────┤
    │ 99.9       │ 34           │
    ├────────────┼──────────────┤
    │ 99.99      │ 45           │
    ├────────────┼──────────────┤
    │ 99.999     │ 54           │
    └────────────┴──────────────┘

    132k requests in 15.01s, 78.1 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">9,655</span>
            <span class="am-bench-kpi__sub">147,101 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">10<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 9.7 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">12<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 17 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>9,807</b> · 2 : <b>9,503</b> req/s · spread 3.1 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.6 vCPU</b>, <b>121 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>1.4 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>470 MB</b> · whole server busy <b>92 %</b>, of which kernel (network, disk) <b>35 %</b> · memory used <b>1643 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get by id, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.123:38246/api/schema/bench/postgres/am_bench/public.customers_public/get-by-id/2"
    Running 15s test @ http://192.168.133.123:38246/api/schema/bench/postgres/am_bench/public.customers_public/get-by-id/2
    100 connections
    10 workers

    ┌─────────┬──────┬───────┬───────┬───────┬────────┬────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg    │ Stdev  │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼────────┼────────┼───────┤
    │ Latency │ 9 ms │ 10 ms │ 11 ms │ 12 ms │ 9.7 ms │ 0.8 ms │ 17 ms │
    └─────────┴──────┴───────┴───────┴───────┴────────┴────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Req/Sec   │ 9,695   │ 9,695   │ 9,815   │ 10,047  │ 9,806.67 │ 88.06   │ 9,690   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Bytes/Sec │ 5.44 MB │ 5.44 MB │ 5.51 MB │ 5.64 MB │ 5.5 MB   │ 49.2 kB │ 5.44 MB │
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
    │ 1          │ 9            │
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
    │ 90         │ 10           │
    ├────────────┼──────────────┤
    │ 97.5       │ 11           │
    ├────────────┼──────────────┤
    │ 99         │ 12           │
    ├────────────┼──────────────┤
    │ 99.9       │ 13           │
    ├────────────┼──────────────┤
    │ 99.99      │ 15           │
    ├────────────┼──────────────┤
    │ 99.999     │ 17           │
    └────────────┴──────────────┘

    147k requests in 15.01s, 82.5 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">10,654</span>
            <span class="am-bench-kpi__sub">159,179 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">9<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 8.9 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">11<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 18 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>10,612</b> · 2 : <b>10,695</b> req/s · spread 0.8 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.7 vCPU</b>, <b>126 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>1.1 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>492 MB</b> · whole server busy <b>87 %</b>, of which kernel (network, disk) <b>36 %</b> · memory used <b>1985 MB</b> of 7942 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get by id, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.123:38246/api/schema/bench/mysql/am_bench/customers_public/get-by-id/2"
    Running 15s test @ http://192.168.133.123:38246/api/schema/bench/mysql/am_bench/customers_public/get-by-id/2
    100 connections
    10 workers

    ┌─────────┬──────┬──────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 8 ms │ 9 ms │ 10 ms │ 11 ms │ 8.93 ms │ 0.84 ms │ 18 ms │
    └─────────┴──────┴──────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬────────┬─────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%  │ Avg     │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼────────┼─────────┼─────────┼─────────┤
    │ Req/Sec   │ 10,495  │ 10,495  │ 10,575  │ 11,055 │ 10,612  │ 134.47  │ 10,495  │
    ├───────────┼─────────┼─────────┼─────────┼────────┼─────────┼─────────┼─────────┤
    │ Bytes/Sec │ 5.89 MB │ 5.89 MB │ 5.93 MB │ 6.2 MB │ 5.95 MB │ 75.6 kB │ 5.89 MB │
    └───────────┴─────────┴─────────┴─────────┴────────┴─────────┴─────────┴─────────┘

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
    │ 75         │ 9            │
    ├────────────┼──────────────┤
    │ 90         │ 10           │
    ├────────────┼──────────────┤
    │ 97.5       │ 10           │
    ├────────────┼──────────────┤
    │ 99         │ 11           │
    ├────────────┼──────────────┤
    │ 99.9       │ 13           │
    ├────────────┼──────────────┤
    │ 99.99      │ 15           │
    ├────────────┼──────────────┤
    │ 99.999     │ 18           │
    └────────────┴──────────────┘

    159k requests in 15.01s, 89.3 MB read
    ```

    </div>

### Get by id : both tokens

With `x-am-authorization` and `x-am-user-authorization`, both checked on every request. Each answer : 278 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">8,182</span>
            <span class="am-bench-kpi__sub">122,215 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">12<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 11.8 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">22<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 46 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>8,148</b> · 2 : <b>8,215</b> req/s · spread 0.8 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.0 vCPU</b>, <b>131 MB</b> RSS · MongoDB <b>1.4 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>505 MB</b> · whole server busy <b>99 %</b>, of which kernel (network, disk) <b>33 %</b> · memory used <b>1393 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get by id, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.123:38246/api/schema/bench/mongodb/am_bench/customers/get-by-id/60ae2488c37cd955cc144161"
    Running 15s test @ http://192.168.133.123:38246/api/schema/bench/mongodb/am_bench/customers/get-by-id/60ae2488c37cd955cc144161
    100 connections
    10 workers

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 5 ms │ 12 ms │ 20 ms │ 22 ms │ 11.77 ms │ 3.83 ms │ 46 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev   │ Min    │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┤
    │ Req/Sec   │ 8,091   │ 8,091   │ 8,151   │ 8,231   │ 8,148.4 │ 37.12   │ 8,089  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┤
    │ Bytes/Sec │ 4.81 MB │ 4.81 MB │ 4.84 MB │ 4.89 MB │ 4.84 MB │ 21.5 kB │ 4.8 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴────────┘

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
    │ 50         │ 12           │
    ├────────────┼──────────────┤
    │ 75         │ 14           │
    ├────────────┼──────────────┤
    │ 90         │ 17           │
    ├────────────┼──────────────┤
    │ 97.5       │ 20           │
    ├────────────┼──────────────┤
    │ 99         │ 22           │
    ├────────────┼──────────────┤
    │ 99.9       │ 32           │
    ├────────────┼──────────────┤
    │ 99.99      │ 43           │
    ├────────────┼──────────────┤
    │ 99.999     │ 46           │
    └────────────┴──────────────┘

    122k requests in 15.01s, 72.6 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">8,790</span>
            <span class="am-bench-kpi__sub">131,939 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">11<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 10.9 ms</span>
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

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>8,785</b> · 2 : <b>8,795</b> req/s · spread 0.1 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.7 vCPU</b>, <b>123 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>1.3 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>468 MB</b> · whole server busy <b>90 %</b>, of which kernel (network, disk) <b>32 %</b> · memory used <b>1689 MB</b> of 7942 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get by id, both tokens · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.123:38246/api/schema/bench/postgres/am_bench/public.customers/get-by-id/2"
    Running 15s test @ http://192.168.133.123:38246/api/schema/bench/postgres/am_bench/public.customers/get-by-id/2
    100 connections
    10 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev  │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼────────┼───────┤
    │ Latency │ 10 ms │ 11 ms │ 12 ms │ 13 ms │ 10.87 ms │ 0.9 ms │ 21 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴────────┴───────┘
    ┌───────────┬────────┬────────┬─────────┬─────────┬──────────┬───────┬─────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%     │ 97.5%   │ Avg      │ Stdev │ Min     │
    ├───────────┼────────┼────────┼─────────┼─────────┼──────────┼───────┼─────────┤
    │ Req/Sec   │ 8,727  │ 8,727  │ 8,783   │ 8,935   │ 8,794.94 │ 61.62 │ 8,725   │
    ├───────────┼────────┼────────┼─────────┼─────────┼──────────┼───────┼─────────┤
    │ Bytes/Sec │ 4.9 MB │ 4.9 MB │ 4.93 MB │ 5.01 MB │ 4.93 MB  │ 35 kB │ 4.89 MB │
    └───────────┴────────┴────────┴─────────┴─────────┴──────────┴───────┴─────────┘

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
    │ 1          │ 10           │
    ├────────────┼──────────────┤
    │ 2.5        │ 10           │
    ├────────────┼──────────────┤
    │ 10         │ 10           │
    ├────────────┼──────────────┤
    │ 25         │ 10           │
    ├────────────┼──────────────┤
    │ 50         │ 11           │
    ├────────────┼──────────────┤
    │ 75         │ 11           │
    ├────────────┼──────────────┤
    │ 90         │ 12           │
    ├────────────┼──────────────┤
    │ 97.5       │ 12           │
    ├────────────┼──────────────┤
    │ 99         │ 13           │
    ├────────────┼──────────────┤
    │ 99.9       │ 15           │
    ├────────────┼──────────────┤
    │ 99.99      │ 18           │
    ├────────────┼──────────────┤
    │ 99.999     │ 20           │
    └────────────┴──────────────┘

    132k requests in 15.01s, 74 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">9,758</span>
            <span class="am-bench-kpi__sub">146,675 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">10<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 9.7 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">12<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 20 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>9,780</b> · 2 : <b>9,737</b> req/s · spread 0.4 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.9 vCPU</b>, <b>127 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>1.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>492 MB</b> · whole server busy <b>91 %</b>, of which kernel (network, disk) <b>35 %</b> · memory used <b>1986 MB</b> of 7942 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get by id, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.123:38246/api/schema/bench/mysql/am_bench/customers/get-by-id/2"
    Running 15s test @ http://192.168.133.123:38246/api/schema/bench/mysql/am_bench/customers/get-by-id/2
    100 connections
    10 workers

    ┌─────────┬──────┬───────┬───────┬───────┬─────────┬────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg     │ Stdev  │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼─────────┼────────┼───────┤
    │ Latency │ 9 ms │ 10 ms │ 11 ms │ 12 ms │ 9.73 ms │ 0.8 ms │ 20 ms │
    └─────────┴──────┴───────┴───────┴───────┴─────────┴────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Req/Sec   │ 9,687   │ 9,687   │ 9,775   │ 9,895   │ 9,779.47 │ 58.02   │ 9,681   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Bytes/Sec │ 5.43 MB │ 5.43 MB │ 5.48 MB │ 5.55 MB │ 5.49 MB  │ 32.4 kB │ 5.43 MB │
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
    │ 97.5       │ 11           │
    ├────────────┼──────────────┤
    │ 99         │ 12           │
    ├────────────┼──────────────┤
    │ 99.9       │ 13           │
    ├────────────┼──────────────┤
    │ 99.99      │ 16           │
    ├────────────┼──────────────┤
    │ 99.999     │ 18           │
    └────────────┴──────────────┘

    147k requests in 15.01s, 82.3 MB read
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
            <span class="am-bench-kpi__value">32,588</span>
            <span class="am-bench-kpi__sub">486,856 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">3<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 2.6 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">4<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 12 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>32,458</b> · 2 : <b>32,718</b> req/s · spread 0.8 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.3 vCPU</b>, <b>128 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>505 MB</b> · Redis <b>0.2 vCPU</b> · whole server busy <b>94 %</b>, of which kernel (network, disk) <b>37 %</b> · memory used <b>1405 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get by id with caching, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.123:38246/api/schema/bench/mongodb/am_bench/customers_public_cached/get-by-id/60ae2488c37cd955cc144161"
    Running 15s test @ http://192.168.133.123:38246/api/schema/bench/mongodb/am_bench/customers_public_cached/get-by-id/60ae2488c37cd955cc144161
    100 connections
    10 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼───────┤
    │ Latency │ 1 ms │ 3 ms │ 4 ms  │ 4 ms │ 2.58 ms │ 0.75 ms │ 12 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Req/Sec   │ 31,983  │ 31,983  │ 32,527  │ 32,735  │ 32,458.14 │ 216.24 │ 31,982  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Bytes/Sec │ 19.1 MB │ 19.1 MB │ 19.4 MB │ 19.5 MB │ 19.3 MB   │ 129 kB │ 19.1 MB │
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
    │ 1          │ 1            │
    ├────────────┼──────────────┤
    │ 2.5        │ 1            │
    ├────────────┼──────────────┤
    │ 10         │ 2            │
    ├────────────┼──────────────┤
    │ 25         │ 2            │
    ├────────────┼──────────────┤
    │ 50         │ 3            │
    ├────────────┼──────────────┤
    │ 75         │ 3            │
    ├────────────┼──────────────┤
    │ 90         │ 3            │
    ├────────────┼──────────────┤
    │ 97.5       │ 4            │
    ├────────────┼──────────────┤
    │ 99         │ 4            │
    ├────────────┼──────────────┤
    │ 99.9       │ 5            │
    ├────────────┼──────────────┤
    │ 99.99      │ 10           │
    ├────────────┼──────────────┤
    │ 99.999     │ 11           │
    └────────────┴──────────────┘

    487k requests in 15.01s, 290 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">33,015</span>
            <span class="am-bench-kpi__sub">493,728 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">3<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 2.5 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">4<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 13 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>32,914</b> · 2 : <b>33,115</b> req/s · spread 0.6 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.2 vCPU</b>, <b>121 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>470 MB</b> · Redis <b>0.2 vCPU</b> · whole server busy <b>94 %</b>, of which kernel (network, disk) <b>37 %</b> · memory used <b>1649 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get by id with caching, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.123:38246/api/schema/bench/postgres/am_bench/public.customers_public_cached/get-by-id/2"
    Running 15s test @ http://192.168.133.123:38246/api/schema/bench/postgres/am_bench/public.customers_public_cached/get-by-id/2
    100 connections
    10 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼───────┤
    │ Latency │ 1 ms │ 3 ms │ 4 ms  │ 4 ms │ 2.54 ms │ 0.74 ms │ 13 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼─────────┼─────────┤
    │ Req/Sec   │ 32,671  │ 32,671  │ 32,927  │ 33,151  │ 32,914.14 │ 141.09  │ 32,667  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼─────────┼─────────┤
    │ Bytes/Sec │ 18.4 MB │ 18.4 MB │ 18.5 MB │ 18.7 MB │ 18.5 MB   │ 79.3 kB │ 18.4 MB │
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
    │ 0.1        │ 0            │
    ├────────────┼──────────────┤
    │ 1          │ 1            │
    ├────────────┼──────────────┤
    │ 2.5        │ 1            │
    ├────────────┼──────────────┤
    │ 10         │ 2            │
    ├────────────┼──────────────┤
    │ 25         │ 2            │
    ├────────────┼──────────────┤
    │ 50         │ 3            │
    ├────────────┼──────────────┤
    │ 75         │ 3            │
    ├────────────┼──────────────┤
    │ 90         │ 3            │
    ├────────────┼──────────────┤
    │ 97.5       │ 4            │
    ├────────────┼──────────────┤
    │ 99         │ 4            │
    ├────────────┼──────────────┤
    │ 99.9       │ 5            │
    ├────────────┼──────────────┤
    │ 99.99      │ 9            │
    ├────────────┼──────────────┤
    │ 99.999     │ 12           │
    └────────────┴──────────────┘

    494k requests in 15.01s, 278 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">32,897</span>
            <span class="am-bench-kpi__sub">499,478 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">2<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 2.5 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">4<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 13 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>33,297</b> · 2 : <b>32,497</b> req/s · spread 2.4 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.2 vCPU</b>, <b>125 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>492 MB</b> · Redis <b>0.2 vCPU</b> · whole server busy <b>94 %</b>, of which kernel (network, disk) <b>38 %</b> · memory used <b>1976 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get by id with caching, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.123:38246/api/schema/bench/mysql/am_bench/customers_public_cached/get-by-id/2"
    Running 15s test @ http://192.168.133.123:38246/api/schema/bench/mysql/am_bench/customers_public_cached/get-by-id/2
    100 connections
    10 workers

    ┌─────────┬──────┬──────┬───────┬──────┬────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg    │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼────────┼─────────┼───────┤
    │ Latency │ 1 ms │ 2 ms │ 4 ms  │ 4 ms │ 2.5 ms │ 0.74 ms │ 13 ms │
    └─────────┴──────┴──────┴───────┴──────┴────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Req/Sec   │ 32,767  │ 32,767  │ 33,183  │ 35,135  │ 33,296.54 │ 563.4  │ 32,762  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Bytes/Sec │ 18.4 MB │ 18.4 MB │ 18.7 MB │ 19.8 MB │ 18.7 MB   │ 319 kB │ 18.4 MB │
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
    │ 1          │ 1            │
    ├────────────┼──────────────┤
    │ 2.5        │ 1            │
    ├────────────┼──────────────┤
    │ 10         │ 2            │
    ├────────────┼──────────────┤
    │ 25         │ 2            │
    ├────────────┼──────────────┤
    │ 50         │ 2            │
    ├────────────┼──────────────┤
    │ 75         │ 3            │
    ├────────────┼──────────────┤
    │ 90         │ 3            │
    ├────────────┼──────────────┤
    │ 97.5       │ 4            │
    ├────────────┼──────────────┤
    │ 99         │ 4            │
    ├────────────┼──────────────┤
    │ 99.9       │ 6            │
    ├────────────┼──────────────┤
    │ 99.99      │ 9            │
    ├────────────┼──────────────┤
    │ 99.999     │ 11           │
    └────────────┴──────────────┘

    500k requests in 15.01s, 281 MB read
    ```

    </div>

### Get by id with caching : both tokens

With `x-am-authorization` and `x-am-user-authorization`, both checked on every request. Each answer : 278 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">25,516</span>
            <span class="am-bench-kpi__sub">381,272 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">3<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 3.4 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">6<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 14 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>25,419</b> · 2 : <b>25,612</b> req/s · spread 0.8 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.4 vCPU</b>, <b>127 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>505 MB</b> · Redis <b>0.2 vCPU</b> · whole server busy <b>96 %</b>, of which kernel (network, disk) <b>31 %</b> · memory used <b>1370 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get by id with caching, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.123:38246/api/schema/bench/mongodb/am_bench/customers_cached/get-by-id/60ae2488c37cd955cc144161"
    Running 15s test @ http://192.168.133.123:38246/api/schema/bench/mongodb/am_bench/customers_cached/get-by-id/60ae2488c37cd955cc144161
    100 connections
    10 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼───────┤
    │ Latency │ 2 ms │ 3 ms │ 5 ms  │ 6 ms │ 3.44 ms │ 0.91 ms │ 14 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Req/Sec   │ 25,279  │ 25,279  │ 25,375  │ 25,807  │ 25,419.2 │ 139.02  │ 25,278  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Bytes/Sec │ 15.1 MB │ 15.1 MB │ 15.1 MB │ 15.4 MB │ 15.1 MB  │ 81.5 kB │ 15.1 MB │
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
    │ 90         │ 5            │
    ├────────────┼──────────────┤
    │ 97.5       │ 5            │
    ├────────────┼──────────────┤
    │ 99         │ 6            │
    ├────────────┼──────────────┤
    │ 99.9       │ 7            │
    ├────────────┼──────────────┤
    │ 99.99      │ 10           │
    ├────────────┼──────────────┤
    │ 99.999     │ 13           │
    └────────────┴──────────────┘

    381k requests in 15.01s, 227 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">25,875</span>
            <span class="am-bench-kpi__sub">388,252 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">3<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 3.4 ms</span>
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

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>25,867</b> · 2 : <b>25,882</b> req/s · spread 0.1 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.4 vCPU</b>, <b>121 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>468 MB</b> · Redis <b>0.2 vCPU</b> · whole server busy <b>97 %</b>, of which kernel (network, disk) <b>31 %</b> · memory used <b>1701 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get by id with caching, both tokens · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.123:38246/api/schema/bench/postgres/am_bench/public.customers_cached/get-by-id/2"
    Running 15s test @ http://192.168.133.123:38246/api/schema/bench/postgres/am_bench/public.customers_cached/get-by-id/2
    100 connections
    10 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev  │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼────────┼───────┤
    │ Latency │ 2 ms │ 3 ms │ 5 ms  │ 5 ms │ 3.37 ms │ 0.9 ms │ 14 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Req/Sec   │ 25,439  │ 25,439  │ 25,871  │ 26,191  │ 25,882.14 │ 200.43 │ 25,429  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Bytes/Sec │ 14.3 MB │ 14.3 MB │ 14.6 MB │ 14.7 MB │ 14.6 MB   │ 114 kB │ 14.3 MB │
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
    │ 99.99      │ 10           │
    ├────────────┼──────────────┤
    │ 99.999     │ 13           │
    └────────────┴──────────────┘

    388k requests in 15.01s, 219 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">25,837</span>
            <span class="am-bench-kpi__sub">388,702 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">3<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 3.4 ms</span>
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

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>25,914</b> · 2 : <b>25,761</b> req/s · spread 0.6 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.4 vCPU</b>, <b>125 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>492 MB</b> · Redis <b>0.2 vCPU</b> · whole server busy <b>97 %</b>, of which kernel (network, disk) <b>30 %</b> · memory used <b>1982 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get by id with caching, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.133.123:38246/api/schema/bench/mysql/am_bench/customers_cached/get-by-id/2"
    Running 15s test @ http://192.168.133.123:38246/api/schema/bench/mysql/am_bench/customers_cached/get-by-id/2
    100 connections
    10 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼───────┤
    │ Latency │ 2 ms │ 3 ms │ 5 ms  │ 5 ms │ 3.36 ms │ 0.91 ms │ 15 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Req/Sec   │ 25,487  │ 25,487  │ 25,855  │ 27,039  │ 25,914.14 │ 345.44 │ 25,485  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Bytes/Sec │ 14.4 MB │ 14.4 MB │ 14.6 MB │ 15.2 MB │ 14.6 MB   │ 194 kB │ 14.3 MB │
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
    │ 99.99      │ 10           │
    ├────────────┼──────────────┤
    │ 99.999     │ 14           │
    └────────────┴──────────────┘

    389k requests in 15.01s, 219 MB read
    ```

    </div>

## Insert one row

`POST …/<table>/save-single-or-multiple` with one row of 9 columns in the body : the schema checks and converts it, the database writes it, and the saved row is answered. [About this API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-save-single-or-multiple-api.html).

No token : the API is public. Each answer : 277 bytes (MongoDB), status 201.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">3,574</span>
            <span class="am-bench-kpi__sub">53,698 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">27<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 27.4 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">52<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 124 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>3,580</b> · 2 : <b>3,568</b> req/s · spread 0.3 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.3 vCPU</b>, <b>132 MB</b> RSS · MongoDB <b>2.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>505 MB</b> · whole server busy <b>97 %</b>, of which kernel (network, disk) <b>29 %</b> · memory used <b>1457 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · insert one row, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -m POST -b '{"customer_id":1,"first_name":"BENCH","last_name":"INSERT","phone":1123456789,"last_update":"2006-02-15T04:34:00.330Z","pincode":111111,"shipping_id":2,"dob":"2022-10-30T03:25:03.000Z","country":"India"}' -H "content-type: application/json" "http://192.168.133.123:38246/api/schema/bench/mongodb/am_bench/inserts_public/save-single-or-multiple"
    Running 15s test @ http://192.168.133.123:38246/api/schema/bench/mongodb/am_bench/inserts_public/save-single-or-multiple
    100 connections
    10 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬────────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max    │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼────────┤
    │ Latency │ 14 ms │ 27 ms │ 45 ms │ 52 ms │ 27.42 ms │ 8.27 ms │ 124 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴────────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Req/Sec   │ 3,527   │ 3,527   │ 3,583   │ 3,627   │ 3,580.34 │ 24.71   │ 3,527   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Bytes/Sec │ 2.11 MB │ 2.11 MB │ 2.14 MB │ 2.17 MB │ 2.14 MB  │ 14.8 kB │ 2.11 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴─────────┴─────────┘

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
    │ 1          │ 12           │
    ├────────────┼──────────────┤
    │ 2.5        │ 14           │
    ├────────────┼──────────────┤
    │ 10         │ 18           │
    ├────────────┼──────────────┤
    │ 25         │ 22           │
    ├────────────┼──────────────┤
    │ 50         │ 27           │
    ├────────────┼──────────────┤
    │ 75         │ 32           │
    ├────────────┼──────────────┤
    │ 90         │ 37           │
    ├────────────┼──────────────┤
    │ 97.5       │ 45           │
    ├────────────┼──────────────┤
    │ 99         │ 52           │
    ├────────────┼──────────────┤
    │ 99.9       │ 82           │
    ├────────────┼──────────────┤
    │ 99.99      │ 103          │
    ├────────────┼──────────────┤
    │ 99.999     │ 124          │
    └────────────┴──────────────┘

    54k requests in 15.01s, 32.1 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">4,236</span>
            <span class="am-bench-kpi__sub">64,298 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">23<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 22.8 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">28<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 44 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>4,287</b> · 2 : <b>4,185</b> req/s · spread 2.4 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.2 vCPU</b>, <b>124 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>1.5 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>470 MB</b> · whole server busy <b>85 %</b>, of which kernel (network, disk) <b>31 %</b> · memory used <b>1674 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · insert one row, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -m POST -b '{"first_name":"BENCH","last_name":"INSERT","phone":1123456789,"last_update":"2006-02-15T04:34:00.330Z","pincode":111111,"shipping_id":2,"dob":"2022-10-30T03:25:03.000Z","country":"India"}' -H "content-type: application/json" "http://192.168.133.123:38246/api/schema/bench/postgres/am_bench/public.inserts_public/save-single-or-multiple"
    Running 15s test @ http://192.168.133.123:38246/api/schema/bench/postgres/am_bench/public.inserts_public/save-single-or-multiple
    100 connections
    10 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 21 ms │ 23 ms │ 27 ms │ 28 ms │ 22.82 ms │ 2.12 ms │ 44 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Req/Sec   │ 4,057   │ 4,057   │ 4,275   │ 4,595   │ 4,287.34 │ 164.35  │ 4,057   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Bytes/Sec │ 2.31 MB │ 2.31 MB │ 2.43 MB │ 2.61 MB │ 2.44 MB  │ 93.4 kB │ 2.31 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 150

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 4            │
    ├────────────┼──────────────┤
    │ 1          │ 20           │
    ├────────────┼──────────────┤
    │ 2.5        │ 21           │
    ├────────────┼──────────────┤
    │ 10         │ 21           │
    ├────────────┼──────────────┤
    │ 25         │ 22           │
    ├────────────┼──────────────┤
    │ 50         │ 23           │
    ├────────────┼──────────────┤
    │ 75         │ 24           │
    ├────────────┼──────────────┤
    │ 90         │ 25           │
    ├────────────┼──────────────┤
    │ 97.5       │ 27           │
    ├────────────┼──────────────┤
    │ 99         │ 28           │
    ├────────────┼──────────────┤
    │ 99.9       │ 40           │
    ├────────────┼──────────────┤
    │ 99.99      │ 43           │
    ├────────────┼──────────────┤
    │ 99.999     │ 44           │
    └────────────┴──────────────┘

    64k requests in 15.01s, 36.6 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">3,462</span>
            <span class="am-bench-kpi__sub">51,392 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">29<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 28.7 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">33<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 49 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>3,427</b> · 2 : <b>3,498</b> req/s · spread 2 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.0 vCPU</b>, <b>129 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · MySQL <b>1.1 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>492 MB</b> · whole server busy <b>78 %</b>, of which kernel (network, disk) <b>33 %</b> · memory used <b>1996 MB</b> of 7941 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · insert one row, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l -m POST -b '{"first_name":"BENCH","last_name":"INSERT","phone":1123456789,"last_update":"2006-02-15T04:34:00.330Z","pincode":111111,"shipping_id":2,"dob":"2022-10-30T03:25:03.000Z","country":"India"}' -H "content-type: application/json" "http://192.168.133.123:38246/api/schema/bench/mysql/am_bench/inserts_public/save-single-or-multiple"
    Running 15s test @ http://192.168.133.123:38246/api/schema/bench/mysql/am_bench/inserts_public/save-single-or-multiple
    100 connections
    10 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 26 ms │ 29 ms │ 32 ms │ 33 ms │ 28.67 ms │ 1.99 ms │ 49 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Req/Sec   │ 3,319   │ 3,319   │ 3,431   │ 3,485   │ 3,426.74 │ 36.23   │ 3,318   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Bytes/Sec │ 1.89 MB │ 1.89 MB │ 1.95 MB │ 1.98 MB │ 1.95 MB  │ 20.7 kB │ 1.89 MB │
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
    │ 0.1        │ 5            │
    ├────────────┼──────────────┤
    │ 1          │ 26           │
    ├────────────┼──────────────┤
    │ 2.5        │ 26           │
    ├────────────┼──────────────┤
    │ 10         │ 27           │
    ├────────────┼──────────────┤
    │ 25         │ 28           │
    ├────────────┼──────────────┤
    │ 50         │ 29           │
    ├────────────┼──────────────┤
    │ 75         │ 29           │
    ├────────────┼──────────────┤
    │ 90         │ 30           │
    ├────────────┼──────────────┤
    │ 97.5       │ 32           │
    ├────────────┼──────────────┤
    │ 99         │ 33           │
    ├────────────┼──────────────┤
    │ 99.9       │ 45           │
    ├────────────┼──────────────┤
    │ 99.99      │ 47           │
    ├────────────┼──────────────┤
    │ 99.999     │ 49           │
    └────────────┴──────────────┘

    51k requests in 15.01s, 29.2 MB read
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
            <span class="am-bench-kpi__value">21,532</span>
            <span class="am-bench-kpi__sub">323,087 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">4<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 4.2 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">8<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 19 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>21,526</b> · 2 : <b>21,539</b> req/s · spread 0.1 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>4.0 vCPU</b>, <b>124 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>507 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>24 %</b> · memory used <b>1508 MB</b> of 7942 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · custom API without a database, in the server (lean code) · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.123:38246/api/custom-api/bench/bench_no_db"
    Running 15s test @ http://192.168.133.123:38246/api/custom-api/bench/bench_no_db
    100 connections
    10 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev  │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼────────┼───────┤
    │ Latency │ 1 ms │ 4 ms │ 7 ms  │ 8 ms │ 4.15 ms │ 1.7 ms │ 19 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼─────────┼─────────┤
    │ Req/Sec   │ 21,359  │ 21,359  │ 21,519  │ 22,239  │ 21,538.67 │ 210.38  │ 21,352  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼─────────┼─────────┤
    │ Bytes/Sec │ 8.52 MB │ 8.52 MB │ 8.59 MB │ 8.87 MB │ 8.59 MB   │ 83.3 kB │ 8.52 MB │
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
    │ 0.1        │ 0            │
    ├────────────┼──────────────┤
    │ 1          │ 0            │
    ├────────────┼──────────────┤
    │ 2.5        │ 1            │
    ├────────────┼──────────────┤
    │ 10         │ 2            │
    ├────────────┼──────────────┤
    │ 25         │ 3            │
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
    │ 99.9       │ 10           │
    ├────────────┼──────────────┤
    │ 99.99      │ 11           │
    ├────────────┼──────────────┤
    │ 99.999     │ 14           │
    └────────────┴──────────────┘

    323k requests in 15.01s, 129 MB read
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
            <span class="am-bench-kpi__value">18,562</span>
            <span class="am-bench-kpi__sub">278,386 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">5<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 4.9 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">10<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 18 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>18,558</b> · 2 : <b>18,566</b> req/s · spread 0 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.7 vCPU</b>, <b>128 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · sandboxes <b>1.2 vCPU</b>, <b>509 MB</b> · whole server busy <b>98 %</b>, of which kernel (network, disk) <b>27 %</b> · memory used <b>1515 MB</b> of 7942 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · custom API without a database, in the sandbox · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 10 -l "http://192.168.133.123:38246/api/custom-api/bench/bench_sandbox_no_db"
    Running 15s test @ http://192.168.133.123:38246/api/custom-api/bench/bench_sandbox_no_db
    100 connections
    10 workers

    ┌─────────┬──────┬──────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 2 ms │ 5 ms │ 9 ms  │ 10 ms │ 4.89 ms │ 1.91 ms │ 18 ms │
    └─────────┴──────┴──────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼─────────┼─────────┤
    │ Req/Sec   │ 18,383  │ 18,383  │ 18,559  │ 18,767  │ 18,558.41 │ 110.36  │ 18,378  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼─────────┼─────────┤
    │ Bytes/Sec │ 7.59 MB │ 7.59 MB │ 7.66 MB │ 7.75 MB │ 7.66 MB   │ 45.7 kB │ 7.59 MB │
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
    │ 0.1        │ 0            │
    ├────────────┼──────────────┤
    │ 1          │ 1            │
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
    │ 90         │ 7            │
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

    278k requests in 15.01s, 115 MB read
    ```

    </div>

## More connections

*Get all, public* and *Get by id with caching, public* on MongoDB, one run of 15 seconds for each number of connections. More clients at once wait longer for their answer, and the server keeps answering them all.

### Get all, public, by connections

<figure class="am-bench-chart" aria-label="Get all, public, MongoDB : requests per second by connections">
    <figcaption class="am-bench-chart__head"><strong>Get all, public, MongoDB : requests per second by connections</strong></figcaption>
    <div class="am-bench-row"><span class="am-bench-row__label">10 connections<small>p50 1 ms · p99 2 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:73.2%"></span><span class="am-bench-bar__value">6,558</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">50 connections<small>p50 6 ms · p99 14 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:85.0%"></span><span class="am-bench-bar__value">7,616</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">100 connections<small>p50 12 ms · p99 28 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:84.4%"></span><span class="am-bench-bar__value">7,565</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">250 connections<small>p50 33 ms · p99 56 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:81.2%"></span><span class="am-bench-bar__value">7,278</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">500 connections<small>p50 70 ms · p99 86 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:79.2%"></span><span class="am-bench-bar__value">7,099</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">1,000 connections<small>p50 141 ms · p99 157 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:78.8%"></span><span class="am-bench-bar__value">7,063</span></span></span></div>
</figure>

| Connections | Requests / second | p50 | p99 | Max | Errors | Server busy | API Maker RSS |
|--:|--:|--:|--:|--:|--:|--:|--:|
| 10 | **6,558** | 1 ms | 2 ms | 11 ms | 0 | 87 % | 123 MB |
| 50 | **7,616** | 6 ms | 14 ms | 32 ms | 0 | 98 % | 127 MB |
| 100 | **7,565** | 12 ms | 28 ms | 77 ms | 0 | 99 % | 132 MB |
| 250 | **7,278** | 33 ms | 56 ms | 113 ms | 0 | 99 % | 144 MB |
| 500 | **7,099** | 70 ms | 86 ms | 123 ms | 0 | 99 % | 158 MB |
| 1,000 | **7,063** | 141 ms | 157 ms | 211 ms | 0 | 99 % | 194 MB |

### Get by id with caching, public, by connections

<figure class="am-bench-chart" aria-label="Get by id with caching, public, MongoDB : requests per second by connections">
    <figcaption class="am-bench-chart__head"><strong>Get by id with caching, public, MongoDB : requests per second by connections</strong></figcaption>
    <div class="am-bench-row"><span class="am-bench-row__label">10 connections<small>p50 0 ms · p99 1 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:40.6%"></span><span class="am-bench-bar__value">15,484</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">50 connections<small>p50 1 ms · p99 2 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:76.7%"></span><span class="am-bench-bar__value">29,267</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">100 connections<small>p50 3 ms · p99 4 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:84.7%"></span><span class="am-bench-bar__value">32,315</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">250 connections<small>p50 7 ms · p99 12 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:85.0%"></span><span class="am-bench-bar__value">32,425</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">500 connections<small>p50 15 ms · p99 22 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:83.4%"></span><span class="am-bench-bar__value">31,813</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">1,000 connections<small>p50 32 ms · p99 43 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:81.1%"></span><span class="am-bench-bar__value">30,921</span></span></span></div>
</figure>

| Connections | Requests / second | p50 | p99 | Max | Errors | Server busy | API Maker RSS |
|--:|--:|--:|--:|--:|--:|--:|--:|
| 10 | **15,484** | 0 ms | 1 ms | 11 ms | 0 | 68 % | 129 MB |
| 50 | **29,267** | 1 ms | 2 ms | 8 ms | 0 | 89 % | 129 MB |
| 100 | **32,315** | 3 ms | 4 ms | 13 ms | 0 | 94 % | 133 MB |
| 250 | **32,425** | 7 ms | 12 ms | 24 ms | 0 | 97 % | 141 MB |
| 500 | **31,813** | 15 ms | 22 ms | 49 ms | 0 | 98 % | 154 MB |
| 1,000 | **30,921** | 32 ms | 43 ms | 75 ms | 0 | 98 % | 182 MB |

## Questions

### How many requests per second can API Maker serve on 4 dedicated vCPUs ?

On this 8 GB server, with the database on the same machine : 7,614 requests per second for a whole table of ten rows on MongoDB (PostgreSQL 8,912 · MySQL 10,000), 8,777 for one row by its id, and 32,588 when the answer is cached in Redis. A custom API in TypeScript which reads the table answers 5,228 requests per second when API Maker runs it itself (lean code), 4,491 when it runs in the sandbox of the account.

### How much memory does API Maker use ?

The API Maker process held 104 MB at rest and 140 MB at most under load on this server, in RAM. The rest of the memory went to the databases (MongoDB, Redis, PostgreSQL or MySQL), the sandboxes which run the code of the account, and Linux itself.

### Do the two tokens slow the APIs down ?

API Maker checks both tokens (x-am-authorization and x-am-user-authorization) and the groups of the API user on every request. Get all with both tokens answered 7,220 requests per second on MongoDB (public : 7,614), 8,245 requests per second on PostgreSQL (public : 8,912), 9,236 requests per second on MySQL (public : 10,000). The checks show most where the database does no work : a cached get all answered 23,619 requests per second with both tokens against 29,762 public on MongoDB.

### What does a pre hook cost ?

A pre hook runs code of the account before the API ; a lean hook like this one runs in the server itself, with QuickJS. Get all with a row scoping pre hook answered 5,460 requests per second on MongoDB, against 7,220 for the same API without the hook. On 4 vCPUs, the API, the hook and the database share the same 4 vCPUs.

### Can I run these benchmarks myself ?

Yes : [How API Maker is benchmarked](/v4/docs/benchmarks/methodology.html) gives the dataset, the settings of every API and the exact autocannon commands.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "How many requests per second can API Maker serve on 4 dedicated vCPUs ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "On this 8 GB server, with the database on the same machine : 7,614 requests per second for a whole table of ten rows on MongoDB (PostgreSQL 8,912 · MySQL 10,000), 8,777 for one row by its id, and 32,588 when the answer is cached in Redis. A custom API in TypeScript which reads the table answers 5,228 requests per second when API Maker runs it itself (lean code), 4,491 when it runs in the sandbox of the account."
      }
    },
    {
      "@type": "Question",
      "name": "How much memory does API Maker use ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "The API Maker process held 104 MB at rest and 140 MB at most under load on this server, in RAM. The rest of the memory went to the databases (MongoDB, Redis, PostgreSQL or MySQL), the sandboxes which run the code of the account, and Linux itself."
      }
    },
    {
      "@type": "Question",
      "name": "Do the two tokens slow the APIs down ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "API Maker checks both tokens (x-am-authorization and x-am-user-authorization) and the groups of the API user on every request. Get all with both tokens answered 7,220 requests per second on MongoDB (public : 7,614), 8,245 requests per second on PostgreSQL (public : 8,912), 9,236 requests per second on MySQL (public : 10,000). The checks show most where the database does no work : a cached get all answered 23,619 requests per second with both tokens against 29,762 public on MongoDB."
      }
    },
    {
      "@type": "Question",
      "name": "What does a pre hook cost ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "A pre hook runs code of the account before the API ; a lean hook like this one runs in the server itself, with QuickJS. Get all with a row scoping pre hook answered 5,460 requests per second on MongoDB, against 7,220 for the same API without the hook. On 4 vCPUs, the API, the hook and the database share the same 4 vCPUs."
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
