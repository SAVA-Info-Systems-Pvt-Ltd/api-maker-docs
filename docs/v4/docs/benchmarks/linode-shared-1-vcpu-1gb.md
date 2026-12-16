---
title: "API Maker benchmark : 1 vCPU, 1 GB RAM (Linode shared CPU)"
description: "API Maker on 1 shared vCPU, 1 GB (Linode) : 2,435 req/s get all, 12,140 cached, on MongoDB, PostgreSQL and MySQL, with memory and autocannon output."
keywords: API Maker benchmark, 1 vCPU, 1 GB RAM, Linode shared CPU, requests per second, autocannon, MongoDB, PostgreSQL, MySQL, REST API performance, pre hook, caching, memory usage, Rust API server
---

<nav class="am-bench-switch" aria-label="Benchmark servers"><div class="am-bench-switch__row am-bench-switch__row--shared"><span class="am-bench-switch__group">Shared CPU</span><div class="am-bench-switch__items"><a class="am-bench-switch__item is-current" href="/v4/docs/benchmarks/linode-shared-1-vcpu-1gb.html" aria-current="page">1 vCPU<small>1 GB · $5</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/linode-shared-2-vcpu-4gb.html">2 vCPU<small>4 GB · $24</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/linode-shared-4-vcpu-8gb.html">4 vCPU<small>8 GB · $48</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/linode-shared-8-vcpu-32gb.html">8 vCPU<small>32 GB · $192</small></a></div></div><div class="am-bench-switch__row am-bench-switch__row--dedicated"><span class="am-bench-switch__group">Dedicated CPU</span><div class="am-bench-switch__items"><a class="am-bench-switch__item" href="/v4/docs/benchmarks/linode-dedicated-2-vcpu-4gb.html">2 vCPU<small>4 GB · $36</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/linode-dedicated-4-vcpu-8gb.html">4 vCPU<small>8 GB · $72</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/linode-dedicated-8-vcpu-16gb.html">8 vCPU<small>16 GB · $144</small></a></div></div><div class="am-bench-switch__row am-bench-switch__row--compare"><span class="am-bench-switch__group">Compare</span><div class="am-bench-switch__items"><a class="am-bench-switch__item am-bench-switch__item--all" href="/v4/docs/benchmarks/summary.html">All results<small>every server side by side</small></a></div></div></nav>

<div class="am-hero am-bench-hero">
    <div class="am-hero__eyebrow"><i></i> Benchmark · Linode (Akamai Cloud) · Shared CPU · 12 October 2026</div>
    <h1 class="am-hero__title">1 vCPU, 1 GB RAM : <span>2,435 to 4,623 requests per second</span> for a whole table.</h1>
    <p class="am-hero__lead">API Maker 4.0.0 on the smallest Linode server, a Nanode 1 GB (g6-nanode-1) at $5 a month, its databases on the same machine. Every API was loaded for 15 seconds by autocannon from a second server, two times, on MongoDB, PostgreSQL and MySQL, public and with two tokens, while the server sampled the memory and CPU of every part each second.</p>
    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Get all · MongoDB</span>
            <span class="am-bench-kpi__value">2,435<small>req/s</small></span>
            <span class="am-bench-kpi__sub">PostgreSQL 3,787 · MySQL 4,623</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Get by id, cached</span>
            <span class="am-bench-kpi__value">12,140<small>req/s</small></span>
            <span class="am-bench-kpi__sub">answered from Redis · PostgreSQL 12,083 · MySQL 12,193</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Custom API · MongoDB</span>
            <span class="am-bench-kpi__value">1,909<small>req/s</small></span>
            <span class="am-bench-kpi__sub">TypeScript, lean : run in the server · in the sandbox 1,389</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">API Maker memory</span>
            <span class="am-bench-kpi__value">84<small>MB</small></span>
            <span class="am-bench-kpi__sub">at rest · 111 MB at most under load</span>
        </div>
    </div>
</div>

## The server

<div class="am-facts" markdown>

| | |
|---|---|
| Server | Linode (Akamai Cloud), Nanode 1 GB (g6-nanode-1), shared cpu, $5 / month |
| CPU | AMD EPYC 7642 48-Core Processor, 1 shared vCPU (KVM)<br><small>KVM guest, 1 thread per core · L1d 64 KiB (1 instance) · L2 512 KiB (1 instance) · L3 16 MiB (1 instance) · BogoMIPS 4600.00</small> |
| Memory | 1 GB (961 MB usable), swap 2.5 GB (496 MB of Linode + 2 GB made by the installer) |
| Disk, region | 25 GB SSD, Mumbai, India (ap-west) |
| System | Ubuntu 24.04.4 LTS, Linux 6.8.0-134, Docker 29.9.0 |
| API Maker | 4.0.0 : release build of api_maker_be_rust 864bb64 (opt-level 3, fat LTO), installed by its installer (https://apimaker.dev/v4/install.sh), no reverse proxy |
| Settings | the defaults of the installer (lean code of the account runs in the server with QuickJS : sandbox.codeInServer), and the sandboxes kept running for the whole run (removeSandboxInactiveSinceMinutes 1440) |
| Databases | MongoDB 8.0.10 (the MongoDB of API Maker, a replica set of one member, in Docker) · Redis 7.0.5 (the Redis of API Maker, in Docker) · PostgreSQL 18.6 (official image postgres:18, max_connections 500) · MySQL 8.4.11 (official image mysql:8.4, max_connections 500) : all on the same server |
| Sandboxes | TypeScript on Node.js 24.21.0 (an image of 403 MB built by API Maker), 2 sandboxes of the account (its sandbox count), each opening up to 1 runner when it is busy (one per vCPU) |
| Load generator | Dedicated 8 GB (g6-dedicated-4) : AMD EPYC 7713 64-Core Processor, 4 dedicated vCPUs, Ubuntu 24.04.4 LTS, Node.js 24.21.0, autocannon 8.0.0 with 4 worker threads |
| Network | Private network of the same data centre, round trip 0.45 ms (ping) |
| Host | All seven servers were measured at the same time, each by a load generator of its own. |
| Date | 12 October 2026, 05:30 to 07:05 UTC (its MongoDB block measured again from 06:46) |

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

<figure class="am-bench-chart" aria-label="Requests per second · 1 vCPU, 1 GB RAM, shared CPU">
    <figcaption class="am-bench-chart__head"><strong>Requests per second · 1 vCPU, 1 GB RAM, shared CPU</strong><span class="am-bench-chart__legend"><span><i class="am-bench-key am-bench-key--mongodb"></i>MongoDB</span><span><i class="am-bench-key am-bench-key--postgres"></i>PostgreSQL</span><span><i class="am-bench-key am-bench-key--mysql"></i>MySQL</span></span></figcaption>
    <div class="am-bench-row"><span class="am-bench-row__label">Get all<small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:17.0%"></span><span class="am-bench-bar__value">2,435</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:26.4%"></span><span class="am-bench-bar__value">3,787</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:32.2%"></span><span class="am-bench-bar__value">4,623</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get all<small>both tokens</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:17.0%"></span><span class="am-bench-bar__value">2,439</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:24.8%"></span><span class="am-bench-bar__value">3,560</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:28.8%"></span><span class="am-bench-bar__value">4,126</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get all with caching<small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:77.1%"></span><span class="am-bench-bar__value">11,054</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:77.1%"></span><span class="am-bench-bar__value">11,064</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:78.4%"></span><span class="am-bench-bar__value">11,245</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get all with caching<small>both tokens</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:60.7%"></span><span class="am-bench-bar__value">8,709</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:61.3%"></span><span class="am-bench-bar__value">8,797</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:61.8%"></span><span class="am-bench-bar__value">8,870</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get all by stream<small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:17.7%"></span><span class="am-bench-bar__value">2,545</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:27.8%"></span><span class="am-bench-bar__value">3,989</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:29.4%"></span><span class="am-bench-bar__value">4,213</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get all by stream<small>both tokens</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:17.8%"></span><span class="am-bench-bar__value">2,548</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:24.1%"></span><span class="am-bench-bar__value">3,461</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:25.5%"></span><span class="am-bench-bar__value">3,662</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Custom API calling get all <span class="am-bench-engine am-bench-engine--quickjs" tabindex="0" aria-label="QuickJS : in the server itself. This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest." data-am-tip-title="QuickJS : in the server itself" data-am-tip="This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest.">QuickJS</span><small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:13.3%"></span><span class="am-bench-bar__value">1,909</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:15.2%"></span><span class="am-bench-bar__value">2,178</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:16.9%"></span><span class="am-bench-bar__value">2,419</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Custom API calling get all <span class="am-bench-engine am-bench-engine--quickjs" tabindex="0" aria-label="QuickJS : in the server itself. This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest." data-am-tip-title="QuickJS : in the server itself" data-am-tip="This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest.">QuickJS</span><small>both tokens</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:11.8%"></span><span class="am-bench-bar__value">1,699</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:14.1%"></span><span class="am-bench-bar__value">2,016</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:15.6%"></span><span class="am-bench-bar__value">2,231</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Custom API in the sandbox <span class="am-bench-engine am-bench-engine--sandbox" tabindex="0" aria-label="Sandbox : a container of the account. This code runs in the sandbox of the account, a container with Node.js 24 : the request goes from API Maker to a runner of the sandbox and back. Code which needs more than lean code (a package, the time of the machine, g.shared) runs here." data-am-tip-title="Sandbox : a container of the account" data-am-tip="This code runs in the sandbox of the account, a container with Node.js 24 : the request goes from API Maker to a runner of the sandbox and back. Code which needs more than lean code (a package, the time of the machine, g.shared) runs here.">Sandbox</span><small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:9.7%"></span><span class="am-bench-bar__value">1,389</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:13.0%"></span><span class="am-bench-bar__value">1,871</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:15.1%"></span><span class="am-bench-bar__value">2,170</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get all with a pre hook <span class="am-bench-engine am-bench-engine--quickjs" tabindex="0" aria-label="QuickJS : in the server itself. This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest." data-am-tip-title="QuickJS : in the server itself" data-am-tip="This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest.">QuickJS</span><small>both tokens</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:13.8%"></span><span class="am-bench-bar__value">1,984</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:16.2%"></span><span class="am-bench-bar__value">2,318</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:18.7%"></span><span class="am-bench-bar__value">2,688</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get by id<small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:21.6%"></span><span class="am-bench-bar__value">3,100</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:28.6%"></span><span class="am-bench-bar__value">4,105</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:35.5%"></span><span class="am-bench-bar__value">5,090</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get by id<small>both tokens</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:21.2%"></span><span class="am-bench-bar__value">3,044</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:27.1%"></span><span class="am-bench-bar__value">3,887</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:31.6%"></span><span class="am-bench-bar__value">4,526</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get by id with caching<small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:84.6%"></span><span class="am-bench-bar__value">12,140</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:84.2%"></span><span class="am-bench-bar__value">12,083</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:85.0%"></span><span class="am-bench-bar__value">12,193</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Get by id with caching<small>both tokens</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:66.1%"></span><span class="am-bench-bar__value">9,481</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:65.5%"></span><span class="am-bench-bar__value">9,402</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:64.3%"></span><span class="am-bench-bar__value">9,217</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">Insert one row<small>public</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:8.1%"></span><span class="am-bench-bar__value">1,156</span></span><span class="am-bench-bar am-bench-bar--postgres"><span class="am-bench-bar__fill" style="width:12.7%"></span><span class="am-bench-bar__value">1,818</span></span><span class="am-bench-bar am-bench-bar--mysql"><span class="am-bench-bar__fill" style="width:11.5%"></span><span class="am-bench-bar__value">1,651</span></span></span></div>
</figure>

| API | Access | MongoDB | PostgreSQL | MySQL |
|---|---|--:|--:|--:|
| [Get all](#get-all) | Public | **2,435** <small>p99 46 ms</small> | **3,787** <small>p99 51 ms</small> | **4,623** <small>p99 27 ms</small> |
| [Get all](#get-all) | Both tokens | **2,439** <small>p99 52 ms</small> | **3,560** <small>p99 36 ms</small> | **4,126** <small>p99 31 ms</small> |
| [Get all with caching](#get-all-with-caching) | Public | **11,054** <small>p99 13 ms</small> | **11,064** <small>p99 13 ms</small> | **11,245** <small>p99 13 ms</small> |
| [Get all with caching](#get-all-with-caching) | Both tokens | **8,709** <small>p99 17 ms</small> | **8,797** <small>p99 17 ms</small> | **8,870** <small>p99 17 ms</small> |
| [Get all by stream](#get-all-by-stream) | Public | **2,545** <small>p99 46 ms</small> | **3,989** <small>p99 31 ms</small> | **4,213** <small>p99 29 ms</small> |
| [Get all by stream](#get-all-by-stream) | Both tokens | **2,548** <small>p99 54 ms</small> | **3,461** <small>p99 37 ms</small> | **3,662** <small>p99 34 ms</small> |
| [Custom API calling get all](#custom-api-calling-get-all) <span class="am-bench-engine am-bench-engine--quickjs" tabindex="0" aria-label="QuickJS : in the server itself. This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest." data-am-tip-title="QuickJS : in the server itself" data-am-tip="This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest.">QuickJS</span> | Public | **1,909** <small>p99 69 ms</small> | **2,178** <small>p99 57 ms</small> | **2,419** <small>p99 51 ms</small> |
| [Custom API calling get all](#custom-api-calling-get-all) <span class="am-bench-engine am-bench-engine--quickjs" tabindex="0" aria-label="QuickJS : in the server itself. This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest." data-am-tip-title="QuickJS : in the server itself" data-am-tip="This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest.">QuickJS</span> | Both tokens | **1,699** <small>p99 125 ms</small> | **2,016** <small>p99 57 ms</small> | **2,231** <small>p99 53 ms</small> |
| [Custom API in the sandbox](#custom-api-in-the-sandbox) <span class="am-bench-engine am-bench-engine--sandbox" tabindex="0" aria-label="Sandbox : a container of the account. This code runs in the sandbox of the account, a container with Node.js 24 : the request goes from API Maker to a runner of the sandbox and back. Code which needs more than lean code (a package, the time of the machine, g.shared) runs here." data-am-tip-title="Sandbox : a container of the account" data-am-tip="This code runs in the sandbox of the account, a container with Node.js 24 : the request goes from API Maker to a runner of the sandbox and back. Code which needs more than lean code (a package, the time of the machine, g.shared) runs here.">Sandbox</span> | Public | **1,389** <small>p99 97 ms</small> | **1,871** <small>p99 100 ms</small> | **2,170** <small>p99 70 ms</small> |
| [Get all with a pre hook](#get-all-with-a-pre-hook) <span class="am-bench-engine am-bench-engine--quickjs" tabindex="0" aria-label="QuickJS : in the server itself. This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest." data-am-tip-title="QuickJS : in the server itself" data-am-tip="This code runs inside API Maker with QuickJS, an embedded JavaScript engine, on the thread which answers the request : no hop to a sandbox, the request never leaves the server. Lean code only : it reads what it is handed and asks g.sys for the rest.">QuickJS</span> | Both tokens | **1,984** <small>p99 66 ms</small> | **2,318** <small>p99 53 ms</small> | **2,688** <small>p99 47 ms</small> |
| [Get by id](#get-by-id) | Public | **3,100** <small>p99 37 ms</small> | **4,105** <small>p99 31 ms</small> | **5,090** <small>p99 25 ms</small> |
| [Get by id](#get-by-id) | Both tokens | **3,044** <small>p99 44 ms</small> | **3,887** <small>p99 32 ms</small> | **4,526** <small>p99 28 ms</small> |
| [Get by id with caching](#get-by-id-with-caching) | Public | **12,140** <small>p99 12 ms</small> | **12,083** <small>p99 12 ms</small> | **12,193** <small>p99 12 ms</small> |
| [Get by id with caching](#get-by-id-with-caching) | Both tokens | **9,481** <small>p99 16 ms</small> | **9,402** <small>p99 16 ms</small> | **9,217** <small>p99 16 ms</small> |
| [Insert one row](#insert-one-row) | Public | **1,156** <small>p99 110 ms</small> | **1,818** <small>p99 64 ms</small> | **1,651** <small>p99 71 ms</small> |
| [Custom API without a database](#custom-api-without-a-database) | Public | **8,096** <small>p99 18 ms</small> | | |
| [Custom API without a database, in the sandbox](#custom-api-without-a-database) | Public | **9,258** <small>p99 17 ms</small> | | |

<span class="am-pill am-pill--green">0 errors</span> Every one of the **8,390,598 requests** of these runs was answered with status 200 or 201 : no error, no timeout.

## Memory

What each part of the server held, in MB : at rest (the 60 seconds after API Maker and its sandboxes started, before any request) and under load. The bars show the second the whole server held the most memory while its database was loaded, out of the 961 MB of the server ; the table gives the most each part held on its own. API Maker is the resident memory of its process ; a container is counted the way `docker stats` counts it.

With 961 MB for API Maker, its MongoDB, Redis, the database under test and two sandboxes, the server used its swap : up to 634 MB. Linux puts there the memory nothing touches, and takes it back when it is touched again. API Maker had up to 50 MB in swap, memory it holds but does not use while it serves requests, and kept as little as 44 MB in RAM. The rows *in swap* show what each part had there, the counts of pages swapped in and out are in the line under each run. Before MySQL, the swap could not be emptied : with it running, what the swap held did not fit in the memory of the server any more, and the runs of MySQL started with the swap in use.


<div class="am-bench-stack-legend"><span><i class="am-bench-stack__seg--am"></i>API Maker</span><span><i class="am-bench-stack__seg--mongo"></i>MongoDB of API Maker</span><span><i class="am-bench-stack__seg--redis"></i>Redis</span><span><i class="am-bench-stack__seg--data"></i>PostgreSQL / MySQL</span><span><i class="am-bench-stack__seg--sandbox"></i>Sandboxes</span><span><i class="am-bench-stack__seg--os"></i>Linux, Docker, the rest</span><span><i class="am-bench-stack__seg--free"></i>Available</span></div>

<div class="am-bench-mem"><span class="am-bench-mem__name">MongoDB</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">at rest</span><div class="am-bench-stack" role="img" aria-label="MongoDB : 686 MB of 961 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:8.8%" title="API Maker : 84 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:22.6%" title="MongoDB of API Maker : 217 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.3%" title="Redis : 3 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:5.2%" title="Sandboxes : 50 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:34.5%" title="Linux, Docker, the rest : 331 MB"></span></div><span class="am-bench-mem__when">under load</span><div class="am-bench-stack" role="img" aria-label="MongoDB : 807 MB of 961 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:10.8%" title="API Maker : 103 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:21.1%" title="MongoDB of API Maker : 203 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.4%" title="Redis : 4 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:21.0%" title="Sandboxes : 202 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:30.7%" title="Linux, Docker, the rest : 295 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">PostgreSQL</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">at rest</span><div class="am-bench-stack" role="img" aria-label="PostgreSQL : 716 MB of 961 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:9.2%" title="API Maker : 88 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:22.4%" title="MongoDB of API Maker : 215 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.4%" title="Redis : 4 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--data" style="width:7.1%" title="PostgreSQL : 68 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:5.2%" title="Sandboxes : 50 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:30.1%" title="Linux, Docker, the rest : 289 MB"></span></div><span class="am-bench-mem__when">under load</span><div class="am-bench-stack" role="img" aria-label="PostgreSQL : 770 MB of 961 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:10.3%" title="API Maker : 99 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:11.8%" title="MongoDB of API Maker : 113 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.2%" title="Redis : 2 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--data" style="width:11.7%" title="PostgreSQL : 113 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:19.6%" title="Sandboxes : 188 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:26.5%" title="Linux, Docker, the rest : 255 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">MySQL</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">at rest</span><div class="am-bench-stack" role="img" aria-label="MySQL : 764 MB of 961 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:7.9%" title="API Maker : 76 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:7.6%" title="MongoDB of API Maker : 73 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.3%" title="Redis : 3 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--data" style="width:33.6%" title="MySQL : 323 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:6.5%" title="Sandboxes : 63 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:23.6%" title="Linux, Docker, the rest : 227 MB"></span></div><span class="am-bench-mem__when">under load</span><div class="am-bench-stack" role="img" aria-label="MySQL : 775 MB of 961 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:8.5%" title="API Maker : 81 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:7.8%" title="MongoDB of API Maker : 75 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.3%" title="Redis : 3 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--data" style="width:34.0%" title="MySQL : 327 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:7.6%" title="Sandboxes : 73 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:22.5%" title="Linux, Docker, the rest : 216 MB"></span></div></div></div>

| Part | MongoDB<br><small>at rest → under load</small> | PostgreSQL<br><small>at rest → under load</small> | MySQL<br><small>at rest → under load</small> |
|---|--:|--:|--:|
| **API Maker** (process), in RAM | 84 → **111** | 88 → **105** | 76 → **88** |
| … and in swap | 0 → **16** | 0 → **0** | 2 → **50** |
| MongoDB of API Maker, in RAM | 217 → **231** | 215 → **215** | 73 → **81** |
| … and in swap | 0 → **54** | 0 → **97** | 161 → **161** |
| Redis, in RAM | 3 → **4** | 4 → **4** | 3 → **3** |
| Database under test, in RAM | MongoDB above | 68 → **113** | 323 → **327** |
| … and in swap | MongoDB above | 0 → **1** | 103 → **347** |
| Sandboxes (2 containers), in RAM | 50 → **204** | 50 → **200** | 63 → **173** |
| … and in swap | 0 → **0** | 0 → **0** | 0 → **4** |
| **Whole server**, RAM used | 686 → **807** | 716 → **770** | 764 → **775** |
| Swap used | 1 → **90** | 1 → **136** | 342 → **634** |

## CPU

On 1 vCPU, API Maker and the database share the same core : every request costs the work of both. During *get all, public*, the core was split this way (average of the 15 seconds, in vCPUs : 1.0 is the whole core ; a process counts its own kernel time) :

| | MongoDB | PostgreSQL | MySQL |
|---|--:|--:|--:|
| API Maker | 0.4 vCPU | 0.4 vCPU | 0.5 vCPU |
| The database | 0.5 vCPU | 0.4 vCPU | 0.4 vCPU |
| MongoDB of API Maker (when it is not the one tested) | – | 0.0 vCPU | 0.0 vCPU |
| Sandboxes (idle : no code runs in get all) | 0.0 vCPU | 0.0 vCPU | 0.0 vCPU |
| Whole server busy (of its 1 vCPU) | 100 % | 100 % | 100 % |
| … of which kernel time (network, disk), counted in the lines above too | 33 % | 35 % | 39 % |

Steal time (CPU the hypervisor gave to other servers) was 0 % on average, 1 % at most. The load generator, sampled the same way, was never more than 40 % busy over its 4 cores : it was never the limit.

## Get all

The schema API of a table answers all its rows : `GET /api/schema/<user>/<instance>/<database>/<table>`. Every request reads the ten rows from the database, converts them with the schema of the table and sends them as JSON. [About this API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-get-all-api.html).

### Get all : public

No token : the API is public. Each answer : 2,418 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">2,435</span>
            <span class="am-bench-kpi__sub">37,654 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">39<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 39.3 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">46<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 224 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>2,511</b> · 2 : <b>2,359</b> req/s · spread 6.2 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.4 vCPU</b>, <b>97 MB</b> RSS · MongoDB <b>0.5 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>50 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>33 %</b> · memory used <b>690 MB</b> of 961 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get all, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l "http://192.168.140.110:38246/api/schema/bench/mongodb/am_bench/customers_public"
    Running 15s test @ http://192.168.140.110:38246/api/schema/bench/mongodb/am_bench/customers_public
    100 connections
    4 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬────────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max    │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼────────┤
    │ Latency │ 36 ms │ 39 ms │ 44 ms │ 46 ms │ 39.31 ms │ 4.08 ms │ 224 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴────────┘
    ┌───────────┬────────┬────────┬─────────┬─────────┬─────────┬─────────┬────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%     │ 97.5%   │ Avg     │ Stdev   │ Min    │
    ├───────────┼────────┼────────┼─────────┼─────────┼─────────┼─────────┼────────┤
    │ Req/Sec   │ 2,449  │ 2,449  │ 2,509   │ 2,579   │ 2,510.6 │ 34.53   │ 2,449  │
    ├───────────┼────────┼────────┼─────────┼─────────┼─────────┼─────────┼────────┤
    │ Bytes/Sec │ 6.7 MB │ 6.7 MB │ 6.86 MB │ 7.06 MB │ 6.87 MB │ 94.4 kB │ 6.7 MB │
    └───────────┴────────┴────────┴─────────┴─────────┴─────────┴─────────┴────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 2            │
    ├────────────┼──────────────┤
    │ 0.01       │ 9            │
    ├────────────┼──────────────┤
    │ 0.1        │ 16           │
    ├────────────┼──────────────┤
    │ 1          │ 34           │
    ├────────────┼──────────────┤
    │ 2.5        │ 36           │
    ├────────────┼──────────────┤
    │ 10         │ 37           │
    ├────────────┼──────────────┤
    │ 25         │ 38           │
    ├────────────┼──────────────┤
    │ 50         │ 39           │
    ├────────────┼──────────────┤
    │ 75         │ 40           │
    ├────────────┼──────────────┤
    │ 90         │ 42           │
    ├────────────┼──────────────┤
    │ 97.5       │ 44           │
    ├────────────┼──────────────┤
    │ 99         │ 46           │
    ├────────────┼──────────────┤
    │ 99.9       │ 76           │
    ├────────────┼──────────────┤
    │ 99.99      │ 203          │
    ├────────────┼──────────────┤
    │ 99.999     │ 224          │
    └────────────┴──────────────┘

    38k requests in 15.02s, 103 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">3,787</span>
            <span class="am-bench-kpi__sub">56,194 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">25<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 26.2 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">51<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 61 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>3,747</b> · 2 : <b>3,826</b> req/s · spread 2.1 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.4 vCPU</b>, <b>96 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.4 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>50 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>35 %</b> · memory used <b>737 MB</b> of 961 MB · steal <b>0 %</b> · swap <b>1511</b> pages moved</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get all, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l "http://192.168.140.110:38246/api/schema/bench/postgres/am_bench/public.customers_public"
    Running 15s test @ http://192.168.140.110:38246/api/schema/bench/postgres/am_bench/public.customers_public
    100 connections
    4 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 22 ms │ 25 ms │ 47 ms │ 51 ms │ 26.19 ms │ 5.18 ms │ 61 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Req/Sec   │ 2,259   │ 2,259   │ 3,859   │ 4,061   │ 3,747   │ 434.28  │ 2,258   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Bytes/Sec │ 5.48 MB │ 5.48 MB │ 9.36 MB │ 9.85 MB │ 9.08 MB │ 1.05 MB │ 5.47 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 4            │
    ├────────────┼──────────────┤
    │ 0.1        │ 6            │
    ├────────────┼──────────────┤
    │ 1          │ 22           │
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
    │ 97.5       │ 47           │
    ├────────────┼──────────────┤
    │ 99         │ 51           │
    ├────────────┼──────────────┤
    │ 99.9       │ 57           │
    ├────────────┼──────────────┤
    │ 99.99      │ 60           │
    ├────────────┼──────────────┤
    │ 99.999     │ 61           │
    └────────────┴──────────────┘

    56k requests in 15.02s, 136 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">4,623</span>
            <span class="am-bench-kpi__sub">70,425 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">21<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 20.8 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">27<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 44 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>4,696</b> · 2 : <b>4,550</b> req/s · spread 3.2 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.5 vCPU</b>, <b>83 MB</b> RSS (+ 12 MB in swap) · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.4 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>73 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>39 %</b> · memory used <b>775 MB</b> of 962 MB · steal <b>0 %</b> · swap <b>40</b> pages moved</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get all, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l "http://192.168.140.110:38246/api/schema/bench/mysql/am_bench/customers_public"
    Running 15s test @ http://192.168.140.110:38246/api/schema/bench/mysql/am_bench/customers_public
    100 connections
    4 workers

    ┌─────────┬───────┬───────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 18 ms │ 21 ms │ 25 ms │ 27 ms │ 20.8 ms │ 1.82 ms │ 44 ms │
    └─────────┴───────┴───────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬───────┬───────┬─────────┬───────┬──────────┬────────┬───────┐
    │ Stat      │ 1%    │ 2.5%  │ 50%     │ 97.5% │ Avg      │ Stdev  │ Min   │
    ├───────────┼───────┼───────┼─────────┼───────┼──────────┼────────┼───────┤
    │ Req/Sec   │ 4,535 │ 4,535 │ 4,647   │ 4,959 │ 4,695.87 │ 114.72 │ 4,533 │
    ├───────────┼───────┼───────┼─────────┼───────┼──────────┼────────┼───────┤
    │ Bytes/Sec │ 11 MB │ 11 MB │ 11.3 MB │ 12 MB │ 11.4 MB  │ 280 kB │ 11 MB │
    └───────────┴───────┴───────┴─────────┴───────┴──────────┴────────┴───────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 3            │
    ├────────────┼──────────────┤
    │ 0.1        │ 5            │
    ├────────────┼──────────────┤
    │ 1          │ 18           │
    ├────────────┼──────────────┤
    │ 2.5        │ 18           │
    ├────────────┼──────────────┤
    │ 10         │ 19           │
    ├────────────┼──────────────┤
    │ 25         │ 20           │
    ├────────────┼──────────────┤
    │ 50         │ 21           │
    ├────────────┼──────────────┤
    │ 75         │ 21           │
    ├────────────┼──────────────┤
    │ 90         │ 22           │
    ├────────────┼──────────────┤
    │ 97.5       │ 25           │
    ├────────────┼──────────────┤
    │ 99         │ 27           │
    ├────────────┼──────────────┤
    │ 99.9       │ 33           │
    ├────────────┼──────────────┤
    │ 99.99      │ 39           │
    ├────────────┼──────────────┤
    │ 99.999     │ 44           │
    └────────────┴──────────────┘

    71k requests in 15.03s, 171 MB read
    ```

    </div>

### Get all : both tokens

With `x-am-authorization` and `x-am-user-authorization`, both checked on every request. Each answer : 2,418 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">2,439</span>
            <span class="am-bench-kpi__sub">37,858 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">39<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 39.1 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">52<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 76 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>2,524</b> · 2 : <b>2,354</b> req/s · spread 7 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.4 vCPU</b>, <b>101 MB</b> RSS · MongoDB <b>0.4 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>60 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>31 %</b> · memory used <b>692 MB</b> of 961 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get all, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.140.110:38246/api/schema/bench/mongodb/am_bench/customers"
    Running 15s test @ http://192.168.140.110:38246/api/schema/bench/mongodb/am_bench/customers
    100 connections
    4 workers

    ┌─────────┬───────┬───────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 29 ms │ 39 ms │ 48 ms │ 52 ms │ 39.1 ms │ 4.39 ms │ 76 ms │
    └─────────┴───────┴───────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬────────┬─────────┬─────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%    │ 97.5%   │ Avg     │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼────────┼─────────┼─────────┼────────┼─────────┤
    │ Req/Sec   │ 2,421   │ 2,421   │ 2,487  │ 2,645   │ 2,524.2 │ 80.05  │ 2,421   │
    ├───────────┼─────────┼─────────┼────────┼─────────┼─────────┼────────┼─────────┤
    │ Bytes/Sec │ 6.62 MB │ 6.62 MB │ 6.8 MB │ 7.24 MB │ 6.9 MB  │ 219 kB │ 6.62 MB │
    └───────────┴─────────┴─────────┴────────┴─────────┴─────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 5            │
    ├────────────┼──────────────┤
    │ 0.01       │ 8            │
    ├────────────┼──────────────┤
    │ 0.1        │ 16           │
    ├────────────┼──────────────┤
    │ 1          │ 25           │
    ├────────────┼──────────────┤
    │ 2.5        │ 29           │
    ├────────────┼──────────────┤
    │ 10         │ 35           │
    ├────────────┼──────────────┤
    │ 25         │ 37           │
    ├────────────┼──────────────┤
    │ 50         │ 39           │
    ├────────────┼──────────────┤
    │ 75         │ 41           │
    ├────────────┼──────────────┤
    │ 90         │ 44           │
    ├────────────┼──────────────┤
    │ 97.5       │ 48           │
    ├────────────┼──────────────┤
    │ 99         │ 52           │
    ├────────────┼──────────────┤
    │ 99.9       │ 60           │
    ├────────────┼──────────────┤
    │ 99.99      │ 69           │
    ├────────────┼──────────────┤
    │ 99.999     │ 76           │
    └────────────┴──────────────┘

    38k requests in 15.04s, 104 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">3,560</span>
            <span class="am-bench-kpi__sub">52,112 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">28<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 28.3 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">36<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 55 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>3,475</b> · 2 : <b>3,645</b> req/s · spread 4.8 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.5 vCPU</b>, <b>97 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.3 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>52 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>32 %</b> · memory used <b>735 MB</b> of 961 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get all, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.140.110:38246/api/schema/bench/postgres/am_bench/public.customers"
    Running 15s test @ http://192.168.140.110:38246/api/schema/bench/postgres/am_bench/public.customers
    100 connections
    4 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 25 ms │ 28 ms │ 34 ms │ 36 ms │ 28.27 ms │ 2.14 ms │ 55 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 3,375   │ 3,375   │ 3,489   │ 3,573   │ 3,474.87 │ 50.71  │ 3,375   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 8.18 MB │ 8.18 MB │ 8.46 MB │ 8.67 MB │ 8.42 MB  │ 123 kB │ 8.18 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 5            │
    ├────────────┼──────────────┤
    │ 0.01       │ 8            │
    ├────────────┼──────────────┤
    │ 0.1        │ 21           │
    ├────────────┼──────────────┤
    │ 1          │ 25           │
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
    │ 97.5       │ 34           │
    ├────────────┼──────────────┤
    │ 99         │ 36           │
    ├────────────┼──────────────┤
    │ 99.9       │ 44           │
    ├────────────┼──────────────┤
    │ 99.99      │ 52           │
    ├────────────┼──────────────┤
    │ 99.999     │ 55           │
    └────────────┴──────────────┘

    52k requests in 15.02s, 126 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">4,126</span>
            <span class="am-bench-kpi__sub">63,281 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">23<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 23.2 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">31<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 51 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>4,220</b> · 2 : <b>4,031</b> req/s · spread 4.6 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.5 vCPU</b>, <b>84 MB</b> RSS (+ 12 MB in swap) · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.3 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>74 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>37 %</b> · memory used <b>771 MB</b> of 962 MB · steal <b>0 %</b> · swap <b>188</b> pages moved</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get all, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.140.110:38246/api/schema/bench/mysql/am_bench/customers"
    Running 15s test @ http://192.168.140.110:38246/api/schema/bench/mysql/am_bench/customers
    100 connections
    4 workers

    ┌─────────┬───────┬───────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 20 ms │ 23 ms │ 28 ms │ 31 ms │ 23.2 ms │ 1.96 ms │ 51 ms │
    └─────────┴───────┴───────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 4,071   │ 4,071   │ 4,223   │ 4,343   │ 4,219.67 │ 79.41  │ 4,070   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 9.87 MB │ 9.87 MB │ 10.2 MB │ 10.5 MB │ 10.2 MB  │ 192 kB │ 9.87 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 14           │
    ├────────────┼──────────────┤
    │ 0.01       │ 16           │
    ├────────────┼──────────────┤
    │ 0.1        │ 19           │
    ├────────────┼──────────────┤
    │ 1          │ 20           │
    ├────────────┼──────────────┤
    │ 2.5        │ 20           │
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
    │ 97.5       │ 28           │
    ├────────────┼──────────────┤
    │ 99         │ 31           │
    ├────────────┼──────────────┤
    │ 99.9       │ 39           │
    ├────────────┼──────────────┤
    │ 99.99      │ 46           │
    ├────────────┼──────────────┤
    │ 99.999     │ 51           │
    └────────────┴──────────────┘

    63k requests in 15.03s, 153 MB read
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
            <span class="am-bench-kpi__value">11,054</span>
            <span class="am-bench-kpi__sub">163,851 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">9<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 8.7 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">13<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 64 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>10,924</b> · 2 : <b>11,185</b> req/s · spread 2.4 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.7 vCPU</b>, <b>99 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>60 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>47 %</b> · memory used <b>689 MB</b> of 962 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get all with caching, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l "http://192.168.140.110:38246/api/schema/bench/mongodb/am_bench/customers_public_cached"
    Running 15s test @ http://192.168.140.110:38246/api/schema/bench/mongodb/am_bench/customers_public_cached
    100 connections
    4 workers

    ┌─────────┬──────┬──────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 6 ms │ 9 ms │ 12 ms │ 13 ms │ 8.66 ms │ 1.81 ms │ 64 ms │
    └─────────┴──────┴──────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Req/Sec   │ 10,407  │ 10,407  │ 10,943  │ 11,375  │ 10,924  │ 214.63 │ 10,403  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Bytes/Sec │ 28.5 MB │ 28.5 MB │ 29.9 MB │ 31.1 MB │ 29.9 MB │ 588 kB │ 28.5 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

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
    │ 10         │ 7            │
    ├────────────┼──────────────┤
    │ 25         │ 8            │
    ├────────────┼──────────────┤
    │ 50         │ 9            │
    ├────────────┼──────────────┤
    │ 75         │ 10           │
    ├────────────┼──────────────┤
    │ 90         │ 11           │
    ├────────────┼──────────────┤
    │ 97.5       │ 12           │
    ├────────────┼──────────────┤
    │ 99         │ 13           │
    ├────────────┼──────────────┤
    │ 99.9       │ 17           │
    ├────────────┼──────────────┤
    │ 99.99      │ 49           │
    ├────────────┼──────────────┤
    │ 99.999     │ 64           │
    └────────────┴──────────────┘

    164k requests in 15.04s, 448 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">11,064</span>
            <span class="am-bench-kpi__sub">166,921 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">8<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 8.5 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">13<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 47 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>11,129</b> · 2 : <b>11,000</b> req/s · spread 1.2 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.7 vCPU</b>, <b>96 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>52 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>47 %</b> · memory used <b>731 MB</b> of 962 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get all with caching, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l "http://192.168.140.110:38246/api/schema/bench/postgres/am_bench/public.customers_public_cached"
    Running 15s test @ http://192.168.140.110:38246/api/schema/bench/postgres/am_bench/public.customers_public_cached
    100 connections
    4 workers

    ┌─────────┬──────┬──────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 6 ms │ 8 ms │ 12 ms │ 13 ms │ 8.48 ms │ 1.79 ms │ 47 ms │
    └─────────┴──────┴──────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Req/Sec   │ 9,975   │ 9,975   │ 11,367  │ 11,687  │ 11,128.8 │ 502.65  │ 9,971   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Bytes/Sec │ 24.2 MB │ 24.2 MB │ 27.6 MB │ 28.3 MB │ 27 MB    │ 1.22 MB │ 24.2 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 3            │
    ├────────────┼──────────────┤
    │ 1          │ 5            │
    ├────────────┼──────────────┤
    │ 2.5        │ 6            │
    ├────────────┼──────────────┤
    │ 10         │ 7            │
    ├────────────┼──────────────┤
    │ 25         │ 7            │
    ├────────────┼──────────────┤
    │ 50         │ 8            │
    ├────────────┼──────────────┤
    │ 75         │ 9            │
    ├────────────┼──────────────┤
    │ 90         │ 10           │
    ├────────────┼──────────────┤
    │ 97.5       │ 12           │
    ├────────────┼──────────────┤
    │ 99         │ 13           │
    ├────────────┼──────────────┤
    │ 99.9       │ 17           │
    ├────────────┼──────────────┤
    │ 99.99      │ 43           │
    ├────────────┼──────────────┤
    │ 99.999     │ 44           │
    └────────────┴──────────────┘

    167k requests in 15.03s, 405 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">11,245</span>
            <span class="am-bench-kpi__sub">167,442 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">8<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 8.5 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">13<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 57 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>11,326</b> · 2 : <b>11,164</b> req/s · spread 1.4 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.7 vCPU</b>, <b>48 MB</b> RSS (+ 50 MB in swap) · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>173 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>46 %</b> · memory used <b>683 MB</b> of 962 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get all with caching, public · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l "http://192.168.140.110:38246/api/schema/bench/mysql/am_bench/customers_public_cached"
    Running 15s test @ http://192.168.140.110:38246/api/schema/bench/mysql/am_bench/customers_public_cached
    100 connections
    4 workers

    ┌─────────┬──────┬──────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 6 ms │ 8 ms │ 12 ms │ 13 ms │ 8.46 ms │ 1.76 ms │ 57 ms │
    └─────────┴──────┴──────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Req/Sec   │ 10,791  │ 10,791  │ 11,071  │ 11,751  │ 11,164  │ 264.85 │ 10,786  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Bytes/Sec │ 26.2 MB │ 26.2 MB │ 26.9 MB │ 28.5 MB │ 27.1 MB │ 645 kB │ 26.2 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 3            │
    ├────────────┼──────────────┤
    │ 1          │ 5            │
    ├────────────┼──────────────┤
    │ 2.5        │ 6            │
    ├────────────┼──────────────┤
    │ 10         │ 7            │
    ├────────────┼──────────────┤
    │ 25         │ 7            │
    ├────────────┼──────────────┤
    │ 50         │ 8            │
    ├────────────┼──────────────┤
    │ 75         │ 9            │
    ├────────────┼──────────────┤
    │ 90         │ 10           │
    ├────────────┼──────────────┤
    │ 97.5       │ 12           │
    ├────────────┼──────────────┤
    │ 99         │ 13           │
    ├────────────┼──────────────┤
    │ 99.9       │ 17           │
    ├────────────┼──────────────┤
    │ 99.99      │ 51           │
    ├────────────┼──────────────┤
    │ 99.999     │ 55           │
    └────────────┴──────────────┘

    168k requests in 15.02s, 406 MB read
    ```

    </div>

### Get all with caching : both tokens

With `x-am-authorization` and `x-am-user-authorization`, both checked on every request. Each answer : 2,418 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">8,709</span>
            <span class="am-bench-kpi__sub">128,865 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">11<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 11.2 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">17<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 46 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>8,591</b> · 2 : <b>8,828</b> req/s · spread 2.7 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.8 vCPU</b>, <b>98 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>60 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>40 %</b> · memory used <b>680 MB</b> of 961 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get all with caching, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.140.110:38246/api/schema/bench/mongodb/am_bench/customers_cached"
    Running 15s test @ http://192.168.140.110:38246/api/schema/bench/mongodb/am_bench/customers_cached
    100 connections
    4 workers

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 7 ms │ 11 ms │ 16 ms │ 17 ms │ 11.15 ms │ 2.23 ms │ 46 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 8,431   │ 8,431   │ 8,591   │ 8,879   │ 8,590.67 │ 152.18 │ 8,427   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 23.1 MB │ 23.1 MB │ 23.5 MB │ 24.3 MB │ 23.5 MB  │ 418 kB │ 23.1 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 3            │
    ├────────────┼──────────────┤
    │ 1          │ 6            │
    ├────────────┼──────────────┤
    │ 2.5        │ 7            │
    ├────────────┼──────────────┤
    │ 10         │ 9            │
    ├────────────┼──────────────┤
    │ 25         │ 10           │
    ├────────────┼──────────────┤
    │ 50         │ 11           │
    ├────────────┼──────────────┤
    │ 75         │ 12           │
    ├────────────┼──────────────┤
    │ 90         │ 14           │
    ├────────────┼──────────────┤
    │ 97.5       │ 16           │
    ├────────────┼──────────────┤
    │ 99         │ 17           │
    ├────────────┼──────────────┤
    │ 99.9       │ 24           │
    ├────────────┼──────────────┤
    │ 99.99      │ 40           │
    ├────────────┼──────────────┤
    │ 99.999     │ 42           │
    └────────────┴──────────────┘

    129k requests in 15.04s, 353 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">8,797</span>
            <span class="am-bench-kpi__sub">129,573 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">11<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 11.1 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">17<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 48 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>8,955</b> · 2 : <b>8,639</b> req/s · spread 3.6 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.8 vCPU</b>, <b>96 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>200 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>39 %</b> · memory used <b>763 MB</b> of 962 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get all with caching, both tokens · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.140.110:38246/api/schema/bench/postgres/am_bench/public.customers_cached"
    Running 15s test @ http://192.168.140.110:38246/api/schema/bench/postgres/am_bench/public.customers_cached
    100 connections
    4 workers

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 7 ms │ 11 ms │ 16 ms │ 17 ms │ 11.08 ms │ 2.27 ms │ 48 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Req/Sec   │ 8,191   │ 8,191   │ 8,679   │ 8,959   │ 8,638.8 │ 206.06 │ 8,190   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Bytes/Sec │ 19.9 MB │ 19.9 MB │ 21.1 MB │ 21.7 MB │ 21 MB   │ 499 kB │ 19.9 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 3            │
    ├────────────┼──────────────┤
    │ 1          │ 6            │
    ├────────────┼──────────────┤
    │ 2.5        │ 7            │
    ├────────────┼──────────────┤
    │ 10         │ 9            │
    ├────────────┼──────────────┤
    │ 25         │ 10           │
    ├────────────┼──────────────┤
    │ 50         │ 11           │
    ├────────────┼──────────────┤
    │ 75         │ 12           │
    ├────────────┼──────────────┤
    │ 90         │ 14           │
    ├────────────┼──────────────┤
    │ 97.5       │ 16           │
    ├────────────┼──────────────┤
    │ 99         │ 17           │
    ├────────────┼──────────────┤
    │ 99.9       │ 24           │
    ├────────────┼──────────────┤
    │ 99.99      │ 42           │
    ├────────────┼──────────────┤
    │ 99.999     │ 44           │
    └────────────┴──────────────┘

    130k requests in 15.04s, 314 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">8,870</span>
            <span class="am-bench-kpi__sub">131,305 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">11<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 10.9 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">17<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 49 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>8,986</b> · 2 : <b>8,753</b> req/s · spread 2.6 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.8 vCPU</b>, <b>49 MB</b> RSS (+ 50 MB in swap) · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>173 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>40 %</b> · memory used <b>682 MB</b> of 962 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get all with caching, both tokens · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.140.110:38246/api/schema/bench/mysql/am_bench/customers_cached"
    Running 15s test @ http://192.168.140.110:38246/api/schema/bench/mysql/am_bench/customers_cached
    100 connections
    4 workers

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 7 ms │ 11 ms │ 15 ms │ 17 ms │ 10.93 ms │ 2.24 ms │ 49 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬───────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5% │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼───────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 8,455   │ 8,455   │ 8,711   │ 9,063 │ 8,753.34 │ 183.78 │ 8,451   │
    ├───────────┼─────────┼─────────┼─────────┼───────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 20.5 MB │ 20.5 MB │ 21.1 MB │ 22 MB │ 21.2 MB  │ 447 kB │ 20.5 MB │
    └───────────┴─────────┴─────────┴─────────┴───────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 2            │
    ├────────────┼──────────────┤
    │ 1          │ 6            │
    ├────────────┼──────────────┤
    │ 2.5        │ 7            │
    ├────────────┼──────────────┤
    │ 10         │ 8            │
    ├────────────┼──────────────┤
    │ 25         │ 10           │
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
    │ 99.9       │ 22           │
    ├────────────┼──────────────┤
    │ 99.99      │ 41           │
    ├────────────┼──────────────┤
    │ 99.999     │ 48           │
    └────────────┴──────────────┘

    131k requests in 15.02s, 319 MB read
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
            <span class="am-bench-kpi__value">2,545</span>
            <span class="am-bench-kpi__sub">38,872 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">38<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 38.1 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">46<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 78 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>2,498</b> · 2 : <b>2,592</b> req/s · spread 3.7 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.4 vCPU</b>, <b>90 MB</b> RSS (+ 16 MB in swap) · MongoDB <b>0.4 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>194 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>30 %</b> · memory used <b>751 MB</b> of 962 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get all by stream, public · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l "http://192.168.140.110:38246/api/schema/bench/mongodb/am_bench/customers_public/stream"
    Running 15s test @ http://192.168.140.110:38246/api/schema/bench/mongodb/am_bench/customers_public/stream
    100 connections
    4 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 34 ms │ 38 ms │ 44 ms │ 46 ms │ 38.06 ms │ 2.92 ms │ 78 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 2,441   │ 2,441   │ 2,619   │ 2,687   │ 2,592.07 │ 74.81  │ 2,440   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 7.04 MB │ 7.04 MB │ 7.55 MB │ 7.75 MB │ 7.47 MB  │ 216 kB │ 7.04 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 10           │
    ├────────────┼──────────────┤
    │ 0.01       │ 16           │
    ├────────────┼──────────────┤
    │ 0.1        │ 24           │
    ├────────────┼──────────────┤
    │ 1          │ 33           │
    ├────────────┼──────────────┤
    │ 2.5        │ 34           │
    ├────────────┼──────────────┤
    │ 10         │ 35           │
    ├────────────┼──────────────┤
    │ 25         │ 36           │
    ├────────────┼──────────────┤
    │ 50         │ 38           │
    ├────────────┼──────────────┤
    │ 75         │ 40           │
    ├────────────┼──────────────┤
    │ 90         │ 42           │
    ├────────────┼──────────────┤
    │ 97.5       │ 44           │
    ├────────────┼──────────────┤
    │ 99         │ 46           │
    ├────────────┼──────────────┤
    │ 99.9       │ 53           │
    ├────────────┼──────────────┤
    │ 99.99      │ 76           │
    ├────────────┼──────────────┤
    │ 99.999     │ 78           │
    └────────────┴──────────────┘

    39k requests in 15.03s, 112 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">3,989</span>
            <span class="am-bench-kpi__sub">61,363 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">24<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 23.9 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">31<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 44 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>4,092</b> · 2 : <b>3,887</b> req/s · spread 5.1 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.4 vCPU</b>, <b>96 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.4 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>52 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>37 %</b> · memory used <b>731 MB</b> of 961 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get all by stream, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l "http://192.168.140.110:38246/api/schema/bench/postgres/am_bench/public.customers_public/stream"
    Running 15s test @ http://192.168.140.110:38246/api/schema/bench/postgres/am_bench/public.customers_public/stream
    100 connections
    4 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 21 ms │ 24 ms │ 29 ms │ 31 ms │ 23.95 ms │ 2.16 ms │ 44 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 3,921   │ 3,921   │ 4,131   │ 4,171   │ 4,091.47 │ 73.36  │ 3,920   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 10.1 MB │ 10.1 MB │ 10.6 MB │ 10.7 MB │ 10.5 MB  │ 189 kB │ 10.1 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 4            │
    ├────────────┼──────────────┤
    │ 0.01       │ 4            │
    ├────────────┼──────────────┤
    │ 0.1        │ 6            │
    ├────────────┼──────────────┤
    │ 1          │ 21           │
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
    │ 97.5       │ 29           │
    ├────────────┼──────────────┤
    │ 99         │ 31           │
    ├────────────┼──────────────┤
    │ 99.9       │ 37           │
    ├────────────┼──────────────┤
    │ 99.99      │ 42           │
    ├────────────┼──────────────┤
    │ 99.999     │ 44           │
    └────────────┴──────────────┘

    61k requests in 15.03s, 158 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">4,213</span>
            <span class="am-bench-kpi__sub">65,583 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">22<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 22.4 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">29<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 53 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>4,373</b> · 2 : <b>4,052</b> req/s · spread 7.6 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.5 vCPU</b>, <b>84 MB</b> RSS (+ 12 MB in swap) · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.3 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>74 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>38 %</b> · memory used <b>769 MB</b> of 962 MB · steal <b>0 %</b> · swap <b>4</b> pages moved</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get all by stream, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l "http://192.168.140.110:38246/api/schema/bench/mysql/am_bench/customers_public/stream"
    Running 15s test @ http://192.168.140.110:38246/api/schema/bench/mysql/am_bench/customers_public/stream
    100 connections
    4 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 20 ms │ 22 ms │ 27 ms │ 29 ms │ 22.37 ms │ 1.72 ms │ 53 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬───────┬───────┬─────────┬─────────┬─────────┬────────┬───────┐
    │ Stat      │ 1%    │ 2.5%  │ 50%     │ 97.5%   │ Avg     │ Stdev  │ Min   │
    ├───────────┼───────┼───────┼─────────┼─────────┼─────────┼────────┼───────┤
    │ Req/Sec   │ 4,279 │ 4,279 │ 4,387   │ 4,471   │ 4,373.2 │ 42.99  │ 4,276 │
    ├───────────┼───────┼───────┼─────────┼─────────┼─────────┼────────┼───────┤
    │ Bytes/Sec │ 11 MB │ 11 MB │ 11.3 MB │ 11.5 MB │ 11.3 MB │ 110 kB │ 11 MB │
    └───────────┴───────┴───────┴─────────┴─────────┴─────────┴────────┴───────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 11           │
    ├────────────┼──────────────┤
    │ 0.01       │ 14           │
    ├────────────┼──────────────┤
    │ 0.1        │ 18           │
    ├────────────┼──────────────┤
    │ 1          │ 20           │
    ├────────────┼──────────────┤
    │ 2.5        │ 20           │
    ├────────────┼──────────────┤
    │ 10         │ 21           │
    ├────────────┼──────────────┤
    │ 25         │ 21           │
    ├────────────┼──────────────┤
    │ 50         │ 22           │
    ├────────────┼──────────────┤
    │ 75         │ 23           │
    ├────────────┼──────────────┤
    │ 90         │ 24           │
    ├────────────┼──────────────┤
    │ 97.5       │ 27           │
    ├────────────┼──────────────┤
    │ 99         │ 29           │
    ├────────────┼──────────────┤
    │ 99.9       │ 36           │
    ├────────────┼──────────────┤
    │ 99.99      │ 51           │
    ├────────────┼──────────────┤
    │ 99.999     │ 53           │
    └────────────┴──────────────┘

    66k requests in 15.03s, 169 MB read
    ```

    </div>

### Get all by stream : both tokens

With `x-am-authorization` and `x-am-user-authorization`, both checked on every request. Each answer : 2,577 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">2,548</span>
            <span class="am-bench-kpi__sub">38,640 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">39<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 38.3 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">54<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 80 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>2,577</b> · 2 : <b>2,519</b> req/s · spread 2.3 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.4 vCPU</b>, <b>101 MB</b> RSS · MongoDB <b>0.4 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>61 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>29 %</b> · memory used <b>690 MB</b> of 962 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get all by stream, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.140.110:38246/api/schema/bench/mongodb/am_bench/customers/stream"
    Running 15s test @ http://192.168.140.110:38246/api/schema/bench/mongodb/am_bench/customers/stream
    100 connections
    4 workers

    ┌─────────┬───────┬───────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 25 ms │ 39 ms │ 51 ms │ 54 ms │ 38.3 ms │ 6.64 ms │ 80 ms │
    └─────────┴───────┴───────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Req/Sec   │ 2,461   │ 2,461   │ 2,591   │ 2,637   │ 2,576.6 │ 49.32  │ 2,460   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Bytes/Sec │ 7.34 MB │ 7.34 MB │ 7.73 MB │ 7.87 MB │ 7.69 MB │ 147 kB │ 7.34 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 7            │
    ├────────────┼──────────────┤
    │ 0.01       │ 8            │
    ├────────────┼──────────────┤
    │ 0.1        │ 13           │
    ├────────────┼──────────────┤
    │ 1          │ 22           │
    ├────────────┼──────────────┤
    │ 2.5        │ 25           │
    ├────────────┼──────────────┤
    │ 10         │ 30           │
    ├────────────┼──────────────┤
    │ 25         │ 34           │
    ├────────────┼──────────────┤
    │ 50         │ 39           │
    ├────────────┼──────────────┤
    │ 75         │ 43           │
    ├────────────┼──────────────┤
    │ 90         │ 46           │
    ├────────────┼──────────────┤
    │ 97.5       │ 51           │
    ├────────────┼──────────────┤
    │ 99         │ 54           │
    ├────────────┼──────────────┤
    │ 99.9       │ 60           │
    ├────────────┼──────────────┤
    │ 99.99      │ 68           │
    ├────────────┼──────────────┤
    │ 99.999     │ 80           │
    └────────────┴──────────────┘

    39k requests in 15.03s, 115 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">3,461</span>
            <span class="am-bench-kpi__sub">50,678 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">29<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 29.1 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">37<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 52 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>3,379</b> · 2 : <b>3,542</b> req/s · spread 4.7 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.5 vCPU</b>, <b>97 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.3 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>52 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>34 %</b> · memory used <b>730 MB</b> of 962 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get all by stream, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.140.110:38246/api/schema/bench/postgres/am_bench/public.customers/stream"
    Running 15s test @ http://192.168.140.110:38246/api/schema/bench/postgres/am_bench/public.customers/stream
    100 connections
    4 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 26 ms │ 29 ms │ 35 ms │ 37 ms │ 29.09 ms │ 2.35 ms │ 52 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 3,273   │ 3,273   │ 3,373   │ 3,455   │ 3,379.14 │ 47.57  │ 3,272   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 8.75 MB │ 8.75 MB │ 9.02 MB │ 9.24 MB │ 9.03 MB  │ 128 kB │ 8.75 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 4            │
    ├────────────┼──────────────┤
    │ 0.01       │ 5            │
    ├────────────┼──────────────┤
    │ 0.1        │ 7            │
    ├────────────┼──────────────┤
    │ 1          │ 25           │
    ├────────────┼──────────────┤
    │ 2.5        │ 26           │
    ├────────────┼──────────────┤
    │ 10         │ 27           │
    ├────────────┼──────────────┤
    │ 25         │ 28           │
    ├────────────┼──────────────┤
    │ 50         │ 29           │
    ├────────────┼──────────────┤
    │ 75         │ 30           │
    ├────────────┼──────────────┤
    │ 90         │ 31           │
    ├────────────┼──────────────┤
    │ 97.5       │ 35           │
    ├────────────┼──────────────┤
    │ 99         │ 37           │
    ├────────────┼──────────────┤
    │ 99.9       │ 44           │
    ├────────────┼──────────────┤
    │ 99.99      │ 48           │
    ├────────────┼──────────────┤
    │ 99.999     │ 52           │
    └────────────┴──────────────┘

    51k requests in 15.02s, 135 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">3,662</span>
            <span class="am-bench-kpi__sub">55,776 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">26<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 26.4 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">34<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 52 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>3,719</b> · 2 : <b>3,605</b> req/s · spread 3.1 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.5 vCPU</b>, <b>84 MB</b> RSS (+ 12 MB in swap) · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.3 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>75 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>35 %</b> · memory used <b>773 MB</b> of 962 MB · steal <b>0 %</b> · swap <b>20</b> pages moved</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get all by stream, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.140.110:38246/api/schema/bench/mysql/am_bench/customers/stream"
    Running 15s test @ http://192.168.140.110:38246/api/schema/bench/mysql/am_bench/customers/stream
    100 connections
    4 workers

    ┌─────────┬───────┬───────┬───────┬───────┬─────────┬────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg     │ Stdev  │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼─────────┼────────┼───────┤
    │ Latency │ 23 ms │ 26 ms │ 31 ms │ 34 ms │ 26.4 ms │ 2.2 ms │ 52 ms │
    └─────────┴───────┴───────┴───────┴───────┴─────────┴────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 3,529   │ 3,529   │ 3,709   │ 3,929   │ 3,718.87 │ 96.01  │ 3,529   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 9.44 MB │ 9.44 MB │ 9.92 MB │ 10.5 MB │ 9.94 MB  │ 256 kB │ 9.43 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 2            │
    ├────────────┼──────────────┤
    │ 0.01       │ 3            │
    ├────────────┼──────────────┤
    │ 0.1        │ 7            │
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
    │ 97.5       │ 31           │
    ├────────────┼──────────────┤
    │ 99         │ 34           │
    ├────────────┼──────────────┤
    │ 99.9       │ 39           │
    ├────────────┼──────────────┤
    │ 99.99      │ 48           │
    ├────────────┼──────────────┤
    │ 99.999     │ 52           │
    └────────────┴──────────────┘

    56k requests in 15.04s, 149 MB read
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
            <span class="am-bench-kpi__value">1,909</span>
            <span class="am-bench-kpi__sub">28,756 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">53<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 51.6 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">69<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 96 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>1,917</b> · 2 : <b>1,901</b> req/s · spread 0.9 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.6 vCPU</b>, <b>108 MB</b> RSS · MongoDB <b>0.3 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>61 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>23 %</b> · memory used <b>695 MB</b> of 962 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · custom api calling get all, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l "http://192.168.140.110:38246/api/custom-api/bench/bench_mongodb_public"
    Running 15s test @ http://192.168.140.110:38246/api/custom-api/bench/bench_mongodb_public
    100 connections
    4 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 32 ms │ 53 ms │ 65 ms │ 69 ms │ 51.61 ms │ 8.57 ms │ 96 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Req/Sec   │ 1,880   │ 1,880   │ 1,919   │ 1,955   │ 1,917.07 │ 22.1    │ 1,880   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Bytes/Sec │ 5.14 MB │ 5.14 MB │ 5.25 MB │ 5.35 MB │ 5.24 MB  │ 60.5 kB │ 5.14 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 15           │
    ├────────────┼──────────────┤
    │ 1          │ 22           │
    ├────────────┼──────────────┤
    │ 2.5        │ 32           │
    ├────────────┼──────────────┤
    │ 10         │ 39           │
    ├────────────┼──────────────┤
    │ 25         │ 49           │
    ├────────────┼──────────────┤
    │ 50         │ 53           │
    ├────────────┼──────────────┤
    │ 75         │ 57           │
    ├────────────┼──────────────┤
    │ 90         │ 60           │
    ├────────────┼──────────────┤
    │ 97.5       │ 65           │
    ├────────────┼──────────────┤
    │ 99         │ 69           │
    ├────────────┼──────────────┤
    │ 99.9       │ 80           │
    ├────────────┼──────────────┤
    │ 99.99      │ 89           │
    ├────────────┼──────────────┤
    │ 99.999     │ 96           │
    └────────────┴──────────────┘

    29k requests in 15.04s, 78.6 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">2,178</span>
            <span class="am-bench-kpi__sub">32,318 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">46<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 45.9 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">57<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 84 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>2,155</b> · 2 : <b>2,201</b> req/s · spread 2.1 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.7 vCPU</b>, <b>104 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.2 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>52 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>23 %</b> · memory used <b>734 MB</b> of 961 MB · steal <b>0 %</b> · swap <b>3219</b> pages moved</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · custom api calling get all, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l "http://192.168.140.110:38246/api/custom-api/bench/bench_postgres_public"
    Running 15s test @ http://192.168.140.110:38246/api/custom-api/bench/bench_postgres_public
    100 connections
    4 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 41 ms │ 46 ms │ 53 ms │ 57 ms │ 45.87 ms │ 3.67 ms │ 84 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Req/Sec   │ 2,099   │ 2,099   │ 2,151   │ 2,211   │ 2,154.87 │ 29.93   │ 2,098   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Bytes/Sec │ 5.09 MB │ 5.09 MB │ 5.21 MB │ 5.36 MB │ 5.22 MB  │ 73.1 kB │ 5.09 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 5            │
    ├────────────┼──────────────┤
    │ 0.01       │ 6            │
    ├────────────┼──────────────┤
    │ 0.1        │ 10           │
    ├────────────┼──────────────┤
    │ 1          │ 40           │
    ├────────────┼──────────────┤
    │ 2.5        │ 41           │
    ├────────────┼──────────────┤
    │ 10         │ 43           │
    ├────────────┼──────────────┤
    │ 25         │ 44           │
    ├────────────┼──────────────┤
    │ 50         │ 46           │
    ├────────────┼──────────────┤
    │ 75         │ 47           │
    ├────────────┼──────────────┤
    │ 90         │ 49           │
    ├────────────┼──────────────┤
    │ 97.5       │ 53           │
    ├────────────┼──────────────┤
    │ 99         │ 57           │
    ├────────────┼──────────────┤
    │ 99.9       │ 73           │
    ├────────────┼──────────────┤
    │ 99.99      │ 82           │
    ├────────────┼──────────────┤
    │ 99.999     │ 84           │
    └────────────┴──────────────┘

    32k requests in 15.03s, 78.3 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">2,419</span>
            <span class="am-bench-kpi__sub">36,218 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">41<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 40.9 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">51<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 68 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>2,415</b> · 2 : <b>2,423</b> req/s · spread 0.3 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.7 vCPU</b>, <b>88 MB</b> RSS (+ 20 MB in swap) · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.2 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>53 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>25 %</b> · memory used <b>770 MB</b> of 962 MB · steal <b>0 %</b> · swap <b>2601</b> pages moved</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · custom api calling get all, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l "http://192.168.140.110:38246/api/custom-api/bench/bench_mysql_public"
    Running 15s test @ http://192.168.140.110:38246/api/custom-api/bench/bench_mysql_public
    100 connections
    4 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 36 ms │ 41 ms │ 48 ms │ 51 ms │ 40.89 ms │ 3.29 ms │ 68 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Req/Sec   │ 2,295   │ 2,295   │ 2,383   │ 2,575   │ 2,415   │ 80.14  │ 2,295   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Bytes/Sec │ 5.57 MB │ 5.57 MB │ 5.78 MB │ 6.24 MB │ 5.85 MB │ 194 kB │ 5.56 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 7            │
    ├────────────┼──────────────┤
    │ 0.01       │ 12           │
    ├────────────┼──────────────┤
    │ 0.1        │ 32           │
    ├────────────┼──────────────┤
    │ 1          │ 35           │
    ├────────────┼──────────────┤
    │ 2.5        │ 36           │
    ├────────────┼──────────────┤
    │ 10         │ 37           │
    ├────────────┼──────────────┤
    │ 25         │ 39           │
    ├────────────┼──────────────┤
    │ 50         │ 41           │
    ├────────────┼──────────────┤
    │ 75         │ 42           │
    ├────────────┼──────────────┤
    │ 90         │ 44           │
    ├────────────┼──────────────┤
    │ 97.5       │ 48           │
    ├────────────┼──────────────┤
    │ 99         │ 51           │
    ├────────────┼──────────────┤
    │ 99.9       │ 65           │
    ├────────────┼──────────────┤
    │ 99.99      │ 67           │
    ├────────────┼──────────────┤
    │ 99.999     │ 68           │
    └────────────┴──────────────┘

    36k requests in 15.04s, 87.8 MB read
    ```

    </div>

### Custom API calling get all : both tokens

With `x-am-authorization` and `x-am-user-authorization`, both checked on every request. Each answer : 2,418 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">1,699</span>
            <span class="am-bench-kpi__sub">24,489 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">61<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 60.7 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">125<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 157 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>1,633</b> · 2 : <b>1,766</b> req/s · spread 7.8 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.6 vCPU</b>, <b>111 MB</b> RSS · MongoDB <b>0.3 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>61 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>23 %</b> · memory used <b>699 MB</b> of 962 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · custom api calling get all, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.140.110:38246/api/custom-api/bench/bench_mongodb_tokens"
    Running 15s test @ http://192.168.140.110:38246/api/custom-api/bench/bench_mongodb_tokens
    100 connections
    4 workers

    ┌─────────┬───────┬───────┬────────┬────────┬──────────┬──────────┬────────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5%  │ 99%    │ Avg      │ Stdev    │ Max    │
    ├─────────┼───────┼───────┼────────┼────────┼──────────┼──────────┼────────┤
    │ Latency │ 37 ms │ 61 ms │ 103 ms │ 125 ms │ 60.66 ms │ 14.43 ms │ 157 ms │
    └─────────┴───────┴───────┴────────┴────────┴──────────┴──────────┴────────┘
    ┌───────────┬────────┬────────┬─────────┬─────────┬─────────┬────────┬────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%     │ 97.5%   │ Avg     │ Stdev  │ Min    │
    ├───────────┼────────┼────────┼─────────┼─────────┼─────────┼────────┼────────┤
    │ Req/Sec   │ 1,244  │ 1,244  │ 1,674   │ 1,746   │ 1,632.6 │ 150.66 │ 1,244  │
    ├───────────┼────────┼────────┼─────────┼─────────┼─────────┼────────┼────────┤
    │ Bytes/Sec │ 3.4 MB │ 3.4 MB │ 4.58 MB │ 4.78 MB │ 4.47 MB │ 412 kB │ 3.4 MB │
    └───────────┴────────┴────────┴─────────┴─────────┴─────────┴────────┴────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 6            │
    ├────────────┼──────────────┤
    │ 0.1        │ 17           │
    ├────────────┼──────────────┤
    │ 1          │ 25           │
    ├────────────┼──────────────┤
    │ 2.5        │ 37           │
    ├────────────┼──────────────┤
    │ 10         │ 44           │
    ├────────────┼──────────────┤
    │ 25         │ 56           │
    ├────────────┼──────────────┤
    │ 50         │ 61           │
    ├────────────┼──────────────┤
    │ 75         │ 65           │
    ├────────────┼──────────────┤
    │ 90         │ 70           │
    ├────────────┼──────────────┤
    │ 97.5       │ 103          │
    ├────────────┼──────────────┤
    │ 99         │ 125          │
    ├────────────┼──────────────┤
    │ 99.9       │ 141          │
    ├────────────┼──────────────┤
    │ 99.99      │ 157          │
    ├────────────┼──────────────┤
    │ 99.999     │ 157          │
    └────────────┴──────────────┘

    25k requests in 15.03s, 67 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">2,016</span>
            <span class="am-bench-kpi__sub">31,030 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">48<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 47.8 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">57<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 76 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>1,964</b> · 2 : <b>2,069</b> req/s · spread 5.2 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.7 vCPU</b>, <b>99 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.2 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>188 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>22 %</b> · memory used <b>769 MB</b> of 961 MB · steal <b>0 %</b> · swap <b>23</b> pages moved</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · custom api calling get all, both tokens · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.140.110:38246/api/custom-api/bench/bench_postgres_tokens"
    Running 15s test @ http://192.168.140.110:38246/api/custom-api/bench/bench_postgres_tokens
    100 connections
    4 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 43 ms │ 48 ms │ 55 ms │ 57 ms │ 47.81 ms │ 2.83 ms │ 76 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬───────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼───────┼─────────┤
    │ Req/Sec   │ 2,030   │ 2,030   │ 2,079   │ 2,093   │ 2,069.07 │ 20.02 │ 2,030   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼───────┼─────────┤
    │ Bytes/Sec │ 4.92 MB │ 4.92 MB │ 5.04 MB │ 5.07 MB │ 5.01 MB  │ 48 kB │ 4.92 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴───────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 29           │
    ├────────────┼──────────────┤
    │ 0.01       │ 35           │
    ├────────────┼──────────────┤
    │ 0.1        │ 39           │
    ├────────────┼──────────────┤
    │ 1          │ 42           │
    ├────────────┼──────────────┤
    │ 2.5        │ 43           │
    ├────────────┼──────────────┤
    │ 10         │ 45           │
    ├────────────┼──────────────┤
    │ 25         │ 46           │
    ├────────────┼──────────────┤
    │ 50         │ 48           │
    ├────────────┼──────────────┤
    │ 75         │ 49           │
    ├────────────┼──────────────┤
    │ 90         │ 50           │
    ├────────────┼──────────────┤
    │ 97.5       │ 55           │
    ├────────────┼──────────────┤
    │ 99         │ 57           │
    ├────────────┼──────────────┤
    │ 99.9       │ 67           │
    ├────────────┼──────────────┤
    │ 99.99      │ 74           │
    ├────────────┼──────────────┤
    │ 99.999     │ 76           │
    └────────────┴──────────────┘

    31k requests in 15.03s, 75.2 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">2,231</span>
            <span class="am-bench-kpi__sub">33,315 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">44<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 44.5 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">53<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 68 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>2,222</b> · 2 : <b>2,240</b> req/s · spread 0.8 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.7 vCPU</b>, <b>85 MB</b> RSS (+ 20 MB in swap) · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.2 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>53 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>24 %</b> · memory used <b>762 MB</b> of 962 MB · steal <b>0 %</b> · swap <b>1</b> pages moved</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · custom api calling get all, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.140.110:38246/api/custom-api/bench/bench_mysql_tokens"
    Running 15s test @ http://192.168.140.110:38246/api/custom-api/bench/bench_mysql_tokens
    100 connections
    4 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 40 ms │ 44 ms │ 51 ms │ 53 ms │ 44.49 ms │ 2.89 ms │ 68 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬───────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼───────┼─────────┤
    │ Req/Sec   │ 2,179   │ 2,179   │ 2,223   │ 2,271   │ 2,221.81 │ 21.87 │ 2,178   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼───────┼─────────┤
    │ Bytes/Sec │ 5.28 MB │ 5.28 MB │ 5.39 MB │ 5.51 MB │ 5.38 MB  │ 53 kB │ 5.28 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴───────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 11           │
    ├────────────┼──────────────┤
    │ 0.01       │ 15           │
    ├────────────┼──────────────┤
    │ 0.1        │ 30           │
    ├────────────┼──────────────┤
    │ 1          │ 39           │
    ├────────────┼──────────────┤
    │ 2.5        │ 40           │
    ├────────────┼──────────────┤
    │ 10         │ 41           │
    ├────────────┼──────────────┤
    │ 25         │ 43           │
    ├────────────┼──────────────┤
    │ 50         │ 44           │
    ├────────────┼──────────────┤
    │ 75         │ 46           │
    ├────────────┼──────────────┤
    │ 90         │ 47           │
    ├────────────┼──────────────┤
    │ 97.5       │ 51           │
    ├────────────┼──────────────┤
    │ 99         │ 53           │
    ├────────────┼──────────────┤
    │ 99.9       │ 63           │
    ├────────────┼──────────────┤
    │ 99.99      │ 68           │
    ├────────────┼──────────────┤
    │ 99.999     │ 68           │
    └────────────┴──────────────┘

    33k requests in 15.03s, 80.8 MB read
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
            <span class="am-bench-kpi__value">1,389</span>
            <span class="am-bench-kpi__sub">20,704 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">75<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 71.8 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">97<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 126 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>1,380</b> · 2 : <b>1,397</b> req/s · spread 1.2 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.2 vCPU</b>, <b>104 MB</b> RSS · MongoDB <b>0.3 vCPU</b> · sandboxes <b>0.5 vCPU</b>, <b>204 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>22 %</b> · memory used <b>807 MB</b> of 961 MB · steal <b>0 %</b> · swap <b>2180</b> pages moved</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · custom api in the sandbox, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l "http://192.168.140.110:38246/api/custom-api/bench/bench_mongodb_sandbox"
    Running 15s test @ http://192.168.140.110:38246/api/custom-api/bench/bench_mongodb_sandbox
    100 connections
    4 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬──────────┬────────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev    │ Max    │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼──────────┼────────┤
    │ Latency │ 13 ms │ 75 ms │ 91 ms │ 97 ms │ 71.82 ms │ 15.58 ms │ 126 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴──────────┴────────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬───────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼───────┼─────────┤
    │ Req/Sec   │ 1,342   │ 1,342   │ 1,373   │ 1,442   │ 1,380.27 │ 29.58 │ 1,342   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼───────┼─────────┤
    │ Bytes/Sec │ 3.67 MB │ 3.67 MB │ 3.76 MB │ 3.94 MB │ 3.77 MB  │ 81 kB │ 3.67 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴───────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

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
    │ 2.5        │ 13           │
    ├────────────┼──────────────┤
    │ 10         │ 59           │
    ├────────────┼──────────────┤
    │ 25         │ 71           │
    ├────────────┼──────────────┤
    │ 50         │ 75           │
    ├────────────┼──────────────┤
    │ 75         │ 79           │
    ├────────────┼──────────────┤
    │ 90         │ 83           │
    ├────────────┼──────────────┤
    │ 97.5       │ 91           │
    ├────────────┼──────────────┤
    │ 99         │ 97           │
    ├────────────┼──────────────┤
    │ 99.9       │ 114          │
    ├────────────┼──────────────┤
    │ 99.99      │ 125          │
    ├────────────┼──────────────┤
    │ 99.999     │ 126          │
    └────────────┴──────────────┘

    21k requests in 15.02s, 56.6 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">1,871</span>
            <span class="am-bench-kpi__sub">27,550 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">52<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 53.9 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">100<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 151 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>1,837</b> · 2 : <b>1,905</b> req/s · spread 3.6 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.2 vCPU</b>, <b>99 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.2 vCPU</b> · sandboxes <b>0.4 vCPU</b>, <b>179 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>24 %</b> · memory used <b>765 MB</b> of 962 MB · steal <b>0 %</b> · swap <b>7252</b> pages moved</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · custom api in the sandbox, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l "http://192.168.140.110:38246/api/custom-api/bench/bench_postgres_sandbox"
    Running 15s test @ http://192.168.140.110:38246/api/custom-api/bench/bench_postgres_sandbox
    100 connections
    4 workers

    ┌─────────┬───────┬───────┬───────┬────────┬──────────┬─────────┬────────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%    │ Avg      │ Stdev   │ Max    │
    ├─────────┼───────┼───────┼───────┼────────┼──────────┼─────────┼────────┤
    │ Latency │ 29 ms │ 52 ms │ 89 ms │ 100 ms │ 53.89 ms │ 15.2 ms │ 151 ms │
    └─────────┴───────┴───────┴───────┴────────┴──────────┴─────────┴────────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 1,343   │ 1,343   │ 1,916   │ 1,973   │ 1,836.67 │ 183.21 │ 1,343   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 3.26 MB │ 3.26 MB │ 4.64 MB │ 4.78 MB │ 4.45 MB  │ 444 kB │ 3.26 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 8            │
    ├────────────┼──────────────┤
    │ 1          │ 24           │
    ├────────────┼──────────────┤
    │ 2.5        │ 29           │
    ├────────────┼──────────────┤
    │ 10         │ 37           │
    ├────────────┼──────────────┤
    │ 25         │ 44           │
    ├────────────┼──────────────┤
    │ 50         │ 52           │
    ├────────────┼──────────────┤
    │ 75         │ 62           │
    ├────────────┼──────────────┤
    │ 90         │ 73           │
    ├────────────┼──────────────┤
    │ 97.5       │ 89           │
    ├────────────┼──────────────┤
    │ 99         │ 100          │
    ├────────────┼──────────────┤
    │ 99.9       │ 130          │
    ├────────────┼──────────────┤
    │ 99.99      │ 143          │
    ├────────────┼──────────────┤
    │ 99.999     │ 151          │
    └────────────┴──────────────┘

    28k requests in 15.04s, 66.8 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">2,170</span>
            <span class="am-bench-kpi__sub">33,456 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">43<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 44.3 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">70<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 91 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>2,231</b> · 2 : <b>2,109</b> req/s · spread 5.6 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.3 vCPU</b>, <b>73 MB</b> RSS (+ 28 MB in swap) · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.2 vCPU</b> · sandboxes <b>0.4 vCPU</b>, <b>155 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>26 %</b> · memory used <b>752 MB</b> of 961 MB · steal <b>0 %</b> · swap <b>7405</b> pages moved</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · custom api in the sandbox, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l "http://192.168.140.110:38246/api/custom-api/bench/bench_mysql_sandbox"
    Running 15s test @ http://192.168.140.110:38246/api/custom-api/bench/bench_mysql_sandbox
    100 connections
    4 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 27 ms │ 43 ms │ 65 ms │ 70 ms │ 44.26 ms │ 9.86 ms │ 91 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Req/Sec   │ 2,131   │ 2,131   │ 2,233   │ 2,343   │ 2,231   │ 53.64  │ 2,131   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Bytes/Sec │ 5.17 MB │ 5.17 MB │ 5.41 MB │ 5.68 MB │ 5.41 MB │ 130 kB │ 5.17 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 12           │
    ├────────────┼──────────────┤
    │ 0.01       │ 15           │
    ├────────────┼──────────────┤
    │ 0.1        │ 19           │
    ├────────────┼──────────────┤
    │ 1          │ 24           │
    ├────────────┼──────────────┤
    │ 2.5        │ 27           │
    ├────────────┼──────────────┤
    │ 10         │ 32           │
    ├────────────┼──────────────┤
    │ 25         │ 37           │
    ├────────────┼──────────────┤
    │ 50         │ 43           │
    ├────────────┼──────────────┤
    │ 75         │ 51           │
    ├────────────┼──────────────┤
    │ 90         │ 58           │
    ├────────────┼──────────────┤
    │ 97.5       │ 65           │
    ├────────────┼──────────────┤
    │ 99         │ 70           │
    ├────────────┼──────────────┤
    │ 99.9       │ 79           │
    ├────────────┼──────────────┤
    │ 99.99      │ 87           │
    ├────────────┼──────────────┤
    │ 99.999     │ 91           │
    └────────────┴──────────────┘

    34k requests in 15.03s, 81.1 MB read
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
            <span class="am-bench-kpi__value">1,984</span>
            <span class="am-bench-kpi__sub">29,638 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">52<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 50.1 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">66<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 79 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>1,991</b> · 2 : <b>1,976</b> req/s · spread 0.8 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.5 vCPU</b>, <b>103 MB</b> RSS (+ 1 MB in swap) · MongoDB <b>0.4 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>112 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>25 %</b> · memory used <b>717 MB</b> of 962 MB · steal <b>0 %</b> · swap <b>1</b> pages moved</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get all with a pre hook, both tokens · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.140.110:38246/api/schema/bench/mongodb/am_bench/customers_pre_hook"
    Running 15s test @ http://192.168.140.110:38246/api/schema/bench/mongodb/am_bench/customers_pre_hook
    100 connections
    4 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 31 ms │ 52 ms │ 63 ms │ 66 ms │ 50.06 ms │ 8.33 ms │ 79 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬────────┬─────────┬──────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%    │ 97.5%   │ Avg      │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼────────┼─────────┼──────────┼─────────┼─────────┤
    │ Req/Sec   │ 1,934   │ 1,934   │ 1,973  │ 2,035   │ 1,975.87 │ 24.02   │ 1,934   │
    ├───────────┼─────────┼─────────┼────────┼─────────┼──────────┼─────────┼─────────┤
    │ Bytes/Sec │ 5.29 MB │ 5.29 MB │ 5.4 MB │ 5.57 MB │ 5.4 MB   │ 65.2 kB │ 5.29 MB │
    └───────────┴─────────┴─────────┴────────┴─────────┴──────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 5            │
    ├────────────┼──────────────┤
    │ 0.1        │ 13           │
    ├────────────┼──────────────┤
    │ 1          │ 22           │
    ├────────────┼──────────────┤
    │ 2.5        │ 31           │
    ├────────────┼──────────────┤
    │ 10         │ 37           │
    ├────────────┼──────────────┤
    │ 25         │ 47           │
    ├────────────┼──────────────┤
    │ 50         │ 52           │
    ├────────────┼──────────────┤
    │ 75         │ 55           │
    ├────────────┼──────────────┤
    │ 90         │ 58           │
    ├────────────┼──────────────┤
    │ 97.5       │ 63           │
    ├────────────┼──────────────┤
    │ 99         │ 66           │
    ├────────────┼──────────────┤
    │ 99.9       │ 73           │
    ├────────────┼──────────────┤
    │ 99.99      │ 77           │
    ├────────────┼──────────────┤
    │ 99.999     │ 79           │
    └────────────┴──────────────┘

    30k requests in 15.03s, 81.1 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">2,318</span>
            <span class="am-bench-kpi__sub">34,706 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">42<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 42.7 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">53<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 68 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>2,314</b> · 2 : <b>2,321</b> req/s · spread 0.3 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.6 vCPU</b>, <b>99 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.3 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>179 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>25 %</b> · memory used <b>765 MB</b> of 962 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get all with a pre hook, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.140.110:38246/api/schema/bench/postgres/am_bench/public.customers_pre_hook"
    Running 15s test @ http://192.168.140.110:38246/api/schema/bench/postgres/am_bench/public.customers_pre_hook
    100 connections
    4 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 38 ms │ 42 ms │ 50 ms │ 53 ms │ 42.69 ms │ 2.96 ms │ 68 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬────────┬────────┬─────────┬─────────┬──────────┬───────┬────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%     │ 97.5%   │ Avg      │ Stdev │ Min    │
    ├───────────┼────────┼────────┼─────────┼─────────┼──────────┼───────┼────────┤
    │ Req/Sec   │ 2,269  │ 2,269  │ 2,313   │ 2,399   │ 2,314.34 │ 36.23 │ 2,269  │
    ├───────────┼────────┼────────┼─────────┼─────────┼──────────┼───────┼────────┤
    │ Bytes/Sec │ 5.5 MB │ 5.5 MB │ 5.61 MB │ 5.82 MB │ 5.61 MB  │ 88 kB │ 5.5 MB │
    └───────────┴────────┴────────┴─────────┴─────────┴──────────┴───────┴────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 20           │
    ├────────────┼──────────────┤
    │ 0.01       │ 27           │
    ├────────────┼──────────────┤
    │ 0.1        │ 35           │
    ├────────────┼──────────────┤
    │ 1          │ 37           │
    ├────────────┼──────────────┤
    │ 2.5        │ 38           │
    ├────────────┼──────────────┤
    │ 10         │ 40           │
    ├────────────┼──────────────┤
    │ 25         │ 41           │
    ├────────────┼──────────────┤
    │ 50         │ 42           │
    ├────────────┼──────────────┤
    │ 75         │ 44           │
    ├────────────┼──────────────┤
    │ 90         │ 45           │
    ├────────────┼──────────────┤
    │ 97.5       │ 50           │
    ├────────────┼──────────────┤
    │ 99         │ 53           │
    ├────────────┼──────────────┤
    │ 99.9       │ 60           │
    ├────────────┼──────────────┤
    │ 99.99      │ 67           │
    ├────────────┼──────────────┤
    │ 99.999     │ 68           │
    └────────────┴──────────────┘

    35k requests in 15.03s, 84.1 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">2,688</span>
            <span class="am-bench-kpi__sub">40,026 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">37<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 37.0 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">47<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 67 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>2,669</b> · 2 : <b>2,707</b> req/s · spread 1.4 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.6 vCPU</b>, <b>74 MB</b> RSS (+ 28 MB in swap) · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.2 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>155 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>25 %</b> · memory used <b>749 MB</b> of 961 MB · steal <b>0 %</b> · swap <b>550</b> pages moved</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get all with a pre hook, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.140.110:38246/api/schema/bench/mysql/am_bench/customers_pre_hook"
    Running 15s test @ http://192.168.140.110:38246/api/schema/bench/mysql/am_bench/customers_pre_hook
    100 connections
    4 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 32 ms │ 37 ms │ 45 ms │ 47 ms │ 36.95 ms │ 3.03 ms │ 67 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 2,581   │ 2,581   │ 2,661   │ 2,775   │ 2,668.87 │ 69.33  │ 2,581   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 6.26 MB │ 6.26 MB │ 6.45 MB │ 6.73 MB │ 6.47 MB  │ 168 kB │ 6.26 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 12           │
    ├────────────┼──────────────┤
    │ 0.01       │ 25           │
    ├────────────┼──────────────┤
    │ 0.1        │ 30           │
    ├────────────┼──────────────┤
    │ 1          │ 32           │
    ├────────────┼──────────────┤
    │ 2.5        │ 32           │
    ├────────────┼──────────────┤
    │ 10         │ 34           │
    ├────────────┼──────────────┤
    │ 25         │ 35           │
    ├────────────┼──────────────┤
    │ 50         │ 37           │
    ├────────────┼──────────────┤
    │ 75         │ 38           │
    ├────────────┼──────────────┤
    │ 90         │ 40           │
    ├────────────┼──────────────┤
    │ 97.5       │ 45           │
    ├────────────┼──────────────┤
    │ 99         │ 47           │
    ├────────────┼──────────────┤
    │ 99.9       │ 57           │
    ├────────────┼──────────────┤
    │ 99.99      │ 64           │
    ├────────────┼──────────────┤
    │ 99.999     │ 67           │
    └────────────┴──────────────┘

    40k requests in 15.04s, 97 MB read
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
            <span class="am-bench-kpi__value">3,100</span>
            <span class="am-bench-kpi__sub">46,704 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">31<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 31.6 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">37<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 55 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>3,114</b> · 2 : <b>3,085</b> req/s · spread 0.9 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.4 vCPU</b>, <b>101 MB</b> RSS (+ 1 MB in swap) · MongoDB <b>0.4 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>201 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>33 %</b> · memory used <b>797 MB</b> of 961 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get by id, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l "http://192.168.140.110:38246/api/schema/bench/mongodb/am_bench/customers_public/get-by-id/60ae2488c37cd955cc144161"
    Running 15s test @ http://192.168.140.110:38246/api/schema/bench/mongodb/am_bench/customers_public/get-by-id/60ae2488c37cd955cc144161
    100 connections
    4 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 28 ms │ 31 ms │ 36 ms │ 37 ms │ 31.61 ms │ 2.21 ms │ 55 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬────────┬─────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%  │ Avg     │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼────────┼─────────┼─────────┼─────────┤
    │ Req/Sec   │ 2,977   │ 2,977   │ 3,121   │ 3,197  │ 3,114.2 │ 61.51   │ 2,976   │
    ├───────────┼─────────┼─────────┼─────────┼────────┼─────────┼─────────┼─────────┤
    │ Bytes/Sec │ 1.77 MB │ 1.77 MB │ 1.85 MB │ 1.9 MB │ 1.85 MB │ 36.7 kB │ 1.77 MB │
    └───────────┴─────────┴─────────┴─────────┴────────┴─────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 5            │
    ├────────────┼──────────────┤
    │ 0.01       │ 8            │
    ├────────────┼──────────────┤
    │ 0.1        │ 16           │
    ├────────────┼──────────────┤
    │ 1          │ 27           │
    ├────────────┼──────────────┤
    │ 2.5        │ 28           │
    ├────────────┼──────────────┤
    │ 10         │ 29           │
    ├────────────┼──────────────┤
    │ 25         │ 30           │
    ├────────────┼──────────────┤
    │ 50         │ 31           │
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
    │ 99.99      │ 51           │
    ├────────────┼──────────────┤
    │ 99.999     │ 55           │
    └────────────┴──────────────┘

    47k requests in 15.03s, 27.7 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">4,105</span>
            <span class="am-bench-kpi__sub">61,466 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">24<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 23.9 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">31<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 47 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>4,099</b> · 2 : <b>4,112</b> req/s · spread 0.3 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.4 vCPU</b>, <b>98 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.4 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>179 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>34 %</b> · memory used <b>765 MB</b> of 961 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get by id, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l "http://192.168.140.110:38246/api/schema/bench/postgres/am_bench/public.customers_public/get-by-id/2"
    Running 15s test @ http://192.168.140.110:38246/api/schema/bench/postgres/am_bench/public.customers_public/get-by-id/2
    100 connections
    4 workers

    ┌─────────┬───────┬───────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 21 ms │ 24 ms │ 29 ms │ 31 ms │ 23.9 ms │ 1.89 ms │ 47 ms │
    └─────────┴───────┴───────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Req/Sec   │ 3,945   │ 3,945   │ 4,119   │ 4,203   │ 4,098.54 │ 62.76   │ 3,945   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Bytes/Sec │ 2.21 MB │ 2.21 MB │ 2.31 MB │ 2.36 MB │ 2.3 MB   │ 35.2 kB │ 2.21 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 16           │
    ├────────────┼──────────────┤
    │ 0.01       │ 17           │
    ├────────────┼──────────────┤
    │ 0.1        │ 20           │
    ├────────────┼──────────────┤
    │ 1          │ 21           │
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
    │ 97.5       │ 29           │
    ├────────────┼──────────────┤
    │ 99         │ 31           │
    ├────────────┼──────────────┤
    │ 99.9       │ 37           │
    ├────────────┼──────────────┤
    │ 99.99      │ 44           │
    ├────────────┼──────────────┤
    │ 99.999     │ 47           │
    └────────────┴──────────────┘

    62k requests in 15.03s, 34.5 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">5,090</span>
            <span class="am-bench-kpi__sub">76,966 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">19<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 19.0 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">25<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 56 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>5,132</b> · 2 : <b>5,048</b> req/s · spread 1.6 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.5 vCPU</b>, <b>73 MB</b> RSS (+ 28 MB in swap) · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.3 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>155 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>39 %</b> · memory used <b>740 MB</b> of 961 MB · steal <b>0 %</b> · swap <b>2</b> pages moved</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get by id, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l "http://192.168.140.110:38246/api/schema/bench/mysql/am_bench/customers_public/get-by-id/2"
    Running 15s test @ http://192.168.140.110:38246/api/schema/bench/mysql/am_bench/customers_public/get-by-id/2
    100 connections
    4 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 17 ms │ 19 ms │ 23 ms │ 25 ms │ 18.99 ms │ 1.79 ms │ 56 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Req/Sec   │ 4,915   │ 4,915   │ 5,199   │ 5,339   │ 5,131.61 │ 143.87  │ 4,912   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Bytes/Sec │ 2.76 MB │ 2.76 MB │ 2.92 MB │ 2.99 MB │ 2.88 MB  │ 80.6 kB │ 2.76 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 3            │
    ├────────────┼──────────────┤
    │ 0.01       │ 7            │
    ├────────────┼──────────────┤
    │ 0.1        │ 14           │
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
    │ 90         │ 21           │
    ├────────────┼──────────────┤
    │ 97.5       │ 23           │
    ├────────────┼──────────────┤
    │ 99         │ 25           │
    ├────────────┼──────────────┤
    │ 99.9       │ 32           │
    ├────────────┼──────────────┤
    │ 99.99      │ 54           │
    ├────────────┼──────────────┤
    │ 99.999     │ 56           │
    └────────────┴──────────────┘

    77k requests in 15.04s, 43.2 MB read
    ```

    </div>

### Get by id : both tokens

With `x-am-authorization` and `x-am-user-authorization`, both checked on every request. Each answer : 278 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">3,044</span>
            <span class="am-bench-kpi__sub">45,922 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">33<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 32.1 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">44<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 64 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>3,062</b> · 2 : <b>3,025</b> req/s · spread 1.2 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.5 vCPU</b>, <b>101 MB</b> RSS (+ 1 MB in swap) · MongoDB <b>0.4 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>112 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>29 %</b> · memory used <b>747 MB</b> of 962 MB · steal <b>0 %</b> · swap <b>13</b> pages moved</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get by id, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.140.110:38246/api/schema/bench/mongodb/am_bench/customers/get-by-id/60ae2488c37cd955cc144161"
    Running 15s test @ http://192.168.140.110:38246/api/schema/bench/mongodb/am_bench/customers/get-by-id/60ae2488c37cd955cc144161
    100 connections
    4 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 20 ms │ 33 ms │ 41 ms │ 44 ms │ 32.15 ms │ 5.58 ms │ 64 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬────────┬─────────┬──────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%    │ 97.5%   │ Avg      │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼────────┼─────────┼──────────┼─────────┼─────────┤
    │ Req/Sec   │ 2,955   │ 2,955   │ 3,033  │ 3,169   │ 3,061.94 │ 63.98   │ 2,955   │
    ├───────────┼─────────┼─────────┼────────┼─────────┼──────────┼─────────┼─────────┤
    │ Bytes/Sec │ 1.76 MB │ 1.76 MB │ 1.8 MB │ 1.88 MB │ 1.82 MB  │ 38.1 kB │ 1.76 MB │
    └───────────┴─────────┴─────────┴────────┴─────────┴──────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 4            │
    ├────────────┼──────────────┤
    │ 0.1        │ 10           │
    ├────────────┼──────────────┤
    │ 1          │ 15           │
    ├────────────┼──────────────┤
    │ 2.5        │ 20           │
    ├────────────┼──────────────┤
    │ 10         │ 24           │
    ├────────────┼──────────────┤
    │ 25         │ 30           │
    ├────────────┼──────────────┤
    │ 50         │ 33           │
    ├────────────┼──────────────┤
    │ 75         │ 35           │
    ├────────────┼──────────────┤
    │ 90         │ 38           │
    ├────────────┼──────────────┤
    │ 97.5       │ 41           │
    ├────────────┼──────────────┤
    │ 99         │ 44           │
    ├────────────┼──────────────┤
    │ 99.9       │ 53           │
    ├────────────┼──────────────┤
    │ 99.99      │ 62           │
    ├────────────┼──────────────┤
    │ 99.999     │ 64           │
    └────────────┴──────────────┘

    46k requests in 15.04s, 27.3 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">3,887</span>
            <span class="am-bench-kpi__sub">58,517 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">25<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 25.1 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">32<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 54 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>3,871</b> · 2 : <b>3,902</b> req/s · spread 0.8 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.4 vCPU</b>, <b>100 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.4 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>131 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>33 %</b> · memory used <b>728 MB</b> of 961 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get by id, both tokens · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.140.110:38246/api/schema/bench/postgres/am_bench/public.customers/get-by-id/2"
    Running 15s test @ http://192.168.140.110:38246/api/schema/bench/postgres/am_bench/public.customers/get-by-id/2
    100 connections
    4 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 23 ms │ 25 ms │ 30 ms │ 32 ms │ 25.13 ms │ 1.91 ms │ 54 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Req/Sec   │ 3,761   │ 3,761   │ 3,895   │ 4,001   │ 3,901.8 │ 65.19   │ 3,760   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Bytes/Sec │ 2.11 MB │ 2.11 MB │ 2.19 MB │ 2.24 MB │ 2.19 MB │ 36.7 kB │ 2.11 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 12           │
    ├────────────┼──────────────┤
    │ 0.01       │ 15           │
    ├────────────┼──────────────┤
    │ 0.1        │ 21           │
    ├────────────┼──────────────┤
    │ 1          │ 22           │
    ├────────────┼──────────────┤
    │ 2.5        │ 23           │
    ├────────────┼──────────────┤
    │ 10         │ 23           │
    ├────────────┼──────────────┤
    │ 25         │ 24           │
    ├────────────┼──────────────┤
    │ 50         │ 25           │
    ├────────────┼──────────────┤
    │ 75         │ 26           │
    ├────────────┼──────────────┤
    │ 90         │ 27           │
    ├────────────┼──────────────┤
    │ 97.5       │ 30           │
    ├────────────┼──────────────┤
    │ 99         │ 32           │
    ├────────────┼──────────────┤
    │ 99.9       │ 39           │
    ├────────────┼──────────────┤
    │ 99.99      │ 53           │
    ├────────────┼──────────────┤
    │ 99.999     │ 54           │
    └────────────┴──────────────┘

    59k requests in 15.03s, 32.8 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">4,526</span>
            <span class="am-bench-kpi__sub">67,876 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">21<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 21.6 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">28<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 56 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>4,525</b> · 2 : <b>4,527</b> req/s · spread 0 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.5 vCPU</b>, <b>74 MB</b> RSS (+ 28 MB in swap) · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.3 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>155 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>36 %</b> · memory used <b>740 MB</b> of 961 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get by id, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.140.110:38246/api/schema/bench/mysql/am_bench/customers/get-by-id/2"
    Running 15s test @ http://192.168.140.110:38246/api/schema/bench/mysql/am_bench/customers/get-by-id/2
    100 connections
    4 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 19 ms │ 21 ms │ 26 ms │ 28 ms │ 21.59 ms │ 1.85 ms │ 56 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Req/Sec   │ 4,255   │ 4,255   │ 4,563   │ 4,619   │ 4,525.2 │ 93.83   │ 4,254   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Bytes/Sec │ 2.39 MB │ 2.39 MB │ 2.56 MB │ 2.59 MB │ 2.54 MB │ 52.4 kB │ 2.39 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 10           │
    ├────────────┼──────────────┤
    │ 0.01       │ 11           │
    ├────────────┼──────────────┤
    │ 0.1        │ 18           │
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
    │ 97.5       │ 26           │
    ├────────────┼──────────────┤
    │ 99         │ 28           │
    ├────────────┼──────────────┤
    │ 99.9       │ 36           │
    ├────────────┼──────────────┤
    │ 99.99      │ 54           │
    ├────────────┼──────────────┤
    │ 99.999     │ 56           │
    └────────────┴──────────────┘

    68k requests in 15.03s, 38.1 MB read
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
            <span class="am-bench-kpi__value">12,140</span>
            <span class="am-bench-kpi__sub">185,403 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">7<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 7.6 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">12<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 44 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>11,918</b> · 2 : <b>12,361</b> req/s · spread 3.6 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.7 vCPU</b>, <b>99 MB</b> RSS (+ 1 MB in swap) · MongoDB <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>112 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>43 %</b> · memory used <b>711 MB</b> of 962 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get by id with caching, public · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l "http://192.168.140.110:38246/api/schema/bench/mongodb/am_bench/customers_public_cached/get-by-id/60ae2488c37cd955cc144161"
    Running 15s test @ http://192.168.140.110:38246/api/schema/bench/mongodb/am_bench/customers_public_cached/get-by-id/60ae2488c37cd955cc144161
    100 connections
    4 workers

    ┌─────────┬──────┬──────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 5 ms │ 7 ms │ 11 ms │ 12 ms │ 7.59 ms │ 1.67 ms │ 44 ms │
    └─────────┴──────┴──────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 11,623  │ 11,623  │ 12,479  │ 12,727  │ 12,360.8 │ 288.56 │ 11,617  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 6.93 MB │ 6.93 MB │ 7.44 MB │ 7.59 MB │ 7.37 MB  │ 172 kB │ 6.92 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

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
    │ 50         │ 7            │
    ├────────────┼──────────────┤
    │ 75         │ 8            │
    ├────────────┼──────────────┤
    │ 90         │ 9            │
    ├────────────┼──────────────┤
    │ 97.5       │ 11           │
    ├────────────┼──────────────┤
    │ 99         │ 12           │
    ├────────────┼──────────────┤
    │ 99.9       │ 17           │
    ├────────────┼──────────────┤
    │ 99.99      │ 38           │
    ├────────────┼──────────────┤
    │ 99.999     │ 44           │
    └────────────┴──────────────┘

    186k requests in 15.03s, 111 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">12,083</span>
            <span class="am-bench-kpi__sub">182,365 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">8<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 7.7 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">12<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 57 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>12,159</b> · 2 : <b>12,008</b> req/s · spread 1.2 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.7 vCPU</b>, <b>99 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>132 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>44 %</b> · memory used <b>712 MB</b> of 962 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get by id with caching, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l "http://192.168.140.110:38246/api/schema/bench/postgres/am_bench/public.customers_public_cached/get-by-id/2"
    Running 15s test @ http://192.168.140.110:38246/api/schema/bench/postgres/am_bench/public.customers_public_cached/get-by-id/2
    100 connections
    4 workers

    ┌─────────┬──────┬──────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 5 ms │ 8 ms │ 11 ms │ 12 ms │ 7.73 ms │ 1.76 ms │ 57 ms │
    └─────────┴──────┴──────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Req/Sec   │ 11,215  │ 11,215  │ 12,303  │ 12,687  │ 12,158.67 │ 460.72 │ 11,214  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Bytes/Sec │ 6.32 MB │ 6.32 MB │ 6.93 MB │ 7.14 MB │ 6.84 MB   │ 259 kB │ 6.31 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴───────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 3            │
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
    │ 90         │ 10           │
    ├────────────┼──────────────┤
    │ 97.5       │ 11           │
    ├────────────┼──────────────┤
    │ 99         │ 12           │
    ├────────────┼──────────────┤
    │ 99.9       │ 19           │
    ├────────────┼──────────────┤
    │ 99.99      │ 50           │
    ├────────────┼──────────────┤
    │ 99.999     │ 56           │
    └────────────┴──────────────┘

    182k requests in 15.03s, 103 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">12,193</span>
            <span class="am-bench-kpi__sub">182,382 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">8<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 7.7 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">12<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 42 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>12,226</b> · 2 : <b>12,159</b> req/s · spread 0.6 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.7 vCPU</b>, <b>50 MB</b> RSS (+ 48 MB in swap) · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>160 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>45 %</b> · memory used <b>684 MB</b> of 961 MB · steal <b>0 %</b> · swap <b>7</b> pages moved</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get by id with caching, public · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l "http://192.168.140.110:38246/api/schema/bench/mysql/am_bench/customers_public_cached/get-by-id/2"
    Running 15s test @ http://192.168.140.110:38246/api/schema/bench/mysql/am_bench/customers_public_cached/get-by-id/2
    100 connections
    4 workers

    ┌─────────┬──────┬──────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 5 ms │ 8 ms │ 11 ms │ 12 ms │ 7.73 ms │ 1.67 ms │ 42 ms │
    └─────────┴──────┴──────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Req/Sec   │ 11,583  │ 11,583  │ 12,103  │ 12,735  │ 12,158.67 │ 290.21 │ 11,577  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Bytes/Sec │ 6.52 MB │ 6.52 MB │ 6.82 MB │ 7.17 MB │ 6.85 MB   │ 164 kB │ 6.52 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴───────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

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
    │ 90         │ 10           │
    ├────────────┼──────────────┤
    │ 97.5       │ 11           │
    ├────────────┼──────────────┤
    │ 99         │ 12           │
    ├────────────┼──────────────┤
    │ 99.9       │ 16           │
    ├────────────┼──────────────┤
    │ 99.99      │ 40           │
    ├────────────┼──────────────┤
    │ 99.999     │ 42           │
    └────────────┴──────────────┘

    182k requests in 15.03s, 103 MB read
    ```

    </div>

### Get by id with caching : both tokens

With `x-am-authorization` and `x-am-user-authorization`, both checked on every request. Each answer : 278 bytes (MongoDB), status 200.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">9,481</span>
            <span class="am-bench-kpi__sub">141,083 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">10<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 10.1 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">16<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 42 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>9,405</b> · 2 : <b>9,557</b> req/s · spread 1.6 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.8 vCPU</b>, <b>99 MB</b> RSS (+ 1 MB in swap) · MongoDB <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>112 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>37 %</b> · memory used <b>718 MB</b> of 962 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · get by id with caching, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.140.110:38246/api/schema/bench/mongodb/am_bench/customers_cached/get-by-id/60ae2488c37cd955cc144161"
    Running 15s test @ http://192.168.140.110:38246/api/schema/bench/mongodb/am_bench/customers_cached/get-by-id/60ae2488c37cd955cc144161
    100 connections
    4 workers

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 7 ms │ 10 ms │ 14 ms │ 16 ms │ 10.13 ms │ 2.13 ms │ 42 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 9,095   │ 9,095   │ 9,423   │ 9,695   │ 9,405.07 │ 193.62 │ 9,094   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 5.42 MB │ 5.42 MB │ 5.62 MB │ 5.78 MB │ 5.61 MB  │ 115 kB │ 5.42 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 4            │
    ├────────────┼──────────────┤
    │ 1          │ 6            │
    ├────────────┼──────────────┤
    │ 2.5        │ 7            │
    ├────────────┼──────────────┤
    │ 10         │ 8            │
    ├────────────┼──────────────┤
    │ 25         │ 9            │
    ├────────────┼──────────────┤
    │ 50         │ 10           │
    ├────────────┼──────────────┤
    │ 75         │ 11           │
    ├────────────┼──────────────┤
    │ 90         │ 13           │
    ├────────────┼──────────────┤
    │ 97.5       │ 14           │
    ├────────────┼──────────────┤
    │ 99         │ 16           │
    ├────────────┼──────────────┤
    │ 99.9       │ 21           │
    ├────────────┼──────────────┤
    │ 99.99      │ 38           │
    ├────────────┼──────────────┤
    │ 99.999     │ 41           │
    └────────────┴──────────────┘

    141k requests in 15.04s, 84.1 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">9,402</span>
            <span class="am-bench-kpi__sub">141,345 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">10<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 10.1 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">16<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 46 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>9,424</b> · 2 : <b>9,380</b> req/s · spread 0.5 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.8 vCPU</b>, <b>99 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>132 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>37 %</b> · memory used <b>713 MB</b> of 961 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · get by id with caching, both tokens · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.140.110:38246/api/schema/bench/postgres/am_bench/public.customers_cached/get-by-id/2"
    Running 15s test @ http://192.168.140.110:38246/api/schema/bench/postgres/am_bench/public.customers_cached/get-by-id/2
    100 connections
    4 workers

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 7 ms │ 10 ms │ 14 ms │ 16 ms │ 10.12 ms │ 2.11 ms │ 46 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 8,863   │ 8,863   │ 9,495   │ 9,703   │ 9,423.74 │ 228.98 │ 8,860   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 4.99 MB │ 4.99 MB │ 5.35 MB │ 5.46 MB │ 5.31 MB  │ 129 kB │ 4.99 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 2            │
    ├────────────┼──────────────┤
    │ 0.1        │ 4            │
    ├────────────┼──────────────┤
    │ 1          │ 6            │
    ├────────────┼──────────────┤
    │ 2.5        │ 7            │
    ├────────────┼──────────────┤
    │ 10         │ 8            │
    ├────────────┼──────────────┤
    │ 25         │ 9            │
    ├────────────┼──────────────┤
    │ 50         │ 10           │
    ├────────────┼──────────────┤
    │ 75         │ 11           │
    ├────────────┼──────────────┤
    │ 90         │ 13           │
    ├────────────┼──────────────┤
    │ 97.5       │ 14           │
    ├────────────┼──────────────┤
    │ 99         │ 16           │
    ├────────────┼──────────────┤
    │ 99.9       │ 23           │
    ├────────────┼──────────────┤
    │ 99.99      │ 40           │
    ├────────────┼──────────────┤
    │ 99.999     │ 43           │
    └────────────┴──────────────┘

    141k requests in 15.04s, 79.6 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">9,217</span>
            <span class="am-bench-kpi__sub">137,702 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">10<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 10.4 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">16<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 45 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>9,254</b> · 2 : <b>9,181</b> req/s · spread 0.8 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.8 vCPU</b>, <b>50 MB</b> RSS (+ 48 MB in swap) · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>151 MB</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>38 %</b> · memory used <b>687 MB</b> of 961 MB · steal <b>0 %</b> · swap <b>1</b> pages moved</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · get by id with caching, both tokens · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://192.168.140.110:38246/api/schema/bench/mysql/am_bench/customers_cached/get-by-id/2"
    Running 15s test @ http://192.168.140.110:38246/api/schema/bench/mysql/am_bench/customers_cached/get-by-id/2
    100 connections
    4 workers

    ┌─────────┬──────┬───────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 7 ms │ 10 ms │ 15 ms │ 16 ms │ 10.4 ms │ 2.16 ms │ 45 ms │
    └─────────┴──────┴───────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬───────┬───────┬─────────┬─────────┬──────────┬─────────┬───────┐
    │ Stat      │ 1%    │ 2.5%  │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min   │
    ├───────────┼───────┼───────┼─────────┼─────────┼──────────┼─────────┼───────┤
    │ Req/Sec   │ 8,887 │ 8,887 │ 9,167   │ 9,447   │ 9,180.54 │ 173.55  │ 8,883 │
    ├───────────┼───────┼───────┼─────────┼─────────┼──────────┼─────────┼───────┤
    │ Bytes/Sec │ 5 MB  │ 5 MB  │ 5.16 MB │ 5.32 MB │ 5.17 MB  │ 98.3 kB │ 5 MB  │
    └───────────┴───────┴───────┴─────────┴─────────┴──────────┴─────────┴───────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 2            │
    ├────────────┼──────────────┤
    │ 0.1        │ 4            │
    ├────────────┼──────────────┤
    │ 1          │ 6            │
    ├────────────┼──────────────┤
    │ 2.5        │ 7            │
    ├────────────┼──────────────┤
    │ 10         │ 8            │
    ├────────────┼──────────────┤
    │ 25         │ 9            │
    ├────────────┼──────────────┤
    │ 50         │ 10           │
    ├────────────┼──────────────┤
    │ 75         │ 12           │
    ├────────────┼──────────────┤
    │ 90         │ 13           │
    ├────────────┼──────────────┤
    │ 97.5       │ 15           │
    ├────────────┼──────────────┤
    │ 99         │ 16           │
    ├────────────┼──────────────┤
    │ 99.9       │ 23           │
    ├────────────┼──────────────┤
    │ 99.99      │ 43           │
    ├────────────┼──────────────┤
    │ 99.999     │ 45           │
    └────────────┴──────────────┘

    138k requests in 15.03s, 77.5 MB read
    ```

    </div>

## Insert one row

`POST …/<table>/save-single-or-multiple` with one row of 9 columns in the body : the schema checks and converts it, the database writes it, and the saved row is answered. [About this API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-save-single-or-multiple-api.html).

No token : the API is public. Each answer : 277 bytes (MongoDB), status 201.

=== "MongoDB"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">1,156</span>
            <span class="am-bench-kpi__sub">17,847 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">83<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 83.3 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">110<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 271 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>1,190</b> · 2 : <b>1,122</b> req/s · spread 5.9 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.3 vCPU</b>, <b>102 MB</b> RSS (+ 1 MB in swap) · MongoDB <b>0.5 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>110 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>30 %</b> · memory used <b>705 MB</b> of 961 MB · steal <b>0 %</b> · swap <b>232</b> pages moved</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MongoDB · insert one row, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l -m POST -b '{"customer_id":1,"first_name":"BENCH","last_name":"INSERT","phone":1123456789,"last_update":"2006-02-15T04:34:00.330Z","pincode":111111,"shipping_id":2,"dob":"2022-10-30T03:25:03.000Z","country":"India"}' -H "content-type: application/json" "http://192.168.140.110:38246/api/schema/bench/mongodb/am_bench/inserts_public/save-single-or-multiple"
    Running 15s test @ http://192.168.140.110:38246/api/schema/bench/mongodb/am_bench/inserts_public/save-single-or-multiple
    100 connections
    4 workers

    ┌─────────┬───────┬───────┬───────┬────────┬──────────┬─────────┬────────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%    │ Avg      │ Stdev   │ Max    │
    ├─────────┼───────┼───────┼───────┼────────┼──────────┼─────────┼────────┤
    │ Latency │ 70 ms │ 83 ms │ 96 ms │ 110 ms │ 83.33 ms │ 9.67 ms │ 271 ms │
    └─────────┴───────┴───────┴───────┴────────┴──────────┴─────────┴────────┘
    ┌───────────┬────────┬────────┬────────┬────────┬─────────┬─────────┬────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%    │ 97.5%  │ Avg     │ Stdev   │ Min    │
    ├───────────┼────────┼────────┼────────┼────────┼─────────┼─────────┼────────┤
    │ Req/Sec   │ 1,120  │ 1,120  │ 1,201  │ 1,236  │ 1,189.8 │ 32.83   │ 1,120  │
    ├───────────┼────────┼────────┼────────┼────────┼─────────┼─────────┼────────┤
    │ Bytes/Sec │ 670 kB │ 670 kB │ 718 kB │ 739 kB │ 712 kB  │ 19.6 kB │ 670 kB │
    └───────────┴────────┴────────┴────────┴────────┴─────────┴─────────┴────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 40           │
    ├────────────┼──────────────┤
    │ 0.01       │ 41           │
    ├────────────┼──────────────┤
    │ 0.1        │ 47           │
    ├────────────┼──────────────┤
    │ 1          │ 64           │
    ├────────────┼──────────────┤
    │ 2.5        │ 70           │
    ├────────────┼──────────────┤
    │ 10         │ 77           │
    ├────────────┼──────────────┤
    │ 25         │ 80           │
    ├────────────┼──────────────┤
    │ 50         │ 83           │
    ├────────────┼──────────────┤
    │ 75         │ 86           │
    ├────────────┼──────────────┤
    │ 90         │ 89           │
    ├────────────┼──────────────┤
    │ 97.5       │ 96           │
    ├────────────┼──────────────┤
    │ 99         │ 110          │
    ├────────────┼──────────────┤
    │ 99.9       │ 218          │
    ├────────────┼──────────────┤
    │ 99.99      │ 267          │
    ├────────────┼──────────────┤
    │ 99.999     │ 271          │
    └────────────┴──────────────┘

    18k requests in 15.03s, 10.7 MB read
    ```

    </div>

=== "PostgreSQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">1,818</span>
            <span class="am-bench-kpi__sub">27,416 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">54<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 54.1 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">64<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 81 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>1,828</b> · 2 : <b>1,808</b> req/s · spread 1.1 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.4 vCPU</b>, <b>100 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · PostgreSQL <b>0.5 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>130 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>35 %</b> · memory used <b>715 MB</b> of 962 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · PostgreSQL · insert one row, public · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l -m POST -b '{"first_name":"BENCH","last_name":"INSERT","phone":1123456789,"last_update":"2006-02-15T04:34:00.330Z","pincode":111111,"shipping_id":2,"dob":"2022-10-30T03:25:03.000Z","country":"India"}' -H "content-type: application/json" "http://192.168.140.110:38246/api/schema/bench/postgres/am_bench/public.inserts_public/save-single-or-multiple"
    Running 15s test @ http://192.168.140.110:38246/api/schema/bench/postgres/am_bench/public.inserts_public/save-single-or-multiple
    100 connections
    4 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 50 ms │ 54 ms │ 61 ms │ 64 ms │ 54.14 ms │ 2.92 ms │ 81 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬────────┬────────┬─────────┬─────────┬──────────┬─────────┬────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min    │
    ├───────────┼────────┼────────┼─────────┼─────────┼──────────┼─────────┼────────┤
    │ Req/Sec   │ 1,735  │ 1,735  │ 1,831   │ 1,869   │ 1,827.74 │ 31.45   │ 1,735  │
    ├───────────┼────────┼────────┼─────────┼─────────┼──────────┼─────────┼────────┤
    │ Bytes/Sec │ 987 kB │ 987 kB │ 1.04 MB │ 1.06 MB │ 1.04 MB  │ 18.1 kB │ 987 kB │
    └───────────┴────────┴────────┴─────────┴─────────┴──────────┴─────────┴────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 33           │
    ├────────────┼──────────────┤
    │ 0.01       │ 37           │
    ├────────────┼──────────────┤
    │ 0.1        │ 48           │
    ├────────────┼──────────────┤
    │ 1          │ 49           │
    ├────────────┼──────────────┤
    │ 2.5        │ 50           │
    ├────────────┼──────────────┤
    │ 10         │ 51           │
    ├────────────┼──────────────┤
    │ 25         │ 52           │
    ├────────────┼──────────────┤
    │ 50         │ 54           │
    ├────────────┼──────────────┤
    │ 75         │ 55           │
    ├────────────┼──────────────┤
    │ 90         │ 57           │
    ├────────────┼──────────────┤
    │ 97.5       │ 61           │
    ├────────────┼──────────────┤
    │ 99         │ 64           │
    ├────────────┼──────────────┤
    │ 99.9       │ 74           │
    ├────────────┼──────────────┤
    │ 99.99      │ 79           │
    ├────────────┼──────────────┤
    │ 99.999     │ 81           │
    └────────────┴──────────────┘

    28k requests in 15.03s, 15.6 MB read
    ```

    </div>

=== "MySQL"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">1,651</span>
            <span class="am-bench-kpi__sub">24,941 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">59<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 59.6 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">71<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 86 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>1,640</b> · 2 : <b>1,663</b> req/s · spread 1.4 % · the output below is round 2, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.4 vCPU</b>, <b>52 MB</b> RSS (+ 48 MB in swap) · MongoDB <b>0.0 vCPU</b> · MySQL <b>0.4 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>150 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>44 %</b> · memory used <b>686 MB</b> of 961 MB · steal <b>0 %</b> · swap <b>3725</b> pages moved</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · MySQL · insert one row, public · round 2 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l -m POST -b '{"first_name":"BENCH","last_name":"INSERT","phone":1123456789,"last_update":"2006-02-15T04:34:00.330Z","pincode":111111,"shipping_id":2,"dob":"2022-10-30T03:25:03.000Z","country":"India"}' -H "content-type: application/json" "http://192.168.140.110:38246/api/schema/bench/mysql/am_bench/inserts_public/save-single-or-multiple"
    Running 15s test @ http://192.168.140.110:38246/api/schema/bench/mysql/am_bench/inserts_public/save-single-or-multiple
    100 connections
    4 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 54 ms │ 59 ms │ 67 ms │ 71 ms │ 59.56 ms │ 3.52 ms │ 86 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬────────┬────────┬────────┬────────┬──────────┬─────────┬────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%    │ 97.5%  │ Avg      │ Stdev   │ Min    │
    ├───────────┼────────┼────────┼────────┼────────┼──────────┼─────────┼────────┤
    │ Req/Sec   │ 1,627  │ 1,627  │ 1,657  │ 1,704  │ 1,662.74 │ 25.87   │ 1,627  │
    ├───────────┼────────┼────────┼────────┼────────┼──────────┼─────────┼────────┤
    │ Bytes/Sec │ 926 kB │ 926 kB │ 943 kB │ 970 kB │ 946 kB   │ 14.6 kB │ 926 kB │
    └───────────┴────────┴────────┴────────┴────────┴──────────┴─────────┴────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 40           │
    ├────────────┼──────────────┤
    │ 0.01       │ 42           │
    ├────────────┼──────────────┤
    │ 0.1        │ 45           │
    ├────────────┼──────────────┤
    │ 1          │ 54           │
    ├────────────┼──────────────┤
    │ 2.5        │ 54           │
    ├────────────┼──────────────┤
    │ 10         │ 56           │
    ├────────────┼──────────────┤
    │ 25         │ 57           │
    ├────────────┼──────────────┤
    │ 50         │ 59           │
    ├────────────┼──────────────┤
    │ 75         │ 61           │
    ├────────────┼──────────────┤
    │ 90         │ 64           │
    ├────────────┼──────────────┤
    │ 97.5       │ 67           │
    ├────────────┼──────────────┤
    │ 99         │ 71           │
    ├────────────┼──────────────┤
    │ 99.9       │ 82           │
    ├────────────┼──────────────┤
    │ 99.99      │ 86           │
    ├────────────┼──────────────┤
    │ 99.999     │ 86           │
    └────────────┴──────────────┘

    25k requests in 15.04s, 14.2 MB read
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
            <span class="am-bench-kpi__value">8,096</span>
            <span class="am-bench-kpi__sub">120,920 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">12<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 12.0 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">18<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 70 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>8,063</b> · 2 : <b>8,129</b> req/s · spread 0.8 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.0 vCPU</b>, <b>93 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b>, <b>162 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>25 %</b> · memory used <b>704 MB</b> of 962 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · custom API without a database, in the server (lean code) · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l "http://192.168.140.110:38246/api/custom-api/bench/bench_no_db"
    Running 15s test @ http://192.168.140.110:38246/api/custom-api/bench/bench_no_db
    100 connections
    4 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 11 ms │ 12 ms │ 15 ms │ 18 ms │ 11.96 ms │ 1.99 ms │ 70 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Req/Sec   │ 7,755   │ 7,755   │ 8,087   │ 8,171   │ 8,062.54 │ 99.26   │ 7,755   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Bytes/Sec │ 3.09 MB │ 3.09 MB │ 3.23 MB │ 3.26 MB │ 3.22 MB  │ 39.4 kB │ 3.09 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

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
    │ 2.5        │ 11           │
    ├────────────┼──────────────┤
    │ 10         │ 12           │
    ├────────────┼──────────────┤
    │ 25         │ 12           │
    ├────────────┼──────────────┤
    │ 50         │ 12           │
    ├────────────┼──────────────┤
    │ 75         │ 12           │
    ├────────────┼──────────────┤
    │ 90         │ 12           │
    ├────────────┼──────────────┤
    │ 97.5       │ 15           │
    ├────────────┼──────────────┤
    │ 99         │ 18           │
    ├────────────┼──────────────┤
    │ 99.9       │ 24           │
    ├────────────┼──────────────┤
    │ 99.99      │ 47           │
    ├────────────┼──────────────┤
    │ 99.999     │ 56           │
    └────────────┴──────────────┘

    121k requests in 15.04s, 48.2 MB read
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
            <span class="am-bench-kpi__value">9,258</span>
            <span class="am-bench-kpi__sub">135,661 requests in 15 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">11<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 10.6 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">17<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 54 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-rounds"><span class="am-pill">2 rounds of 15 s</span> 1 : <b>9,045</b> · 2 : <b>9,470</b> req/s · spread 4.6 % · the output below is round 1, the closer to the average</p>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.7 vCPU</b>, <b>96 MB</b> RSS · MongoDB <b>0.0 vCPU</b> · sandboxes <b>0.3 vCPU</b>, <b>163 MB</b> · whole server busy <b>100 %</b>, of which kernel (network, disk) <b>26 %</b> · memory used <b>714 MB</b> of 962 MB · steal <b>0 %</b> · swap not touched</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · custom API without a database, in the sandbox · round 1 of 2, the closer to the average</span></div>

    ```text
    $ autocannon -c 100 -d 15 -w 4 -l "http://192.168.140.110:38246/api/custom-api/bench/bench_sandbox_no_db"
    Running 15s test @ http://192.168.140.110:38246/api/custom-api/bench/bench_sandbox_no_db
    100 connections
    4 workers

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev  │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼────────┼───────┤
    │ Latency │ 6 ms │ 11 ms │ 15 ms │ 17 ms │ 10.56 ms │ 2.4 ms │ 54 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 8,615   │ 8,615   │ 9,087   │ 9,751   │ 9,045.07 │ 266.15 │ 8,608   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 3.56 MB │ 3.56 MB │ 3.75 MB │ 4.03 MB │ 3.74 MB  │ 110 kB │ 3.56 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 3            │
    ├────────────┼──────────────┤
    │ 1          │ 5            │
    ├────────────┼──────────────┤
    │ 2.5        │ 6            │
    ├────────────┼──────────────┤
    │ 10         │ 8            │
    ├────────────┼──────────────┤
    │ 25         │ 9            │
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
    │ 99.9       │ 25           │
    ├────────────┼──────────────┤
    │ 99.99      │ 48           │
    ├────────────┼──────────────┤
    │ 99.999     │ 54           │
    └────────────┴──────────────┘

    136k requests in 15.04s, 56 MB read
    ```

    </div>

## More connections

*Get all, public* and *Get by id with caching, public* on MongoDB, one run of 15 seconds for each number of connections. More clients at once wait longer for their answer, and the server keeps answering them all.

### Get all, public, by connections

<figure class="am-bench-chart" aria-label="Get all, public, MongoDB : requests per second by connections">
    <figcaption class="am-bench-chart__head"><strong>Get all, public, MongoDB : requests per second by connections</strong></figcaption>
    <div class="am-bench-row"><span class="am-bench-row__label">10 connections<small>p50 3 ms · p99 7 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:85.0%"></span><span class="am-bench-bar__value">2,634</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">50 connections<small>p50 19 ms · p99 24 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:82.8%"></span><span class="am-bench-bar__value">2,566</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">100 connections<small>p50 39 ms · p99 45 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:81.0%"></span><span class="am-bench-bar__value">2,510</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">250 connections<small>p50 97 ms · p99 108 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:82.3%"></span><span class="am-bench-bar__value">2,549</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">500 connections<small>p50 208 ms · p99 226 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:76.6%"></span><span class="am-bench-bar__value">2,373</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">1,000 connections<small>p50 413 ms · p99 441 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:77.3%"></span><span class="am-bench-bar__value">2,395</span></span></span></div>
</figure>

| Connections | Requests / second | p50 | p99 | Max | Errors | Server busy | API Maker RSS |
|--:|--:|--:|--:|--:|--:|--:|--:|
| 10 | **2,634** | 3 ms | 7 ms | 14 ms | 0 | 100 % | 91 MB |
| 50 | **2,566** | 19 ms | 24 ms | 33 ms | 0 | 100 % | 93 MB |
| 100 | **2,510** | 39 ms | 45 ms | 70 ms | 0 | 100 % | 96 MB |
| 250 | **2,549** | 97 ms | 108 ms | 398 ms | 0 | 100 % | 107 MB |
| 500 | **2,373** | 208 ms | 226 ms | 458 ms | 0 | 100 % | 117 MB |
| 1,000 | **2,395** | 413 ms | 441 ms | 616 ms | 0 | 100 % | 146 MB |

### Get by id with caching, public, by connections

<figure class="am-bench-chart" aria-label="Get by id with caching, public, MongoDB : requests per second by connections">
    <figcaption class="am-bench-chart__head"><strong>Get by id with caching, public, MongoDB : requests per second by connections</strong></figcaption>
    <div class="am-bench-row"><span class="am-bench-row__label">10 connections<small>p50 1 ms · p99 2 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:47.9%"></span><span class="am-bench-bar__value">8,594</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">50 connections<small>p50 4 ms · p99 7 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:62.7%"></span><span class="am-bench-bar__value">11,240</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">100 connections<small>p50 8 ms · p99 12 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:67.4%"></span><span class="am-bench-bar__value">12,096</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">250 connections<small>p50 16 ms · p99 23 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:85.0%"></span><span class="am-bench-bar__value">15,248</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">500 connections<small>p50 34 ms · p99 51 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:74.3%"></span><span class="am-bench-bar__value">13,336</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label">1,000 connections<small>p50 86 ms · p99 105 ms</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:63.5%"></span><span class="am-bench-bar__value">11,399</span></span></span></div>
</figure>

| Connections | Requests / second | p50 | p99 | Max | Errors | Server busy | API Maker RSS |
|--:|--:|--:|--:|--:|--:|--:|--:|
| 10 | **8,594** | 1 ms | 2 ms | 9 ms | 0 | 99 % | 88 MB |
| 50 | **11,240** | 4 ms | 7 ms | 20 ms | 0 | 100 % | 83 MB |
| 100 | **12,096** | 8 ms | 12 ms | 76 ms | 0 | 100 % | 85 MB |
| 250 | **15,248** | 16 ms | 23 ms | 62 ms | 0 | 100 % | 91 MB |
| 500 | **13,336** | 34 ms | 51 ms | 165 ms | 0 | 100 % | 103 MB |
| 1,000 | **11,399** | 86 ms | 105 ms | 221 ms | 0 | 100 % | 126 MB |

## Questions

### How many requests per second can API Maker serve on 1 shared vCPU ?

On this 1 GB server, with the database on the same machine : 2,435 requests per second for a whole table of ten rows on MongoDB (PostgreSQL 3,787 · MySQL 4,623), 3,100 for one row by its id, and 12,140 when the answer is cached in Redis. A custom API in TypeScript which reads the table answers 1,909 requests per second when API Maker runs it itself (lean code), 1,389 when it runs in the sandbox of the account.

### How much memory does API Maker use ?

The API Maker process held 84 MB at rest and 111 MB at most under load on this server, in RAM. With the server short of memory, Linux moved up to 50 MB more of it to swap : memory API Maker holds but does not touch while it serves requests. The rest of the memory went to the databases (MongoDB, Redis, PostgreSQL or MySQL), the sandboxes which run the code of the account, and Linux itself.

### Do the two tokens slow the APIs down ?

API Maker checks both tokens (x-am-authorization and x-am-user-authorization) and the groups of the API user on every request. Get all with both tokens answered 2,439 requests per second on MongoDB (public : 2,435), 3,560 requests per second on PostgreSQL (public : 3,787), 4,126 requests per second on MySQL (public : 4,623). The checks show most where the database does no work : a cached get all answered 8,709 requests per second with both tokens against 11,054 public on MongoDB.

### What does a pre hook cost ?

A pre hook runs code of the account before the API ; a lean hook like this one runs in the server itself, with QuickJS. Get all with a row scoping pre hook answered 1,984 requests per second on MongoDB, against 2,439 for the same API without the hook. On 1 vCPU, the API, the hook and the database share the same core.

### Can I run these benchmarks myself ?

Yes : [How API Maker is benchmarked](/v4/docs/benchmarks/methodology.html) gives the dataset, the settings of every API and the exact autocannon commands.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "How many requests per second can API Maker serve on 1 shared vCPU ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "On this 1 GB server, with the database on the same machine : 2,435 requests per second for a whole table of ten rows on MongoDB (PostgreSQL 3,787 · MySQL 4,623), 3,100 for one row by its id, and 12,140 when the answer is cached in Redis. A custom API in TypeScript which reads the table answers 1,909 requests per second when API Maker runs it itself (lean code), 1,389 when it runs in the sandbox of the account."
      }
    },
    {
      "@type": "Question",
      "name": "How much memory does API Maker use ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "The API Maker process held 84 MB at rest and 111 MB at most under load on this server, in RAM. With the server short of memory, Linux moved up to 50 MB more of it to swap : memory API Maker holds but does not touch while it serves requests. The rest of the memory went to the databases (MongoDB, Redis, PostgreSQL or MySQL), the sandboxes which run the code of the account, and Linux itself."
      }
    },
    {
      "@type": "Question",
      "name": "Do the two tokens slow the APIs down ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "API Maker checks both tokens (x-am-authorization and x-am-user-authorization) and the groups of the API user on every request. Get all with both tokens answered 2,439 requests per second on MongoDB (public : 2,435), 3,560 requests per second on PostgreSQL (public : 3,787), 4,126 requests per second on MySQL (public : 4,623). The checks show most where the database does no work : a cached get all answered 8,709 requests per second with both tokens against 11,054 public on MongoDB."
      }
    },
    {
      "@type": "Question",
      "name": "What does a pre hook cost ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "A pre hook runs code of the account before the API ; a lean hook like this one runs in the server itself, with QuickJS. Get all with a row scoping pre hook answered 1,984 requests per second on MongoDB, against 2,439 for the same API without the hook. On 1 vCPU, the API, the hook and the database share the same core."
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
