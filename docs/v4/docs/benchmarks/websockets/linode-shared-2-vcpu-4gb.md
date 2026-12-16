---
title: "API Maker WebSocket benchmark : 2 vCPU, 4 GB RAM (Linode shared CPU)"
description: "API Maker WebSockets on 2 shared vCPUs, 4 GB (Linode) : 338,016 clients connected at once, 8 KB each, 4,041 new clients a second, with memory and outputs."
keywords: API Maker WebSocket benchmark, WebSocket connections, concurrent connections, 2 vCPU, 4 GB RAM, Linode shared CPU, memory per connection, notifications per second, can user connect code, emitEventWS, autocannon, real-time, Rust WebSocket server
---

<nav class="am-bench-switch" aria-label="WebSocket benchmark servers"><div class="am-bench-switch__row am-bench-switch__row--shared"><span class="am-bench-switch__group">Shared CPU</span><div class="am-bench-switch__items"><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html">1 vCPU<small>1 GB · 26k clients</small></a><a class="am-bench-switch__item is-current" href="/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html" aria-current="page">2 vCPU<small>4 GB · 338k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html">4 vCPU<small>8 GB · 802k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html">8 vCPU<small>32 GB · 3.66M clients</small></a></div></div><div class="am-bench-switch__row am-bench-switch__row--dedicated"><span class="am-bench-switch__group">Dedicated CPU</span><div class="am-bench-switch__items"><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html">2 vCPU<small>4 GB · 338k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html">4 vCPU<small>8 GB · 796k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html">8 vCPU<small>16 GB · 1.73M clients</small></a></div></div><div class="am-bench-switch__row am-bench-switch__row--compare"><span class="am-bench-switch__group">Compare</span><div class="am-bench-switch__items"><a class="am-bench-switch__item am-bench-switch__item--all" href="/v4/docs/benchmarks/websockets/index.html">WebSockets<small>the answers</small></a><a class="am-bench-switch__item am-bench-switch__item--all" href="/v4/docs/benchmarks/websockets/summary.html">All results<small>every server side by side</small></a><a class="am-bench-switch__item am-bench-switch__item--all" href="/v4/docs/benchmarks/websockets/scaling.html">Scale to N users<small>one server or many</small></a></div></div></nav>

<div class="am-hero am-bench-hero">
    <div class="am-hero__eyebrow"><i></i> WebSocket benchmark · Linode (Akamai Cloud) · Shared CPU · 14 October 2026</div>
    <h1 class="am-hero__title">2 vCPU, 4 GB RAM : <span>338,016 WebSocket clients</span> connected at once.</h1>
    <p class="am-hero__lead">API Maker 4.0.0 on a Linode 4 GB (g6-standard-2) : 2 shared vCPUs and 4 GB of RAM at $24 a month, its MongoDB and Redis on the same machine. A second server opened WebSocket clients, each with both tokens and a subscription of its own, until the memory of the server was full, while autocannon made the calls which notify them : every run 60 seconds, the memory and CPU of every part sampled each second.</p>
    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Clients connected</span>
            <span class="am-bench-kpi__value">338,016</span>
            <span class="am-bench-kpi__sub">the memory was full : 499 MB left</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Memory per client</span>
            <span class="am-bench-kpi__value">8.5<small>KB</small></span>
            <span class="am-bench-kpi__sub">API Maker 3.1 · kernel 4.3 · Redis 1.0</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">New clients / second</span>
            <span class="am-bench-kpi__value">4,041</span>
            <span class="am-bench-kpi__sub">both tokens and a subscription · 9,504 without one</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Notification delivered in</span>
            <span class="am-bench-kpi__value">1.45<small>ms</small></span>
            <span class="am-bench-kpi__sub">p50 at 1,000 a second · p99 3.15 ms</span>
        </div>
    </div>
</div>

## The server

<div class="am-facts" markdown>

| | |
|---|---|
| Server | Linode (Akamai Cloud), Linode 4 GB (g6-standard-2), shared cpu, $24 / month |
| CPU | AMD EPYC 7642 48-Core Processor, 2 shared vCPUs (KVM)<br><small>KVM guest, 1 thread per core · L1d 128 KiB (2 instances) · L2 1 MiB (2 instances) · L3 32 MiB (2 instances) · BogoMIPS 4599.99</small> |
| Memory | 4 GB (3,915 MB usable), swap 4.3 GB (496 MB of Linode + 3.8 GB made by the installer) |
| Disk, region | 80 GB SSD, Mumbai, India (ap-west) |
| System | Ubuntu 24.04.4 LTS, Linux 6.8.0-134, Docker 29.9.0 |
| API Maker | 4.0.0 : release build of api_maker_be_rust 423a34c with the new WebSocket core of 14 October 2026 (opt-level 3, fat LTO), installed by its installer (https://apimaker.dev/v4/install.sh), no reverse proxy |
| Settings | the defaults of the installer : one worker thread per vCPU, up to 1,048,576 open files for the service (`LimitNOFILE`), and the sandboxes kept running for the whole run (removeSandboxInactiveSinceMinutes 1440) |
| Network limits | as the installer sets them : 1,002,240 connections tracked by the firewall of Linux (`net.netfilter.nf_conntrack_max`), 16,384 waiting to be accepted (`net.core.somaxconn`). The memory of all its TCP connections together : raised by API Maker as the clients came, to 979 MB at the most (`net.ipv4.tcp_mem`, 25 % of the memory ; Linux gives 9 %) |
| Databases | MongoDB 8.0.10 (the MongoDB of API Maker, a replica set of one member, in Docker) · Redis 7.0.5 (the Redis of API Maker, in Docker) : on the same server. No other database runs |
| Sandboxes | TypeScript on Node.js 24.21.0 (an image of 404 MB built by API Maker), 2 sandboxes of the account (its sandbox count) |
| Load generator | Dedicated 8 GB (g6-dedicated-4) : AMD EPYC 7642 48-Core Processor, 4 dedicated vCPUs, Ubuntu 24.04.4 LTS. The WebSocket clients : am_ws_load, a program in Rust made for these benchmarks, a socket and a task per client, from 21 addresses of the load generator. The HTTP calls : Node.js 24.21.0, autocannon 8.0.0 |
| Network | A VLAN of the same data centre, round trip 0.35 ms (ping) |
| Date | 14 October 2026, 03:17 to 03:54 UTC |

</div>

Only what the run needs was running : API Maker and its two sandboxes, its MongoDB and its Redis. API Maker was restarted and the swap emptied before the run. How every number was taken : [How the WebSocket benchmarks are made](/v4/docs/benchmarks/websockets/methodology.html). Every server side by side : [All results](/v4/docs/benchmarks/websockets/summary.html). The APIs of this server : [2 vCPU · 4 GB, API benchmark](/v4/docs/benchmarks/linode-shared-2-vcpu-4gb.html).

## The data

- **The clients** connect to `ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>` : the token of an API user, and the token of a person, a row of the `customers` table of the [benchmark dataset](https://apimaker.dev/json/benchmark_dataset.json) (`https://apimaker.dev/json/benchmark_dataset.json`) made by a DB token generator. API Maker checks both.
- **A subscription** is one `REGISTER` for the custom WebSocket event `order-updates` with a condition of its own : `{ conditionType: 'RESPONSE', criteria: { recipientId: '<the number of the client>' } }`. It is the way [one notification reaches one person](/v4/docs/pages/web-socket-event-page.html).
- **A notification** for one person is 141 bytes ; a row of the dataset told to the clients of a table is 321 bytes.
- **The tables** are the ones of the [API benchmarks](/v4/docs/benchmarks/methodology.html#the-data), in MongoDB : ten rows of customers, ten columns each.

## Results at a glance

<figure class="am-bench-chart" aria-label="New clients per second">
    <figcaption class="am-bench-chart__head"><strong>New clients per second</strong></figcaption>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#connect-1-token">Connect : the token of the API user</a><small></small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:85.0%"></span><span class="am-bench-bar__value">9,799</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#connect-2-tokens">Connect : both tokens</a><small></small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:82.4%"></span><span class="am-bench-bar__value">9,504</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#subscribe">Connect with both tokens and subscribe</a><small></small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:35.1%"></span><span class="am-bench-bar__value">4,041</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#can-user-connect">Subscribe to an event with a can user connect code</a><small>the code ran in the server</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:29.8%"></span><span class="am-bench-bar__value">3,438</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#can-user-connect-database">Subscribe : the code reads the database</a><small>the code ran in the sandbox</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:13.9%"></span><span class="am-bench-bar__value">1,605</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#can-user-connect-sandbox">Subscribe : the code reads the clock</a><small>the code ran in the sandbox</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:26.3%"></span><span class="am-bench-bar__value">3,031</span></span></span></div>
    <p class="am-bench-chart__note">100 clients at a time connect, are let in and leave, for 60 seconds.</p>
</figure>

<figure class="am-bench-chart" aria-label="Notifications per second">
    <figcaption class="am-bench-chart__head"><strong>Notifications per second</strong></figcaption>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#one-person">A notification for one person</a><small>7,657 calls / second</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:6.2%"></span><span class="am-bench-bar__value">7,562</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#broadcast">A broadcast</a><small>105 calls / second</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:85.0%"></span><span class="am-bench-bar__value">103,387</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#insert">Rows inserted in a table</a><small>604 calls / second</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:48.7%"></span><span class="am-bench-bar__value">59,275</span></span></span></div>
    <p class="am-bench-chart__note">As many calls as the server takes : what the clients received each second.</p>
</figure>

## How many clients fit { #capacity }

Clients connect 2,000 a second, level after level, each with both tokens and a subscription of its own ; at each level they wait 30 seconds while the server is sampled (the level the run stops at, 60). The run stopped adding clients at **338,016** : the memory of the server was full. 446 MB of its 3,916 MB were still counted as available, and Linux had moved 282 MB to the swap since the clients began to connect, to make that room : 164 MB were left (the run stops when what is available, less what Linux moved to the swap since the clients began to connect, is under 5 % of the memory of the server).

<div class="am-diagram">
<svg viewBox="0 0 760 230" role="img" aria-label="The run of this server, second after second : the WebSocket clients connected, up to 338,016, and the memory the server used, up to 3,463 MB of 3,915 MB.">
<title>Clients connected and memory used during the run</title>
<path d="M52 200.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="203" text-anchor="end" class="am-d__x am-d__c--blue">0</text><text x="714" y="203" class="am-d__x am-d__c--green">0 MB</text><path d="M52 154.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="157" text-anchor="end" class="am-d__x am-d__c--blue">85k</text><text x="714" y="157" class="am-d__x am-d__c--green">979 MB</text><path d="M52 108.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="111" text-anchor="end" class="am-d__x am-d__c--blue">169k</text><text x="714" y="111" class="am-d__x am-d__c--green">1.9 GB</text><path d="M52 62.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="65" text-anchor="end" class="am-d__x am-d__c--blue">254k</text><text x="714" y="65" class="am-d__x am-d__c--green">2.9 GB</text><path d="M52 16.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="19" text-anchor="end" class="am-d__x am-d__c--blue">338k</text><text x="714" y="19" class="am-d__x am-d__c--green">3.8 GB</text>
<polyline points="52.0,161.8 54.1,161.9 56.2,162.7 58.3,162.7 60.4,162.5 62.4,160.9 64.5,160.2 66.6,159.7 68.7,160.4 70.8,160.4 72.9,160.0 75.0,159.6 77.1,159.5 79.2,160.1 81.2,159.8 83.3,159.9 85.4,160.7 87.5,159.9 89.6,159.0 91.7,158.5 93.8,157.9 95.9,157.6 98.0,157.5 100.1,157.9 102.1,157.9 104.2,157.8 106.3,157.8 108.4,157.8 110.5,157.9 112.6,157.8 114.7,158.0 116.8,158.1 118.9,157.6 120.9,157.4 123.0,157.3 125.1,157.8 127.2,158.0 129.3,157.9 131.4,158.0 133.5,158.1 135.6,158.1 137.7,158.3 139.7,158.5 141.8,158.6 143.9,158.8 146.0,158.9 148.1,158.9 150.2,158.8 152.3,158.7 154.4,159.0 156.5,159.4 158.5,159.5 160.6,159.6 162.7,159.7 164.8,159.7 166.9,159.3 169.0,159.8 171.1,160.0 173.2,160.1 175.3,152.7 177.4,152.1 179.4,151.6 181.5,151.1 183.6,151.1 185.7,151.0 187.8,151.0 189.9,150.8 192.0,151.0 194.1,150.8 196.2,150.8 198.2,149.9 200.3,149.9 202.4,149.6 204.5,149.5 206.6,150.1 208.7,150.0 210.8,149.9 212.9,149.9 215.0,149.7 217.0,150.1 219.1,150.1 221.2,147.3 223.3,147.1 225.4,147.1 227.5,147.1 229.6,146.9 231.7,147.3 233.8,147.3 235.8,147.3 237.9,147.3 240.0,148.0 242.1,148.0 244.2,148.0 246.3,147.9 248.4,147.9 250.5,147.7 252.6,147.7 254.6,147.6 256.7,147.9 258.8,147.8 260.9,148.0 263.0,147.7 265.1,148.0 267.2,148.0 269.3,147.7 271.4,147.4 273.5,147.5 275.5,147.5 277.6,147.9 279.7,147.2 281.8,147.5 283.9,147.1 286.0,147.5 288.1,147.4 290.2,147.3 292.3,147.7 294.3,147.6 296.4,147.5 298.5,147.6 300.6,147.5 302.7,147.5 304.8,147.0 306.9,147.1 309.0,147.1 311.1,147.5 313.1,147.3 315.2,147.2 317.3,147.3 319.4,147.3 321.5,147.5 323.6,147.2 325.7,147.3 327.8,147.4 329.9,148.1 331.9,148.1 334.0,148.0 336.1,148.0 338.2,148.1 340.3,148.1 342.4,148.1 344.5,148.1 346.6,148.1 348.7,148.1 350.8,148.1 352.8,148.1 354.9,147.1 357.0,146.8 359.1,146.1 361.2,145.9 363.3,145.7 365.4,145.6 367.5,145.4 369.6,145.1 371.6,145.0 373.7,145.1 375.8,145.0 377.9,145.2 380.0,142.4 382.1,140.1 384.2,140.1 386.3,140.1 388.4,140.1 390.4,140.1 392.5,135.6 394.6,131.4 396.7,131.5 398.8,131.1 400.9,131.3 403.0,131.3 405.1,130.4 407.2,129.9 409.2,129.2 411.3,128.6 413.4,128.3 415.5,126.7 417.6,127.6 419.7,127.7 421.8,127.3 423.9,127.3 426.0,125.9 428.1,125.8 430.1,126.8 432.2,126.8 434.3,126.7 436.4,127.0 438.5,127.3 440.6,127.7 442.7,127.5 444.8,128.4 446.9,127.0 448.9,122.9 451.0,118.3 453.1,113.3 455.2,112.3 457.3,112.3 459.4,112.2 461.5,112.4 463.6,110.1 465.7,105.6 467.7,101.3 469.8,94.9 471.9,92.8 474.0,93.2 476.1,93.9 478.2,93.8 480.3,92.8 482.4,89.2 484.5,84.4 486.5,79.5 488.6,75.6 490.7,75.4 492.8,75.3 494.9,75.3 497.0,75.1 499.1,72.6 501.2,68.2 503.3,62.2 505.4,57.2 507.4,57.7 509.5,57.6 511.6,57.6 513.7,57.6 515.8,55.7 517.9,50.0 520.0,45.9 522.1,43.0 524.2,42.4 526.2,43.4 528.3,43.6 530.4,44.0 532.5,44.1 534.6,41.1 536.7,38.0 538.8,37.5 540.9,37.3 543.0,37.2 545.0,40.2 547.1,40.3 549.2,40.5 551.3,40.4 553.4,40.5 555.5,40.4 557.6,40.0 559.7,40.8 561.8,41.1 563.8,41.0 565.9,40.9 568.0,41.1 570.1,41.2 572.2,41.1 574.3,41.2 576.4,41.1 578.5,41.1 580.6,41.1 582.6,40.5 584.7,40.6 586.8,40.7 588.9,40.5 591.0,40.3 593.1,40.5 595.2,40.3 597.3,40.8 599.4,40.5 601.5,40.6 603.5,40.6 605.6,40.9 607.7,39.0 609.8,39.2 611.9,38.2 614.0,38.3 616.1,38.7 618.2,38.7 620.3,38.4 622.3,38.4 624.4,38.2 626.5,37.6 628.6,38.4 630.7,40.5 632.8,50.1 634.9,56.6 637.0,57.3 639.1,57.4 641.1,57.3 643.2,57.2 647.4,78.6 649.5,148.5 651.6,136.0 653.7,116.8 655.8,93.3 657.9,89.0 659.9,81.9 662.0,70.4 664.1,66.1 666.2,67.8 668.3,67.2 670.4,66.8 672.5,66.3 674.6,66.4 676.7,66.3 678.8,66.6 680.8,67.4 682.9,67.2 685.0,67.3 687.1,67.8 689.2,68.7 691.3,68.6 693.4,68.9 695.5,68.6 697.6,68.5 699.6,69.4 701.7,69.1 703.8,69.0 705.9,45.8 708.0,99.0" class="am-d__wire am-d__wire--ok" stroke-width="1.6"/>
<polyline points="52.0,200.0 54.1,200.0 56.2,200.0 58.3,200.0 60.4,200.0 62.4,200.0 64.5,200.0 66.6,200.0 68.7,200.0 70.8,200.0 72.9,200.0 75.0,200.0 77.1,200.0 79.2,200.0 81.2,200.0 83.3,200.0 85.4,200.0 87.5,200.0 89.6,200.0 91.7,200.0 93.8,200.0 95.9,200.0 98.0,200.0 100.1,200.0 102.1,200.0 104.2,200.0 106.3,200.0 108.4,200.0 110.5,200.0 112.6,200.0 114.7,200.0 116.8,200.0 118.9,200.0 120.9,200.0 123.0,200.0 125.1,200.0 127.2,200.0 129.3,200.0 131.4,200.0 133.5,200.0 135.6,200.0 137.7,200.0 139.7,200.0 141.8,200.0 143.9,200.0 146.0,200.0 148.1,200.0 150.2,200.0 152.3,200.0 154.4,200.0 156.5,200.0 158.5,200.0 160.6,200.0 162.7,200.0 164.8,200.0 166.9,200.0 169.0,200.0 171.1,200.0 173.2,200.0 175.3,200.0 177.4,200.0 179.4,200.0 181.5,200.0 183.6,200.0 185.7,200.0 187.8,200.0 189.9,200.0 192.0,200.0 194.1,200.0 196.2,200.0 198.2,200.0 200.3,200.0 202.4,200.0 204.5,200.0 206.6,200.0 208.7,200.0 210.8,200.0 212.9,200.0 215.0,200.0 217.0,200.0 219.1,199.9 221.2,194.6 223.3,194.6 225.4,194.6 227.5,194.6 229.6,194.6 231.7,194.6 233.8,194.6 235.8,194.6 237.9,194.6 240.0,194.6 242.1,194.6 244.2,194.6 246.3,194.6 248.4,194.6 250.5,194.6 252.6,194.6 254.6,194.6 256.7,194.6 258.8,194.6 260.9,194.6 263.0,194.6 265.1,194.6 267.2,194.6 269.3,194.6 271.4,194.6 273.5,194.6 275.5,194.6 277.6,194.6 279.7,194.0 281.8,194.0 283.9,194.0 286.0,194.0 288.1,194.0 290.2,194.0 292.3,194.0 294.3,194.0 296.4,194.0 298.5,194.0 300.6,194.0 302.7,194.0 304.8,194.0 306.9,194.0 309.0,194.0 311.1,194.0 313.1,194.0 315.2,194.0 317.3,194.0 319.4,194.0 321.5,194.0 323.6,194.0 325.7,194.0 327.8,194.0 329.9,194.5 331.9,194.5 334.0,194.5 336.1,194.5 338.2,194.5 340.3,194.5 342.4,194.5 344.5,194.5 346.6,194.5 348.7,194.5 350.8,194.5 352.8,194.5 354.9,194.5 357.0,194.5 359.1,194.5 361.2,194.5 363.3,194.5 365.4,194.5 367.5,194.5 369.6,194.5 371.6,194.5 373.7,194.5 375.8,194.5 377.9,194.6 380.0,189.5 382.1,186.4 384.2,186.4 386.3,186.4 388.4,186.4 390.4,186.4 392.5,179.2 394.6,172.8 396.7,172.8 398.8,172.8 400.9,172.8 403.0,172.8 405.1,172.8 407.2,172.8 409.2,172.8 411.3,172.8 413.4,172.8 415.5,172.8 417.6,172.8 419.7,172.8 421.8,172.8 423.9,172.8 426.0,172.8 428.1,172.8 430.1,172.8 432.2,172.8 434.3,172.8 436.4,172.8 438.5,172.8 440.6,172.8 442.7,172.8 444.8,172.8 446.9,169.5 448.9,161.8 451.0,154.2 453.1,146.6 455.2,145.6 457.3,145.6 459.4,145.6 461.5,145.6 463.6,143.9 465.7,136.3 467.7,128.7 469.8,121.1 471.9,118.3 474.0,118.3 476.1,118.3 478.2,118.3 480.3,118.3 482.4,111.2 484.5,103.6 486.5,95.9 488.6,91.1 490.7,91.1 492.8,91.1 494.9,91.1 497.0,91.1 499.1,85.7 501.2,78.0 503.3,70.4 505.4,63.9 507.4,63.9 509.5,63.9 511.6,63.9 513.7,63.9 515.8,60.8 517.9,53.2 520.0,45.6 522.1,38.1 524.2,36.7 526.2,36.7 528.3,36.7 530.4,36.7 532.5,35.7 534.6,28.1 536.7,20.5 538.8,16.0 540.9,16.0 543.0,16.0 545.0,16.0 547.1,16.0 549.2,16.0 551.3,16.0 553.4,16.0 555.5,16.0 557.6,16.0 559.7,16.0 561.8,16.0 563.8,16.0 565.9,16.0 568.0,16.0 570.1,16.0 572.2,16.0 574.3,16.0 576.4,16.0 578.5,16.0 580.6,16.0 582.6,16.0 584.7,16.0 586.8,16.0 588.9,16.0 591.0,16.0 593.1,16.0 595.2,16.0 597.3,16.0 599.4,16.0 601.5,16.0 603.5,16.0 605.6,16.0 607.7,16.0 609.8,16.0 611.9,16.0 614.0,16.0 616.1,16.0 618.2,16.0 620.3,16.0 622.3,16.0 624.4,16.0 626.5,16.0 628.6,16.0 630.7,60.2 632.8,62.0 634.9,62.0 637.0,62.0 639.1,62.0 641.1,62.0 643.2,62.0 647.4,197.4 649.5,200.0 651.6,199.0 653.7,196.2 655.8,192.3 657.9,170.2 659.9,137.5 662.0,113.5 664.1,71.5 666.2,63.8 668.3,63.7 670.4,62.9 672.5,62.0 674.6,62.0 676.7,62.0 678.8,62.0 680.8,62.0 682.9,62.0 685.0,62.0 687.1,62.0 689.2,62.0 691.3,62.0 693.4,62.0 695.5,62.0 697.6,62.0 699.6,62.0 701.7,62.0 703.8,62.0 705.9,147.0 708.0,200.0" class="am-d__wire am-d__wire--req" stroke-width="1.8"/>
<text x="52.0" y="218" text-anchor="middle" class="am-d__x">0 min</text><text x="159.4" y="218" text-anchor="middle" class="am-d__x">6 min</text><text x="266.9" y="218" text-anchor="middle" class="am-d__x">12 min</text><text x="374.3" y="218" text-anchor="middle" class="am-d__x">18 min</text><text x="481.8" y="218" text-anchor="middle" class="am-d__x">24 min</text><text x="589.2" y="218" text-anchor="middle" class="am-d__x">30 min</text><text x="696.7" y="218" text-anchor="middle" class="am-d__x">36 min</text>
<text x="52" y="11" class="am-d__tag am-d__c--blue">clients connected</text>
<text x="708" y="11" text-anchor="end" class="am-d__tag am-d__c--green">memory used, of 3.8 GB</text>
</svg>
</div>

<div class="am-bench-stack-legend"><span><i class="am-bench-stack__seg--am"></i>API Maker</span><span><i class="am-bench-stack__seg--mongo"></i>MongoDB of API Maker</span><span><i class="am-bench-stack__seg--redis"></i>Redis</span><span><i class="am-bench-stack__seg--sandbox"></i>Sandboxes</span><span><i class="am-bench-stack__seg--os"></i>Linux : its sockets, Docker, the rest</span><span><i class="am-bench-stack__seg--free"></i>Available</span></div>

<div class="am-bench-mem"><span class="am-bench-mem__name">No client</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">at rest</span><div class="am-bench-stack" role="img" aria-label="No client : 802 MB of 3916 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:2.8%" title="API Maker : 110 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:3.1%" title="MongoDB of API Maker : 123 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.1%" title="Redis : 3 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:1.3%" title="Sandboxes : 51 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:13.2%" title="Linux : its sockets, Docker, the rest : 516 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">10,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="10,000 clients : 1,124 MB of 3916 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:3.8%" title="API Maker : 149 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:4.0%" title="MongoDB of API Maker : 157 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.3%" title="Redis : 14 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:6.3%" title="Sandboxes : 246 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:14.3%" title="Linux : its sockets, Docker, the rest : 558 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">25,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="25,000 clients : 1,275 MB of 3916 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:5.2%" title="API Maker : 202 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:5.0%" title="MongoDB of API Maker : 195 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.7%" title="Redis : 29 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:6.3%" title="Sandboxes : 246 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:15.4%" title="Linux : its sockets, Docker, the rest : 603 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">50,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="50,000 clients : 1,462 MB of 3916 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:7.0%" title="API Maker : 275 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:4.9%" title="MongoDB of API Maker : 192 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:1.4%" title="Redis : 55 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:6.3%" title="Sandboxes : 246 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:17.7%" title="Linux : its sockets, Docker, the rest : 695 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">100,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="100,000 clients : 1,866 MB of 3916 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:11.2%" title="API Maker : 437 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:4.9%" title="MongoDB of API Maker : 192 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:2.7%" title="Redis : 106 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:6.3%" title="Sandboxes : 246 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:22.6%" title="Linux : its sockets, Docker, the rest : 885 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">150,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="150,000 clients : 2,267 MB of 3916 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:15.3%" title="API Maker : 599 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:4.9%" title="MongoDB of API Maker : 192 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:4.2%" title="Redis : 163 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:6.3%" title="Sandboxes : 246 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:27.3%" title="Linux : its sockets, Docker, the rest : 1,067 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">200,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="200,000 clients : 2,652 MB of 3916 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:19.2%" title="API Maker : 751 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:4.9%" title="MongoDB of API Maker : 192 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:5.4%" title="Redis : 211 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:6.3%" title="Sandboxes : 246 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:32.0%" title="Linux : its sockets, Docker, the rest : 1,253 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">250,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="250,000 clients : 3,030 MB of 3916 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:22.8%" title="API Maker : 892 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:4.9%" title="MongoDB of API Maker : 191 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:6.6%" title="Redis : 259 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:6.3%" title="Sandboxes : 246 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:36.8%" title="Linux : its sockets, Docker, the rest : 1,442 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">300,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="300,000 clients : 3,333 MB of 3916 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:26.0%" title="API Maker : 1,020 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:4.3%" title="MongoDB of API Maker : 170 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:8.3%" title="Redis : 323 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:4.7%" title="Sandboxes : 183 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:41.8%" title="Linux : its sockets, Docker, the rest : 1,637 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">338,016 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="338,016 clients : 3,417 MB of 3916 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:28.3%" title="API Maker : 1,110 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:3.0%" title="MongoDB of API Maker : 117 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:9.1%" title="Redis : 356 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:2.3%" title="Sandboxes : 91 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:44.5%" title="Linux : its sockets, Docker, the rest : 1,743 MB"></span></div></div></div>

| Clients | API Maker | Redis | Kernel | MongoDB | Sandboxes | Server, used | Available | Swap | CPU busy |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| None (at rest) | 110 | 1 | 201 | 123 | 51 | **802** | 3,114 | 0 | 1.4 % |
| **10,000** | 149 | 12 | 270 | 157 | 246 | **1,124** | 2,792 | 0 | 1.3 % |
| **25,000** | 202 | 27 | 310 | 195 | 246 | **1,275** | 2,641 | 0 | 1.4 % |
| **50,000** | 275 | 52 | 412 | 192 | 246 | **1,462** | 2,454 | 0 | 2.1 % |
| **100,000** | 437 | 102 | 626 | 192 | 246 | **1,866** | 2,050 | 0 | 2.6 % |
| **150,000** | 599 | 157 | 838 | 192 | 246 | **2,267** | 1,649 | 0 | 3.7 % |
| **200,000** | 751 | 204 | 1,049 | 192 | 246 | **2,652** | 1,264 | 0 | 6.8 % |
| **250,000** | 892 | 250 | 1,264 | 191 | 246 | **3,030** | 886 | 0 | 8.5 % |
| **300,000** | 1,020 | 313 | 1,473 | 170 | 183 | **3,333** | 583 | 118 | 9.5 % |
| **338,016** | 1,110 | 347 | 1,635 | 117 | 91 | **3,417** | 499 | 310 | 9.7 % |

Memory in MB. API Maker is the resident memory of its process ; Redis is the memory of its data (`used_memory`) ; the kernel of Linux keeps every socket and every tracked connection in its slab ; a container is counted the way `docker stats` counts it. CPU busy is the whole server while the clients wait : the server pings every client once a minute, and each answers.

### Memory when the server is full { #memory-at-full }

With **338,016 clients** connected and waiting, of the 3,916 MB of the server :

| Part | At rest, no client | 338,016 clients | More |
|---|--:|--:|--:|
| **API Maker** (process) | 110 MB | **1,110 MB** | + 1,000 MB |
| Redis (container) | 3 MB | **356 MB** | + 353 MB |
| Linux kernel : sockets, tracked connections (slab) | 201 MB | **1,635 MB** | + 1,434 MB |
| MongoDB of API Maker (container) | 123 MB | **117 MB** | − 6 MB |
| Sandboxes (2 containers) | 51 MB | **91 MB** | + 41 MB |
| **Whole server**, used | 802 MB | **3,417 MB** | + 2,615 MB |
| Available | 3,114 MB | **499 MB** | |
| Swap used | 0 MB | **310 MB** | |
| Open files of API Maker | 28 | **338,044** | |
| Keys of Redis · channels it listens on | 13 · 5 | **676,048 · 338,021** | |

MongoDB and the sandboxes grew during the runs before this one (the inserts, the code of the events), not with the clients.

### What a client costs { #per-client }

Between 100,000 and 250,000 clients (4 levels), each client more cost the server **8.5 KB** :

| Where | Per client | What it is |
|---|--:|---|
| **API Maker** | **3.1 KB** | The client itself : its socket and the one task which reads it, its tokens and what they said, its subscription and the channel it is told on. |
| Linux kernel | 4.3 KB | The TCP socket, and the entry of the connection in the table of the firewall (Docker makes Linux track every connection). |
| Redis | 1.0 KB | The subscription : its key, its place in the list of its condition, and the channel API Maker listens on. |
| **In all** | **8.5 KB** | 123,507 clients per GB of memory. |

Measured over the levels at which nothing was in the swap. The memory the whole server had available went down by 7.9 KB per client : MongoDB, the sandboxes and the cache of files give some back while the clients take theirs.

## One more subscription, and a broadcast to everybody { #everyone }

With 50,000 clients connected, every client sent a second `REGISTER`, for an event without a condition (`announcements`), 2,000 of them a second : 50,000 were taken in 25.0 s. They waited 30 seconds with two subscriptions each, were told 3 broadcasts, one call of the emit event WS API each, and took the subscription back with `UNREGISTER`.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--amber">
        <span class="am-bench-kpi__label">One subscription more</span>
        <span class="am-bench-kpi__value">1.2<small>KB</small></span>
        <span class="am-bench-kpi__sub">per client : API Maker 0.5 KB · Redis 0.8 KB</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">A broadcast to 50k clients</span>
        <span class="am-bench-kpi__value">0.57<small>s</small></span>
        <span class="am-bench-kpi__sub">until the last client read it</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Half of them told after</span>
        <span class="am-bench-kpi__value">363<small>ms</small></span>
        <span class="am-bench-kpi__sub">the first after 157 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--purple">
        <span class="am-bench-kpi__label">Clients told / second</span>
        <span class="am-bench-kpi__value">87,821</span>
        <span class="am-bench-kpi__sub">one call, every client</span>
    </div>
</div>

| Broadcast | Clients told | The call answered after | The first client | Half of them | 99 % of them | The last one | Clients told a second |
|---|--:|--:|--:|--:|--:|--:|--:|
| 1 | 50,000 of 50,000 | 0.77 s | 192 ms | 466 ms | 761 ms | **766 ms** | 65,278 |
| 2 | 50,000 of 50,000 | 0.72 s | 167 ms | 424 ms | 715 ms | **721 ms** | 69,309 |
| 3 | 50,000 of 50,000 | 0.57 s | 157 ms | 363 ms | 565 ms | **569 ms** | 87,821 |

One call of the emit event WS API tells every client : API Maker asks Redis for the clients of the event, publishes the notification for each of them, and the server which holds a client sends it. The times are counted from the moment the call is written to the moment a client reads its notification.

| Memory, 50,000 clients | One subscription each | Two subscriptions each | A subscription more, per client |
|---|--:|--:|--:|
| API Maker | 275 MB | 297 MB | 0.5 KB |
| Redis (its data) | 52 MB | 88 MB | 0.8 KB |
| Keys of Redis · channels | 100,016 · 50,005 | 150,017 · 100,005 | |
| **Whole server**, less available | | | **1.2 KB** |

## New clients per second { #connect }

How many clients a second the server lets in : 100 clients at a time connect, are let in and leave, one after the other, for 60 seconds (after 5 seconds which are not counted). It is what a server faces when its clients all come back, after a deployment or a network cut. The times are counted from the start of the TCP connection.

### Connect : the token of the API user { #connect-1-token }

A client connects with `x-am-authorization` alone, is told `CONNECTED`, and leaves. API Maker checks the token of the API user and finds its groups : what every WebSocket client costs before it asks for anything.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">9,799</span>
        <span class="am-bench-kpi__sub">588,525 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">5.59<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 5.59 ms · TCP 0.22 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">10.8<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 26.7 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.9 vCPU</b> · whole server busy <b>99 %</b> · load generator busy <b>66 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Connect : the token of the API user · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>"
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, leave

┌─────────────┬─────────┬──────────┬──────────┬──────────┬──────────┬─────────┬──────────┐
│ Stat        │ 2.5%    │ 50%      │ 97.5%    │ 99%      │ Avg      │ Stdev   │ Max      │
├─────────────┼─────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ TCP connect │ 0.15 ms │ 0.22 ms  │ 0.58 ms  │ 0.99 ms  │ 0.25 ms  │ 0.21 ms │ 9.82 ms  │
├─────────────┼─────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ CONNECTED   │ 1.87 ms │ 5.59 ms  │ 9.81 ms  │ 10.8 ms  │ 5.6 ms   │ 2.11 ms │ 26.72 ms │
├─────────────┼─────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ Left        │ 5.58 ms │ 10.06 ms │ 15.62 ms │ 17.01 ms │ 10.18 ms │ 2.63 ms │ 39.81 ms │
└─────────────┴─────────┴──────────┴──────────┴──────────┴──────────┴─────────┴──────────┘
┌─────────────┬───────┬───────┬───────┬────────┬─────────┬────────┬───────┐
│ Stat        │ 1%    │ 2.5%  │ 50%   │ 97.5%  │ Avg     │ Stdev  │ Min   │
├─────────────┼───────┼───────┼───────┼────────┼─────────┼────────┼───────┤
│ Clients/Sec │ 7,743 │ 8,580 │ 9,809 │ 10,840 │ 9,808.8 │ 602.66 │ 7,743 │
└─────────────┴───────┴───────┴───────┴────────┴─────────┴────────┴───────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

589k clients let in in 60.06s, 0 refused or lost
```

</div>

### Connect : both tokens { #connect-2-tokens }

A client connects with `x-am-authorization` and `x-am-user-authorization`, is told `CONNECTED`, and leaves. Both tokens are checked : the one of the API user, and the one of a person, made by the DB token generator of the account.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">9,504</span>
        <span class="am-bench-kpi__sub">570,797 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">5.77<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 5.77 ms · TCP 0.24 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">11.4<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 27.5 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.9 vCPU</b> · whole server busy <b>99 %</b> · load generator busy <b>62 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Connect : both tokens · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, leave

┌─────────────┬─────────┬──────────┬──────────┬──────────┬──────────┬─────────┬──────────┐
│ Stat        │ 2.5%    │ 50%      │ 97.5%    │ 99%      │ Avg      │ Stdev   │ Max      │
├─────────────┼─────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ TCP connect │ 0.16 ms │ 0.24 ms  │ 1.01 ms  │ 1.38 ms  │ 0.32 ms  │ 0.29 ms │ 15.18 ms │
├─────────────┼─────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ CONNECTED   │ 1.93 ms │ 5.77 ms  │ 10.42 ms │ 11.44 ms │ 5.84 ms  │ 2.24 ms │ 27.5 ms  │
├─────────────┼─────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ Left        │ 5.59 ms │ 10.29 ms │ 16.56 ms │ 17.94 ms │ 10.49 ms │ 2.83 ms │ 36.1 ms  │
└─────────────┴─────────┴──────────┴──────────┴──────────┴──────────┴─────────┴──────────┘
┌─────────────┬───────┬───────┬────────┬────────┬─────────┬────────┬───────┐
│ Stat        │ 1%    │ 2.5%  │ 50%    │ 97.5%  │ Avg     │ Stdev  │ Min   │
├─────────────┼───────┼───────┼────────┼────────┼─────────┼────────┼───────┤
│ Clients/Sec │ 7,633 │ 7,780 │ 10,036 │ 10,775 │ 9,513.3 │ 945.61 │ 7,633 │
└─────────────┴───────┴───────┴────────┴────────┴─────────┴────────┴───────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

571k clients let in in 60.06s, 0 refused or lost
```

</div>

### Connect with both tokens and subscribe { #subscribe }

The whole of what an application does : connect with both tokens, `CONNECTED`, one `REGISTER` for a custom WebSocket event with a condition of its own (`recipientId` : its user id), the answer, then leave. API Maker checks the groups and the auth provider of the event, keeps the subscription in Redis and listens on its channel ; when the client leaves, all of it is taken back.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">4,041</span>
        <span class="am-bench-kpi__sub">242,684 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">21.5<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 4.80 ms · TCP 0.21 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">31.2<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 54.1 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.5 vCPU</b> · Redis <b>0.2 vCPU</b> · whole server busy <b>100 %</b> · load generator busy <b>37 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Connect with both tokens and subscribe · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>" --register 'order-updates'
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, REGISTER, leave

┌─────────────┬──────────┬──────────┬──────────┬──────────┬──────────┬─────────┬──────────┐
│ Stat        │ 2.5%     │ 50%      │ 97.5%    │ 99%      │ Avg      │ Stdev   │ Max      │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ TCP connect │ 0.15 ms  │ 0.21 ms  │ 0.37 ms  │ 0.53 ms  │ 0.23 ms  │ 0.17 ms │ 9.45 ms  │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ CONNECTED   │ 1.56 ms  │ 4.8 ms   │ 9.02 ms  │ 10.02 ms │ 4.93 ms  │ 1.95 ms │ 24.85 ms │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ REGISTER    │ 13.98 ms │ 21.47 ms │ 29.3 ms  │ 31.2 ms  │ 21.51 ms │ 3.86 ms │ 54.14 ms │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ Left        │ 16.94 ms │ 24.59 ms │ 33.25 ms │ 35.42 ms │ 24.73 ms │ 4.13 ms │ 64.22 ms │
└─────────────┴──────────┴──────────┴──────────┴──────────┴──────────┴─────────┴──────────┘
┌─────────────┬───────┬───────┬───────┬───────┬─────────┬────────┬───────┐
│ Stat        │ 1%    │ 2.5%  │ 50%   │ 97.5% │ Avg     │ Stdev  │ Min   │
├─────────────┼───────┼───────┼───────┼───────┼─────────┼────────┼───────┤
│ Clients/Sec │ 3,652 │ 3,657 │ 4,075 │ 4,381 │ 4,044.7 │ 195.87 │ 3,652 │
└─────────────┴───────┴───────┴───────┴───────┴─────────┴────────┴───────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

243k clients let in in 60.06s, 0 refused or lost
```

</div>

### Subscribe to an event with a can user connect code { #can-user-connect }

The same, on an event whose *can user connect code* decides who may subscribe : it reads the person of `x-am-user-authorization` from `g.req.auth`. The code ran in the server itself (lean code, QuickJS).

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">3,438</span>
        <span class="am-bench-kpi__sub">206,487 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">25.3<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 5.38 ms · TCP 0.21 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">37.0<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 52.7 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.5 vCPU</b> · Redis <b>0.2 vCPU</b> · whole server busy <b>100 %</b> · load generator busy <b>33 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Subscribe to an event with a can user connect code · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>" --register 'checked-token'
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, REGISTER, leave

┌─────────────┬──────────┬──────────┬──────────┬──────────┬──────────┬─────────┬──────────┐
│ Stat        │ 2.5%     │ 50%      │ 97.5%    │ 99%      │ Avg      │ Stdev   │ Max      │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ TCP connect │ 0.15 ms  │ 0.21 ms  │ 0.39 ms  │ 0.63 ms  │ 0.23 ms  │ 0.18 ms │ 11.8 ms  │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ CONNECTED   │ 1.72 ms  │ 5.38 ms  │ 10.26 ms │ 11.5 ms  │ 5.53 ms  │ 2.22 ms │ 22.75 ms │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ REGISTER    │ 16.48 ms │ 25.25 ms │ 34.82 ms │ 36.99 ms │ 25.34 ms │ 4.58 ms │ 52.7 ms  │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ Left        │ 20 ms    │ 28.86 ms │ 39.2 ms  │ 41.73 ms │ 29.07 ms │ 4.85 ms │ 61.6 ms  │
└─────────────┴──────────┴──────────┴──────────┴──────────┴──────────┴─────────┴──────────┘
┌─────────────┬───────┬───────┬───────┬───────┬─────────┬────────┬───────┐
│ Stat        │ 1%    │ 2.5%  │ 50%   │ 97.5% │ Avg     │ Stdev  │ Min   │
├─────────────┼───────┼───────┼───────┼───────┼─────────┼────────┼───────┤
│ Clients/Sec │ 3,048 │ 3,079 │ 3,461 │ 3,684 │ 3,441.4 │ 167.20 │ 3,048 │
└─────────────┴───────┴───────┴───────┴───────┴─────────┴────────┴───────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

206k clients let in in 60.06s, 0 refused or lost
```

</div>

### Subscribe : the code reads the database { #can-user-connect-database }

The same, with a can user connect code which also reads the person from the database (`g.sys.db.getAll` with a `find`) before it answers : one read of MongoDB for every subscription. The code ran in a sandbox of the account.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">1,605</span>
        <span class="am-bench-kpi__sub">96,421 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">56.5<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 8.26 ms · TCP 0.21 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">82.7<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 124 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.7 vCPU</b> · Redis <b>0.1 vCPU</b> · MongoDB <b>0.4 vCPU</b> · sandboxes <b>0.7 vCPU</b> · whole server busy <b>100 %</b> · load generator busy <b>17 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Subscribe : the code reads the database · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>" --register 'checked-database'
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, REGISTER, leave

┌─────────────┬──────────┬──────────┬──────────┬──────────┬──────────┬──────────┬───────────┐
│ Stat        │ 2.5%     │ 50%      │ 97.5%    │ 99%      │ Avg      │ Stdev    │ Max       │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼──────────┼───────────┤
│ TCP connect │ 0.16 ms  │ 0.21 ms  │ 0.34 ms  │ 0.4 ms   │ 0.22 ms  │ 0.09 ms  │ 6.67 ms   │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼──────────┼───────────┤
│ CONNECTED   │ 2.5 ms   │ 8.26 ms  │ 15.96 ms │ 17.52 ms │ 8.5 ms   │ 3.47 ms  │ 27.34 ms  │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼──────────┼───────────┤
│ REGISTER    │ 38.82 ms │ 56.45 ms │ 77.44 ms │ 82.69 ms │ 56.83 ms │ 9.79 ms  │ 123.78 ms │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼──────────┼───────────┤
│ Left        │ 43.81 ms │ 61.82 ms │ 83.65 ms │ 89.28 ms │ 62.28 ms │ 10.09 ms │ 131.84 ms │
└─────────────┴──────────┴──────────┴──────────┴──────────┴──────────┴──────────┴───────────┘
┌─────────────┬───────┬───────┬───────┬───────┬─────────┬───────┬───────┐
│ Stat        │ 1%    │ 2.5%  │ 50%   │ 97.5% │ Avg     │ Stdev │ Min   │
├─────────────┼───────┼───────┼───────┼───────┼─────────┼───────┼───────┤
│ Clients/Sec │ 1,322 │ 1,429 │ 1,620 │ 1,690 │ 1,607.0 │ 60.82 │ 1,322 │
└─────────────┴───────┴───────┴───────┴───────┴─────────┴───────┴───────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

96k clients let in in 60.06s, 0 refused or lost
```

</div>

### Subscribe : the code reads the clock { #can-user-connect-sandbox }

The same, with a can user connect code which reads the time of the machine (`Date.now()`) : code which is not lean, so API Maker runs it in a sandbox of the account. The code ran in a sandbox of the account.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">3,031</span>
        <span class="am-bench-kpi__sub">182,012 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">29.6<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 5.06 ms · TCP 0.21 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">42.7<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 59.9 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.3 vCPU</b> · Redis <b>0.2 vCPU</b> · sandboxes <b>0.3 vCPU</b> · whole server busy <b>100 %</b> · load generator busy <b>31 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Subscribe : the code reads the clock · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>" --register 'checked-sandbox'
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, REGISTER, leave

┌─────────────┬──────────┬──────────┬──────────┬──────────┬──────────┬─────────┬──────────┐
│ Stat        │ 2.5%     │ 50%      │ 97.5%    │ 99%      │ Avg      │ Stdev   │ Max      │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ TCP connect │ 0.15 ms  │ 0.21 ms  │ 0.36 ms  │ 0.47 ms  │ 0.23 ms  │ 0.14 ms │ 10.56 ms │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ CONNECTED   │ 1.75 ms  │ 5.06 ms  │ 9.31 ms  │ 10.31 ms │ 5.18 ms  │ 1.95 ms │ 22.29 ms │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ REGISTER    │ 19.52 ms │ 29.62 ms │ 40.26 ms │ 42.69 ms │ 29.67 ms │ 5.26 ms │ 59.87 ms │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ Left        │ 22.5 ms  │ 32.86 ms │ 44.13 ms │ 46.66 ms │ 32.97 ms │ 5.49 ms │ 63.62 ms │
└─────────────┴──────────┴──────────┴──────────┴──────────┴──────────┴─────────┴──────────┘
┌─────────────┬───────┬───────┬───────┬───────┬─────────┬────────┬───────┐
│ Stat        │ 1%    │ 2.5%  │ 50%   │ 97.5% │ Avg     │ Stdev  │ Min   │
├─────────────┼───────┼───────┼───────┼───────┼─────────┼────────┼───────┤
│ Clients/Sec │ 2,670 │ 2,687 │ 2,996 │ 3,608 │ 3,033.5 │ 211.32 │ 2,670 │
└─────────────┴───────┴───────┴───────┴───────┴─────────┴────────┴───────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

182k clients let in in 60.06s, 0 refused or lost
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
| No code | – | **4,041** | 21.5 ms | 31.2 ms | – |
| Reads the person of the token | the server (QuickJS) | **3,438** | 25.3 ms | 37.0 ms | 15 % fewer |
| Reads the person from the database | a sandbox of the account | **1,605** | 56.5 ms | 82.7 ms | 60 % fewer |
| Reads the clock | a sandbox of the account | **3,031** | 29.6 ms | 42.7 ms | 25 % fewer |

Lean code (it only reads what it is handed) runs in the server itself, with QuickJS, on the thread which serves the client. Code which needs more runs in a sandbox of the account : every subscription is then a round trip to the sandbox.

## Notifications { #notifications }

With 10,000 clients connected, autocannon makes the HTTP calls which notify them, for 60 seconds, and the clients count what they receive and how late. Each kind of notification is measured twice : at a pace far under what the server takes, which shows how long a notification takes, and with no pace, which shows how many a second the server tells. *Delivery* is the time from the moment autocannon writes the request to the moment the client reads the notification : the HTTP call, API Maker, Redis, and the WebSocket.

### A notification for one person { #one-person }

autocannon calls the [emit event WS API](/v4/docs/apis-all/system-apis/system-generated-emit-event-ws-api.html) with both tokens ; every call names another one of the 10,000 connected clients (`recipientId`), which is the only one told. The clients measure how long each notification took from the moment its request was written.

=== "1,000 calls a second"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second (paced)</span>
            <span class="am-bench-kpi__value">1,000</span>
            <span class="am-bench-kpi__sub">60,000 calls in 60 s, 10 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">991</span>
            <span class="am-bench-kpi__sub">60,010 received by 10,000 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">1.45<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 1.52 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">3.15<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 6.24 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.2 vCPU</b> · Redis <b>0.0 vCPU</b> · whole server busy <b>15 %</b> · load generator busy <b>13 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, 1,000 a second</span></div>

    ```text
    $ autocannon -c 10 -d 60 -R 1000 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    10 connections

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬──────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max  │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼──────┤
    │ Latency │ 0 ms │ 1 ms │ 2 ms  │ 3 ms │ 1.18 ms │ 0.51 ms │ 6 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴──────┘
    ┌───────────┬────────┬────────┬────────┬────────┬────────┬────────┬────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%    │ 97.5%  │ Avg    │ Stdev  │ Min    │
    ├───────────┼────────┼────────┼────────┼────────┼────────┼────────┼────────┤
    │ Req/Sec   │ 999    │ 1,000  │ 1,000  │ 1,000  │ 1,000  │ 0.19   │ 999    │
    ├───────────┼────────┼────────┼────────┼────────┼────────┼────────┼────────┤
    │ Bytes/Sec │ 357 kB │ 357 kB │ 357 kB │ 357 kB │ 357 kB │ 46.7 B │ 357 kB │
    └───────────┴────────┴────────┴────────┴────────┴────────┴────────┴────────┘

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
    │ 2.5        │ 0            │
    ├────────────┼──────────────┤
    │ 10         │ 1            │
    ├────────────┼──────────────┤
    │ 25         │ 1            │
    ├────────────┼──────────────┤
    │ 50         │ 1            │
    ├────────────┼──────────────┤
    │ 75         │ 1            │
    ├────────────┼──────────────┤
    │ 90         │ 2            │
    ├────────────┼──────────────┤
    │ 97.5       │ 2            │
    ├────────────┼──────────────┤
    │ 99         │ 3            │
    ├────────────┼──────────────┤
    │ 99.9       │ 4            │
    ├────────────┼──────────────┤
    │ 99.99      │ 5            │
    ├────────────┼──────────────┤
    │ 99.999     │ 6            │
    └────────────┴──────────────┘

    61k requests in 60.06s, 21.4 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    10,000 clients subscribed, 63.57s

    ┌──────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┐
    │ Stat     │ 2.5%    │ 50%     │ 97.5%   │ 99%     │ Avg     │ Stdev   │ Max     │
    ├──────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Delivery │ 0.81 ms │ 1.45 ms │ 2.67 ms │ 3.15 ms │ 1.52 ms │ 0.48 ms │ 6.24 ms │
    └──────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┘
    ┌───────────┬────┬──────┬───────┬───────┬───────┬────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%   │ 97.5% │ Avg   │ Stdev  │ Min │
    ├───────────┼────┼──────┼───────┼───────┼───────┼────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 1,000 │ 1,000 │ 951.8 │ 213.87 │ 0   │
    └───────────┴────┴──────┴───────┴───────┴───────┴────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    60k notifications received in 63.57s (60,010 of 60,000 expected), 10.7 MB read
    ```

    </div>

=== "As many as the server takes"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second</span>
            <span class="am-bench-kpi__value">7,657</span>
            <span class="am-bench-kpi__sub">459,373 calls in 60 s, 100 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">7,562</span>
            <span class="am-bench-kpi__sub">459,473 received by 10,000 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">12.9<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 12.9 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">19.5<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 37.9 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.6 vCPU</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>99 %</b> · load generator busy <b>44 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, as many as the server takes</span></div>

    ```text
    $ autocannon -c 100 -d 60 -w 4 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    100 connections
    4 workers

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 8 ms │ 12 ms │ 18 ms │ 19 ms │ 12.52 ms │ 2.55 ms │ 47 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%  │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 6,543   │ 7,063   │ 7,639   │ 8,131  │ 7,656.74 │ 303.3  │ 6,540   │
    ├───────────┼─────────┼─────────┼─────────┼────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 2.34 MB │ 2.52 MB │ 2.73 MB │ 2.9 MB │ 2.73 MB  │ 108 kB │ 2.33 MB │
    └───────────┴─────────┴─────────┴─────────┴────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 240

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 2            │
    ├────────────┼──────────────┤
    │ 0.01       │ 3            │
    ├────────────┼──────────────┤
    │ 0.1        │ 5            │
    ├────────────┼──────────────┤
    │ 1          │ 7            │
    ├────────────┼──────────────┤
    │ 2.5        │ 8            │
    ├────────────┼──────────────┤
    │ 10         │ 9            │
    ├────────────┼──────────────┤
    │ 25         │ 11           │
    ├────────────┼──────────────┤
    │ 50         │ 12           │
    ├────────────┼──────────────┤
    │ 75         │ 14           │
    ├────────────┼──────────────┤
    │ 90         │ 16           │
    ├────────────┼──────────────┤
    │ 97.5       │ 18           │
    ├────────────┼──────────────┤
    │ 99         │ 19           │
    ├────────────┼──────────────┤
    │ 99.9       │ 24           │
    ├────────────┼──────────────┤
    │ 99.99      │ 35           │
    ├────────────┼──────────────┤
    │ 99.999     │ 45           │
    └────────────┴──────────────┘

    459k requests in 60.04s, 164 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    10,000 clients subscribed, 63.77s

    ┌──────────┬─────────┬──────────┬──────────┬──────────┬─────────┬─────────┬──────────┐
    │ Stat     │ 2.5%    │ 50%      │ 97.5%    │ 99%      │ Avg     │ Stdev   │ Max      │
    ├──────────┼─────────┼──────────┼──────────┼──────────┼─────────┼─────────┼──────────┤
    │ Delivery │ 7.99 ms │ 12.87 ms │ 18.08 ms │ 19.49 ms │ 12.9 ms │ 2.51 ms │ 37.92 ms │
    └──────────┴─────────┴──────────┴──────────┴──────────┴─────────┴─────────┴──────────┘
    ┌───────────┬────┬──────┬───────┬───────┬─────────┬─────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%   │ 97.5% │ Avg     │ Stdev   │ Min │
    ├───────────┼────┼──────┼───────┼───────┼─────────┼─────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 7,654 │ 8,278 │ 7,358.7 │ 1435.98 │ 0   │
    └───────────┴────┴──────┴───────┴───────┴─────────┴─────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    459k notifications received in 63.77s (459,473 of 459,373 expected), 82.3 MB read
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
            <span class="am-bench-kpi__value">4,995</span>
            <span class="am-bench-kpi__sub">300,000 received by 1,000 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">8.82<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 9.18 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">18.0<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 23.5 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.1 vCPU</b> · Redis <b>0.0 vCPU</b> · whole server busy <b>8 %</b> · load generator busy <b>10 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A broadcast to 1,000 clients, 5 a second</span></div>

    ```text
    $ autocannon -c 1 -d 60 -R 5 -l -m POST -b '{"name":"announcements","eventData":{"t":<now>,"type":"announcement","text":"Hello from API Maker"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    1 connections

    ┌─────────┬──────┬──────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 1 ms │ 8 ms │ 17 ms │ 19 ms │ 8.09 ms │ 4.64 ms │ 23 ms │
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
    │ 25         │ 4            │
    ├────────────┼──────────────┤
    │ 50         │ 8            │
    ├────────────┼──────────────┤
    │ 75         │ 12           │
    ├────────────┼──────────────┤
    │ 90         │ 14           │
    ├────────────┼──────────────┤
    │ 97.5       │ 17           │
    ├────────────┼──────────────┤
    │ 99         │ 19           │
    ├────────────┼──────────────┤
    │ 99.9       │ 22           │
    ├────────────┼──────────────┤
    │ 99.99      │ 23           │
    ├────────────┼──────────────┤
    │ 99.999     │ 23           │
    └────────────┴──────────────┘

    305 requests in 60.06s, 108 kB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    1,000 clients subscribed, 63.07s

    ┌──────────┬─────────┬─────────┬──────────┬───────┬─────────┬─────────┬──────────┐
    │ Stat     │ 2.5%    │ 50%     │ 97.5%    │ 99%   │ Avg     │ Stdev   │ Max      │
    ├──────────┼─────────┼─────────┼──────────┼───────┼─────────┼─────────┼──────────┤
    │ Delivery │ 4.04 ms │ 8.82 ms │ 16.42 ms │ 18 ms │ 9.18 ms │ 3.46 ms │ 23.46 ms │
    └──────────┴─────────┴─────────┴──────────┴───────┴─────────┴─────────┴──────────┘
    ┌───────────┬────┬──────┬───────┬───────┬─────────┬────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%   │ 97.5% │ Avg     │ Stdev  │ Min │
    ├───────────┼────┼──────┼───────┼───────┼─────────┼────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 5,000 │ 5,000 │ 4,836.1 │ 890.39 │ 0   │
    └───────────┴────┴──────┴───────┴───────┴─────────┴────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 63

    300k notifications received in 63.07s (300,000 of 300,000 expected), 46.0 MB read
    ```

    </div>

=== "As many as the server takes"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second</span>
            <span class="am-bench-kpi__value">105</span>
            <span class="am-bench-kpi__sub">6,268 calls in 60 s, 10 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">103,387</span>
            <span class="am-bench-kpi__sub">6,273,000 received by 1,000 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">85.3<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 85.6 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">153<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 228 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.8 vCPU</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>98 %</b> · load generator busy <b>65 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A broadcast to 1,000 clients, as many as the server takes</span></div>

    ```text
    $ autocannon -c 10 -d 60 -w 2 -l -m POST -b '{"name":"announcements","eventData":{"t":<now>,"type":"announcement","text":"Hello from API Maker"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    10 connections
    2 workers

    ┌─────────┬───────┬───────┬────────┬────────┬──────────┬──────────┬────────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5%  │ 99%    │ Avg      │ Stdev    │ Max    │
    ├─────────┼───────┼───────┼────────┼────────┼──────────┼──────────┼────────┤
    │ Latency │ 47 ms │ 94 ms │ 150 ms │ 166 ms │ 95.09 ms │ 25.46 ms │ 227 ms │
    └─────────┴───────┴───────┴────────┴────────┴──────────┴──────────┴────────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Req/Sec   │ 72      │ 74      │ 102     │ 144     │ 104.47  │ 14.74   │ 72      │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Bytes/Sec │ 25.9 kB │ 26.7 kB │ 36.7 kB │ 51.9 kB │ 37.6 kB │ 5.31 kB │ 25.9 kB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 120

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 21           │
    ├────────────┼──────────────┤
    │ 0.01       │ 21           │
    ├────────────┼──────────────┤
    │ 0.1        │ 28           │
    ├────────────┼──────────────┤
    │ 1          │ 38           │
    ├────────────┼──────────────┤
    │ 2.5        │ 47           │
    ├────────────┼──────────────┤
    │ 10         │ 63           │
    ├────────────┼──────────────┤
    │ 25         │ 79           │
    ├────────────┼──────────────┤
    │ 50         │ 94           │
    ├────────────┼──────────────┤
    │ 75         │ 110          │
    ├────────────┼──────────────┤
    │ 90         │ 127          │
    ├────────────┼──────────────┤
    │ 97.5       │ 150          │
    ├────────────┼──────────────┤
    │ 99         │ 166          │
    ├────────────┼──────────────┤
    │ 99.9       │ 195          │
    ├────────────┼──────────────┤
    │ 99.99      │ 227          │
    ├────────────┼──────────────┤
    │ 99.999     │ 227          │
    └────────────┴──────────────┘

    6k requests in 60.02s, 2.26 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    1,000 clients subscribed, 63.68s

    ┌──────────┬──────────┬──────────┬───────────┬───────────┬──────────┬──────────┬───────────┐
    │ Stat     │ 2.5%     │ 50%      │ 97.5%     │ 99%       │ Avg      │ Stdev    │ Max       │
    ├──────────┼──────────┼──────────┼───────────┼───────────┼──────────┼──────────┼───────────┤
    │ Delivery │ 38.66 ms │ 85.31 ms │ 138.24 ms │ 152.96 ms │ 85.61 ms │ 24.73 ms │ 227.71 ms │
    └──────────┴──────────┴──────────┴───────────┴───────────┴──────────┴──────────┴───────────┘
    ┌───────────┬────┬──────┬─────────┬─────────┬───────────┬──────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%     │ 97.5%   │ Avg       │ Stdev    │ Min │
    ├───────────┼────┼──────┼─────────┼─────────┼───────────┼──────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 100,764 │ 155,848 │ 100,208.6 │ 23868.95 │ 0   │
    └───────────┴────┴──────┴─────────┴─────────┴───────────┴──────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    6.27M notifications received in 63.68s (6,273,000 of 6,268,000 expected), 962.5 MB read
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
            <span class="am-bench-kpi__value">4,931</span>
            <span class="am-bench-kpi__sub">301,000 received by 100 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">25.3<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 25.3 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">44.4<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 55.3 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.1 vCPU</b> · Redis <b>0.0 vCPU</b> · MongoDB <b>0.0 vCPU</b> · whole server busy <b>9 %</b> · load generator busy <b>11 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · Inserts told to 100 clients, 50 inserts a second</span></div>

    ```text
    $ autocannon -c 10 -d 60 -R 50 -l -m POST -b '{"customer_id":1,"first_name":"BENCH","last_name":"INSERT","phone":<now>,"last_update":"2006-02-15T04:34:00.330Z","pincode":111111,"shipping_id":2,"dob":"2022-10-30T03:25:03.000Z","country":"India"}' -H "content-type: application/json" "http://<server>:38246/api/schema/bench/mongodb/am_bench/inserts_public/save-single-or-multiple"
    Running 60s test @ http://<server>:38246/api/schema/bench/mongodb/am_bench/inserts_public/save-single-or-multiple
    10 connections

    ┌─────────┬──────┬──────┬───────┬───────┬────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg    │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼────────┼─────────┼───────┤
    │ Latency │ 1 ms │ 8 ms │ 21 ms │ 24 ms │ 8.6 ms │ 5.64 ms │ 36 ms │
    └─────────┴──────┴──────┴───────┴───────┴────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Req/Sec   │ 50      │ 50      │ 50      │ 50      │ 50      │ 0      │ 50      │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Bytes/Sec │ 30.2 kB │ 30.2 kB │ 30.3 kB │ 30.3 kB │ 30.2 kB │ 2.88 B │ 30.2 kB │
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
    │ 10         │ 2            │
    ├────────────┼──────────────┤
    │ 25         │ 4            │
    ├────────────┼──────────────┤
    │ 50         │ 8            │
    ├────────────┼──────────────┤
    │ 75         │ 12           │
    ├────────────┼──────────────┤
    │ 90         │ 16           │
    ├────────────┼──────────────┤
    │ 97.5       │ 21           │
    ├────────────┼──────────────┤
    │ 99         │ 24           │
    ├────────────┼──────────────┤
    │ 99.9       │ 31           │
    ├────────────┼──────────────┤
    │ 99.99      │ 34           │
    ├────────────┼──────────────┤
    │ 99.999     │ 36           │
    └────────────┴──────────────┘

    3k requests in 60.03s, 1.81 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    100 clients subscribed, 64.04s

    ┌──────────┬──────────┬─────────┬──────────┬──────────┬──────────┬─────────┬──────────┐
    │ Stat     │ 2.5%     │ 50%     │ 97.5%    │ 99%      │ Avg      │ Stdev   │ Max      │
    ├──────────┼──────────┼─────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
    │ Delivery │ 10.29 ms │ 25.3 ms │ 40.32 ms │ 44.42 ms │ 25.32 ms │ 7.56 ms │ 55.33 ms │
    └──────────┴──────────┴─────────┴──────────┴──────────┴──────────┴─────────┴──────────┘
    ┌───────────┬────┬──────┬───────┬───────┬─────────┬─────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%   │ 97.5% │ Avg     │ Stdev   │ Min │
    ├───────────┼────┼──────┼───────┼───────┼─────────┼─────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 5,000 │ 5,000 │ 4,774.2 │ 1006.74 │ 0   │
    └───────────┴────┴──────┴───────┴───────┴─────────┴─────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    301k notifications received in 64.04s (301,000 of 300,000 expected), 94.4 MB read
    ```

    </div>

=== "As many as the server takes"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second</span>
            <span class="am-bench-kpi__value">604</span>
            <span class="am-bench-kpi__sub">36,218 calls in 60 s, 100 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">59,275</span>
            <span class="am-bench-kpi__sub">3,631,600 received by 100 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">562<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 560 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">716<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 842 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.4 vCPU</b> · Redis <b>0.1 vCPU</b> · MongoDB <b>0.4 vCPU</b> · whole server busy <b>99 %</b> · load generator busy <b>39 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · Inserts told to 100 clients, as many as the server takes</span></div>

    ```text
    $ autocannon -c 100 -d 60 -w 4 -l -m POST -b '{"customer_id":1,"first_name":"BENCH","last_name":"INSERT","phone":<now>,"last_update":"2006-02-15T04:34:00.330Z","pincode":111111,"shipping_id":2,"dob":"2022-10-30T03:25:03.000Z","country":"India"}' -H "content-type: application/json" "http://<server>:38246/api/schema/bench/mongodb/am_bench/inserts_public/save-single-or-multiple"
    Running 60s test @ http://<server>:38246/api/schema/bench/mongodb/am_bench/inserts_public/save-single-or-multiple
    100 connections
    4 workers

    ┌─────────┬───────┬────────┬────────┬────────┬───────────┬──────────┬────────┐
    │ Stat    │ 2.5%  │ 50%    │ 97.5%  │ 99%    │ Avg       │ Stdev    │ Max    │
    ├─────────┼───────┼────────┼────────┼────────┼───────────┼──────────┼────────┤
    │ Latency │ 92 ms │ 163 ms │ 249 ms │ 286 ms │ 164.89 ms │ 39.85 ms │ 403 ms │
    └─────────┴───────┴────────┴────────┴────────┴───────────┴──────────┴────────┘
    ┌───────────┬────────┬────────┬────────┬────────┬────────┬─────────┬────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%    │ 97.5%  │ Avg    │ Stdev   │ Min    │
    ├───────────┼────────┼────────┼────────┼────────┼────────┼─────────┼────────┤
    │ Req/Sec   │ 489    │ 511    │ 605    │ 684    │ 603.64 │ 51.02   │ 489    │
    ├───────────┼────────┼────────┼────────┼────────┼────────┼─────────┼────────┤
    │ Bytes/Sec │ 296 kB │ 309 kB │ 366 kB │ 414 kB │ 365 kB │ 30.8 kB │ 296 kB │
    └───────────┴────────┴────────┴────────┴────────┴────────┴─────────┴────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 240

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 19           │
    ├────────────┼──────────────┤
    │ 0.01       │ 32           │
    ├────────────┼──────────────┤
    │ 0.1        │ 43           │
    ├────────────┼──────────────┤
    │ 1          │ 73           │
    ├────────────┼──────────────┤
    │ 2.5        │ 92           │
    ├────────────┼──────────────┤
    │ 10         │ 119          │
    ├────────────┼──────────────┤
    │ 25         │ 140          │
    ├────────────┼──────────────┤
    │ 50         │ 163          │
    ├────────────┼──────────────┤
    │ 75         │ 187          │
    ├────────────┼──────────────┤
    │ 90         │ 212          │
    ├────────────┼──────────────┤
    │ 97.5       │ 249          │
    ├────────────┼──────────────┤
    │ 99         │ 286          │
    ├────────────┼──────────────┤
    │ 99.9       │ 362          │
    ├────────────┼──────────────┤
    │ 99.99      │ 401          │
    ├────────────┼──────────────┤
    │ 99.999     │ 403          │
    └────────────┴──────────────┘

    36k requests in 60.03s, 21.9 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    100 clients subscribed, 64.27s

    ┌──────────┬───────────┬───────────┬───────────┬───────────┬───────────┬──────────┬───────────┐
    │ Stat     │ 2.5%      │ 50%       │ 97.5%     │ 99%       │ Avg       │ Stdev    │ Max       │
    ├──────────┼───────────┼───────────┼───────────┼───────────┼───────────┼──────────┼───────────┤
    │ Delivery │ 415.23 ms │ 561.66 ms │ 684.54 ms │ 715.78 ms │ 559.78 ms │ 70.38 ms │ 841.73 ms │
    └──────────┴───────────┴───────────┴───────────┴───────────┴───────────┴──────────┴───────────┘
    ┌───────────┬────┬──────┬────────┬────────┬──────────┬──────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%    │ 97.5%  │ Avg      │ Stdev    │ Min │
    ├───────────┼────┼──────┼────────┼────────┼──────────┼──────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 59,959 │ 67,002 │ 58,105.2 │ 11502.50 │ 0   │
    └───────────┴────┴──────┴────────┴────────┴──────────┴──────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    3.63M notifications received in 64.27s (3,631,600 of 3,621,800 expected), 1139.1 MB read
    ```

    </div>


## With every client connected { #full }

The same runs once more, with 338,016 clients connected and waiting : what a server which is full of WebSocket clients still does.

| | No client, or 10,000 | 338,016 clients connected |
|---|--:|--:|
| A notification for one person, 1,000 a second : delivery p50 | 1.45 ms | **1.47 ms** |
| … p99 | 3.15 ms | **3.27 ms** |
| A notification for one person, as many as the server takes | 7,562 / s | **6,967 / s** |
| Get all with both tokens, 100 connections (autocannon) | 3,379 req/s | **3,006 req/s** |
| … latency p50 / p99 | 29 ms / 49 ms | **30 ms / 128 ms** |

=== "Notification, 1,000 a second"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second (paced)</span>
            <span class="am-bench-kpi__value">1,000</span>
            <span class="am-bench-kpi__sub">60,000 calls in 60 s, 10 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">991</span>
            <span class="am-bench-kpi__sub">60,006 received by 338,016 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">1.47<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 1.56 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">3.27<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 26.1 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.3 vCPU</b> · Redis <b>0.0 vCPU</b> · whole server busy <b>22 %</b> · load generator busy <b>17 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, 1,000 a second, every client connected</span></div>

    ```text
    $ autocannon -c 10 -d 60 -R 1000 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    10 connections

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼───────┤
    │ Latency │ 0 ms │ 1 ms │ 3 ms  │ 4 ms │ 1.28 ms │ 1.18 ms │ 26 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴───────┘
    ┌───────────┬────────┬────────┬────────┬────────┬────────┬───────┬────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%    │ 97.5%  │ Avg    │ Stdev │ Min    │
    ├───────────┼────────┼────────┼────────┼────────┼────────┼───────┼────────┤
    │ Req/Sec   │ 998    │ 998    │ 1,000  │ 1,001  │ 1,000  │ 0.61  │ 998    │
    ├───────────┼────────┼────────┼────────┼────────┼────────┼───────┼────────┤
    │ Bytes/Sec │ 356 kB │ 356 kB │ 357 kB │ 357 kB │ 357 kB │ 187 B │ 356 kB │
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
    │ 1          │ 0            │
    ├────────────┼──────────────┤
    │ 2.5        │ 0            │
    ├────────────┼──────────────┤
    │ 10         │ 1            │
    ├────────────┼──────────────┤
    │ 25         │ 1            │
    ├────────────┼──────────────┤
    │ 50         │ 1            │
    ├────────────┼──────────────┤
    │ 75         │ 1            │
    ├────────────┼──────────────┤
    │ 90         │ 2            │
    ├────────────┼──────────────┤
    │ 97.5       │ 3            │
    ├────────────┼──────────────┤
    │ 99         │ 4            │
    ├────────────┼──────────────┤
    │ 99.9       │ 20           │
    ├────────────┼──────────────┤
    │ 99.99      │ 24           │
    ├────────────┼──────────────┤
    │ 99.999     │ 26           │
    └────────────┴──────────────┘

    61k requests in 60.05s, 21.4 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    338,016 clients subscribed, 63.56s

    ┌──────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬──────────┐
    │ Stat     │ 2.5%    │ 50%     │ 97.5%   │ 99%     │ Avg     │ Stdev   │ Max      │
    ├──────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼──────────┤
    │ Delivery │ 0.81 ms │ 1.47 ms │ 2.77 ms │ 3.27 ms │ 1.56 ms │ 0.67 ms │ 26.14 ms │
    └──────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴──────────┘
    ┌───────────┬────┬──────┬───────┬───────┬───────┬────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%   │ 97.5% │ Avg   │ Stdev  │ Min │
    ├───────────┼────┼──────┼───────┼───────┼───────┼────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 1,000 │ 1,000 │ 951.7 │ 214.15 │ 0   │
    └───────────┴────┴──────┴───────┴───────┴───────┴────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    60k notifications received in 63.56s (60,006 of 60,000 expected), 10.8 MB read
    ```

    </div>

=== "Notification, as many as the server takes"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second</span>
            <span class="am-bench-kpi__value">7,055</span>
            <span class="am-bench-kpi__sub">423,236 calls in 60 s, 100 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">6,967</span>
            <span class="am-bench-kpi__sub">423,336 received by 338,016 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">13.0<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 14.0 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">43.4<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 258 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.6 vCPU</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>99 %</b> · load generator busy <b>50 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, as many as the server takes, every client connected</span></div>

    ```text
    $ autocannon -c 100 -d 60 -w 4 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    100 connections
    4 workers

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬─────────┬────────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max    │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼─────────┼────────┤
    │ Latency │ 8 ms │ 13 ms │ 28 ms │ 43 ms │ 13.64 ms │ 7.38 ms │ 188 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴─────────┴────────┘
    ┌───────────┬─────────┬─────────┬────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%    │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 6,495   │ 6,539   │ 6,991  │ 7,747   │ 7,054.54 │ 296.01 │ 6,493   │
    ├───────────┼─────────┼─────────┼────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 2.32 MB │ 2.33 MB │ 2.5 MB │ 2.77 MB │ 2.52 MB  │ 106 kB │ 2.32 MB │
    └───────────┴─────────┴─────────┴────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 240

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 2            │
    ├────────────┼──────────────┤
    │ 0.01       │ 3            │
    ├────────────┼──────────────┤
    │ 0.1        │ 4            │
    ├────────────┼──────────────┤
    │ 1          │ 7            │
    ├────────────┼──────────────┤
    │ 2.5        │ 8            │
    ├────────────┼──────────────┤
    │ 10         │ 9            │
    ├────────────┼──────────────┤
    │ 25         │ 11           │
    ├────────────┼──────────────┤
    │ 50         │ 13           │
    ├────────────┼──────────────┤
    │ 75         │ 14           │
    ├────────────┼──────────────┤
    │ 90         │ 17           │
    ├────────────┼──────────────┤
    │ 97.5       │ 28           │
    ├────────────┼──────────────┤
    │ 99         │ 43           │
    ├────────────┼──────────────┤
    │ 99.9       │ 98           │
    ├────────────┼──────────────┤
    │ 99.99      │ 155          │
    ├────────────┼──────────────┤
    │ 99.999     │ 186          │
    └────────────┴──────────────┘

    423k requests in 60.03s, 151 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    338,016 clients subscribed, 63.77s

    ┌──────────┬─────────┬──────────┬──────────┬──────────┬───────┬─────────┬───────────┐
    │ Stat     │ 2.5%    │ 50%      │ 97.5%    │ 99%      │ Avg   │ Stdev   │ Max       │
    ├──────────┼─────────┼──────────┼──────────┼──────────┼───────┼─────────┼───────────┤
    │ Delivery │ 7.93 ms │ 12.98 ms │ 28.13 ms │ 43.42 ms │ 14 ms │ 7.29 ms │ 258.18 ms │
    └──────────┴─────────┴──────────┴──────────┴──────────┴───────┴─────────┴───────────┘
    ┌───────────┬────┬──────┬───────┬───────┬─────────┬─────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%   │ 97.5% │ Avg     │ Stdev   │ Min │
    ├───────────┼────┼──────┼───────┼───────┼─────────┼─────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 6,963 │ 7,626 │ 6,774.2 │ 1329.02 │ 0   │
    └───────────┴────┴──────┴───────┴───────┴─────────┴─────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    423k notifications received in 63.77s (423,336 of 423,236 expected), 76.6 MB read
    ```

    </div>

=== "Get all with both tokens"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">3,006</span>
            <span class="am-bench-kpi__sub">180,301 requests in 60 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">30<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 32.77 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">128<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 374 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.1 vCPU</b> · Redis <b>0.0 vCPU</b> · MongoDB <b>0.6 vCPU</b> · whole server busy <b>100 %</b> · load generator busy <b>28 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · get all with both tokens · 338,016 WebSocket clients connected</span></div>

    ```text
    $ autocannon -c 100 -d 60 -w 4 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://<server>:38246/api/schema/bench/mongodb/am_bench/customers"
    Running 60s test @ http://<server>:38246/api/schema/bench/mongodb/am_bench/customers
    100 connections
    4 workers

    ┌─────────┬───────┬───────┬───────┬────────┬──────────┬──────────┬────────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%    │ Avg      │ Stdev    │ Max    │
    ├─────────┼───────┼───────┼───────┼────────┼──────────┼──────────┼────────┤
    │ Latency │ 12 ms │ 30 ms │ 73 ms │ 128 ms │ 32.77 ms │ 22.13 ms │ 374 ms │
    └─────────┴───────┴───────┴───────┴────────┴──────────┴──────────┴────────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 2,529   │ 2,535   │ 2,973   │ 3,677   │ 3,005.57 │ 266.17 │ 2,529   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 6.92 MB │ 6.93 MB │ 8.13 MB │ 10.1 MB │ 8.22 MB  │ 728 kB │ 6.92 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 240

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
    │ 2.5        │ 12           │
    ├────────────┼──────────────┤
    │ 10         │ 18           │
    ├────────────┼──────────────┤
    │ 25         │ 24           │
    ├────────────┼──────────────┤
    │ 50         │ 30           │
    ├────────────┼──────────────┤
    │ 75         │ 36           │
    ├────────────┼──────────────┤
    │ 90         │ 44           │
    ├────────────┼──────────────┤
    │ 97.5       │ 73           │
    ├────────────┼──────────────┤
    │ 99         │ 128          │
    ├────────────┼──────────────┤
    │ 99.9       │ 297          │
    ├────────────┼──────────────┤
    │ 99.99      │ 340          │
    ├────────────┼──────────────┤
    │ 99.999     │ 370          │
    └────────────┴──────────────┘

    180k requests in 60.03s, 493 MB read
    ```

    </div>


## A restart { #restart }

API Maker was restarted (`systemctl restart api_maker_be`) with 253,512 clients connected : the newest left first, down to 75 % of the 338,016 it held. Every client of a restarted server comes back within the same seconds and waits for its turn with its request in the kernel, about 4 KB each : a server needs that room. It takes what Redis keeps of them out first, then closes every client with the code `1001` (*Server is going away*) ; each client waits one to five seconds, as an application does, connects again with the same tokens and sends its `REGISTER` again. The server which comes back lets 256 clients in at a time and handles the messages of 256 at a time, the others wait for their turn : its memory comes back to what it was, not higher.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--amber">
        <span class="am-bench-kpi__label">Clients dropped</span>
        <span class="am-bench-kpi__value">253,512</span>
        <span class="am-bench-kpi__sub">of 253,512 connected</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">All back after</span>
        <span class="am-bench-kpi__value">90.0<small>s</small></span>
        <span class="am-bench-kpi__sub">the restart itself : 18.7 s</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">A client was away, p50</span>
        <span class="am-bench-kpi__value">48.9<small>s</small></span>
        <span class="am-bench-kpi__sub">its own wait of 1 to 5 s counted</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">A client was away, p99</span>
        <span class="am-bench-kpi__value">78.2<small>s</small></span>
        <span class="am-bench-kpi__sub">the longest : 86.5 s</span>
    </div>
</div>

After the restart, with the 253,512 clients back : API Maker 944 MB (1,110 MB before it), 1,075 MB of memory available. They were then told again, each for itself, 1,000 notifications a second for 60 seconds : **all 60,000 arrived**, in 1.66 ms (p50) and 3.97 ms (p99). A client whose subscription had not come back with it would have been told nothing.

### Every client leaves at once { #leave }

At the end of the run, the 253,512 clients closed their connection in the same second, as when a network or a load balancer in front of the server goes. The server had closed every one of their sockets after **10.1 s**, and Redis held nothing of them any more after **13.8 s**. A socket is closed at once, and Redis is told behind it.

## Questions

### How many WebSocket connections can API Maker hold on 2 shared vCPUs and 4 GB ?

338,016 clients were connected at the same time on this server, each with both tokens and a subscription of its own, with MongoDB, Redis and two sandboxes on the same machine. Memory is what ends first : a client costs about 8.5 KB of the server in all.

### How much memory does a WebSocket client cost ?

About 8.5 KB : 3.1 KB in the API Maker process, 4.3 KB in the Linux kernel (its socket) and 1.0 KB in Redis (its subscription). Measured between 100,000 and 250,000 clients which wait, each connected with both tokens and one subscription.

### How many clients can connect each second ?

4,041 clients a second connected with both tokens, subscribed and left, 100 at a time ; 9,504 a second without a subscription. With a can user connect code on the event : 3,438 a second.

### How fast does a notification reach a client ?

At 1,000 notifications a second, each for one person among 10,000 : 1.45 ms from the HTTP call to the client (p50), 3.15 ms for 99 % of them. With as many calls as the server takes : 7,562 notifications a second.

### Do connected WebSocket clients slow the APIs down ?

Get all with both tokens answered 3,379 requests a second with no WebSocket client, and 3,006 with 338,016 clients connected and waiting. A client which waits costs memory ; its CPU is a ping a minute.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "How many WebSocket connections can API Maker hold on 2 shared vCPUs and 4 GB ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "338,016 clients were connected at the same time on this server, each with both tokens and a subscription of its own, with MongoDB, Redis and two sandboxes on the same machine. Memory is what ends first : a client costs about 8.5 KB of the server in all."
      }
    },
    {
      "@type": "Question",
      "name": "How much memory does a WebSocket client cost ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "About 8.5 KB : 3.1 KB in the API Maker process, 4.3 KB in the Linux kernel (its socket) and 1.0 KB in Redis (its subscription). Measured between 100,000 and 250,000 clients which wait, each connected with both tokens and one subscription."
      }
    },
    {
      "@type": "Question",
      "name": "How many clients can connect each second ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "4,041 clients a second connected with both tokens, subscribed and left, 100 at a time ; 9,504 a second without a subscription. With a can user connect code on the event : 3,438 a second."
      }
    },
    {
      "@type": "Question",
      "name": "How fast does a notification reach a client ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "At 1,000 notifications a second, each for one person among 10,000 : 1.45 ms from the HTTP call to the client (p50), 3.15 ms for 99 % of them. With as many calls as the server takes : 7,562 notifications a second."
      }
    },
    {
      "@type": "Question",
      "name": "Do connected WebSocket clients slow the APIs down ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Get all with both tokens answered 3,379 requests a second with no WebSocket client, and 3,006 with 338,016 clients connected and waiting. A client which waits costs memory ; its CPU is a ping a minute."
      }
    }
  ]
}
</script>
