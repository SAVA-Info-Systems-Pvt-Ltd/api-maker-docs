---
title: "API Maker WebSocket benchmark : 1 vCPU, 1 GB RAM (Linode shared CPU)"
description: "API Maker WebSockets on 1 shared vCPU, 1 GB (Linode) : 26,484 clients connected at once, 9 KB each, 2,602 new clients a second, with memory and outputs."
keywords: API Maker WebSocket benchmark, WebSocket connections, concurrent connections, 1 vCPU, 1 GB RAM, Linode shared CPU, memory per connection, notifications per second, can user connect code, emitEventWS, autocannon, real-time, Rust WebSocket server
---

<nav class="am-bench-switch" aria-label="WebSocket benchmark servers"><div class="am-bench-switch__row am-bench-switch__row--shared"><span class="am-bench-switch__group">Shared CPU</span><div class="am-bench-switch__items"><a class="am-bench-switch__item is-current" href="/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html" aria-current="page">1 vCPU<small>1 GB · 26k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html">2 vCPU<small>4 GB · 338k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html">4 vCPU<small>8 GB · 802k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html">8 vCPU<small>32 GB · 3.66M clients</small></a></div></div><div class="am-bench-switch__row am-bench-switch__row--dedicated"><span class="am-bench-switch__group">Dedicated CPU</span><div class="am-bench-switch__items"><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html">2 vCPU<small>4 GB · 338k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html">4 vCPU<small>8 GB · 796k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html">8 vCPU<small>16 GB · 1.73M clients</small></a></div></div><div class="am-bench-switch__row am-bench-switch__row--compare"><span class="am-bench-switch__group">Compare</span><div class="am-bench-switch__items"><a class="am-bench-switch__item am-bench-switch__item--all" href="/v4/docs/benchmarks/websockets/index.html">WebSockets<small>the answers</small></a><a class="am-bench-switch__item am-bench-switch__item--all" href="/v4/docs/benchmarks/websockets/summary.html">All results<small>every server side by side</small></a><a class="am-bench-switch__item am-bench-switch__item--all" href="/v4/docs/benchmarks/websockets/scaling.html">Scale to N users<small>one server or many</small></a></div></div></nav>

<div class="am-hero am-bench-hero">
    <div class="am-hero__eyebrow"><i></i> WebSocket benchmark · Linode (Akamai Cloud) · Shared CPU · 14 October 2026</div>
    <h1 class="am-hero__title">1 vCPU, 1 GB RAM : <span>26,484 WebSocket clients</span> connected at once.</h1>
    <p class="am-hero__lead">API Maker 4.0.0 on the smallest Linode server, a Nanode 1 GB (g6-nanode-1) : 1 shared vCPU and 1 GB of RAM at $5 a month, its MongoDB and Redis on the same machine. A second server opened WebSocket clients, each with both tokens and a subscription of its own, until the memory of the server was full, while autocannon made the calls which notify them : every run 60 seconds, the memory and CPU of every part sampled each second.</p>
    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Clients connected</span>
            <span class="am-bench-kpi__value">26,484</span>
            <span class="am-bench-kpi__sub">the memory was full : 149 MB left</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Memory per client</span>
            <span class="am-bench-kpi__value">8.6<small>KB</small></span>
            <span class="am-bench-kpi__sub">API Maker 3.3 · kernel 4.3 · Redis 1.0</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">New clients / second</span>
            <span class="am-bench-kpi__value">2,602</span>
            <span class="am-bench-kpi__sub">both tokens and a subscription · 5,302 without one</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Notification delivered in</span>
            <span class="am-bench-kpi__value">2.51<small>ms</small></span>
            <span class="am-bench-kpi__sub">p50 at 1,000 a second · p99 3.82 ms</span>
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
| API Maker | 4.0.0 : release build of api_maker_be_rust 423a34c with the new WebSocket core of 14 October 2026 (opt-level 3, fat LTO), installed by its installer (https://apimaker.dev/v4/install.sh), no reverse proxy |
| Settings | the defaults of the installer : one worker thread per vCPU, up to 1,048,576 open files for the service (`LimitNOFILE`), and the sandboxes kept running for the whole run (removeSandboxInactiveSinceMinutes 1440) |
| Network limits | as the installer sets them : 246,016 connections tracked by the firewall of Linux (`net.netfilter.nf_conntrack_max`), 16,384 waiting to be accepted (`net.core.somaxconn`). The memory of all its TCP connections together : raised by API Maker as the clients came, to 240 MB at the most (`net.ipv4.tcp_mem`, 25 % of the memory ; Linux gives 9 %) |
| Databases | MongoDB 8.0.10 (the MongoDB of API Maker, a replica set of one member, in Docker) · Redis 7.0.5 (the Redis of API Maker, in Docker) : on the same server. No other database runs |
| Sandboxes | TypeScript on Node.js 24.21.0 (an image of 404 MB built by API Maker), 2 sandboxes of the account (its sandbox count) |
| Load generator | Dedicated 8 GB (g6-dedicated-4) : AMD EPYC 7713 64-Core Processor, 4 dedicated vCPUs, Ubuntu 24.04.4 LTS. The WebSocket clients : am_ws_load, a program in Rust made for these benchmarks, a socket and a task per client, from 11 addresses of the load generator. The HTTP calls : Node.js 24.21.0, autocannon 8.0.0 |
| Network | A VLAN of the same data centre, round trip 0.47 ms (ping) |
| Date | 14 October 2026, 03:18 to 03:49 UTC |

</div>

Only what the run needs was running : API Maker and its two sandboxes, its MongoDB and its Redis. API Maker was restarted and the swap emptied before the run. How every number was taken : [How the WebSocket benchmarks are made](/v4/docs/benchmarks/websockets/methodology.html). Every server side by side : [All results](/v4/docs/benchmarks/websockets/summary.html). The APIs of this server : [1 vCPU · 1 GB, API benchmark](/v4/docs/benchmarks/linode-shared-1-vcpu-1gb.html).

## The data

- **The clients** connect to `ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>` : the token of an API user, and the token of a person, a row of the `customers` table of the [benchmark dataset](https://apimaker.dev/json/benchmark_dataset.json) (`https://apimaker.dev/json/benchmark_dataset.json`) made by a DB token generator. API Maker checks both.
- **A subscription** is one `REGISTER` for the custom WebSocket event `order-updates` with a condition of its own : `{ conditionType: 'RESPONSE', criteria: { recipientId: '<the number of the client>' } }`. It is the way [one notification reaches one person](/v4/docs/pages/web-socket-event-page.html).
- **A notification** for one person is 141 bytes ; a row of the dataset told to the clients of a table is 321 bytes.
- **The tables** are the ones of the [API benchmarks](/v4/docs/benchmarks/methodology.html#the-data), in MongoDB : ten rows of customers, ten columns each.

## Results at a glance

<figure class="am-bench-chart" aria-label="New clients per second">
    <figcaption class="am-bench-chart__head"><strong>New clients per second</strong></figcaption>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#connect-1-token">Connect : the token of the API user</a><small></small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:85.0%"></span><span class="am-bench-bar__value">5,905</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#connect-2-tokens">Connect : both tokens</a><small></small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:76.3%"></span><span class="am-bench-bar__value">5,302</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#subscribe">Connect with both tokens and subscribe</a><small></small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:37.5%"></span><span class="am-bench-bar__value">2,602</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#can-user-connect">Subscribe to an event with a can user connect code</a><small>the code ran in the server</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:30.2%"></span><span class="am-bench-bar__value">2,097</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#can-user-connect-database">Subscribe : the code reads the database</a><small>the code ran in the sandbox</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:13.8%"></span><span class="am-bench-bar__value">959</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#can-user-connect-sandbox">Subscribe : the code reads the clock</a><small>the code ran in the sandbox</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:28.2%"></span><span class="am-bench-bar__value">1,960</span></span></span></div>
    <p class="am-bench-chart__note">100 clients at a time connect, are let in and leave, for 60 seconds.</p>
</figure>

<figure class="am-bench-chart" aria-label="Notifications per second">
    <figcaption class="am-bench-chart__head"><strong>Notifications per second</strong></figcaption>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#one-person">A notification for one person</a><small>5,285 calls / second</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:6.1%"></span><span class="am-bench-bar__value">5,216</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#broadcast">A broadcast</a><small>73 calls / second</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:85.0%"></span><span class="am-bench-bar__value">72,245</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#insert">Rows inserted in a table</a><small>416 calls / second</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:47.6%"></span><span class="am-bench-bar__value">40,498</span></span></span></div>
    <p class="am-bench-chart__note">As many calls as the server takes : what the clients received each second.</p>
</figure>

## How many clients fit { #capacity }

Clients connect 1,000 a second, level after level, each with both tokens and a subscription of its own ; at each level they wait 30 seconds while the server is sampled (the level the run stops at, 60). The run stopped adding clients at **26,484** : the memory of the server was full. 139 MB of its 961 MB were still counted as available, and Linux had moved 77 MB to the swap since the clients began to connect, to make that room : 62 MB were left (the run stops when what is available, less what Linux moved to the swap since the clients began to connect, is under 5 % of the memory of the server).

<div class="am-diagram">
<svg viewBox="0 0 760 230" role="img" aria-label="The run of this server, second after second : the WebSocket clients connected, up to 26,484, and the memory the server used, up to 836 MB of 961 MB.">
<title>Clients connected and memory used during the run</title>
<path d="M52 200.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="203" text-anchor="end" class="am-d__x am-d__c--blue">0</text><text x="714" y="203" class="am-d__x am-d__c--green">0 MB</text><path d="M52 154.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="157" text-anchor="end" class="am-d__x am-d__c--blue">6.6k</text><text x="714" y="157" class="am-d__x am-d__c--green">240 MB</text><path d="M52 108.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="111" text-anchor="end" class="am-d__x am-d__c--blue">13k</text><text x="714" y="111" class="am-d__x am-d__c--green">481 MB</text><path d="M52 62.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="65" text-anchor="end" class="am-d__x am-d__c--blue">20k</text><text x="714" y="65" class="am-d__x am-d__c--green">721 MB</text><path d="M52 16.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="19" text-anchor="end" class="am-d__x am-d__c--blue">26k</text><text x="714" y="19" class="am-d__x am-d__c--green">961 MB</text>
<polyline points="52.0,84.9 54.1,85.5 56.2,84.9 58.3,85.7 60.5,84.9 62.6,84.7 64.7,75.9 66.8,73.6 68.9,73.6 71.0,73.6 73.2,73.8 75.3,73.6 77.4,73.8 79.5,73.8 81.6,73.4 83.7,73.4 85.9,73.4 88.0,73.4 90.1,73.4 92.2,72.1 94.3,71.7 96.4,70.4 98.6,69.0 100.7,68.3 102.8,67.3 104.9,67.3 107.0,67.1 109.1,68.7 111.3,68.5 113.4,68.5 115.5,68.5 117.6,68.5 119.7,68.3 121.8,68.3 123.9,68.3 126.1,68.7 128.2,69.2 130.3,69.2 132.4,69.0 134.5,69.0 136.6,69.6 138.8,69.6 140.9,70.2 143.0,70.2 145.1,70.0 147.2,70.2 149.3,70.0 151.5,71.7 153.6,72.1 155.7,72.1 157.8,72.5 159.9,72.9 162.0,72.7 164.2,72.7 166.3,72.9 168.4,72.7 170.5,73.1 172.6,73.2 174.7,73.6 176.9,73.2 179.0,74.2 181.1,74.6 183.2,74.6 185.3,74.6 187.4,74.8 189.5,74.6 191.7,74.4 193.8,74.4 195.9,74.2 198.0,65.4 200.1,60.4 202.2,60.6 204.4,60.6 206.5,60.8 208.6,58.9 210.7,57.2 212.8,57.4 214.9,57.2 217.1,56.6 219.2,57.4 221.3,57.0 223.4,57.9 225.5,58.9 227.6,58.5 229.8,58.7 231.9,58.1 234.0,58.3 236.1,57.7 238.2,57.5 240.3,57.7 242.5,58.3 244.6,59.5 246.7,59.5 248.8,59.5 250.9,58.1 253.0,57.2 255.1,57.2 257.3,57.2 259.4,57.2 261.5,57.9 263.6,59.5 265.7,59.5 267.8,59.7 270.0,59.7 272.1,60.0 274.2,60.0 276.3,60.0 278.4,63.3 280.5,63.3 282.7,63.3 284.8,62.5 286.9,63.5 289.0,61.8 291.1,61.8 293.2,61.4 295.4,61.2 297.5,61.2 299.6,60.6 301.7,61.0 303.8,61.0 305.9,59.7 308.1,59.7 310.2,60.0 312.3,60.0 314.4,60.0 316.5,60.0 318.6,60.0 320.7,59.8 322.9,59.5 325.0,59.8 327.1,59.8 329.2,59.7 331.3,59.8 333.4,59.8 335.6,59.8 337.7,59.7 339.8,59.7 341.9,59.7 344.0,59.5 346.1,59.8 348.3,59.5 350.4,59.5 352.5,59.7 354.6,59.7 356.7,59.1 358.8,59.3 361.0,59.1 363.1,59.5 365.2,59.1 367.3,59.1 369.4,59.3 371.5,59.3 373.7,59.3 375.8,59.1 377.9,59.1 380.0,60.6 382.1,60.6 384.2,60.6 386.3,60.4 388.5,60.6 390.6,60.6 392.7,60.6 394.8,60.8 396.9,60.8 399.0,61.0 401.2,61.0 403.3,61.2 405.4,61.2 407.5,61.0 409.6,59.5 411.7,58.7 413.9,56.6 416.0,57.5 418.1,57.4 420.2,57.2 422.3,59.3 424.4,59.3 426.6,59.1 428.7,58.3 430.8,57.7 432.9,58.3 435.0,58.9 437.1,58.9 439.3,58.9 441.4,57.9 443.5,57.7 445.6,58.1 447.7,59.3 449.8,59.3 451.9,57.4 454.1,58.7 456.2,60.0 458.3,60.2 460.4,60.2 462.5,60.4 464.6,61.2 466.8,58.3 468.9,58.3 471.0,58.3 473.1,58.3 475.2,58.3 477.3,58.3 479.5,58.3 481.6,59.8 483.7,59.5 485.8,59.5 487.9,59.5 490.0,60.2 492.2,60.2 494.3,60.2 496.4,60.2 498.5,60.2 500.6,60.2 502.7,55.8 504.9,55.8 507.0,55.6 509.1,55.6 511.2,55.4 513.3,55.4 515.4,55.3 517.5,49.9 519.7,50.1 521.8,50.1 523.9,49.9 526.0,49.7 528.1,46.6 530.2,45.7 532.4,45.9 534.5,45.7 536.6,45.7 538.7,45.9 540.8,45.7 542.9,42.4 545.1,43.8 547.2,43.8 549.3,43.4 551.4,43.4 553.5,44.7 555.6,44.7 557.8,44.7 559.9,44.7 562.0,46.1 564.1,41.5 566.2,42.6 568.3,42.6 570.5,42.6 572.6,42.8 574.7,42.8 576.8,42.8 578.9,42.8 581.0,44.1 583.1,45.5 585.3,45.9 587.4,46.8 589.5,46.6 591.6,46.4 593.7,45.5 595.8,45.5 598.0,44.9 600.1,44.7 602.2,44.7 604.3,45.7 606.4,45.9 608.5,46.1 610.7,45.9 612.8,45.1 614.9,45.1 617.0,45.1 619.1,45.5 621.2,45.5 623.4,42.6 625.5,40.3 627.6,39.9 629.7,40.9 631.8,40.7 633.9,41.1 636.1,40.7 638.2,40.7 640.3,40.7 642.4,40.7 644.5,40.7 646.6,40.7 648.7,40.7 650.9,45.3 653.0,46.6 655.1,46.6 657.2,46.6 659.3,46.6 661.4,46.6 663.6,47.2 665.7,47.6 667.8,76.7 669.9,76.5 672.0,76.7 674.1,75.9 676.3,75.9 678.4,76.3 680.5,75.0 682.6,73.4 684.7,73.4 686.8,73.4 689.0,73.4 691.1,73.6 693.2,78.0 695.3,78.6 697.4,78.6 699.5,78.6 701.7,78.6 703.8,78.6 705.9,78.6 708.0,78.6" class="am-d__wire am-d__wire--ok" stroke-width="1.6"/>
<polyline points="52.0,200.0 54.1,200.0 56.2,200.0 58.3,200.0 60.5,200.0 62.6,200.0 64.7,200.0 66.8,200.0 68.9,200.0 71.0,200.0 73.2,200.0 75.3,200.0 77.4,200.0 79.5,200.0 81.6,200.0 83.7,200.0 85.9,200.0 88.0,200.0 90.1,200.0 92.2,200.0 94.3,200.0 96.4,200.0 98.6,200.0 100.7,200.0 102.8,200.0 104.9,200.0 107.0,200.0 109.1,200.0 111.3,200.0 113.4,200.0 115.5,200.0 117.6,200.0 119.7,200.0 121.8,200.0 123.9,200.0 126.1,200.0 128.2,200.0 130.3,200.0 132.4,200.0 134.5,200.0 136.6,200.0 138.8,200.0 140.9,200.0 143.0,200.0 145.1,200.0 147.2,200.0 149.3,200.0 151.5,200.0 153.6,200.0 155.7,200.0 157.8,200.0 159.9,200.0 162.0,200.0 164.2,200.0 166.3,200.0 168.4,200.0 170.5,200.0 172.6,200.0 174.7,200.0 176.9,200.0 179.0,200.0 181.1,200.0 183.2,200.0 185.3,200.0 187.4,200.0 189.5,200.0 191.7,200.0 193.8,200.0 195.9,200.0 198.0,200.0 200.1,200.0 202.2,200.0 204.4,200.0 206.5,200.0 208.6,200.0 210.7,200.0 212.8,200.0 214.9,200.0 217.1,200.0 219.2,200.0 221.3,200.0 223.4,200.0 225.5,200.0 227.6,200.0 229.8,200.0 231.9,200.0 234.0,200.0 236.1,200.0 238.2,200.0 240.3,200.0 242.5,200.0 244.6,200.0 246.7,200.0 248.8,200.0 250.9,174.4 253.0,165.3 255.1,165.3 257.3,165.3 259.4,165.3 261.5,165.3 263.6,165.3 265.7,165.3 267.8,165.3 270.0,165.3 272.1,165.3 274.2,165.3 276.3,165.3 278.4,165.3 280.5,165.3 282.7,165.3 284.8,165.3 286.9,165.3 289.0,165.3 291.1,165.3 293.2,165.3 295.4,165.3 297.5,165.3 299.6,165.3 301.7,165.3 303.8,165.3 305.9,165.3 308.1,165.3 310.2,165.3 312.3,165.3 314.4,165.3 316.5,165.3 318.6,165.3 320.7,159.3 322.9,158.3 325.0,158.3 327.1,158.3 329.2,158.3 331.3,158.3 333.4,158.3 335.6,158.3 337.7,158.3 339.8,158.3 341.9,158.3 344.0,158.3 346.1,158.3 348.3,158.3 350.4,158.3 352.5,158.3 354.6,158.3 356.7,158.3 358.8,158.3 361.0,158.3 363.1,158.3 365.2,158.3 367.3,158.3 369.4,158.3 371.5,158.3 373.7,158.3 375.8,158.3 377.9,158.3 380.0,164.6 382.1,164.6 384.2,164.6 386.3,164.6 388.5,164.6 390.6,164.6 392.7,164.6 394.8,164.6 396.9,164.6 399.0,164.6 401.2,164.6 403.3,164.6 405.4,164.6 407.5,164.6 409.6,164.6 411.7,164.6 413.9,164.6 416.0,164.6 418.1,164.6 420.2,164.6 422.3,164.6 424.4,164.6 426.6,164.6 428.7,164.6 430.8,164.6 432.9,164.6 435.0,164.6 437.1,164.6 439.3,165.3 441.4,147.9 443.5,147.9 445.6,147.9 447.7,147.9 449.8,147.9 451.9,147.9 454.1,147.9 456.2,147.9 458.3,147.9 460.4,147.9 462.5,147.9 464.6,147.9 466.8,147.9 468.9,147.9 471.0,147.9 473.1,147.9 475.2,147.9 477.3,147.9 479.5,147.9 481.6,147.9 483.7,147.9 485.8,147.9 487.9,147.9 490.0,130.5 492.2,130.5 494.3,130.5 496.4,130.5 498.5,130.5 500.6,130.5 502.7,100.4 504.9,95.8 507.0,95.8 509.1,95.8 511.2,95.8 513.3,95.8 515.4,80.3 517.5,61.0 519.7,61.0 521.8,61.0 523.9,61.0 526.0,61.0 528.1,56.7 530.2,26.3 532.4,26.3 534.5,26.3 536.6,26.3 538.7,26.3 540.8,26.3 542.9,16.0 545.1,16.0 547.2,16.0 549.3,16.0 551.4,16.0 553.5,16.0 555.6,16.0 557.8,16.0 559.9,16.0 562.0,16.0 564.1,16.0 566.2,16.0 568.3,16.0 570.5,16.0 572.6,16.0 574.7,16.0 576.8,16.0 578.9,16.0 581.0,16.0 583.1,16.0 585.3,16.0 587.4,16.0 589.5,16.0 591.6,16.0 593.7,16.0 595.8,16.0 598.0,16.0 600.1,16.0 602.2,16.0 604.3,16.0 606.4,16.0 608.5,16.0 610.7,16.0 612.8,16.0 614.9,16.0 617.0,16.0 619.1,16.0 621.2,16.0 623.4,16.0 625.5,16.0 627.6,16.0 629.7,16.0 631.8,16.0 633.9,16.0 636.1,16.0 638.2,16.0 640.3,16.0 642.4,16.0 644.5,16.0 646.6,16.0 648.7,16.0 650.9,62.0 653.0,62.0 655.1,62.0 657.2,62.0 659.3,62.0 661.4,62.0 663.6,62.0 665.7,62.0 667.8,182.7 669.9,62.0 672.0,62.0 674.1,62.0 676.3,62.0 678.4,62.0 680.5,62.0 682.6,62.0 684.7,62.0 686.8,62.0 689.0,62.0 691.1,62.0 693.2,62.0 695.3,62.0 697.4,62.0 699.5,62.0 701.7,62.0 703.8,62.0 705.9,62.0 708.0,62.0" class="am-d__wire am-d__wire--req" stroke-width="1.8"/>
<text x="52.0" y="218" text-anchor="middle" class="am-d__x">0 min</text><text x="157.8" y="218" text-anchor="middle" class="am-d__x">5 min</text><text x="263.6" y="218" text-anchor="middle" class="am-d__x">10 min</text><text x="369.4" y="218" text-anchor="middle" class="am-d__x">15 min</text><text x="475.2" y="218" text-anchor="middle" class="am-d__x">20 min</text><text x="581.0" y="218" text-anchor="middle" class="am-d__x">25 min</text><text x="686.8" y="218" text-anchor="middle" class="am-d__x">30 min</text>
<text x="52" y="11" class="am-d__tag am-d__c--blue">clients connected</text>
<text x="708" y="11" text-anchor="end" class="am-d__tag am-d__c--green">memory used, of 961 MB</text>
</svg>
</div>

<div class="am-bench-stack-legend"><span><i class="am-bench-stack__seg--am"></i>API Maker</span><span><i class="am-bench-stack__seg--mongo"></i>MongoDB of API Maker</span><span><i class="am-bench-stack__seg--redis"></i>Redis</span><span><i class="am-bench-stack__seg--sandbox"></i>Sandboxes</span><span><i class="am-bench-stack__seg--os"></i>Linux : its sockets, Docker, the rest</span><span><i class="am-bench-stack__seg--free"></i>Available</span></div>

<div class="am-bench-mem"><span class="am-bench-mem__name">No client</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">at rest</span><div class="am-bench-stack" role="img" aria-label="No client : 600 MB of 961 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:10.7%" title="API Maker : 103 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:14.5%" title="MongoDB of API Maker : 139 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.3%" title="Redis : 3 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:5.3%" title="Sandboxes : 51 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:31.6%" title="Linux : its sockets, Docker, the rest : 304 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">5,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="5,000 clients : 746 MB of 961 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:11.6%" title="API Maker : 112 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:15.0%" title="MongoDB of API Maker : 145 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:1.2%" title="Redis : 12 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:15.2%" title="Sandboxes : 146 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:34.5%" title="Linux : its sockets, Docker, the rest : 332 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">7,500 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="7,500 clients : 739 MB of 961 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:10.7%" title="API Maker : 103 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:14.6%" title="MongoDB of API Maker : 141 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:1.1%" title="Redis : 10 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:15.0%" title="Sandboxes : 145 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:35.4%" title="Linux : its sockets, Docker, the rest : 340 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">10,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="10,000 clients : 730 MB of 961 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:9.4%" title="API Maker : 91 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:13.0%" title="MongoDB of API Maker : 125 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:1.4%" title="Redis : 13 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:15.0%" title="Sandboxes : 145 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:37.1%" title="Linux : its sockets, Docker, the rest : 356 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">15,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="15,000 clients : 755 MB of 961 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:11.0%" title="API Maker : 105 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:12.9%" title="MongoDB of API Maker : 124 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:1.9%" title="Redis : 18 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:14.9%" title="Sandboxes : 144 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:37.9%" title="Linux : its sockets, Docker, the rest : 364 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">20,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="20,000 clients : 784 MB of 961 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:11.1%" title="API Maker : 106 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:12.5%" title="MongoDB of API Maker : 120 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:2.5%" title="Redis : 24 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:14.6%" title="Sandboxes : 140 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:41.0%" title="Linux : its sockets, Docker, the rest : 394 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">25,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="25,000 clients : 806 MB of 961 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:12.3%" title="API Maker : 118 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:11.9%" title="MongoDB of API Maker : 114 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:2.9%" title="Redis : 28 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:14.8%" title="Sandboxes : 142 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:42.0%" title="Linux : its sockets, Docker, the rest : 404 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">26,484 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="26,484 clients : 813 MB of 961 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:13.1%" title="API Maker : 126 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:11.5%" title="MongoDB of API Maker : 110 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:3.1%" title="Redis : 30 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:14.9%" title="Sandboxes : 143 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:42.0%" title="Linux : its sockets, Docker, the rest : 404 MB"></span></div></div></div>

| Clients | API Maker | Redis | Kernel | MongoDB | Sandboxes | Server, used | Available | Swap | CPU busy |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| None (at rest) | 103 | 1 | 88 | 139 | 51 | **600** | 362 | 0 | 3.1 % |
| **5,000** | 112 | 7 | 124 | 145 | 146 | **746** | 216 | 50 | 2.6 % |
| **7,500** | 103 | 9 | 122 | 141 | 145 | **739** | 223 | 102 | 1.8 % |
| **10,000** | 91 | 12 | 131 | 125 | 145 | **730** | 231 | 120 | 2.0 % |
| **15,000** | 105 | 16 | 152 | 124 | 144 | **755** | 207 | 124 | 2.2 % |
| **20,000** | 106 | 22 | 174 | 120 | 140 | **784** | 178 | 155 | 2.7 % |
| **25,000** | 118 | 27 | 194 | 114 | 142 | **806** | 156 | 168 | 2.5 % |
| **26,484** | 126 | 28 | 200 | 110 | 143 | **813** | 149 | 176 | 2.5 % |

Memory in MB. API Maker is the resident memory of its process ; Redis is the memory of its data (`used_memory`) ; the kernel of Linux keeps every socket and every tracked connection in its slab ; a container is counted the way `docker stats` counts it. CPU busy is the whole server while the clients wait : the server pings every client once a minute, and each answers.

### Memory when the server is full { #memory-at-full }

With **26,484 clients** connected and waiting, of the 961 MB of the server :

| Part | At rest, no client | 26,484 clients | More |
|---|--:|--:|--:|
| **API Maker** (process) | 103 MB | **126 MB** | + 23 MB |
| Redis (container) | 3 MB | **30 MB** | + 27 MB |
| Linux kernel : sockets, tracked connections (slab) | 88 MB | **200 MB** | + 112 MB |
| MongoDB of API Maker (container) | 139 MB | **110 MB** | − 29 MB |
| Sandboxes (2 containers) | 51 MB | **143 MB** | + 93 MB |
| **Whole server**, used | 600 MB | **813 MB** | + 213 MB |
| Available | 362 MB | **149 MB** | |
| Swap used | 0 MB | **176 MB** | |
| Open files of API Maker | 27 | **26,510** | |
| Keys of Redis · channels it listens on | 13 · 5 | **52,984 · 26,489** | |

MongoDB and the sandboxes grew during the runs before this one (the inserts, the code of the events), not with the clients.

### What a client costs { #per-client }

Between 10,000 and 26,484 clients (5 levels), each client more cost the server **8.6 KB** :

| Where | Per client | What it is |
|---|--:|---|
| **API Maker** | **3.3 KB** | The client itself : its socket and the one task which reads it, its tokens and what they said, its subscription and the channel it is told on. |
| Linux kernel | 4.3 KB | The TCP socket, and the entry of the connection in the table of the firewall (Docker makes Linux track every connection). |
| Redis | 1.0 KB | The subscription : its key, its place in the list of its condition, and the channel API Maker listens on. |
| **In all** | **8.6 KB** | 121,927 clients per GB of memory. |

Measured over every level from the first after the second subscriptions were taken back : what Linux moved of API Maker to the swap is counted with it. The memory the whole server had available went down by 5.2 KB per client : MongoDB, the sandboxes and the cache of files give some back while the clients take theirs.

## One more subscription, and a broadcast to everybody { #everyone }

With 7,500 clients connected, every client sent a second `REGISTER`, for an event without a condition (`announcements`), 1,000 of them a second : 7,500 were taken in 7.5 s. They waited 30 seconds with two subscriptions each, were told 3 broadcasts, one call of the emit event WS API each, and took the subscription back with `UNREGISTER`.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--amber">
        <span class="am-bench-kpi__label">One subscription more</span>
        <span class="am-bench-kpi__value">0.7<small>KB</small></span>
        <span class="am-bench-kpi__sub">per client : API Maker -0.0 KB · Redis 0.7 KB</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">A broadcast to 7.5k clients</span>
        <span class="am-bench-kpi__value">0.16<small>s</small></span>
        <span class="am-bench-kpi__sub">until the last client read it</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Half of them told after</span>
        <span class="am-bench-kpi__value">92.1<small>ms</small></span>
        <span class="am-bench-kpi__sub">the first after 28.4 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--purple">
        <span class="am-bench-kpi__label">Clients told / second</span>
        <span class="am-bench-kpi__value">46,688</span>
        <span class="am-bench-kpi__sub">one call, every client</span>
    </div>
</div>

| Broadcast | Clients told | The call answered after | The first client | Half of them | 99 % of them | The last one | Clients told a second |
|---|--:|--:|--:|--:|--:|--:|--:|
| 1 | 7,500 of 7,500 | 0.18 s | 49.6 ms | 110 ms | 178 ms | **179 ms** | 41,822 |
| 2 | 7,500 of 7,500 | 0.17 s | 26.3 ms | 92.5 ms | 163 ms | **164 ms** | 45,670 |
| 3 | 7,500 of 7,500 | 0.16 s | 28.4 ms | 92.1 ms | 159 ms | **161 ms** | 46,688 |

One call of the emit event WS API tells every client : API Maker asks Redis for the clients of the event, publishes the notification for each of them, and the server which holds a client sends it. The times are counted from the moment the call is written to the moment a client reads its notification.

| Memory, 7,500 clients | One subscription each | Two subscriptions each | A subscription more, per client |
|---|--:|--:|--:|
| API Maker | 103 MB | 95 MB | -0.0 KB |
| Redis (its data) | 9 MB | 14 MB | 0.7 KB |
| Keys of Redis · channels | 15,016 · 7,505 | 22,517 · 15,005 | |
| **Whole server**, less available | | | **0.7 KB** |

## New clients per second { #connect }

How many clients a second the server lets in : 100 clients at a time connect, are let in and leave, one after the other, for 60 seconds (after 5 seconds which are not counted). It is what a server faces when its clients all come back, after a deployment or a network cut. The times are counted from the start of the TCP connection.

### Connect : the token of the API user { #connect-1-token }

A client connects with `x-am-authorization` alone, is told `CONNECTED`, and leaves. API Maker checks the token of the API user and finds its groups : what every WebSocket client costs before it asks for anything.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">5,905</span>
        <span class="am-bench-kpi__sub">354,665 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">9.42<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 9.42 ms · TCP 0.36 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">16.8<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 32.4 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.9 vCPU</b> · whole server busy <b>100 %</b> · load generator busy <b>66 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Connect : the token of the API user · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>"
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, leave

┌─────────────┬─────────┬──────────┬──────────┬──────────┬─────────┬─────────┬──────────┐
│ Stat        │ 2.5%    │ 50%      │ 97.5%    │ 99%      │ Avg     │ Stdev   │ Max      │
├─────────────┼─────────┼──────────┼──────────┼──────────┼─────────┼─────────┼──────────┤
│ TCP connect │ 0.27 ms │ 0.36 ms  │ 0.91 ms  │ 1.21 ms  │ 0.43 ms │ 0.22 ms │ 8.5 ms   │
├─────────────┼─────────┼──────────┼──────────┼──────────┼─────────┼─────────┼──────────┤
│ CONNECTED   │ 4.94 ms │ 9.42 ms  │ 14.37 ms │ 16.78 ms │ 9.51 ms │ 2.38 ms │ 32.42 ms │
├─────────────┼─────────┼──────────┼──────────┼──────────┼─────────┼─────────┼──────────┤
│ Left        │ 10.9 ms │ 16.83 ms │ 23.87 ms │ 27.47 ms │ 16.9 ms │ 3.32 ms │ 48.51 ms │
└─────────────┴─────────┴──────────┴──────────┴──────────┴─────────┴─────────┴──────────┘
┌─────────────┬───────┬───────┬───────┬───────┬─────────┬────────┬───────┐
│ Stat        │ 1%    │ 2.5%  │ 50%   │ 97.5% │ Avg     │ Stdev  │ Min   │
├─────────────┼───────┼───────┼───────┼───────┼─────────┼────────┼───────┤
│ Clients/Sec │ 4,018 │ 4,931 │ 5,930 │ 6,672 │ 5,911.1 │ 408.05 │ 4,018 │
└─────────────┴───────┴───────┴───────┴───────┴─────────┴────────┴───────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

355k clients let in in 60.06s, 0 refused or lost
```

</div>

### Connect : both tokens { #connect-2-tokens }

A client connects with `x-am-authorization` and `x-am-user-authorization`, is told `CONNECTED`, and leaves. Both tokens are checked : the one of the API user, and the one of a person, made by the DB token generator of the account.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">5,302</span>
        <span class="am-bench-kpi__sub">318,458 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">10.5<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 10.5 ms · TCP 0.37 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">17.7<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 39.5 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.9 vCPU</b> · whole server busy <b>100 %</b> · load generator busy <b>56 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Connect : both tokens · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, leave

┌─────────────┬──────────┬──────────┬─────────┬──────────┬──────────┬─────────┬──────────┐
│ Stat        │ 2.5%     │ 50%      │ 97.5%   │ 99%      │ Avg      │ Stdev   │ Max      │
├─────────────┼──────────┼──────────┼─────────┼──────────┼──────────┼─────────┼──────────┤
│ TCP connect │ 0.27 ms  │ 0.37 ms  │ 0.97 ms │ 1.23 ms  │ 0.44 ms  │ 0.21 ms │ 5.34 ms  │
├─────────────┼──────────┼──────────┼─────────┼──────────┼──────────┼─────────┼──────────┤
│ CONNECTED   │ 5.22 ms  │ 10.49 ms │ 16 ms   │ 17.71 ms │ 10.56 ms │ 2.6 ms  │ 39.55 ms │
├─────────────┼──────────┼──────────┼─────────┼──────────┼──────────┼─────────┼──────────┤
│ Left        │ 12.06 ms │ 18.77 ms │ 26.1 ms │ 29.02 ms │ 18.82 ms │ 3.43 ms │ 50.37 ms │
└─────────────┴──────────┴──────────┴─────────┴──────────┴──────────┴─────────┴──────────┘
┌─────────────┬───────┬───────┬───────┬───────┬─────────┬────────┬───────┐
│ Stat        │ 1%    │ 2.5%  │ 50%   │ 97.5% │ Avg     │ Stdev  │ Min   │
├─────────────┼───────┼───────┼───────┼───────┼─────────┼────────┼───────┤
│ Clients/Sec │ 4,092 │ 4,682 │ 5,315 │ 5,751 │ 5,307.6 │ 292.19 │ 4,092 │
└─────────────┴───────┴───────┴───────┴───────┴─────────┴────────┴───────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

318k clients let in in 60.06s, 0 refused or lost
```

</div>

### Connect with both tokens and subscribe { #subscribe }

The whole of what an application does : connect with both tokens, `CONNECTED`, one `REGISTER` for a custom WebSocket event with a condition of its own (`recipientId` : its user id), the answer, then leave. API Maker checks the groups and the auth provider of the event, keeps the subscription in Redis and listens on its channel ; when the client leaves, all of it is taken back.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">2,602</span>
        <span class="am-bench-kpi__sub">156,295 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">33.2<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 8.00 ms · TCP 0.34 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">47.5<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 65.7 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.7 vCPU</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>100 %</b> · load generator busy <b>33 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Connect with both tokens and subscribe · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>" --register 'order-updates'
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, REGISTER, leave

┌─────────────┬──────────┬──────────┬──────────┬──────────┬──────────┬─────────┬──────────┐
│ Stat        │ 2.5%     │ 50%      │ 97.5%    │ 99%      │ Avg      │ Stdev   │ Max      │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ TCP connect │ 0.27 ms  │ 0.34 ms  │ 0.66 ms  │ 0.77 ms  │ 0.37 ms  │ 0.12 ms │ 4.08 ms  │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ CONNECTED   │ 3.86 ms  │ 8 ms     │ 14.14 ms │ 15.9 ms  │ 8.26 ms  │ 2.58 ms │ 27.74 ms │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ REGISTER    │ 23.02 ms │ 33.22 ms │ 44.22 ms │ 47.49 ms │ 33.27 ms │ 5.18 ms │ 65.66 ms │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ Left        │ 27.95 ms │ 38.27 ms │ 49.89 ms │ 53.54 ms │ 38.39 ms │ 5.29 ms │ 71.55 ms │
└─────────────┴──────────┴──────────┴──────────┴──────────┴──────────┴─────────┴──────────┘
┌─────────────┬───────┬───────┬───────┬───────┬─────────┬────────┬───────┐
│ Stat        │ 1%    │ 2.5%  │ 50%   │ 97.5% │ Avg     │ Stdev  │ Min   │
├─────────────┼───────┼───────┼───────┼───────┼─────────┼────────┼───────┤
│ Clients/Sec │ 2,086 │ 2,400 │ 2,625 │ 2,763 │ 2,604.9 │ 110.13 │ 2,086 │
└─────────────┴───────┴───────┴───────┴───────┴─────────┴────────┴───────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

156k clients let in in 60.06s, 0 refused or lost
```

</div>

### Subscribe to an event with a can user connect code { #can-user-connect }

The same, on an event whose *can user connect code* decides who may subscribe : it reads the person of `x-am-user-authorization` from `g.req.auth`. The code ran in the server itself (lean code, QuickJS).

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">2,097</span>
        <span class="am-bench-kpi__sub">125,939 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">41.7<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 9.86 ms · TCP 0.35 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">57.8<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 78.8 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.7 vCPU</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>100 %</b> · load generator busy <b>27 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Subscribe to an event with a can user connect code · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>" --register 'checked-token'
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, REGISTER, leave

┌─────────────┬──────────┬──────────┬──────────┬──────────┬──────────┬─────────┬──────────┐
│ Stat        │ 2.5%     │ 50%      │ 97.5%    │ 99%      │ Avg      │ Stdev   │ Max      │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ TCP connect │ 0.27 ms  │ 0.35 ms  │ 0.7 ms   │ 0.84 ms  │ 0.39 ms  │ 0.16 ms │ 8.18 ms  │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ CONNECTED   │ 4.36 ms  │ 9.86 ms  │ 17.63 ms │ 20.43 ms │ 10.1 ms  │ 3.35 ms │ 42.11 ms │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ REGISTER    │ 29.01 ms │ 41.73 ms │ 54.37 ms │ 57.76 ms │ 41.72 ms │ 6.21 ms │ 78.78 ms │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ Left        │ 35.01 ms │ 47.49 ms │ 61.06 ms │ 64.96 ms │ 47.65 ms │ 6.42 ms │ 88.58 ms │
└─────────────┴──────────┴──────────┴──────────┴──────────┴──────────┴─────────┴──────────┘
┌─────────────┬───────┬───────┬───────┬───────┬─────────┬───────┬───────┐
│ Stat        │ 1%    │ 2.5%  │ 50%   │ 97.5% │ Avg     │ Stdev │ Min   │
├─────────────┼───────┼───────┼───────┼───────┼─────────┼───────┼───────┤
│ Clients/Sec │ 1,794 │ 1,850 │ 2,101 │ 2,220 │ 2,099.0 │ 86.01 │ 1,794 │
└─────────────┴───────┴───────┴───────┴───────┴─────────┴───────┴───────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

126k clients let in in 60.06s, 0 refused or lost
```

</div>

### Subscribe : the code reads the database { #can-user-connect-database }

The same, with a can user connect code which also reads the person from the database (`g.sys.db.getAll` with a `find`) before it answers : one read of MongoDB for every subscription. The code ran in a sandbox of the account.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">959</span>
        <span class="am-bench-kpi__sub">57,569 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">93.8<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 14.0 ms · TCP 0.35 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">144<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 194 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.3 vCPU</b> · Redis <b>0.1 vCPU</b> · MongoDB <b>0.2 vCPU</b> · sandboxes <b>0.3 vCPU</b> · whole server busy <b>100 %</b> · load generator busy <b>13 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Subscribe : the code reads the database · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>" --register 'checked-database'
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, REGISTER, leave

┌─────────────┬──────────┬───────────┬───────────┬───────────┬──────────┬──────────┬───────────┐
│ Stat        │ 2.5%     │ 50%       │ 97.5%     │ 99%       │ Avg      │ Stdev    │ Max       │
├─────────────┼──────────┼───────────┼───────────┼───────────┼──────────┼──────────┼───────────┤
│ TCP connect │ 0.27 ms  │ 0.35 ms   │ 0.62 ms   │ 0.7 ms    │ 0.38 ms  │ 0.1 ms   │ 4.28 ms   │
├─────────────┼──────────┼───────────┼───────────┼───────────┼──────────┼──────────┼───────────┤
│ CONNECTED   │ 6.48 ms  │ 14.03 ms  │ 24.3 ms   │ 27.14 ms  │ 14.41 ms │ 4.67 ms  │ 83.14 ms  │
├─────────────┼──────────┼───────────┼───────────┼───────────┼──────────┼──────────┼───────────┤
│ REGISTER    │ 65.5 ms  │ 93.82 ms  │ 128.06 ms │ 143.87 ms │ 94.41 ms │ 15.51 ms │ 194.43 ms │
├─────────────┼──────────┼───────────┼───────────┼───────────┼──────────┼──────────┼───────────┤
│ Left        │ 74.62 ms │ 103.74 ms │ 139.39 ms │ 157.18 ms │ 104.3 ms │ 16.16 ms │ 224.38 ms │
└─────────────┴──────────┴───────────┴───────────┴───────────┴──────────┴──────────┴───────────┘
┌─────────────┬─────┬──────┬─────┬───────┬───────┬───────┬─────┐
│ Stat        │ 1%  │ 2.5% │ 50% │ 97.5% │ Avg   │ Stdev │ Min │
├─────────────┼─────┼──────┼─────┼───────┼───────┼───────┼─────┤
│ Clients/Sec │ 632 │ 727  │ 970 │ 1,026 │ 959.5 │ 65.68 │ 632 │
└─────────────┴─────┴──────┴─────┴───────┴───────┴───────┴─────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

58k clients let in in 60.06s, 0 refused or lost
```

</div>

### Subscribe : the code reads the clock { #can-user-connect-sandbox }

The same, with a can user connect code which reads the time of the machine (`Date.now()`) : code which is not lean, so API Maker runs it in a sandbox of the account. The code ran in a sandbox of the account.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">1,960</span>
        <span class="am-bench-kpi__sub">117,720 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">45.5<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 8.11 ms · TCP 0.35 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">65.1<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 88.3 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.6 vCPU</b> · Redis <b>0.1 vCPU</b> · sandboxes <b>0.1 vCPU</b> · whole server busy <b>100 %</b> · load generator busy <b>32 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Subscribe : the code reads the clock · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>" --register 'checked-sandbox'
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, REGISTER, leave

┌─────────────┬──────────┬──────────┬──────────┬──────────┬──────────┬─────────┬──────────┐
│ Stat        │ 2.5%     │ 50%      │ 97.5%    │ 99%      │ Avg      │ Stdev   │ Max      │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ TCP connect │ 0.27 ms  │ 0.35 ms  │ 0.66 ms  │ 0.76 ms  │ 0.38 ms  │ 0.12 ms │ 3.97 ms  │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ CONNECTED   │ 4.31 ms  │ 8.11 ms  │ 12.94 ms │ 14.61 ms │ 8.3 ms   │ 2.21 ms │ 32.58 ms │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ REGISTER    │ 32.35 ms │ 45.47 ms │ 59.81 ms │ 65.12 ms │ 45.66 ms │ 6.83 ms │ 88.32 ms │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ Left        │ 37.5 ms  │ 50.78 ms │ 65.66 ms │ 71.68 ms │ 51 ms    │ 7 ms    │ 96.83 ms │
└─────────────┴──────────┴──────────┴──────────┴──────────┴──────────┴─────────┴──────────┘
┌─────────────┬───────┬───────┬───────┬───────┬─────────┬───────┬───────┐
│ Stat        │ 1%    │ 2.5%  │ 50%   │ 97.5% │ Avg     │ Stdev │ Min   │
├─────────────┼───────┼───────┼───────┼───────┼─────────┼───────┼───────┤
│ Clients/Sec │ 1,665 │ 1,673 │ 1,957 │ 2,132 │ 1,962.0 │ 86.63 │ 1,665 │
└─────────────┴───────┴───────┴───────┴───────┴─────────┴───────┴───────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

118k clients let in in 60.06s, 0 refused or lost
```

</div>

## Can user connect code { #can-user-connect-code }

An event of the WebSocket Events page can carry a *can user connect code* : API Maker runs it for every subscription to the event, with the tokens of the client in `g.req.auth` and the subscription in `g.req.eventData`, and lets the client subscribe when it returns `{ canConnect: true }`. Three codes were measured : one which reads the person of the token, one which also reads the database, one which reads the clock.

=== "Reads the person of the token"

    ```typescript title="Can user connect code of the event checked-token : ran in the server"
    import * as T from 'types';

    async function main(g: T.IAMGlobal) {
        // The person of x-am-user-authorization : only somebody who signed in subscribes, from a country we serve.
        const person = g.req.auth.authAMDB;
        if (!person) return { canConnect: false, errorText: 'Sign in first.' };
        return { canConnect: person.country === 'India', errorText: 'Not available in your country.' };
    };
    module.exports = main;
    ```

=== "Reads the database"

    ```typescript title="Can user connect code of the event checked-database : ran in the sandbox"
    import * as T from 'types';

    async function main(g: T.IAMGlobal) {
        const person = g.req.auth.authAMDB;
        if (!person) return { canConnect: false, errorText: 'Sign in first.' };
        // Still a customer ? One read of the database for every subscription.
        const rows = await g.sys.db.getAll({ instance: 'mongodb', database: 'am_bench', collection: 'customers', queryParams: { find: { customer_id: person.customer_id } } });
        return { canConnect: rows.length === 1 && rows[0].country === 'India', errorText: 'Not a customer any more.' };
    };
    module.exports = main;
    ```

=== "Reads the clock"

    ```typescript title="Can user connect code of the event checked-sandbox : ran in the sandbox"
    import * as T from 'types';

    async function main(g: T.IAMGlobal) {
        const person = g.req.auth.authAMDB;
        if (!person) return { canConnect: false, errorText: 'Sign in first.' };
        // The time of the machine : this code runs in the sandbox of the account.
        const hour = new Date(Date.now()).getUTCHours();
        return { canConnect: person.country === 'India' && hour >= 0, errorText: 'Not available in your country.' };
    };
    module.exports = main;
    ```


| Can user connect code | Runs in | Clients / second | Subscribed after, p50 | p99 | Against no code |
|---|---|--:|--:|--:|--:|
| No code | – | **2,602** | 33.2 ms | 47.5 ms | – |
| Reads the person of the token | the server (QuickJS) | **2,097** | 41.7 ms | 57.8 ms | 19 % fewer |
| Reads the person from the database | a sandbox of the account | **959** | 93.8 ms | 144 ms | 63 % fewer |
| Reads the clock | a sandbox of the account | **1,960** | 45.5 ms | 65.1 ms | 25 % fewer |

Lean code (it only reads what it is handed) runs in the server itself, with QuickJS, on the thread which serves the client. Code which needs more runs in a sandbox of the account : every subscription is then a round trip to the sandbox.

## Notifications { #notifications }

With 5,000 clients connected, autocannon makes the HTTP calls which notify them, for 60 seconds, and the clients count what they receive and how late. Each kind of notification is measured twice : at a pace far under what the server takes, which shows how long a notification takes, and with no pace, which shows how many a second the server tells. *Delivery* is the time from the moment autocannon writes the request to the moment the client reads the notification : the HTTP call, API Maker, Redis, and the WebSocket.

### A notification for one person { #one-person }

autocannon calls the [emit event WS API](/v4/docs/apis-all/system-apis/system-generated-emit-event-ws-api.html) with both tokens ; every call names another one of the 5,000 connected clients (`recipientId`), which is the only one told. The clients measure how long each notification took from the moment its request was written.

=== "1,000 calls a second"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second (paced)</span>
            <span class="am-bench-kpi__value">1,000</span>
            <span class="am-bench-kpi__sub">60,000 calls in 60 s, 10 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">983</span>
            <span class="am-bench-kpi__sub">60,009 received by 5,000 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">2.51<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 2.50 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">3.82<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 8.06 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.2 vCPU</b> · Redis <b>0.0 vCPU</b> · whole server busy <b>29 %</b> · load generator busy <b>15 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, 1,000 a second</span></div>

    ```text
    $ autocannon -c 10 -d 60 -R 1000 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    10 connections

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼───────┤
    │ Latency │ 1 ms │ 2 ms │ 3 ms  │ 3 ms │ 1.69 ms │ 0.73 ms │ 10 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴───────┘
    ┌───────────┬────────┬────────┬────────┬────────┬────────┬───────┬────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%    │ 97.5%  │ Avg    │ Stdev │ Min    │
    ├───────────┼────────┼────────┼────────┼────────┼────────┼───────┼────────┤
    │ Req/Sec   │ 1,000  │ 1,000  │ 1,000  │ 1,000  │ 1,000  │ 0     │ 1,000  │
    ├───────────┼────────┼────────┼────────┼────────┼────────┼───────┼────────┤
    │ Bytes/Sec │ 357 kB │ 357 kB │ 357 kB │ 357 kB │ 357 kB │ 0 B   │ 357 kB │
    └───────────┴────────┴────────┴────────┴────────┴────────┴───────┴────────┘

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
    │ 1          │ 1            │
    ├────────────┼──────────────┤
    │ 2.5        │ 1            │
    ├────────────┼──────────────┤
    │ 10         │ 1            │
    ├────────────┼──────────────┤
    │ 25         │ 1            │
    ├────────────┼──────────────┤
    │ 50         │ 2            │
    ├────────────┼──────────────┤
    │ 75         │ 2            │
    ├────────────┼──────────────┤
    │ 90         │ 3            │
    ├────────────┼──────────────┤
    │ 97.5       │ 3            │
    ├────────────┼──────────────┤
    │ 99         │ 3            │
    ├────────────┼──────────────┤
    │ 99.9       │ 4            │
    ├────────────┼──────────────┤
    │ 99.99      │ 7            │
    ├────────────┼──────────────┤
    │ 99.999     │ 9            │
    └────────────┴──────────────┘

    61k requests in 60.05s, 21.4 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    5,000 clients subscribed, 64.07s

    ┌──────────┬─────────┬─────────┬─────────┬─────────┬────────┬─────────┬─────────┐
    │ Stat     │ 2.5%    │ 50%     │ 97.5%   │ 99%     │ Avg    │ Stdev   │ Max     │
    ├──────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┼─────────┤
    │ Delivery │ 1.48 ms │ 2.51 ms │ 3.54 ms │ 3.82 ms │ 2.5 ms │ 0.54 ms │ 8.06 ms │
    └──────────┴─────────┴─────────┴─────────┴─────────┴────────┴─────────┴─────────┘
    ┌───────────┬────┬──────┬───────┬───────┬───────┬────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%   │ 97.5% │ Avg   │ Stdev  │ Min │
    ├───────────┼────┼──────┼───────┼───────┼───────┼────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 1,000 │ 1,000 │ 951.8 │ 213.94 │ 0   │
    └───────────┴────┴──────┴───────┴───────┴───────┴────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    60k notifications received in 64.07s (60,009 of 60,000 expected), 10.7 MB read
    ```

    </div>

=== "As many as the server takes"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second</span>
            <span class="am-bench-kpi__value">5,285</span>
            <span class="am-bench-kpi__sub">317,042 calls in 60 s, 100 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">5,216</span>
            <span class="am-bench-kpi__sub">317,140 received by 5,000 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">18.6<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 18.8 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">30.0<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 65.6 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.8 vCPU</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>100 %</b> · load generator busy <b>42 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, as many as the server takes</span></div>

    ```text
    $ autocannon -c 100 -d 60 -w 4 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    100 connections
    4 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 12 ms │ 18 ms │ 26 ms │ 30 ms │ 18.38 ms │ 3.72 ms │ 65 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%    │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 3,957   │ 4,571   │ 5,315  │ 5,679   │ 5,284.52 │ 290.39 │ 3,956   │
    ├───────────┼─────────┼─────────┼────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 1.41 MB │ 1.63 MB │ 1.9 MB │ 2.03 MB │ 1.89 MB  │ 104 kB │ 1.41 MB │
    └───────────┴─────────┴─────────┴────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 240

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 4            │
    ├────────────┼──────────────┤
    │ 0.01       │ 5            │
    ├────────────┼──────────────┤
    │ 0.1        │ 7            │
    ├────────────┼──────────────┤
    │ 1          │ 9            │
    ├────────────┼──────────────┤
    │ 2.5        │ 12           │
    ├────────────┼──────────────┤
    │ 10         │ 14           │
    ├────────────┼──────────────┤
    │ 25         │ 16           │
    ├────────────┼──────────────┤
    │ 50         │ 18           │
    ├────────────┼──────────────┤
    │ 75         │ 20           │
    ├────────────┼──────────────┤
    │ 90         │ 22           │
    ├────────────┼──────────────┤
    │ 97.5       │ 26           │
    ├────────────┼──────────────┤
    │ 99         │ 30           │
    ├────────────┼──────────────┤
    │ 99.9       │ 50           │
    ├────────────┼──────────────┤
    │ 99.99      │ 60           │
    ├────────────┼──────────────┤
    │ 99.999     │ 62           │
    └────────────┴──────────────┘

    317k requests in 60.04s, 113 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    5,000 clients subscribed, 63.81s

    ┌──────────┬──────────┬──────────┬──────────┬──────────┬──────────┬─────────┬─────────┐
    │ Stat     │ 2.5%     │ 50%      │ 97.5%    │ 99%      │ Avg      │ Stdev   │ Max     │
    ├──────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼─────────┤
    │ Delivery │ 11.98 ms │ 18.64 ms │ 26.26 ms │ 30.03 ms │ 18.77 ms │ 3.68 ms │ 65.6 ms │
    └──────────┴──────────┴──────────┴──────────┴──────────┴──────────┴─────────┴─────────┘
    ┌───────────┬────┬──────┬───────┬───────┬─────────┬────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%   │ 97.5% │ Avg     │ Stdev  │ Min │
    ├───────────┼────┼──────┼───────┼───────┼─────────┼────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 5,336 │ 5,634 │ 5,080.5 │ 998.31 │ 0   │
    └───────────┴────┴──────┴───────┴───────┴─────────┴────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    317k notifications received in 63.81s (317,140 of 317,042 expected), 56.8 MB read
    ```

    </div>


### A broadcast { #broadcast }

1,000 more clients subscribe to an event without a condition : every call of the emit event WS API reaches all 1,000 of them.

=== "5 calls a second"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second (paced)</span>
            <span class="am-bench-kpi__value">5</span>
            <span class="am-bench-kpi__sub">300 calls in 60 s, 1 connection</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">4,931</span>
            <span class="am-bench-kpi__sub">301,000 received by 1,000 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">10.3<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 11.1 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">21.6<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 29.4 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.1 vCPU</b> · whole server busy <b>10 %</b> · load generator busy <b>15 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A broadcast to 1,000 clients, 5 a second</span></div>

    ```text
    $ autocannon -c 1 -d 60 -R 5 -l -m POST -b '{"name":"announcements","eventData":{"t":<now>,"type":"announcement","text":"Hello from API Maker"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    1 connections

    ┌─────────┬──────┬──────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 1 ms │ 9 ms │ 20 ms │ 22 ms │ 9.24 ms │ 5.49 ms │ 29 ms │
    └─────────┴──────┴──────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬────────┬────────┬────────┬────────┬────────┬───────┬────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%    │ 97.5%  │ Avg    │ Stdev │ Min    │
    ├───────────┼────────┼────────┼────────┼────────┼────────┼───────┼────────┤
    │ Req/Sec   │ 5      │ 5      │ 5      │ 5      │ 5      │ 0     │ 5      │
    ├───────────┼────────┼────────┼────────┼────────┼────────┼───────┼────────┤
    │ Bytes/Sec │ 1.8 kB │ 1.8 kB │ 1.8 kB │ 1.8 kB │ 1.8 kB │ 0 B   │ 1.8 kB │
    └───────────┴────────┴────────┴────────┴────────┴────────┴───────┴────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 1            │
    ├────────────┼──────────────┤
    │ 1          │ 1            │
    ├────────────┼──────────────┤
    │ 2.5        │ 1            │
    ├────────────┼──────────────┤
    │ 10         │ 2            │
    ├────────────┼──────────────┤
    │ 25         │ 5            │
    ├────────────┼──────────────┤
    │ 50         │ 9            │
    ├────────────┼──────────────┤
    │ 75         │ 13           │
    ├────────────┼──────────────┤
    │ 90         │ 17           │
    ├────────────┼──────────────┤
    │ 97.5       │ 20           │
    ├────────────┼──────────────┤
    │ 99         │ 22           │
    ├────────────┼──────────────┤
    │ 99.9       │ 26           │
    ├────────────┼──────────────┤
    │ 99.99      │ 29           │
    ├────────────┼──────────────┤
    │ 99.999     │ 29           │
    └────────────┴──────────────┘

    305 requests in 60.03s, 108 kB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    1,000 clients subscribed, 64.05s

    ┌──────────┬─────────┬──────────┬──────────┬──────────┬──────────┬─────────┬──────────┐
    │ Stat     │ 2.5%    │ 50%      │ 97.5%    │ 99%      │ Avg      │ Stdev   │ Max      │
    ├──────────┼─────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
    │ Delivery │ 5.28 ms │ 10.33 ms │ 20.14 ms │ 21.57 ms │ 11.05 ms │ 4.08 ms │ 29.41 ms │
    └──────────┴─────────┴──────────┴──────────┴──────────┴──────────┴─────────┴──────────┘
    ┌───────────┬────┬──────┬───────┬───────┬─────────┬─────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%   │ 97.5% │ Avg     │ Stdev   │ Min │
    ├───────────┼────┼──────┼───────┼───────┼─────────┼─────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 5,000 │ 5,000 │ 4,774.2 │ 1006.74 │ 0   │
    └───────────┴────┴──────┴───────┴───────┴─────────┴─────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    301k notifications received in 64.05s (301,000 of 300,000 expected), 46.2 MB read
    ```

    </div>

=== "As many as the server takes"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second</span>
            <span class="am-bench-kpi__value">73</span>
            <span class="am-bench-kpi__sub">4,376 calls in 60 s, 10 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">72,245</span>
            <span class="am-bench-kpi__sub">4,385,000 received by 1,000 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">122<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 124 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">204<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 333 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.8 vCPU</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>100 %</b> · load generator busy <b>63 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A broadcast to 1,000 clients, as many as the server takes</span></div>

    ```text
    $ autocannon -c 10 -d 60 -w 2 -l -m POST -b '{"name":"announcements","eventData":{"t":<now>,"type":"announcement","text":"Hello from API Maker"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    10 connections
    2 workers

    ┌─────────┬───────┬────────┬────────┬────────┬───────────┬──────────┬────────┐
    │ Stat    │ 2.5%  │ 50%    │ 97.5%  │ 99%    │ Avg       │ Stdev    │ Max    │
    ├─────────┼───────┼────────┼────────┼────────┼───────────┼──────────┼────────┤
    │ Latency │ 79 ms │ 135 ms │ 199 ms │ 215 ms │ 136.48 ms │ 29.92 ms │ 332 ms │
    └─────────┴───────┴────────┴────────┴────────┴───────────┴──────────┴────────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Req/Sec   │ 56      │ 59      │ 73      │ 87      │ 72.94   │ 6.89    │ 56      │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Bytes/Sec │ 20.2 kB │ 21.2 kB │ 26.3 kB │ 31.3 kB │ 26.3 kB │ 2.48 kB │ 20.2 kB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 120

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 34           │
    ├────────────┼──────────────┤
    │ 0.01       │ 34           │
    ├────────────┼──────────────┤
    │ 0.1        │ 47           │
    ├────────────┼──────────────┤
    │ 1          │ 69           │
    ├────────────┼──────────────┤
    │ 2.5        │ 79           │
    ├────────────┼──────────────┤
    │ 10         │ 101          │
    ├────────────┼──────────────┤
    │ 25         │ 117          │
    ├────────────┼──────────────┤
    │ 50         │ 135          │
    ├────────────┼──────────────┤
    │ 75         │ 155          │
    ├────────────┼──────────────┤
    │ 90         │ 174          │
    ├────────────┼──────────────┤
    │ 97.5       │ 199          │
    ├────────────┼──────────────┤
    │ 99         │ 215          │
    ├────────────┼──────────────┤
    │ 99.9       │ 266          │
    ├────────────┼──────────────┤
    │ 99.99      │ 332          │
    ├────────────┼──────────────┤
    │ 99.999     │ 332          │
    └────────────┴──────────────┘

    4k requests in 60.03s, 1.58 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    1,000 clients subscribed, 63.70s

    ┌──────────┬──────────┬───────────┬───────────┬──────────┬───────────┬─────────┬───────────┐
    │ Stat     │ 2.5%     │ 50%       │ 97.5%     │ 99%      │ Avg       │ Stdev   │ Max       │
    ├──────────┼──────────┼───────────┼───────────┼──────────┼───────────┼─────────┼───────────┤
    │ Delivery │ 70.78 ms │ 122.37 ms │ 186.37 ms │ 203.9 ms │ 124.18 ms │ 29.3 ms │ 332.54 ms │
    └──────────┴──────────┴───────────┴───────────┴──────────┴───────────┴─────────┴───────────┘
    ┌───────────┬────┬──────┬────────┬────────┬──────────┬──────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%    │ 97.5%  │ Avg      │ Stdev    │ Min │
    ├───────────┼────┼──────┼────────┼────────┼──────────┼──────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 73,403 │ 84,274 │ 70,307.9 │ 14890.79 │ 0   │
    └───────────┴────┴──────┴────────┴────────┴──────────┴──────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    4.38M notifications received in 63.70s (4,385,000 of 4,376,000 expected), 672.8 MB read
    ```

    </div>


### Rows inserted in a table { #insert }

100 clients subscribe to the insert API of a table (`SCHEMA_POST_BULK_INSERT` on `inserts_public`, `getEventData: true`) ; autocannon inserts rows of the [dataset](https://apimaker.dev/json/benchmark_dataset.json) through the [insert API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-save-single-or-multiple-api.html), and every row saved is told to each of the 100 clients, with its columns.

=== "50 calls a second"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second (paced)</span>
            <span class="am-bench-kpi__value">50</span>
            <span class="am-bench-kpi__sub">3,000 calls in 60 s, 10 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">4,930</span>
            <span class="am-bench-kpi__sub">301,000 received by 100 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">51.3<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 53.4 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">103<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 127 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.1 vCPU</b> · Redis <b>0.0 vCPU</b> · MongoDB <b>0.1 vCPU</b> · whole server busy <b>21 %</b> · load generator busy <b>13 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · Inserts told to 100 clients, 50 inserts a second</span></div>

    ```text
    $ autocannon -c 10 -d 60 -R 50 -l -m POST -b '{"customer_id":1,"first_name":"BENCH","last_name":"INSERT","phone":<now>,"last_update":"2006-02-15T04:34:00.330Z","pincode":111111,"shipping_id":2,"dob":"2022-10-30T03:25:03.000Z","country":"India"}' -H "content-type: application/json" "http://<server>:38246/api/schema/bench/mongodb/am_bench/inserts_public/save-single-or-multiple"
    Running 60s test @ http://<server>:38246/api/schema/bench/mongodb/am_bench/inserts_public/save-single-or-multiple
    10 connections

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬──────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev    │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼──────────┼───────┤
    │ Latency │ 1 ms │ 17 ms │ 51 ms │ 58 ms │ 19.31 ms │ 13.54 ms │ 92 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴──────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Req/Sec   │ 50      │ 50      │ 50      │ 50      │ 50      │ 0      │ 50      │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Bytes/Sec │ 30.2 kB │ 30.2 kB │ 30.3 kB │ 30.3 kB │ 30.2 kB │ 3.49 B │ 30.2 kB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 60

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 1            │
    ├────────────┼──────────────┤
    │ 1          │ 1            │
    ├────────────┼──────────────┤
    │ 2.5        │ 1            │
    ├────────────┼──────────────┤
    │ 10         │ 4            │
    ├────────────┼──────────────┤
    │ 25         │ 8            │
    ├────────────┼──────────────┤
    │ 50         │ 17           │
    ├────────────┼──────────────┤
    │ 75         │ 28           │
    ├────────────┼──────────────┤
    │ 90         │ 38           │
    ├────────────┼──────────────┤
    │ 97.5       │ 51           │
    ├────────────┼──────────────┤
    │ 99         │ 58           │
    ├────────────┼──────────────┤
    │ 99.9       │ 71           │
    ├────────────┼──────────────┤
    │ 99.99      │ 89           │
    ├────────────┼──────────────┤
    │ 99.999     │ 92           │
    └────────────┴──────────────┘

    3k requests in 60.04s, 1.81 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    100 clients subscribed, 64.06s

    ┌──────────┬──────────┬──────────┬──────────┬───────────┬──────────┬──────────┬──────────┐
    │ Stat     │ 2.5%     │ 50%      │ 97.5%    │ 99%       │ Avg      │ Stdev    │ Max      │
    ├──────────┼──────────┼──────────┼──────────┼───────────┼──────────┼──────────┼──────────┤
    │ Delivery │ 19.22 ms │ 51.33 ms │ 94.59 ms │ 103.36 ms │ 53.35 ms │ 18.86 ms │ 127.3 ms │
    └──────────┴──────────┴──────────┴──────────┴───────────┴──────────┴──────────┴──────────┘
    ┌───────────┬────┬──────┬───────┬───────┬─────────┬─────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%   │ 97.5% │ Avg     │ Stdev   │ Min │
    ├───────────┼────┼──────┼───────┼───────┼─────────┼─────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 5,000 │ 5,000 │ 4,774.2 │ 1006.74 │ 0   │
    └───────────┴────┴──────┴───────┴───────┴─────────┴─────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    301k notifications received in 64.06s (301,000 of 300,000 expected), 94.4 MB read
    ```

    </div>

=== "As many as the server takes"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second</span>
            <span class="am-bench-kpi__value">416</span>
            <span class="am-bench-kpi__sub">24,934 calls in 60 s, 100 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">40,498</span>
            <span class="am-bench-kpi__sub">2,503,300 received by 100 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">574<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 571 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">785<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 993 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.6 vCPU</b> · Redis <b>0.1 vCPU</b> · MongoDB <b>0.2 vCPU</b> · whole server busy <b>99 %</b> · load generator busy <b>36 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · Inserts told to 100 clients, as many as the server takes</span></div>

    ```text
    $ autocannon -c 100 -d 60 -w 4 -l -m POST -b '{"customer_id":1,"first_name":"BENCH","last_name":"INSERT","phone":<now>,"last_update":"2006-02-15T04:34:00.330Z","pincode":111111,"shipping_id":2,"dob":"2022-10-30T03:25:03.000Z","country":"India"}' -H "content-type: application/json" "http://<server>:38246/api/schema/bench/mongodb/am_bench/inserts_public/save-single-or-multiple"
    Running 60s test @ http://<server>:38246/api/schema/bench/mongodb/am_bench/inserts_public/save-single-or-multiple
    100 connections
    4 workers

    ┌─────────┬────────┬────────┬────────┬────────┬──────────┬──────────┬────────┐
    │ Stat    │ 2.5%   │ 50%    │ 97.5%  │ 99%    │ Avg      │ Stdev    │ Max    │
    ├─────────┼────────┼────────┼────────┼────────┼──────────┼──────────┼────────┤
    │ Latency │ 155 ms │ 239 ms │ 332 ms │ 363 ms │ 239.7 ms │ 43.51 ms │ 481 ms │
    └─────────┴────────┴────────┴────────┴────────┴──────────┴──────────┴────────┘
    ┌───────────┬────────┬────────┬────────┬────────┬────────┬─────────┬────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%    │ 97.5%  │ Avg    │ Stdev   │ Min    │
    ├───────────┼────────┼────────┼────────┼────────┼────────┼─────────┼────────┤
    │ Req/Sec   │ 302    │ 339    │ 417    │ 461    │ 415.57 │ 31.84   │ 302    │
    ├───────────┼────────┼────────┼────────┼────────┼────────┼─────────┼────────┤
    │ Bytes/Sec │ 183 kB │ 205 kB │ 252 kB │ 279 kB │ 251 kB │ 19.3 kB │ 183 kB │
    └───────────┴────────┴────────┴────────┴────────┴────────┴─────────┴────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 240

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 53           │
    ├────────────┼──────────────┤
    │ 0.01       │ 65           │
    ├────────────┼──────────────┤
    │ 0.1        │ 86           │
    ├────────────┼──────────────┤
    │ 1          │ 136          │
    ├────────────┼──────────────┤
    │ 2.5        │ 155          │
    ├────────────┼──────────────┤
    │ 10         │ 189          │
    ├────────────┼──────────────┤
    │ 25         │ 213          │
    ├────────────┼──────────────┤
    │ 50         │ 239          │
    ├────────────┼──────────────┤
    │ 75         │ 265          │
    ├────────────┼──────────────┤
    │ 90         │ 292          │
    ├────────────┼──────────────┤
    │ 97.5       │ 332          │
    ├────────────┼──────────────┤
    │ 99         │ 363          │
    ├────────────┼──────────────┤
    │ 99.9       │ 436          │
    ├────────────┼──────────────┤
    │ 99.99      │ 478          │
    ├────────────┼──────────────┤
    │ 99.999     │ 481          │
    └────────────┴──────────────┘

    25k requests in 60.05s, 15.1 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    100 clients subscribed, 64.82s

    ┌──────────┬───────────┬───────────┬──────────┬───────────┬───────────┬──────────┬───────────┐
    │ Stat     │ 2.5%      │ 50%       │ 97.5%    │ 99%       │ Avg       │ Stdev    │ Max       │
    ├──────────┼───────────┼───────────┼──────────┼───────────┼───────────┼──────────┼───────────┤
    │ Delivery │ 410.62 ms │ 574.46 ms │ 720.9 ms │ 785.41 ms │ 571.38 ms │ 78.34 ms │ 992.77 ms │
    └──────────┴───────────┴───────────┴──────────┴───────────┴───────────┴──────────┴───────────┘
    ┌───────────┬────┬──────┬────────┬────────┬──────────┬─────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%    │ 97.5%  │ Avg      │ Stdev   │ Min │
    ├───────────┼────┼──────┼────────┼────────┼──────────┼─────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 41,651 │ 46,300 │ 39,596.8 │ 9525.96 │ 0   │
    └───────────┴────┴──────┴────────┴────────┴──────────┴─────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 65

    2.50M notifications received in 64.82s (2,503,300 of 2,493,400 expected), 785.2 MB read
    ```

    </div>


## With every client connected { #full }

The same runs once more, with 26,484 clients connected and waiting : what a server which is full of WebSocket clients still does.

| | No client, or 5,000 | 26,484 clients connected |
|---|--:|--:|
| A notification for one person, 1,000 a second : delivery p50 | 2.51 ms | **2.49 ms** |
| … p99 | 3.82 ms | **7.48 ms** |
| A notification for one person, as many as the server takes | 5,216 / s | **5,226 / s** |
| Get all with both tokens, 100 connections (autocannon) | 2,095 req/s | **1,983 req/s** |
| … latency p50 / p99 | 48 ms / 68 ms | **50 ms / 92 ms** |

=== "Notification, 1,000 a second"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second (paced)</span>
            <span class="am-bench-kpi__value">1,000</span>
            <span class="am-bench-kpi__sub">60,000 calls in 60 s, 10 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">983</span>
            <span class="am-bench-kpi__sub">60,009 received by 26,484 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">2.49<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 2.60 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">7.48<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 25.4 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.2 vCPU</b> · Redis <b>0.0 vCPU</b> · whole server busy <b>29 %</b> · load generator busy <b>15 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, 1,000 a second, every client connected</span></div>

    ```text
    $ autocannon -c 10 -d 60 -R 1000 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    10 connections

    ┌─────────┬──────┬──────┬───────┬──────┬────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg    │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼────────┼─────────┼───────┤
    │ Latency │ 1 ms │ 2 ms │ 5 ms  │ 8 ms │ 1.9 ms │ 1.37 ms │ 25 ms │
    └─────────┴──────┴──────┴───────┴──────┴────────┴─────────┴───────┘
    ┌───────────┬────────┬────────┬────────┬────────┬────────┬───────┬────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%    │ 97.5%  │ Avg    │ Stdev │ Min    │
    ├───────────┼────────┼────────┼────────┼────────┼────────┼───────┼────────┤
    │ Req/Sec   │ 993    │ 994    │ 1,000  │ 1,006  │ 1,000  │ 2.26  │ 993    │
    ├───────────┼────────┼────────┼────────┼────────┼────────┼───────┼────────┤
    │ Bytes/Sec │ 355 kB │ 355 kB │ 357 kB │ 359 kB │ 357 kB │ 805 B │ 355 kB │
    └───────────┴────────┴────────┴────────┴────────┴────────┴───────┴────────┘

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
    │ 1          │ 1            │
    ├────────────┼──────────────┤
    │ 2.5        │ 1            │
    ├────────────┼──────────────┤
    │ 10         │ 1            │
    ├────────────┼──────────────┤
    │ 25         │ 1            │
    ├────────────┼──────────────┤
    │ 50         │ 2            │
    ├────────────┼──────────────┤
    │ 75         │ 2            │
    ├────────────┼──────────────┤
    │ 90         │ 3            │
    ├────────────┼──────────────┤
    │ 97.5       │ 5            │
    ├────────────┼──────────────┤
    │ 99         │ 8            │
    ├────────────┼──────────────┤
    │ 99.9       │ 14           │
    ├────────────┼──────────────┤
    │ 99.99      │ 23           │
    ├────────────┼──────────────┤
    │ 99.999     │ 25           │
    └────────────┴──────────────┘

    61k requests in 60.03s, 21.4 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    26,484 clients subscribed, 64.04s

    ┌──────────┬─────────┬─────────┬─────────┬─────────┬────────┬─────────┬──────────┐
    │ Stat     │ 2.5%    │ 50%     │ 97.5%   │ 99%     │ Avg    │ Stdev   │ Max      │
    ├──────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┼──────────┤
    │ Delivery │ 1.47 ms │ 2.49 ms │ 4.32 ms │ 7.48 ms │ 2.6 ms │ 1.03 ms │ 25.44 ms │
    └──────────┴─────────┴─────────┴─────────┴─────────┴────────┴─────────┴──────────┘
    ┌───────────┬────┬──────┬───────┬───────┬───────┬────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%   │ 97.5% │ Avg   │ Stdev  │ Min │
    ├───────────┼────┼──────┼───────┼───────┼───────┼────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 1,000 │ 1,000 │ 951.8 │ 213.94 │ 0   │
    └───────────┴────┴──────┴───────┴───────┴───────┴────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    60k notifications received in 64.04s (60,009 of 60,000 expected), 10.8 MB read
    ```

    </div>

=== "Notification, as many as the server takes"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second</span>
            <span class="am-bench-kpi__value">5,297</span>
            <span class="am-bench-kpi__sub">317,793 calls in 60 s, 100 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">5,226</span>
            <span class="am-bench-kpi__sub">317,890 received by 26,484 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">18.5<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 18.7 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">30.2<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 91.6 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.8 vCPU</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>100 %</b> · load generator busy <b>37 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, as many as the server takes, every client connected</span></div>

    ```text
    $ autocannon -c 100 -d 60 -w 4 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    100 connections
    4 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 11 ms │ 18 ms │ 26 ms │ 30 ms │ 18.34 ms │ 4.01 ms │ 91 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 4,103   │ 4,743   │ 5,279   │ 5,723   │ 5,297.27 │ 336.78 │ 4,101   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 1.46 MB │ 1.69 MB │ 1.89 MB │ 2.04 MB │ 1.89 MB  │ 120 kB │ 1.46 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 240

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 4            │
    ├────────────┼──────────────┤
    │ 0.01       │ 5            │
    ├────────────┼──────────────┤
    │ 0.1        │ 6            │
    ├────────────┼──────────────┤
    │ 1          │ 9            │
    ├────────────┼──────────────┤
    │ 2.5        │ 11           │
    ├────────────┼──────────────┤
    │ 10         │ 14           │
    ├────────────┼──────────────┤
    │ 25         │ 16           │
    ├────────────┼──────────────┤
    │ 50         │ 18           │
    ├────────────┼──────────────┤
    │ 75         │ 20           │
    ├────────────┼──────────────┤
    │ 90         │ 23           │
    ├────────────┼──────────────┤
    │ 97.5       │ 26           │
    ├────────────┼──────────────┤
    │ 99         │ 30           │
    ├────────────┼──────────────┤
    │ 99.9       │ 50           │
    ├────────────┼──────────────┤
    │ 99.99      │ 78           │
    ├────────────┼──────────────┤
    │ 99.999     │ 89           │
    └────────────┴──────────────┘

    318k requests in 60.04s, 113 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    26,484 clients subscribed, 63.84s

    ┌──────────┬──────────┬─────────┬──────────┬──────────┬──────────┬─────────┬──────────┐
    │ Stat     │ 2.5%     │ 50%     │ 97.5%    │ 99%      │ Avg      │ Stdev   │ Max      │
    ├──────────┼──────────┼─────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
    │ Delivery │ 11.82 ms │ 18.5 ms │ 26.66 ms │ 30.16 ms │ 18.72 ms │ 3.97 ms │ 91.58 ms │
    └──────────┴──────────┴─────────┴──────────┴──────────┴──────────┴─────────┴──────────┘
    ┌───────────┬────┬──────┬───────┬───────┬─────────┬────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%   │ 97.5% │ Avg     │ Stdev  │ Min │
    ├───────────┼────┼──────┼───────┼───────┼─────────┼────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 5,256 │ 5,725 │ 5,111.6 │ 996.02 │ 0   │
    └───────────┴────┴──────┴───────┴───────┴─────────┴────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    318k notifications received in 63.84s (317,890 of 317,793 expected), 57.1 MB read
    ```

    </div>

=== "Get all with both tokens"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">1,983</span>
            <span class="am-bench-kpi__sub">118,976 requests in 60 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">50<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 49.92 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">92<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 161 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.5 vCPU</b> · Redis <b>0.0 vCPU</b> · MongoDB <b>0.3 vCPU</b> · whole server busy <b>100 %</b> · load generator busy <b>24 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · get all with both tokens · 26,484 WebSocket clients connected</span></div>

    ```text
    $ autocannon -c 100 -d 60 -w 4 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://<server>:38246/api/schema/bench/mongodb/am_bench/customers"
    Running 60s test @ http://<server>:38246/api/schema/bench/mongodb/am_bench/customers
    100 connections
    4 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬──────────┬────────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev    │ Max    │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼──────────┼────────┤
    │ Latency │ 26 ms │ 50 ms │ 74 ms │ 92 ms │ 49.92 ms │ 12.53 ms │ 161 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴──────────┴────────┘
    ┌───────────┬─────────┬────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%   │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 1,648   │ 1,756  │ 1,985   │ 2,087   │ 1,983.04 │ 70.75  │ 1,648   │
    ├───────────┼─────────┼────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 4.51 MB │ 4.8 MB │ 5.43 MB │ 5.71 MB │ 5.42 MB  │ 193 kB │ 4.51 MB │
    └───────────┴─────────┴────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 240

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 2            │
    ├────────────┼──────────────┤
    │ 0.1        │ 8            │
    ├────────────┼──────────────┤
    │ 1          │ 18           │
    ├────────────┼──────────────┤
    │ 2.5        │ 26           │
    ├────────────┼──────────────┤
    │ 10         │ 36           │
    ├────────────┼──────────────┤
    │ 25         │ 45           │
    ├────────────┼──────────────┤
    │ 50         │ 50           │
    ├────────────┼──────────────┤
    │ 75         │ 55           │
    ├────────────┼──────────────┤
    │ 90         │ 60           │
    ├────────────┼──────────────┤
    │ 97.5       │ 74           │
    ├────────────┼──────────────┤
    │ 99         │ 92           │
    ├────────────┼──────────────┤
    │ 99.9       │ 145          │
    ├────────────┼──────────────┤
    │ 99.99      │ 154          │
    ├────────────┼──────────────┤
    │ 99.999     │ 157          │
    └────────────┴──────────────┘

    119k requests in 60.03s, 325 MB read
    ```

    </div>


## A restart { #restart }

API Maker was restarted (`systemctl restart api_maker_be`) with 19,863 clients connected : the newest left first, down to 75 % of the 26,484 it held. Every client of a restarted server comes back within the same seconds and waits for its turn with its request in the kernel, about 4 KB each : a server needs that room. It takes what Redis keeps of them out first, then closes every client with the code `1001` (*Server is going away*) ; each client waits one to five seconds, as an application does, connects again with the same tokens and sends its `REGISTER` again. The server which comes back lets 256 clients in at a time and handles the messages of 256 at a time, the others wait for their turn : its memory comes back to what it was, not higher.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--amber">
        <span class="am-bench-kpi__label">Clients dropped</span>
        <span class="am-bench-kpi__value">19,863</span>
        <span class="am-bench-kpi__sub">of 19,863 connected</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">All back after</span>
        <span class="am-bench-kpi__value">10.0<small>s</small></span>
        <span class="am-bench-kpi__sub">the restart itself : 2.5 s</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">A client was away, p50</span>
        <span class="am-bench-kpi__value">7.4<small>s</small></span>
        <span class="am-bench-kpi__sub">its own wait of 1 to 5 s counted</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">A client was away, p99</span>
        <span class="am-bench-kpi__value">9.1<small>s</small></span>
        <span class="am-bench-kpi__sub">the longest : 9.2 s</span>
    </div>
</div>

After the restart, with the 19,863 clients back : API Maker 121 MB (126 MB before it), 314 MB of memory available. They were then told again, each for itself, 1,000 notifications a second for 60 seconds : **all 60,000 arrived**, in 2.52 ms (p50) and 4.18 ms (p99). A client whose subscription had not come back with it would have been told nothing.

### Every client leaves at once { #leave }

At the end of the run, the 19,863 clients closed their connection in the same second, as when a network or a load balancer in front of the server goes. The server had closed every one of their sockets after **1.5 s**, and Redis held nothing of them any more after **2.6 s**. A socket is closed at once, and Redis is told behind it.

## Questions

### How many WebSocket connections can API Maker hold on 1 shared vCPU and 1 GB ?

26,484 clients were connected at the same time on this server, each with both tokens and a subscription of its own, with MongoDB, Redis and two sandboxes on the same machine. Memory is what ends first : a client costs about 8.6 KB of the server in all.

### How much memory does a WebSocket client cost ?

About 8.6 KB : 3.3 KB in the API Maker process, 4.3 KB in the Linux kernel (its socket) and 1.0 KB in Redis (its subscription). Measured between 10,000 and 26,484 clients which wait, each connected with both tokens and one subscription.

### How many clients can connect each second ?

2,602 clients a second connected with both tokens, subscribed and left, 100 at a time ; 5,302 a second without a subscription. With a can user connect code on the event : 2,097 a second.

### How fast does a notification reach a client ?

At 1,000 notifications a second, each for one person among 5,000 : 2.51 ms from the HTTP call to the client (p50), 3.82 ms for 99 % of them. With as many calls as the server takes : 5,216 notifications a second.

### Do connected WebSocket clients slow the APIs down ?

Get all with both tokens answered 2,095 requests a second with no WebSocket client, and 1,983 with 26,484 clients connected and waiting. A client which waits costs memory ; its CPU is a ping a minute.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "How many WebSocket connections can API Maker hold on 1 shared vCPU and 1 GB ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "26,484 clients were connected at the same time on this server, each with both tokens and a subscription of its own, with MongoDB, Redis and two sandboxes on the same machine. Memory is what ends first : a client costs about 8.6 KB of the server in all."
      }
    },
    {
      "@type": "Question",
      "name": "How much memory does a WebSocket client cost ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "About 8.6 KB : 3.3 KB in the API Maker process, 4.3 KB in the Linux kernel (its socket) and 1.0 KB in Redis (its subscription). Measured between 10,000 and 26,484 clients which wait, each connected with both tokens and one subscription."
      }
    },
    {
      "@type": "Question",
      "name": "How many clients can connect each second ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "2,602 clients a second connected with both tokens, subscribed and left, 100 at a time ; 5,302 a second without a subscription. With a can user connect code on the event : 2,097 a second."
      }
    },
    {
      "@type": "Question",
      "name": "How fast does a notification reach a client ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "At 1,000 notifications a second, each for one person among 5,000 : 2.51 ms from the HTTP call to the client (p50), 3.82 ms for 99 % of them. With as many calls as the server takes : 5,216 notifications a second."
      }
    },
    {
      "@type": "Question",
      "name": "Do connected WebSocket clients slow the APIs down ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Get all with both tokens answered 2,095 requests a second with no WebSocket client, and 1,983 with 26,484 clients connected and waiting. A client which waits costs memory ; its CPU is a ping a minute."
      }
    }
  ]
}
</script>
