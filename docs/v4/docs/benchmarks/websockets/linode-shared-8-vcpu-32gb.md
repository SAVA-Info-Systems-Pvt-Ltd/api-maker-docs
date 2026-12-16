---
title: "API Maker WebSocket benchmark : 8 vCPU, 32 GB RAM (Linode shared CPU)"
description: "API Maker WebSockets on 8 shared vCPUs, 32 GB (Linode) : 3,662,564 clients connected at once, 9 KB each, 10,939 new clients a second, with memory and outputs."
keywords: API Maker WebSocket benchmark, WebSocket connections, concurrent connections, 8 vCPU, 32 GB RAM, Linode shared CPU, memory per connection, notifications per second, can user connect code, emitEventWS, autocannon, real-time, Rust WebSocket server
---

<nav class="am-bench-switch" aria-label="WebSocket benchmark servers"><div class="am-bench-switch__row am-bench-switch__row--shared"><span class="am-bench-switch__group">Shared CPU</span><div class="am-bench-switch__items"><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html">1 vCPU<small>1 GB · 26k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html">2 vCPU<small>4 GB · 338k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html">4 vCPU<small>8 GB · 802k clients</small></a><a class="am-bench-switch__item is-current" href="/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html" aria-current="page">8 vCPU<small>32 GB · 3.66M clients</small></a></div></div><div class="am-bench-switch__row am-bench-switch__row--dedicated"><span class="am-bench-switch__group">Dedicated CPU</span><div class="am-bench-switch__items"><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html">2 vCPU<small>4 GB · 338k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html">4 vCPU<small>8 GB · 796k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html">8 vCPU<small>16 GB · 1.73M clients</small></a></div></div><div class="am-bench-switch__row am-bench-switch__row--compare"><span class="am-bench-switch__group">Compare</span><div class="am-bench-switch__items"><a class="am-bench-switch__item am-bench-switch__item--all" href="/v4/docs/benchmarks/websockets/index.html">WebSockets<small>the answers</small></a><a class="am-bench-switch__item am-bench-switch__item--all" href="/v4/docs/benchmarks/websockets/summary.html">All results<small>every server side by side</small></a><a class="am-bench-switch__item am-bench-switch__item--all" href="/v4/docs/benchmarks/websockets/scaling.html">Scale to N users<small>one server or many</small></a></div></div></nav>

<div class="am-hero am-bench-hero">
    <div class="am-hero__eyebrow"><i></i> WebSocket benchmark · Linode (Akamai Cloud) · Shared CPU · 14 October 2026</div>
    <h1 class="am-hero__title">8 vCPU, 32 GB RAM : <span>3,662,564 WebSocket clients</span> connected at once.</h1>
    <p class="am-hero__lead">API Maker 4.0.0 on a Linode 32 GB (g6-standard-8) : 8 shared vCPUs and 32 GB of RAM at $192 a month, its MongoDB and Redis on the same machine. A second server opened WebSocket clients, each with both tokens and a subscription of its own, until the memory of the server was full, while autocannon made the calls which notify them : every run 60 seconds, the memory and CPU of every part sampled each second.</p>
    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Clients connected</span>
            <span class="am-bench-kpi__value">3,662,564</span>
            <span class="am-bench-kpi__sub">the memory was full : 4,478 MB left</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Memory per client</span>
            <span class="am-bench-kpi__value">8.8<small>KB</small></span>
            <span class="am-bench-kpi__sub">API Maker 3.2 · kernel 4.5 · Redis 1.1</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">New clients / second</span>
            <span class="am-bench-kpi__value">10,939</span>
            <span class="am-bench-kpi__sub">both tokens and a subscription · 24,719 without one</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Notification delivered in</span>
            <span class="am-bench-kpi__value">0.94<small>ms</small></span>
            <span class="am-bench-kpi__sub">p50 at 1,000 a second · p99 6.54 ms</span>
        </div>
    </div>
</div>

## The server

<div class="am-facts" markdown>

| | |
|---|---|
| Server | Linode (Akamai Cloud), Linode 32 GB (g6-standard-8), shared cpu, $192 / month |
| CPU | AMD EPYC 7642 48-Core Processor, 8 shared vCPUs (KVM)<br><small>KVM guest, 1 thread per core · L1d 512 KiB (8 instances) · L2 4 MiB (8 instances) · L3 128 MiB (8 instances) · BogoMIPS 4599.99</small> |
| Memory | 32 GB (32,095 MB usable), swap 8.5 GB (496 MB of Linode + 8 GB made by the installer) |
| Disk, region | 640 GB SSD, Mumbai, India (ap-west) |
| System | Ubuntu 24.04.4 LTS, Linux 6.8.0-134, Docker 29.9.0 |
| API Maker | 4.0.0 : release build of api_maker_be_rust 423a34c with the new WebSocket core of 14 October 2026 (opt-level 3, fat LTO), installed by its installer (https://apimaker.dev/v4/install.sh), no reverse proxy |
| Settings | the defaults of the installer : one worker thread per vCPU, up to 8,216,320 open files for the service (`LimitNOFILE`), and the sandboxes kept running for the whole run (removeSandboxInactiveSinceMinutes 1440) |
| Network limits | as the installer sets them : 8,216,320 connections tracked by the firewall of Linux (`net.netfilter.nf_conntrack_max`), 16,384 waiting to be accepted (`net.core.somaxconn`). The memory of all its TCP connections together : raised by API Maker as the clients came, to 7.8 GB at the most (`net.ipv4.tcp_mem`, 25 % of the memory ; Linux gives 9 %) |
| Databases | MongoDB 8.0.10 (the MongoDB of API Maker, a replica set of one member, in Docker) · Redis 7.0.5 (the Redis of API Maker, in Docker) : on the same server. No other database runs |
| Sandboxes | TypeScript on Node.js 24.21.0 (an image of 404 MB built by API Maker), 2 sandboxes of the account (its sandbox count) |
| Load generator | Dedicated 64 GB (g6-dedicated-32) : AMD EPYC 7642 48-Core Processor, 32 dedicated vCPUs, Ubuntu 24.04.4 LTS. The WebSocket clients : am_ws_load, a program in Rust made for these benchmarks, a socket and a task per client, from 151 addresses of the load generator. The HTTP calls : Node.js 24.21.0, autocannon 8.0.0 |
| Network | A VLAN of the same data centre, round trip 1.89 ms (ping) |
| Date | 14 October 2026, 03:18 to 04:26 UTC |

</div>

Only what the run needs was running : API Maker and its two sandboxes, its MongoDB and its Redis. API Maker was restarted and the swap emptied before the run. How every number was taken : [How the WebSocket benchmarks are made](/v4/docs/benchmarks/websockets/methodology.html). Every server side by side : [All results](/v4/docs/benchmarks/websockets/summary.html). The APIs of this server : [8 vCPU · 32 GB, API benchmark](/v4/docs/benchmarks/linode-shared-8-vcpu-32gb.html).

## The data

- **The clients** connect to `ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>` : the token of an API user, and the token of a person, a row of the `customers` table of the [benchmark dataset](https://apimaker.dev/json/benchmark_dataset.json) (`https://apimaker.dev/json/benchmark_dataset.json`) made by a DB token generator. API Maker checks both.
- **A subscription** is one `REGISTER` for the custom WebSocket event `order-updates` with a condition of its own : `{ conditionType: 'RESPONSE', criteria: { recipientId: '<the number of the client>' } }`. It is the way [one notification reaches one person](/v4/docs/pages/web-socket-event-page.html).
- **A notification** for one person is 141 bytes ; a row of the dataset told to the clients of a table is 321 bytes.
- **The tables** are the ones of the [API benchmarks](/v4/docs/benchmarks/methodology.html#the-data), in MongoDB : ten rows of customers, ten columns each.

## Results at a glance

<figure class="am-bench-chart" aria-label="New clients per second">
    <figcaption class="am-bench-chart__head"><strong>New clients per second</strong></figcaption>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#connect-1-token">Connect : the token of the API user</a><small></small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:84.3%"></span><span class="am-bench-bar__value">24,511</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#connect-2-tokens">Connect : both tokens</a><small></small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:85.0%"></span><span class="am-bench-bar__value">24,719</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#subscribe">Connect with both tokens and subscribe</a><small></small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:37.6%"></span><span class="am-bench-bar__value">10,939</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#can-user-connect">Subscribe to an event with a can user connect code</a><small>the code ran in the server</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:31.9%"></span><span class="am-bench-bar__value">9,280</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#can-user-connect-database">Subscribe : the code reads the database</a><small>the code ran in the sandbox</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:15.1%"></span><span class="am-bench-bar__value">4,381</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#can-user-connect-sandbox">Subscribe : the code reads the clock</a><small>the code ran in the sandbox</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:26.6%"></span><span class="am-bench-bar__value">7,741</span></span></span></div>
    <p class="am-bench-chart__note">100 clients at a time connect, are let in and leave, for 60 seconds.</p>
</figure>

<figure class="am-bench-chart" aria-label="Notifications per second">
    <figcaption class="am-bench-chart__head"><strong>Notifications per second</strong></figcaption>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#one-person">A notification for one person</a><small>21,628 calls / second</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:9.2%"></span><span class="am-bench-bar__value">21,208</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#broadcast">A broadcast</a><small>199 calls / second</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:85.0%"></span><span class="am-bench-bar__value">196,995</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#insert">Rows inserted in a table</a><small>1,396 calls / second</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:59.1%"></span><span class="am-bench-bar__value">136,942</span></span></span></div>
    <p class="am-bench-chart__note">As many calls as the server takes : what the clients received each second.</p>
</figure>

## How many clients fit { #capacity }

Clients connect 8,000 a second, level after level, each with both tokens and a subscription of its own ; at each level they wait 30 seconds while the server is sampled (the level the run stops at, 60). The run stopped adding clients at **3,662,564** : the memory of the server was full. 4,129 MB of its 32,096 MB were still counted as available, and Linux had moved 2,537 MB to the swap since the clients began to connect, to make that room : 1,592 MB were left (the run stops when what is available, less what Linux moved to the swap since the clients began to connect, is under 5 % of the memory of the server).

<div class="am-diagram">
<svg viewBox="0 0 760 230" role="img" aria-label="The run of this server, second after second : the WebSocket clients connected, up to 3,662,564, and the memory the server used, up to 28,325 MB of 32,095 MB.">
<title>Clients connected and memory used during the run</title>
<path d="M52 200.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="203" text-anchor="end" class="am-d__x am-d__c--blue">0</text><text x="714" y="203" class="am-d__x am-d__c--green">0 MB</text><path d="M52 154.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="157" text-anchor="end" class="am-d__x am-d__c--blue">916k</text><text x="714" y="157" class="am-d__x am-d__c--green">7.8 GB</text><path d="M52 108.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="111" text-anchor="end" class="am-d__x am-d__c--blue">1.83M</text><text x="714" y="111" class="am-d__x am-d__c--green">15.7 GB</text><path d="M52 62.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="65" text-anchor="end" class="am-d__x am-d__c--blue">2.75M</text><text x="714" y="65" class="am-d__x am-d__c--green">23.5 GB</text><path d="M52 16.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="19" text-anchor="end" class="am-d__x am-d__c--blue">3.66M</text><text x="714" y="19" class="am-d__x am-d__c--green">31.3 GB</text>
<polyline points="52.0,193.7 53.9,193.8 55.9,193.8 57.8,193.4 59.8,193.4 61.7,193.3 63.7,193.3 65.6,193.4 67.6,193.3 69.5,193.3 71.5,192.8 73.4,192.4 75.4,192.0 77.3,191.8 79.3,191.8 81.2,191.9 83.1,191.9 85.1,192.0 87.0,192.1 89.0,192.0 90.9,192.0 92.9,191.9 94.8,192.0 96.8,191.9 98.7,192.9 100.7,192.8 102.6,192.7 104.6,192.7 106.5,192.7 108.5,192.6 110.4,192.7 112.3,192.7 114.3,192.6 116.2,192.6 118.2,192.6 120.1,188.6 122.1,188.2 124.0,188.5 126.0,188.4 127.9,188.1 129.9,188.0 131.8,188.0 133.8,187.9 135.7,187.9 137.6,187.8 139.6,187.8 141.5,187.8 143.5,187.6 145.4,187.9 147.4,188.0 149.3,188.1 151.3,188.1 153.2,188.1 155.2,188.2 157.1,188.3 159.1,188.3 161.0,188.3 163.0,188.1 164.9,188.1 166.8,188.1 168.8,188.0 170.7,188.1 172.7,188.0 174.6,188.0 176.6,187.9 178.5,188.0 180.5,188.0 182.4,188.0 184.4,188.0 186.3,188.1 188.3,188.1 190.2,188.0 192.2,188.0 194.1,188.0 196.0,188.0 198.0,188.0 199.9,188.0 201.9,188.1 203.8,188.1 205.8,188.1 207.7,188.1 209.7,188.1 211.6,188.0 213.6,188.0 215.5,188.0 217.5,187.9 219.4,187.8 221.4,187.7 223.3,187.7 225.2,187.5 227.2,187.5 229.1,187.4 231.1,183.3 233.0,179.1 235.0,177.0 236.9,177.0 238.9,177.0 240.8,173.6 242.8,169.5 244.7,165.6 246.7,165.6 248.6,165.6 250.6,165.1 252.5,164.5 254.4,163.8 256.4,163.3 258.3,162.4 260.3,161.3 262.2,161.7 264.2,161.7 266.1,161.1 268.1,161.1 270.0,161.2 272.0,161.4 273.9,161.1 275.9,161.5 277.8,161.8 279.8,162.2 281.7,162.6 283.6,163.0 285.6,163.4 287.5,163.7 289.5,163.0 291.4,159.3 293.4,154.8 295.3,150.9 297.3,146.9 299.2,142.3 301.2,142.0 303.1,142.0 305.1,141.1 307.0,137.0 308.9,132.6 310.9,128.3 312.8,124.7 314.8,120.4 316.7,119.4 318.7,119.2 320.6,118.8 322.6,115.0 324.5,110.5 326.5,106.0 328.4,101.3 330.4,96.3 332.3,94.7 334.3,95.9 336.2,95.9 338.1,93.5 340.1,89.6 342.0,86.2 344.0,81.9 345.9,77.2 347.9,74.6 349.8,71.3 351.8,73.3 353.7,73.3 355.7,73.3 357.6,70.7 359.6,67.2 361.5,63.5 363.5,60.6 365.4,57.2 367.3,53.8 369.3,51.7 371.2,51.8 373.2,51.5 375.1,51.5 377.1,50.8 379.0,48.9 381.0,45.6 382.9,42.6 384.9,39.3 386.8,38.5 388.8,40.0 390.7,42.1 392.7,40.6 394.6,40.7 396.5,40.4 398.5,40.5 400.4,38.4 402.4,39.1 404.3,39.3 406.3,39.7 408.2,40.4 410.2,42.2 412.1,42.5 414.1,42.4 416.0,42.3 418.0,42.2 419.9,42.2 421.9,42.2 423.8,42.5 425.7,43.7 427.7,44.0 429.6,44.1 431.6,44.0 433.5,43.9 435.5,43.8 437.4,43.8 439.4,43.8 441.3,43.8 443.3,43.7 445.2,43.4 447.2,43.4 449.1,43.5 451.1,43.4 453.0,43.4 454.9,43.4 456.9,37.6 458.8,39.4 460.8,58.6 462.7,56.5 464.7,56.8 466.6,54.5 468.6,47.1 470.5,43.0 472.5,38.5 474.4,125.3 476.4,134.1 478.3,142.7 480.2,151.8 484.1,172.5 488.0,145.2 490.0,137.5 491.9,119.9 493.9,117.0 495.8,110.5 497.8,104.7 499.7,98.2 501.7,95.4 503.6,93.1 505.6,86.1 507.5,86.3 509.4,85.3 511.4,96.1 513.3,111.2 515.3,112.3 517.2,106.8 519.2,98.2 521.1,92.2 523.1,85.7 525.0,77.7 527.0,77.3 528.9,72.6 530.9,67.2 532.8,62.9 534.8,59.3 536.7,64.9 538.6,79.7 540.6,77.1 542.5,87.3 544.5,87.5 546.4,85.0 548.4,86.1 550.3,84.0 552.3,89.8 554.2,89.1 556.2,84.3 558.1,75.4 560.1,74.2 562.0,70.8 564.0,70.1 565.9,64.6 567.8,67.1 569.8,68.0 571.7,65.4 573.7,69.4 575.6,73.8 577.6,74.1 579.5,77.3 581.5,77.5 583.4,79.5 585.4,82.6 587.3,80.6 589.3,76.9 591.2,77.4 593.2,77.7 595.1,78.2 597.0,71.9 599.0,73.2 600.9,77.7 602.9,69.1 604.8,70.4 606.8,73.0 608.7,68.2 610.7,72.1 612.6,75.1 614.6,80.3 616.5,76.1 618.5,76.7 620.4,76.7 622.4,79.3 624.3,76.8 626.2,78.1 628.2,71.8 630.1,72.4 632.1,76.9 634.0,68.2 636.0,76.3 637.9,79.5 639.9,81.4 641.8,80.1 643.8,80.6 645.7,79.4 647.7,81.6 649.6,75.9 651.5,80.8 653.5,81.5 655.4,79.8 657.4,77.7 659.3,79.0 661.3,77.4 663.2,76.5 665.2,68.4 667.1,70.4 669.1,74.9 671.0,68.0 673.0,74.3 674.9,75.5 676.9,78.2 678.8,80.0 680.7,79.0 682.7,81.7 684.6,84.7 686.6,83.2 688.5,83.3 690.5,84.1 692.4,79.5 694.4,82.2 696.3,78.8 698.3,78.8 700.2,78.9 702.2,76.9 704.1,74.3 706.1,74.1 708.0,75.4" class="am-d__wire am-d__wire--ok" stroke-width="1.6"/>
<polyline points="52.0,200.0 53.9,200.0 55.9,200.0 57.8,200.0 59.8,200.0 61.7,200.0 63.7,200.0 65.6,200.0 67.6,200.0 69.5,200.0 71.5,200.0 73.4,200.0 75.4,200.0 77.3,200.0 79.3,200.0 81.2,200.0 83.1,200.0 85.1,200.0 87.0,200.0 89.0,200.0 90.9,200.0 92.9,200.0 94.8,200.0 96.8,200.0 98.7,200.0 100.7,200.0 102.6,200.0 104.6,200.0 106.5,200.0 108.5,200.0 110.4,200.0 112.3,200.0 114.3,200.0 116.2,200.0 118.2,200.0 120.1,200.0 122.1,200.0 124.0,200.0 126.0,200.0 127.9,200.0 129.9,200.0 131.8,200.0 133.8,200.0 135.7,200.0 137.6,200.0 139.6,200.0 141.5,200.0 143.5,199.5 145.4,199.5 147.4,199.5 149.3,199.5 151.3,199.5 153.2,199.5 155.2,199.5 157.1,199.5 159.1,199.5 161.0,199.5 163.0,199.5 164.9,199.5 166.8,199.5 168.8,199.5 170.7,199.5 172.7,199.5 174.6,199.5 176.6,199.4 178.5,199.4 180.5,199.4 182.4,199.4 184.4,199.4 186.3,199.4 188.3,199.4 190.2,199.4 192.2,199.4 194.1,199.4 196.0,199.4 198.0,199.4 199.9,199.4 201.9,199.5 203.8,199.5 205.8,199.5 207.7,199.5 209.7,199.5 211.6,199.5 213.6,199.5 215.5,199.5 217.5,199.5 219.4,199.5 221.4,199.5 223.3,199.5 225.2,199.5 227.2,199.5 229.1,199.2 231.1,194.4 233.0,189.6 235.0,187.4 236.9,187.4 238.9,187.4 240.8,183.6 242.8,178.9 244.7,174.9 246.7,174.9 248.6,174.9 250.6,174.9 252.5,174.9 254.4,174.9 256.4,174.9 258.3,174.9 260.3,174.9 262.2,174.9 264.2,174.9 266.1,174.9 268.1,174.9 270.0,174.9 272.0,174.9 273.9,174.9 275.9,174.9 277.8,174.9 279.8,174.9 281.7,174.9 283.6,174.9 285.6,174.9 287.5,174.9 289.5,174.1 291.4,169.3 293.4,164.8 295.3,159.7 297.3,154.9 299.2,150.0 301.2,149.8 303.1,149.8 305.1,149.3 307.0,144.7 308.9,139.8 310.9,134.8 312.8,130.8 314.8,125.8 316.7,124.6 318.7,124.6 320.6,124.4 322.6,119.6 324.5,114.7 326.5,109.9 328.4,105.7 330.4,101.2 332.3,99.5 334.3,99.5 336.2,99.5 338.1,96.7 340.1,93.7 342.0,89.8 344.0,86.8 345.9,83.7 347.9,80.6 349.8,76.7 351.8,74.4 353.7,74.4 355.7,74.4 357.6,71.7 359.6,67.7 361.5,64.9 363.5,63.2 365.4,59.8 367.3,56.0 369.3,53.8 371.2,49.7 373.2,49.3 375.1,49.3 377.1,48.9 379.0,46.6 381.0,44.8 382.9,42.0 384.9,38.0 386.8,35.0 388.8,33.6 390.7,30.5 392.7,26.8 394.6,24.2 396.5,24.2 398.5,24.2 400.4,23.1 402.4,20.9 404.3,18.4 406.3,16.0 408.2,16.0 410.2,16.0 412.1,16.0 414.1,16.0 416.0,16.0 418.0,16.0 419.9,16.0 421.9,16.0 423.8,16.0 425.7,16.0 427.7,16.0 429.6,16.0 431.6,16.0 433.5,16.0 435.5,16.0 437.4,16.0 439.4,16.0 441.3,16.0 443.3,16.0 445.2,16.0 447.2,16.0 449.1,16.0 451.1,16.0 453.0,16.0 454.9,16.0 456.9,18.2 458.8,62.0 460.8,62.0 462.7,62.0 464.7,62.0 466.6,62.0 468.6,62.0 470.5,62.0 472.5,64.1 474.4,80.5 476.4,99.4 478.3,118.0 480.2,136.6 484.1,176.9 488.0,200.0 490.0,200.0 491.9,199.9 493.9,199.9 495.8,199.9 497.8,199.9 499.7,199.9 501.7,199.8 503.6,199.8 505.6,199.8 507.5,199.8 509.4,199.8 511.4,199.8 513.3,199.8 515.3,199.8 517.2,199.8 519.2,199.8 521.1,199.8 523.1,199.8 525.0,199.8 527.0,199.8 528.9,199.8 530.9,199.8 532.8,199.8 534.8,199.8 536.7,199.8 538.6,199.8 540.6,199.8 542.5,199.8 544.5,199.8 546.4,199.8 548.4,199.8 550.3,199.8 552.3,199.8 554.2,199.8 556.2,199.8 558.1,199.8 560.1,199.8 562.0,199.8 564.0,199.8 565.9,199.8 567.8,199.8 569.8,199.8 571.7,199.8 573.7,199.8 575.6,199.8 577.6,199.8 579.5,199.8 581.5,199.8 583.4,199.8 585.4,199.8 587.3,199.8 589.3,199.8 591.2,199.8 593.2,199.8 595.1,199.8 597.0,199.8 599.0,199.8 600.9,199.8 602.9,199.8 604.8,199.8 606.8,199.8 608.7,199.8 610.7,199.8 612.6,199.8 614.6,199.8 616.5,199.8 618.5,199.8 620.4,199.8 622.4,199.8 624.3,199.8 626.2,199.8 628.2,199.8 630.1,199.8 632.1,199.8 634.0,199.8 636.0,199.8 637.9,199.8 639.9,199.8 641.8,199.8 643.8,199.8 645.7,199.8 647.7,199.8 649.6,199.8 651.5,199.8 653.5,199.8 655.4,199.8 657.4,199.8 659.3,199.8 661.3,199.8 663.2,199.8 665.2,199.8 667.1,199.8 669.1,199.8 671.0,199.8 673.0,199.8 674.9,199.8 676.9,199.8 678.8,199.8 680.7,199.8 682.7,199.8 684.6,199.8 686.6,199.8 688.5,199.8 690.5,199.8 692.4,199.8 694.4,199.8 696.3,199.8 698.3,199.8 700.2,199.8 702.2,199.8 704.1,199.8 706.1,199.8 708.0,199.8" class="am-d__wire am-d__wire--req" stroke-width="1.8"/>
<text x="52.0" y="218" text-anchor="middle" class="am-d__x">0 min</text><text x="159.1" y="218" text-anchor="middle" class="am-d__x">11 min</text><text x="266.1" y="218" text-anchor="middle" class="am-d__x">22 min</text><text x="373.2" y="218" text-anchor="middle" class="am-d__x">33 min</text><text x="480.2" y="218" text-anchor="middle" class="am-d__x">44 min</text><text x="587.3" y="218" text-anchor="middle" class="am-d__x">55 min</text><text x="694.4" y="218" text-anchor="middle" class="am-d__x">66 min</text>
<text x="52" y="11" class="am-d__tag am-d__c--blue">clients connected</text>
<text x="708" y="11" text-anchor="end" class="am-d__tag am-d__c--green">memory used, of 31.3 GB</text>
</svg>
</div>

<div class="am-bench-stack-legend"><span><i class="am-bench-stack__seg--am"></i>API Maker</span><span><i class="am-bench-stack__seg--mongo"></i>MongoDB of API Maker</span><span><i class="am-bench-stack__seg--redis"></i>Redis</span><span><i class="am-bench-stack__seg--sandbox"></i>Sandboxes</span><span><i class="am-bench-stack__seg--os"></i>Linux : its sockets, Docker, the rest</span><span><i class="am-bench-stack__seg--free"></i>Available</span></div>

<div class="am-bench-mem"><span class="am-bench-mem__name">No client</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">at rest</span><div class="am-bench-stack" role="img" aria-label="No client : 1,083 MB of 32096 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:0.4%" title="API Maker : 121 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:0.4%" title="MongoDB of API Maker : 124 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.0%" title="Redis : 3 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:0.2%" title="Sandboxes : 57 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:2.4%" title="Linux : its sockets, Docker, the rest : 777 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">10,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="10,000 clients : 2,123 MB of 32096 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:0.5%" title="API Maker : 163 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:0.5%" title="MongoDB of API Maker : 162 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.0%" title="Redis : 14 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:2.8%" title="Sandboxes : 904 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:2.7%" title="Linux : its sockets, Docker, the rest : 880 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">250,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="250,000 clients : 4,009 MB of 32096 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:2.9%" title="API Maker : 938 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:0.8%" title="MongoDB of API Maker : 244 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.8%" title="Redis : 256 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:2.8%" title="Sandboxes : 906 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:5.2%" title="Linux : its sockets, Docker, the rest : 1,665 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">500,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="500,000 clients : 6,001 MB of 32096 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:5.4%" title="API Maker : 1,728 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:0.8%" title="MongoDB of API Maker : 243 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:1.6%" title="Redis : 511 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:2.8%" title="Sandboxes : 906 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:8.1%" title="Linux : its sockets, Docker, the rest : 2,613 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">1,000,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="1,000,000 clients : 10,116 MB of 32096 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:10.6%" title="API Maker : 3,395 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:0.8%" title="MongoDB of API Maker : 243 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:3.2%" title="Redis : 1,021 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:2.8%" title="Sandboxes : 906 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:14.2%" title="Linux : its sockets, Docker, the rest : 4,552 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">1,500,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="1,500,000 clients : 14,082 MB of 32096 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:15.3%" title="API Maker : 4,923 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:0.8%" title="MongoDB of API Maker : 243 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:4.9%" title="Redis : 1,570 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:2.8%" title="Sandboxes : 906 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:20.1%" title="Linux : its sockets, Docker, the rest : 6,441 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">2,000,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="2,000,000 clients : 18,249 MB of 32096 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:20.6%" title="API Maker : 6,600 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:0.8%" title="MongoDB of API Maker : 243 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:6.6%" title="Redis : 2,122 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:2.8%" title="Sandboxes : 906 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:26.1%" title="Linux : its sockets, Docker, the rest : 8,379 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">2,500,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="2,500,000 clients : 22,097 MB of 32096 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:25.3%" title="API Maker : 8,129 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:0.8%" title="MongoDB of API Maker : 243 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:8.3%" title="Redis : 2,657 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:2.8%" title="Sandboxes : 906 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:31.7%" title="Linux : its sockets, Docker, the rest : 10,162 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">3,000,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="3,000,000 clients : 25,904 MB of 32096 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:30.1%" title="API Maker : 9,657 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:0.8%" title="MongoDB of API Maker : 243 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:9.7%" title="Redis : 3,127 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:2.8%" title="Sandboxes : 905 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:37.3%" title="Linux : its sockets, Docker, the rest : 11,972 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">3,500,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="3,500,000 clients : 27,815 MB of 32096 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:33.0%" title="API Maker : 10,594 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:0.3%" title="MongoDB of API Maker : 108 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:10.6%" title="Redis : 3,415 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:1.1%" title="Sandboxes : 356 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:41.6%" title="Linux : its sockets, Docker, the rest : 13,342 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">3,662,564 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="3,662,564 clients : 27,618 MB of 32096 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:31.8%" title="API Maker : 10,196 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:0.2%" title="MongoDB of API Maker : 61 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:11.0%" title="Redis : 3,533 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:0.8%" title="Sandboxes : 245 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:42.3%" title="Linux : its sockets, Docker, the rest : 13,582 MB"></span></div></div></div>

| Clients | API Maker | Redis | Kernel | MongoDB | Sandboxes | Server, used | Available | Swap | CPU busy |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| None (at rest) | 121 | 1 | 242 | 124 | 57 | **1,083** | 31,013 | 0 | 0.6 % |
| **10,000** | 163 | 12 | 379 | 162 | 904 | **2,123** | 29,973 | 0 | 1.0 % |
| **250,000** | 938 | 250 | 1,369 | 244 | 906 | **4,009** | 28,087 | 0 | 2.5 % |
| **500,000** | 1,728 | 498 | 2,485 | 243 | 906 | **6,001** | 26,095 | 0 | 6.1 % |
| **1,000,000** | 3,395 | 996 | 4,709 | 243 | 906 | **10,116** | 21,980 | 0 | 11.3 % |
| **1,500,000** | 4,923 | 1,525 | 6,942 | 243 | 906 | **14,082** | 18,014 | 0 | 20.7 % |
| **2,000,000** | 6,600 | 1,990 | 9,174 | 243 | 906 | **18,249** | 13,847 | 0 | 25.6 % |
| **2,500,000** | 8,129 | 2,591 | 11,398 | 243 | 906 | **22,097** | 9,999 | 0 | 26.3 % |
| **3,000,000** | 9,657 | 3,048 | 13,564 | 243 | 905 | **25,904** | 6,191 | 0 | 36.2 % |
| **3,500,000** | 10,594 | 3,505 | 15,732 | 108 | 356 | **27,815** | 4,281 | 1,431 | 46.1 % |
| **3,662,564** | 10,196 | 3,658 | 16,443 | 61 | 245 | **27,618** | 4,478 | 2,691 | 50.6 % |

Memory in MB. API Maker is the resident memory of its process ; Redis is the memory of its data (`used_memory`) ; the kernel of Linux keeps every socket and every tracked connection in its slab ; a container is counted the way `docker stats` counts it. CPU busy is the whole server while the clients wait : the server pings every client once a minute, and each answers.

### Memory when the server is full { #memory-at-full }

With **3,662,564 clients** connected and waiting, of the 32,096 MB of the server :

| Part | At rest, no client | 3,662,564 clients | More |
|---|--:|--:|--:|
| **API Maker** (process) | 121 MB | **10,196 MB** | + 10,075 MB |
| Redis (container) | 3 MB | **3,533 MB** | + 3,530 MB |
| Linux kernel : sockets, tracked connections (slab) | 242 MB | **16,443 MB** | + 16,201 MB |
| MongoDB of API Maker (container) | 124 MB | **61 MB** | − 63 MB |
| Sandboxes (2 containers) | 57 MB | **245 MB** | + 188 MB |
| **Whole server**, used | 1,083 MB | **27,618 MB** | + 26,535 MB |
| Available | 31,013 MB | **4,478 MB** | |
| Swap used | 0 MB | **2,691 MB** | |
| Open files of API Maker | 28 | **3,662,604** | |
| Keys of Redis · channels it listens on | 13 · 5 | **7,325,144 · 3,662,569** | |

MongoDB and the sandboxes grew during the runs before this one (the inserts, the code of the events), not with the clients.

### What a client costs { #per-client }

Between 1,000,000 and 3,000,000 clients (5 levels), each client more cost the server **8.8 KB** :

| Where | Per client | What it is |
|---|--:|---|
| **API Maker** | **3.2 KB** | The client itself : its socket and the one task which reads it, its tokens and what they said, its subscription and the channel it is told on. |
| Linux kernel | 4.5 KB | The TCP socket, and the entry of the connection in the table of the firewall (Docker makes Linux track every connection). |
| Redis | 1.1 KB | The subscription : its key, its place in the list of its condition, and the channel API Maker listens on. |
| **In all** | **8.8 KB** | 118,483 clients per GB of memory. |

Measured over the levels at which nothing was in the swap. The memory the whole server had available went down by 8.1 KB per client : MongoDB, the sandboxes and the cache of files give some back while the clients take theirs.

## One more subscription, and a broadcast to everybody { #everyone }

With 500,000 clients connected, every client sent a second `REGISTER`, for an event without a condition (`announcements`), 8,000 of them a second : 500,000 were taken in 62.5 s. They waited 30 seconds with two subscriptions each, were told 3 broadcasts, one call of the emit event WS API each, and took the subscription back with `UNREGISTER`.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--amber">
        <span class="am-bench-kpi__label">One subscription more</span>
        <span class="am-bench-kpi__value">1.2<small>KB</small></span>
        <span class="am-bench-kpi__sub">per client : API Maker 0.5 KB · Redis 0.7 KB</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">A broadcast to 500k clients</span>
        <span class="am-bench-kpi__value">5.63<small>s</small></span>
        <span class="am-bench-kpi__sub">until the last client read it</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Half of them told after</span>
        <span class="am-bench-kpi__value">4,256<small>ms</small></span>
        <span class="am-bench-kpi__sub">the first after 2,574 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--purple">
        <span class="am-bench-kpi__label">Clients told / second</span>
        <span class="am-bench-kpi__value">88,778</span>
        <span class="am-bench-kpi__sub">one call, every client</span>
    </div>
</div>

| Broadcast | Clients told | The call answered after | The first client | Half of them | 99 % of them | The last one | Clients told a second |
|---|--:|--:|--:|--:|--:|--:|--:|
| 1 | 500,000 of 500,000 | 6.69 s | 3,361 ms | 4,932 ms | 6,652 ms | **6,685 ms** | 74,798 |
| 2 | 500,000 of 500,000 | 5.63 s | 2,574 ms | 4,256 ms | 5,603 ms | **5,632 ms** | 88,778 |
| 3 | 500,000 of 500,000 | 6.06 s | 2,284 ms | 3,686 ms | 6,013 ms | **6,058 ms** | 82,536 |

One call of the emit event WS API tells every client : API Maker asks Redis for the clients of the event, publishes the notification for each of them, and the server which holds a client sends it. The times are counted from the moment the call is written to the moment a client reads its notification.

| Memory, 500,000 clients | One subscription each | Two subscriptions each | A subscription more, per client |
|---|--:|--:|--:|
| API Maker | 1,728 MB | 1,974 MB | 0.5 KB |
| Redis (its data) | 498 MB | 851 MB | 0.7 KB |
| Keys of Redis · channels | 1,000,016 · 500,005 | 1,500,017 · 1,000,005 | |
| **Whole server**, less available | | | **1.2 KB** |

## New clients per second { #connect }

How many clients a second the server lets in : 100 clients at a time connect, are let in and leave, one after the other, for 60 seconds (after 5 seconds which are not counted). It is what a server faces when its clients all come back, after a deployment or a network cut. The times are counted from the start of the TCP connection.

### Connect : the token of the API user { #connect-1-token }

A client connects with `x-am-authorization` alone, is told `CONNECTED`, and leaves. API Maker checks the token of the API user and finds its groups : what every WebSocket client costs before it asks for anything.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">24,511</span>
        <span class="am-bench-kpi__sub">1,472,138 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">2.50<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 2.50 ms · TCP 0.24 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">6.24<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 38.6 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>6.7 vCPU</b> · MongoDB <b>0.0 vCPU</b> · whole server busy <b>89 %</b> · load generator busy <b>17 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Connect : the token of the API user · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>"
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, leave

┌─────────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬──────────┐
│ Stat        │ 2.5%    │ 50%     │ 97.5%   │ 99%     │ Avg     │ Stdev   │ Max      │
├─────────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼──────────┤
│ TCP connect │ 0.18 ms │ 0.24 ms │ 0.52 ms │ 0.98 ms │ 0.28 ms │ 0.3 ms  │ 33.86 ms │
├─────────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼──────────┤
│ CONNECTED   │ 1.12 ms │ 2.5 ms  │ 4.54 ms │ 6.24 ms │ 2.61 ms │ 1.16 ms │ 38.59 ms │
├─────────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼──────────┤
│ Left        │ 2.33 ms │ 3.86 ms │ 6.54 ms │ 9.34 ms │ 4.05 ms │ 1.55 ms │ 47.04 ms │
└─────────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴──────────┘
┌─────────────┬───────┬────────┬────────┬────────┬──────────┬─────────┬───────┐
│ Stat        │ 1%    │ 2.5%   │ 50%    │ 97.5%  │ Avg      │ Stdev   │ Min   │
├─────────────┼───────┼────────┼────────┼────────┼──────────┼─────────┼───────┤
│ Clients/Sec │ 8,641 │ 12,298 │ 25,398 │ 26,978 │ 24,535.6 │ 3295.13 │ 8,641 │
└─────────────┴───────┴────────┴────────┴────────┴──────────┴─────────┴───────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

1.47M clients let in in 60.06s, 0 refused or lost
```

</div>

### Connect : both tokens { #connect-2-tokens }

A client connects with `x-am-authorization` and `x-am-user-authorization`, is told `CONNECTED`, and leaves. Both tokens are checked : the one of the API user, and the one of a person, made by the DB token generator of the account.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">24,719</span>
        <span class="am-bench-kpi__sub">1,484,603 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">2.53<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 2.53 ms · TCP 0.24 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">4.72<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 21.3 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>7.0 vCPU</b> · MongoDB <b>0.0 vCPU</b> · whole server busy <b>92 %</b> · load generator busy <b>20 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Connect : both tokens · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, leave

┌─────────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬──────────┐
│ Stat        │ 2.5%    │ 50%     │ 97.5%   │ 99%     │ Avg     │ Stdev   │ Max      │
├─────────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼──────────┤
│ TCP connect │ 0.18 ms │ 0.24 ms │ 0.47 ms │ 0.58 ms │ 0.27 ms │ 0.17 ms │ 17.74 ms │
├─────────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼──────────┤
│ CONNECTED   │ 1.12 ms │ 2.53 ms │ 4.23 ms │ 4.72 ms │ 2.57 ms │ 0.79 ms │ 21.26 ms │
├─────────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼──────────┤
│ Left        │ 2.35 ms │ 3.94 ms │ 6.13 ms │ 6.69 ms │ 4.02 ms │ 1 ms    │ 22.66 ms │
└─────────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴──────────┘
┌─────────────┬────────┬────────┬────────┬────────┬──────────┬────────┬────────┐
│ Stat        │ 1%     │ 2.5%   │ 50%    │ 97.5%  │ Avg      │ Stdev  │ Min    │
├─────────────┼────────┼────────┼────────┼────────┼──────────┼────────┼────────┤
│ Clients/Sec │ 22,369 │ 22,413 │ 24,828 │ 26,107 │ 24,743.4 │ 803.23 │ 22,369 │
└─────────────┴────────┴────────┴────────┴────────┴──────────┴────────┴────────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

1.48M clients let in in 60.06s, 0 refused or lost
```

</div>

### Connect with both tokens and subscribe { #subscribe }

The whole of what an application does : connect with both tokens, `CONNECTED`, one `REGISTER` for a custom WebSocket event with a condition of its own (`recipientId` : its user id), the answer, then leave. API Maker checks the groups and the auth provider of the event, keeps the subscription in Redis and listens on its channel ; when the client leaves, all of it is taken back.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">10,939</span>
        <span class="am-bench-kpi__sub">656,986 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">7.91<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 2.10 ms · TCP 0.23 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">13.4<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 54.7 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>5.2 vCPU</b> · Redis <b>0.5 vCPU</b> · whole server busy <b>80 %</b> · load generator busy <b>9 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Connect with both tokens and subscribe · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>" --register 'order-updates'
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, REGISTER, leave

┌─────────────┬─────────┬─────────┬──────────┬──────────┬─────────┬─────────┬──────────┐
│ Stat        │ 2.5%    │ 50%     │ 97.5%    │ 99%      │ Avg     │ Stdev   │ Max      │
├─────────────┼─────────┼─────────┼──────────┼──────────┼─────────┼─────────┼──────────┤
│ TCP connect │ 0.18 ms │ 0.23 ms │ 0.47 ms  │ 0.66 ms  │ 0.26 ms │ 0.23 ms │ 16.18 ms │
├─────────────┼─────────┼─────────┼──────────┼──────────┼─────────┼─────────┼──────────┤
│ CONNECTED   │ 0.72 ms │ 2.1 ms  │ 4.35 ms  │ 5.12 ms  │ 2.21 ms │ 1.03 ms │ 22.69 ms │
├─────────────┼─────────┼─────────┼──────────┼──────────┼─────────┼─────────┼──────────┤
│ REGISTER    │ 5.05 ms │ 7.91 ms │ 11.64 ms │ 13.37 ms │ 8.08 ms │ 2.11 ms │ 54.66 ms │
├─────────────┼─────────┼─────────┼──────────┼──────────┼─────────┼─────────┼──────────┤
│ Left        │ 5.96 ms │ 8.9 ms  │ 13.07 ms │ 14.94 ms │ 9.12 ms │ 2.3 ms  │ 56.42 ms │
└─────────────┴─────────┴─────────┴──────────┴──────────┴─────────┴─────────┴──────────┘
┌─────────────┬───────┬───────┬────────┬────────┬──────────┬─────────┬───────┐
│ Stat        │ 1%    │ 2.5%  │ 50%    │ 97.5%  │ Avg      │ Stdev   │ Min   │
├─────────────┼───────┼───────┼────────┼────────┼──────────┼─────────┼───────┤
│ Clients/Sec │ 4,045 │ 9,217 │ 11,172 │ 11,916 │ 10,949.8 │ 1037.85 │ 4,045 │
└─────────────┴───────┴───────┴────────┴────────┴──────────┴─────────┴───────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

657k clients let in in 60.06s, 0 refused or lost
```

</div>

### Subscribe to an event with a can user connect code { #can-user-connect }

The same, on an event whose *can user connect code* decides who may subscribe : it reads the person of `x-am-user-authorization` from `g.req.auth`. The code ran in the server itself (lean code, QuickJS).

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">9,280</span>
        <span class="am-bench-kpi__sub">557,330 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">9.35<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 2.35 ms · TCP 0.23 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">16.9<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 60.5 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>5.5 vCPU</b> · Redis <b>0.4 vCPU</b> · whole server busy <b>83 %</b> · load generator busy <b>8 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Subscribe to an event with a can user connect code · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>" --register 'checked-token'
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, REGISTER, leave

┌─────────────┬─────────┬──────────┬──────────┬─────────┬──────────┬─────────┬──────────┐
│ Stat        │ 2.5%    │ 50%      │ 97.5%    │ 99%     │ Avg      │ Stdev   │ Max      │
├─────────────┼─────────┼──────────┼──────────┼─────────┼──────────┼─────────┼──────────┤
│ TCP connect │ 0.18 ms │ 0.23 ms  │ 0.46 ms  │ 0.65 ms │ 0.26 ms  │ 0.22 ms │ 13.61 ms │
├─────────────┼─────────┼──────────┼──────────┼─────────┼──────────┼─────────┼──────────┤
│ CONNECTED   │ 0.78 ms │ 2.35 ms  │ 5 ms     │ 5.88 ms │ 2.49 ms  │ 1.19 ms │ 28.66 ms │
├─────────────┼─────────┼──────────┼──────────┼─────────┼──────────┼─────────┼──────────┤
│ REGISTER    │ 5.72 ms │ 9.35 ms  │ 14.15 ms │ 16.9 ms │ 9.56 ms  │ 2.59 ms │ 60.54 ms │
├─────────────┼─────────┼──────────┼──────────┼─────────┼──────────┼─────────┼──────────┤
│ Left        │ 6.8 ms  │ 10.46 ms │ 15.81 ms │ 18.8 ms │ 10.75 ms │ 2.82 ms │ 62.27 ms │
└─────────────┴─────────┴──────────┴──────────┴─────────┴──────────┴─────────┴──────────┘
┌─────────────┬───────┬───────┬───────┬────────┬─────────┬────────┬───────┐
│ Stat        │ 1%    │ 2.5%  │ 50%   │ 97.5%  │ Avg     │ Stdev  │ Min   │
├─────────────┼───────┼───────┼───────┼────────┼─────────┼────────┼───────┤
│ Clients/Sec │ 4,722 │ 5,146 │ 9,294 │ 10,398 │ 9,288.8 │ 999.31 │ 4,722 │
└─────────────┴───────┴───────┴───────┴────────┴─────────┴────────┴───────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

557k clients let in in 60.06s, 0 refused or lost
```

</div>

### Subscribe : the code reads the database { #can-user-connect-database }

The same, with a can user connect code which also reads the person from the database (`g.sys.db.getAll` with a `find`) before it answers : one read of MongoDB for every subscription. The code ran in a sandbox of the account.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">4,381</span>
        <span class="am-bench-kpi__sub">263,133 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">21.0<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 2.84 ms · TCP 0.23 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">35.9<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 74.3 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.6 vCPU</b> · Redis <b>0.2 vCPU</b> · MongoDB <b>1.3 vCPU</b> · sandboxes <b>2.8 vCPU</b> · whole server busy <b>92 %</b> · load generator busy <b>4 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Subscribe : the code reads the database · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>" --register 'checked-database'
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, REGISTER, leave

┌─────────────┬──────────┬──────────┬──────────┬─────────┬──────────┬─────────┬──────────┐
│ Stat        │ 2.5%     │ 50%      │ 97.5%    │ 99%     │ Avg      │ Stdev   │ Max      │
├─────────────┼──────────┼──────────┼──────────┼─────────┼──────────┼─────────┼──────────┤
│ TCP connect │ 0.18 ms  │ 0.23 ms  │ 0.43 ms  │ 0.49 ms │ 0.25 ms  │ 0.12 ms │ 15.08 ms │
├─────────────┼──────────┼──────────┼──────────┼─────────┼──────────┼─────────┼──────────┤
│ CONNECTED   │ 1 ms     │ 2.84 ms  │ 7.01 ms  │ 8.19 ms │ 3.14 ms  │ 1.57 ms │ 18.59 ms │
├─────────────┼──────────┼──────────┼──────────┼─────────┼──────────┼─────────┼──────────┤
│ REGISTER    │ 12.35 ms │ 21.01 ms │ 32.99 ms │ 35.9 ms │ 21.43 ms │ 5.28 ms │ 74.3 ms  │
├─────────────┼──────────┼──────────┼──────────┼─────────┼──────────┼─────────┼──────────┤
│ Left        │ 13.51 ms │ 22.37 ms │ 34.56 ms │ 37.5 ms │ 22.81 ms │ 5.39 ms │ 76.1 ms  │
└─────────────┴──────────┴──────────┴──────────┴─────────┴──────────┴─────────┴──────────┘
┌─────────────┬───────┬───────┬───────┬───────┬─────────┬────────┬───────┐
│ Stat        │ 1%    │ 2.5%  │ 50%   │ 97.5% │ Avg     │ Stdev  │ Min   │
├─────────────┼───────┼───────┼───────┼───────┼─────────┼────────┼───────┤
│ Clients/Sec │ 3,972 │ 4,021 │ 4,362 │ 4,869 │ 4,385.6 │ 257.47 │ 3,972 │
└─────────────┴───────┴───────┴───────┴───────┴─────────┴────────┴───────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

263k clients let in in 60.06s, 0 refused or lost
```

</div>

### Subscribe : the code reads the clock { #can-user-connect-sandbox }

The same, with a can user connect code which reads the time of the machine (`Date.now()`) : code which is not lean, so API Maker runs it in a sandbox of the account. The code ran in a sandbox of the account.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">7,741</span>
        <span class="am-bench-kpi__sub">464,920 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">11.3<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 2.10 ms · TCP 0.23 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">25.6<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 66.5 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>4.6 vCPU</b> · Redis <b>0.4 vCPU</b> · MongoDB <b>0.0 vCPU</b> · sandboxes <b>1.3 vCPU</b> · whole server busy <b>88 %</b> · load generator busy <b>6 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Subscribe : the code reads the clock · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>" --register 'checked-sandbox'
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, REGISTER, leave

┌─────────────┬─────────┬──────────┬──────────┬─────────┬─────────┬─────────┬──────────┐
│ Stat        │ 2.5%    │ 50%      │ 97.5%    │ 99%     │ Avg     │ Stdev   │ Max      │
├─────────────┼─────────┼──────────┼──────────┼─────────┼─────────┼─────────┼──────────┤
│ TCP connect │ 0.18 ms │ 0.23 ms  │ 0.49 ms  │ 1.09 ms │ 0.27 ms │ 0.34 ms │ 17.23 ms │
├─────────────┼─────────┼──────────┼──────────┼─────────┼─────────┼─────────┼──────────┤
│ CONNECTED   │ 0.85 ms │ 2.1 ms   │ 4.9 ms   │ 6.51 ms │ 2.31 ms │ 1.22 ms │ 32.18 ms │
├─────────────┼─────────┼──────────┼──────────┼─────────┼─────────┼─────────┼──────────┤
│ REGISTER    │ 6.95 ms │ 11.26 ms │ 19.63 ms │ 25.6 ms │ 11.8 ms │ 3.63 ms │ 66.5 ms  │
├─────────────┼─────────┼──────────┼──────────┼─────────┼─────────┼─────────┼──────────┤
│ Left        │ 7.94 ms │ 12.3 ms  │ 21.07 ms │ 28.1 ms │ 12.9 ms │ 3.85 ms │ 70.27 ms │
└─────────────┴─────────┴──────────┴──────────┴─────────┴─────────┴─────────┴──────────┘
┌─────────────┬───────┬───────┬───────┬───────┬─────────┬────────┬───────┐
│ Stat        │ 1%    │ 2.5%  │ 50%   │ 97.5% │ Avg     │ Stdev  │ Min   │
├─────────────┼───────┼───────┼───────┼───────┼─────────┼────────┼───────┤
│ Clients/Sec │ 3,478 │ 4,539 │ 7,910 │ 8,520 │ 7,748.7 │ 897.72 │ 3,478 │
└─────────────┴───────┴───────┴───────┴───────┴─────────┴────────┴───────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

465k clients let in in 60.06s, 0 refused or lost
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
| No code | – | **10,939** | 7.91 ms | 13.4 ms | – |
| Reads the person of the token | the server (QuickJS) | **9,280** | 9.35 ms | 16.9 ms | 15 % fewer |
| Reads the person from the database | a sandbox of the account | **4,381** | 21.0 ms | 35.9 ms | 60 % fewer |
| Reads the clock | a sandbox of the account | **7,741** | 11.3 ms | 25.6 ms | 29 % fewer |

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
            <span class="am-bench-kpi__value">983</span>
            <span class="am-bench-kpi__sub">60,010 received by 10,000 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">0.94<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 1.14 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">6.54<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 21.3 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.4 vCPU</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>7 %</b> · load generator busy <b>1 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, 1,000 a second</span></div>

    ```text
    $ autocannon -c 10 -d 60 -R 1000 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    10 connections

    ┌─────────┬──────┬──────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 0 ms │ 1 ms │ 7 ms  │ 10 ms │ 1.25 ms │ 1.92 ms │ 23 ms │
    └─────────┴──────┴──────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬────────┬────────┬────────┬────────┬────────┬───────┬────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%    │ 97.5%  │ Avg    │ Stdev │ Min    │
    ├───────────┼────────┼────────┼────────┼────────┼────────┼───────┼────────┤
    │ Req/Sec   │ 995    │ 998    │ 1,000  │ 1,003  │ 1,000  │ 1.26  │ 995    │
    ├───────────┼────────┼────────┼────────┼────────┼────────┼───────┼────────┤
    │ Bytes/Sec │ 355 kB │ 356 kB │ 357 kB │ 358 kB │ 357 kB │ 436 B │ 355 kB │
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
    │ 10         │ 0            │
    ├────────────┼──────────────┤
    │ 25         │ 0            │
    ├────────────┼──────────────┤
    │ 50         │ 1            │
    ├────────────┼──────────────┤
    │ 75         │ 1            │
    ├────────────┼──────────────┤
    │ 90         │ 3            │
    ├────────────┼──────────────┤
    │ 97.5       │ 7            │
    ├────────────┼──────────────┤
    │ 99         │ 10           │
    ├────────────┼──────────────┤
    │ 99.9       │ 17           │
    ├────────────┼──────────────┤
    │ 99.99      │ 20           │
    ├────────────┼──────────────┤
    │ 99.999     │ 23           │
    └────────────┴──────────────┘

    61k requests in 60.03s, 21.4 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    10,000 clients subscribed, 64.04s

    ┌──────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬──────────┐
    │ Stat     │ 2.5%    │ 50%     │ 97.5%   │ 99%     │ Avg     │ Stdev   │ Max      │
    ├──────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼──────────┤
    │ Delivery │ 0.71 ms │ 0.94 ms │ 3.86 ms │ 6.54 ms │ 1.14 ms │ 1.08 ms │ 21.25 ms │
    └──────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴──────────┘
    ┌───────────┬────┬──────┬───────┬───────┬───────┬────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%   │ 97.5% │ Avg   │ Stdev  │ Min │
    ├───────────┼────┼──────┼───────┼───────┼───────┼────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 1,000 │ 1,000 │ 951.8 │ 213.87 │ 0   │
    └───────────┴────┴──────┴───────┴───────┴───────┴────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    60k notifications received in 64.04s (60,010 of 60,000 expected), 10.7 MB read
    ```

    </div>

=== "As many as the server takes"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second</span>
            <span class="am-bench-kpi__value">21,628</span>
            <span class="am-bench-kpi__sub">1,297,651 calls in 60 s, 100 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">21,208</span>
            <span class="am-bench-kpi__sub">1,297,750 received by 10,000 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">4.33<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 4.47 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">7.77<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 45.8 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>6.4 vCPU</b> · Redis <b>0.3 vCPU</b> · whole server busy <b>88 %</b> · load generator busy <b>11 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, as many as the server takes</span></div>

    ```text
    $ autocannon -c 100 -d 60 -w 10 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    100 connections
    10 workers

    ┌─────────┬──────┬──────┬───────┬──────┬────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg    │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼────────┼─────────┼───────┤
    │ Latency │ 2 ms │ 4 ms │ 6 ms  │ 8 ms │ 4.1 ms │ 1.36 ms │ 52 ms │
    └─────────┴──────┴──────┴───────┴──────┴────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬──────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev    │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼──────────┼─────────┤
    │ Req/Sec   │ 10,303  │ 12,919  │ 21,983  │ 23,727  │ 21,627.47 │ 2,180.19 │ 10,297  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼──────────┼─────────┤
    │ Bytes/Sec │ 3.68 MB │ 4.61 MB │ 7.85 MB │ 8.47 MB │ 7.72 MB   │ 778 kB   │ 3.68 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴───────────┴──────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 600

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
    │ 99         │ 8            │
    ├────────────┼──────────────┤
    │ 99.9       │ 19           │
    ├────────────┼──────────────┤
    │ 99.99      │ 29           │
    ├────────────┼──────────────┤
    │ 99.999     │ 39           │
    └────────────┴──────────────┘

    1298k requests in 60.01s, 463 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    10,000 clients subscribed, 64.20s

    ┌──────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬──────────┐
    │ Stat     │ 2.5%    │ 50%     │ 97.5%   │ 99%     │ Avg     │ Stdev   │ Max      │
    ├──────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼──────────┤
    │ Delivery │ 2.76 ms │ 4.33 ms │ 6.72 ms │ 7.77 ms │ 4.47 ms │ 1.31 ms │ 45.76 ms │
    └──────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴──────────┘
    ┌───────────┬────┬──────┬────────┬────────┬──────────┬─────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%    │ 97.5%  │ Avg      │ Stdev   │ Min │
    ├───────────┼────┼──────┼────────┼────────┼──────────┼─────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 21,941 │ 23,650 │ 20,741.1 │ 4670.40 │ 0   │
    └───────────┴────┴──────┴────────┴────────┴──────────┴─────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    1.30M notifications received in 64.20s (1,297,750 of 1,297,651 expected), 232.4 MB read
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
            <span class="am-bench-kpi__value">4,994</span>
            <span class="am-bench-kpi__sub">300,000 received by 1,000 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">8.70<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 9.36 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">19.9<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 43.6 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.2 vCPU</b> · Redis <b>0.0 vCPU</b> · whole server busy <b>3 %</b> · load generator busy <b>4 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A broadcast to 1,000 clients, 5 a second</span></div>

    ```text
    $ autocannon -c 1 -d 60 -R 5 -l -m POST -b '{"name":"announcements","eventData":{"t":<now>,"type":"announcement","text":"Hello from API Maker"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    1 connections

    ┌─────────┬──────┬──────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 1 ms │ 8 ms │ 18 ms │ 20 ms │ 8.77 ms │ 5.22 ms │ 44 ms │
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
    │ 75         │ 13           │
    ├────────────┼──────────────┤
    │ 90         │ 15           │
    ├────────────┼──────────────┤
    │ 97.5       │ 18           │
    ├────────────┼──────────────┤
    │ 99         │ 20           │
    ├────────────┼──────────────┤
    │ 99.9       │ 40           │
    ├────────────┼──────────────┤
    │ 99.99      │ 44           │
    ├────────────┼──────────────┤
    │ 99.999     │ 44           │
    └────────────┴──────────────┘

    305 requests in 60.07s, 108 kB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    1,000 clients subscribed, 63.08s

    ┌──────────┬─────────┬────────┬──────────┬──────────┬─────────┬─────────┬──────────┐
    │ Stat     │ 2.5%    │ 50%    │ 97.5%    │ 99%      │ Avg     │ Stdev   │ Max      │
    ├──────────┼─────────┼────────┼──────────┼──────────┼─────────┼─────────┼──────────┤
    │ Delivery │ 4.58 ms │ 8.7 ms │ 17.44 ms │ 19.94 ms │ 9.36 ms │ 3.71 ms │ 43.62 ms │
    └──────────┴─────────┴────────┴──────────┴──────────┴─────────┴─────────┴──────────┘
    ┌───────────┬────┬──────┬───────┬───────┬─────────┬────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%   │ 97.5% │ Avg     │ Stdev  │ Min │
    ├───────────┼────┼──────┼───────┼───────┼─────────┼────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 5,000 │ 5,000 │ 4,836.1 │ 890.39 │ 0   │
    └───────────┴────┴──────┴───────┴───────┴─────────┴────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 63

    300k notifications received in 63.08s (300,000 of 300,000 expected), 46.0 MB read
    ```

    </div>

=== "As many as the server takes"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second</span>
            <span class="am-bench-kpi__value">199</span>
            <span class="am-bench-kpi__sub">11,947 calls in 60 s, 10 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">196,995</span>
            <span class="am-bench-kpi__sub">11,957,000 received by 1,000 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">40.4<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 41.0 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">69.4<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 152 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>6.2 vCPU</b> · Redis <b>0.3 vCPU</b> · whole server busy <b>86 %</b> · load generator busy <b>14 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A broadcast to 1,000 clients, as many as the server takes</span></div>

    ```text
    $ autocannon -c 10 -d 60 -w 10 -l -m POST -b '{"name":"announcements","eventData":{"t":<now>,"type":"announcement","text":"Hello from API Maker"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    10 connections
    10 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬──────────┬────────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev    │ Max    │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼──────────┼────────┤
    │ Latency │ 32 ms │ 49 ms │ 71 ms │ 77 ms │ 49.65 ms │ 10.48 ms │ 281 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴──────────┴────────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Req/Sec   │ 149     │ 155     │ 196     │ 245     │ 199.12  │ 19.47   │ 149     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Bytes/Sec │ 53.7 kB │ 55.8 kB │ 70.6 kB │ 88.3 kB │ 71.7 kB │ 7.01 kB │ 53.6 kB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 600

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 18           │
    ├────────────┼──────────────┤
    │ 0.01       │ 18           │
    ├────────────┼──────────────┤
    │ 0.1        │ 23           │
    ├────────────┼──────────────┤
    │ 1          │ 28           │
    ├────────────┼──────────────┤
    │ 2.5        │ 32           │
    ├────────────┼──────────────┤
    │ 10         │ 38           │
    ├────────────┼──────────────┤
    │ 25         │ 43           │
    ├────────────┼──────────────┤
    │ 50         │ 49           │
    ├────────────┼──────────────┤
    │ 75         │ 55           │
    ├────────────┼──────────────┤
    │ 90         │ 62           │
    ├────────────┼──────────────┤
    │ 97.5       │ 71           │
    ├────────────┼──────────────┤
    │ 99         │ 77           │
    ├────────────┼──────────────┤
    │ 99.9       │ 114          │
    ├────────────┼──────────────┤
    │ 99.99      │ 267          │
    ├────────────┼──────────────┤
    │ 99.999     │ 281          │
    └────────────┴──────────────┘

    12k requests in 60.01s, 4.3 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    1,000 clients subscribed, 63.70s

    ┌──────────┬──────────┬──────────┬──────────┬──────────┬──────────┬──────────┬───────────┐
    │ Stat     │ 2.5%     │ 50%      │ 97.5%    │ 99%      │ Avg      │ Stdev    │ Max       │
    ├──────────┼──────────┼──────────┼──────────┼──────────┼──────────┼──────────┼───────────┤
    │ Delivery │ 22.45 ms │ 40.38 ms │ 62.82 ms │ 69.38 ms │ 40.99 ms │ 10.27 ms │ 152.06 ms │
    └──────────┴──────────┴──────────┴──────────┴──────────┴──────────┴──────────┴───────────┘
    ┌───────────┬────┬──────┬─────────┬─────────┬───────────┬──────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%     │ 97.5%   │ Avg       │ Stdev    │ Min │
    ├───────────┼────┼──────┼─────────┼─────────┼───────────┼──────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 192,532 │ 245,262 │ 191,659.5 │ 41318.09 │ 0   │
    └───────────┴────┴──────┴─────────┴─────────┴───────────┴──────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    11.96M notifications received in 63.70s (11,957,000 of 11,947,000 expected), 1834.6 MB read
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
            <span class="am-bench-kpi__value">13.4<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 14.1 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">35.5<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 50.0 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.2 vCPU</b> · Redis <b>0.0 vCPU</b> · MongoDB <b>0.1 vCPU</b> · whole server busy <b>4 %</b> · load generator busy <b>5 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · Inserts told to 100 clients, 50 inserts a second</span></div>

    ```text
    $ autocannon -c 10 -d 60 -R 50 -l -m POST -b '{"customer_id":1,"first_name":"BENCH","last_name":"INSERT","phone":<now>,"last_update":"2006-02-15T04:34:00.330Z","pincode":111111,"shipping_id":2,"dob":"2022-10-30T03:25:03.000Z","country":"India"}' -H "content-type: application/json" "http://<server>:38246/api/schema/bench/mongodb/am_bench/inserts_public/save-single-or-multiple"
    Running 60s test @ http://<server>:38246/api/schema/bench/mongodb/am_bench/inserts_public/save-single-or-multiple
    10 connections

    ┌─────────┬──────┬──────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 1 ms │ 4 ms │ 15 ms │ 20 ms │ 5.14 ms │ 3.79 ms │ 31 ms │
    └─────────┴──────┴──────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Req/Sec   │ 50      │ 50      │ 50      │ 50      │ 50      │ 0      │ 50      │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Bytes/Sec │ 30.2 kB │ 30.2 kB │ 30.3 kB │ 30.3 kB │ 30.2 kB │ 4.43 B │ 30.2 kB │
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
    │ 10         │ 1            │
    ├────────────┼──────────────┤
    │ 25         │ 2            │
    ├────────────┼──────────────┤
    │ 50         │ 4            │
    ├────────────┼──────────────┤
    │ 75         │ 7            │
    ├────────────┼──────────────┤
    │ 90         │ 9            │
    ├────────────┼──────────────┤
    │ 97.5       │ 15           │
    ├────────────┼──────────────┤
    │ 99         │ 20           │
    ├────────────┼──────────────┤
    │ 99.9       │ 27           │
    ├────────────┼──────────────┤
    │ 99.99      │ 30           │
    ├────────────┼──────────────┤
    │ 99.999     │ 31           │
    └────────────┴──────────────┘

    3k requests in 60.04s, 1.81 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    100 clients subscribed, 64.06s

    ┌──────────┬─────────┬──────────┬──────────┬──────────┬──────────┬─────────┬──────────┐
    │ Stat     │ 2.5%    │ 50%      │ 97.5%    │ 99%      │ Avg      │ Stdev   │ Max      │
    ├──────────┼─────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
    │ Delivery │ 7.55 ms │ 13.42 ms │ 25.98 ms │ 35.55 ms │ 14.13 ms │ 4.86 ms │ 50.05 ms │
    └──────────┴─────────┴──────────┴──────────┴──────────┴──────────┴─────────┴──────────┘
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
            <span class="am-bench-kpi__value">1,396</span>
            <span class="am-bench-kpi__sub">83,727 calls in 60 s, 100 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">136,942</span>
            <span class="am-bench-kpi__sub">8,382,200 received by 100 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">246<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 248 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">332<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 538 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>4.8 vCPU</b> · Redis <b>0.2 vCPU</b> · MongoDB <b>1.2 vCPU</b> · whole server busy <b>85 %</b> · load generator busy <b>9 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · Inserts told to 100 clients, as many as the server takes</span></div>

    ```text
    $ autocannon -c 100 -d 60 -w 10 -l -m POST -b '{"customer_id":1,"first_name":"BENCH","last_name":"INSERT","phone":<now>,"last_update":"2006-02-15T04:34:00.330Z","pincode":111111,"shipping_id":2,"dob":"2022-10-30T03:25:03.000Z","country":"India"}' -H "content-type: application/json" "http://<server>:38246/api/schema/bench/mongodb/am_bench/inserts_public/save-single-or-multiple"
    Running 60s test @ http://<server>:38246/api/schema/bench/mongodb/am_bench/inserts_public/save-single-or-multiple
    100 connections
    10 workers

    ┌─────────┬───────┬───────┬────────┬────────┬─────────┬──────────┬────────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5%  │ 99%    │ Avg     │ Stdev    │ Max    │
    ├─────────┼───────┼───────┼────────┼────────┼─────────┼──────────┼────────┤
    │ Latency │ 46 ms │ 70 ms │ 101 ms │ 111 ms │ 71.1 ms │ 14.23 ms │ 218 ms │
    └─────────┴───────┴───────┴────────┴────────┴─────────┴──────────┴────────┘
    ┌───────────┬────────┬────────┬────────┬────────┬──────────┬─────────┬────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%    │ 97.5%  │ Avg      │ Stdev   │ Min    │
    ├───────────┼────────┼────────┼────────┼────────┼──────────┼─────────┼────────┤
    │ Req/Sec   │ 969    │ 1,221  │ 1,386  │ 1,637  │ 1,395.45 │ 131.33  │ 969    │
    ├───────────┼────────┼────────┼────────┼────────┼──────────┼─────────┼────────┤
    │ Bytes/Sec │ 586 kB │ 739 kB │ 839 kB │ 991 kB │ 844 kB   │ 79.4 kB │ 586 kB │
    └───────────┴────────┴────────┴────────┴────────┴──────────┴─────────┴────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 600

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 8            │
    ├────────────┼──────────────┤
    │ 0.01       │ 11           │
    ├────────────┼──────────────┤
    │ 0.1        │ 27           │
    ├────────────┼──────────────┤
    │ 1          │ 42           │
    ├────────────┼──────────────┤
    │ 2.5        │ 46           │
    ├────────────┼──────────────┤
    │ 10         │ 55           │
    ├────────────┼──────────────┤
    │ 25         │ 62           │
    ├────────────┼──────────────┤
    │ 50         │ 70           │
    ├────────────┼──────────────┤
    │ 75         │ 79           │
    ├────────────┼──────────────┤
    │ 90         │ 88           │
    ├────────────┼──────────────┤
    │ 97.5       │ 101          │
    ├────────────┼──────────────┤
    │ 99         │ 111          │
    ├────────────┼──────────────┤
    │ 99.9       │ 155          │
    ├────────────┼──────────────┤
    │ 99.99      │ 185          │
    ├────────────┼──────────────┤
    │ 99.999     │ 218          │
    └────────────┴──────────────┘

    84k requests in 60.02s, 50.6 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    100 clients subscribed, 64.22s

    ┌──────────┬───────────┬───────────┬───────────┬───────────┬───────────┬──────────┬───────────┐
    │ Stat     │ 2.5%      │ 50%       │ 97.5%     │ 99%       │ Avg       │ Stdev    │ Max       │
    ├──────────┼───────────┼───────────┼───────────┼───────────┼───────────┼──────────┼───────────┤
    │ Delivery │ 196.48 ms │ 246.27 ms │ 308.48 ms │ 332.03 ms │ 247.98 ms │ 33.43 ms │ 538.11 ms │
    └──────────┴───────────┴───────────┴───────────┴───────────┴───────────┴──────────┴───────────┘
    ┌───────────┬────┬──────┬─────────┬─────────┬───────────┬──────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%     │ 97.5%   │ Avg       │ Stdev    │ Min │
    ├───────────┼────┼──────┼─────────┼─────────┼───────────┼──────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 137,554 │ 164,509 │ 133,707.5 │ 29121.54 │ 0   │
    └───────────┴────┴──────┴─────────┴─────────┴───────────┴──────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    8.38M notifications received in 64.22s (8,382,200 of 8,372,700 expected), 2629.1 MB read
    ```

    </div>


## With every client connected { #full }

The same runs once more, with 3,662,564 clients connected and waiting : what a server which is full of WebSocket clients still does.

| | No client, or 10,000 | 3,662,564 clients connected |
|---|--:|--:|
| A notification for one person, 1,000 a second : delivery p50 | 0.94 ms | **1.28 ms** |
| … p99 | 6.54 ms | **121 ms** |
| A notification for one person, as many as the server takes | 21,208 / s | **8,384 / s** |
| Get all with both tokens, 100 connections (autocannon) | 9,529 req/s | **3,997 req/s** |
| … latency p50 / p99 | 10 ms / 21 ms | **14 ms / 289 ms** |

=== "Notification, 1,000 a second"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second (paced)</span>
            <span class="am-bench-kpi__value">987</span>
            <span class="am-bench-kpi__sub">59,220 calls in 60 s, 10 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">970</span>
            <span class="am-bench-kpi__sub">59,225 received by 3,662,564 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">1.28<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 4.51 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">121<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 454 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.5 vCPU</b> · Redis <b>0.9 vCPU</b> · MongoDB <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b> · whole server busy <b>60 %</b> · load generator busy <b>8 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, 1,000 a second, every client connected</span></div>

    ```text
    $ autocannon -c 10 -d 60 -R 1000 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    10 connections

    ┌─────────┬──────┬───────┬────────┬────────┬──────────┬──────────┬────────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5%  │ 99%    │ Avg      │ Stdev    │ Max    │
    ├─────────┼──────┼───────┼────────┼────────┼──────────┼──────────┼────────┤
    │ Latency │ 1 ms │ 27 ms │ 248 ms │ 291 ms │ 63.77 ms │ 76.63 ms │ 454 ms │
    └─────────┴──────┴───────┴────────┴────────┴──────────┴──────────┴────────┘
    ┌───────────┬────────┬────────┬────────┬────────┬────────┬─────────┬────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%    │ 97.5%  │ Avg    │ Stdev   │ Min    │
    ├───────────┼────────┼────────┼────────┼────────┼────────┼─────────┼────────┤
    │ Req/Sec   │ 490    │ 708    │ 1,000  │ 1,010  │ 987    │ 74.78   │ 490    │
    ├───────────┼────────┼────────┼────────┼────────┼────────┼─────────┼────────┤
    │ Bytes/Sec │ 175 kB │ 253 kB │ 357 kB │ 361 kB │ 352 kB │ 26.7 kB │ 175 kB │
    └───────────┴────────┴────────┴────────┴────────┴────────┴─────────┴────────┘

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
    │ 2.5        │ 1            │
    ├────────────┼──────────────┤
    │ 10         │ 1            │
    ├────────────┼──────────────┤
    │ 25         │ 2            │
    ├────────────┼──────────────┤
    │ 50         │ 27           │
    ├────────────┼──────────────┤
    │ 75         │ 109          │
    ├────────────┼──────────────┤
    │ 90         │ 180          │
    ├────────────┼──────────────┤
    │ 97.5       │ 248          │
    ├────────────┼──────────────┤
    │ 99         │ 291          │
    ├────────────┼──────────────┤
    │ 99.9       │ 425          │
    ├────────────┼──────────────┤
    │ 99.99      │ 451          │
    ├────────────┼──────────────┤
    │ 99.999     │ 453          │
    └────────────┴──────────────┘

    60k requests in 60.03s, 21.1 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    3,662,564 clients subscribed, 64.05s

    ┌──────────┬─────────┬─────────┬──────────┬───────────┬─────────┬──────────┬──────────┐
    │ Stat     │ 2.5%    │ 50%     │ 97.5%    │ 99%       │ Avg     │ Stdev    │ Max      │
    ├──────────┼─────────┼─────────┼──────────┼───────────┼─────────┼──────────┼──────────┤
    │ Delivery │ 0.79 ms │ 1.28 ms │ 24.11 ms │ 121.41 ms │ 4.51 ms │ 22.86 ms │ 454.4 ms │
    └──────────┴─────────┴─────────┴──────────┴───────────┴─────────┴──────────┴──────────┘
    ┌───────────┬────┬──────┬───────┬───────┬───────┬────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%   │ 97.5% │ Avg   │ Stdev  │ Min │
    ├───────────┼────┼──────┼───────┼───────┼───────┼────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 1,000 │ 1,010 │ 939.1 │ 223.73 │ 0   │
    └───────────┴────┴──────┴───────┴───────┴───────┴────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    59k notifications received in 64.05s (59,225 of 59,220 expected), 10.7 MB read
    ```

    </div>

=== "Notification, as many as the server takes"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second</span>
            <span class="am-bench-kpi__value">8,481</span>
            <span class="am-bench-kpi__sub">508,854 calls in 60 s, 100 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">8,384</span>
            <span class="am-bench-kpi__sub">508,954 received by 3,662,564 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">5.85<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 11.6 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">194<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 621 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>6.6 vCPU</b> · Redis <b>0.2 vCPU</b> · MongoDB <b>0.0 vCPU</b> · sandboxes <b>0.0 vCPU</b> · whole server busy <b>91 %</b> · load generator busy <b>17 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, as many as the server takes, every client connected</span></div>

    ```text
    $ autocannon -c 100 -d 60 -w 10 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    100 connections
    10 workers

    ┌─────────┬──────┬──────┬───────┬────────┬──────────┬──────────┬────────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%    │ Avg      │ Stdev    │ Max    │
    ├─────────┼──────┼──────┼───────┼────────┼──────────┼──────────┼────────┤
    │ Latency │ 3 ms │ 5 ms │ 66 ms │ 195 ms │ 11.27 ms │ 32.11 ms │ 496 ms │
    └─────────┴──────┴──────┴───────┴────────┴──────────┴──────────┴────────┘
    ┌───────────┬────────┬─────────┬─────────┬─────────┬──────────┬──────────┬────────┐
    │ Stat      │ 1%     │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev    │ Min    │
    ├───────────┼────────┼─────────┼─────────┼─────────┼──────────┼──────────┼────────┤
    │ Req/Sec   │ 3,069  │ 4,643   │ 8,591   │ 10,215  │ 8,481.09 │ 1,234.13 │ 3,069  │
    ├───────────┼────────┼─────────┼─────────┼─────────┼──────────┼──────────┼────────┤
    │ Bytes/Sec │ 1.1 MB │ 1.66 MB │ 3.07 MB │ 3.65 MB │ 3.03 MB  │ 441 kB   │ 1.1 MB │
    └───────────┴────────┴─────────┴─────────┴─────────┴──────────┴──────────┴────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 600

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
    │ 75         │ 7            │
    ├────────────┼──────────────┤
    │ 90         │ 8            │
    ├────────────┼──────────────┤
    │ 97.5       │ 66           │
    ├────────────┼──────────────┤
    │ 99         │ 195          │
    ├────────────┼──────────────┤
    │ 99.9       │ 389          │
    ├────────────┼──────────────┤
    │ 99.99      │ 459          │
    ├────────────┼──────────────┤
    │ 99.999     │ 490          │
    └────────────┴──────────────┘

    509k requests in 60.01s, 182 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    3,662,564 clients subscribed, 63.71s

    ┌──────────┬─────────┬─────────┬──────────┬───────────┬──────────┬──────────┬───────────┐
    │ Stat     │ 2.5%    │ 50%     │ 97.5%    │ 99%       │ Avg      │ Stdev    │ Max       │
    ├──────────┼─────────┼─────────┼──────────┼───────────┼──────────┼──────────┼───────────┤
    │ Delivery │ 3.65 ms │ 5.85 ms │ 65.98 ms │ 194.43 ms │ 11.58 ms │ 31.99 ms │ 621.06 ms │
    └──────────┴─────────┴─────────┴──────────┴───────────┴──────────┴──────────┴───────────┘
    ┌───────────┬────┬──────┬───────┬────────┬─────────┬─────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%   │ 97.5%  │ Avg     │ Stdev   │ Min │
    ├───────────┼────┼──────┼───────┼────────┼─────────┼─────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 8,416 │ 10,294 │ 8,130.0 │ 2005.53 │ 0   │
    └───────────┴────┴──────┴───────┴────────┴─────────┴─────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    509k notifications received in 63.71s (508,954 of 508,854 expected), 92.4 MB read
    ```

    </div>

=== "Get all with both tokens"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">3,997</span>
            <span class="am-bench-kpi__sub">239,825 requests in 60 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">14<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 24.52 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">289<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 590 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>5.3 vCPU</b> · Redis <b>0.0 vCPU</b> · MongoDB <b>1.4 vCPU</b> · sandboxes <b>0.0 vCPU</b> · whole server busy <b>94 %</b> · load generator busy <b>13 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · get all with both tokens · 3,662,564 WebSocket clients connected</span></div>

    ```text
    $ autocannon -c 100 -d 60 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://<server>:38246/api/schema/bench/mongodb/am_bench/customers"
    Running 60s test @ http://<server>:38246/api/schema/bench/mongodb/am_bench/customers
    100 connections
    10 workers

    ┌─────────┬──────┬───────┬────────┬────────┬──────────┬──────────┬────────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5%  │ 99%    │ Avg      │ Stdev    │ Max    │
    ├─────────┼──────┼───────┼────────┼────────┼──────────┼──────────┼────────┤
    │ Latency │ 6 ms │ 14 ms │ 188 ms │ 289 ms │ 24.52 ms │ 46.55 ms │ 590 ms │
    └─────────┴──────┴───────┴────────┴────────┴──────────┴──────────┴────────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬─────────┬────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min    │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼────────┤
    │ Req/Sec   │ 2,049   │ 3,213   │ 4,051   │ 4,567   │ 3,997.44 │ 432.42  │ 2,049  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼────────┤
    │ Bytes/Sec │ 5.61 MB │ 8.79 MB │ 11.1 MB │ 12.5 MB │ 10.9 MB  │ 1.18 MB │ 5.6 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴─────────┴────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 600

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
    │ 2.5        │ 6            │
    ├────────────┼──────────────┤
    │ 10         │ 8            │
    ├────────────┼──────────────┤
    │ 25         │ 11           │
    ├────────────┼──────────────┤
    │ 50         │ 14           │
    ├────────────┼──────────────┤
    │ 75         │ 18           │
    ├────────────┼──────────────┤
    │ 90         │ 31           │
    ├────────────┼──────────────┤
    │ 97.5       │ 188          │
    ├────────────┼──────────────┤
    │ 99         │ 289          │
    ├────────────┼──────────────┤
    │ 99.9       │ 427          │
    ├────────────┼──────────────┤
    │ 99.99      │ 507          │
    ├────────────┼──────────────┤
    │ 99.999     │ 573          │
    └────────────┴──────────────┘

    240k requests in 60.02s, 656 MB read
    ```

    </div>


## Questions

### How many WebSocket connections can API Maker hold on 8 shared vCPUs and 32 GB ?

3,662,564 clients were connected at the same time on this server, each with both tokens and a subscription of its own, with MongoDB, Redis and two sandboxes on the same machine. Memory is what ends first : a client costs about 8.8 KB of the server in all.

### How much memory does a WebSocket client cost ?

About 8.8 KB : 3.2 KB in the API Maker process, 4.5 KB in the Linux kernel (its socket) and 1.1 KB in Redis (its subscription). Measured between 1,000,000 and 3,000,000 clients which wait, each connected with both tokens and one subscription.

### How many clients can connect each second ?

10,939 clients a second connected with both tokens, subscribed and left, 100 at a time ; 24,719 a second without a subscription. With a can user connect code on the event : 9,280 a second.

### How fast does a notification reach a client ?

At 1,000 notifications a second, each for one person among 10,000 : 0.94 ms from the HTTP call to the client (p50), 6.54 ms for 99 % of them. With as many calls as the server takes : 21,208 notifications a second.

### Do connected WebSocket clients slow the APIs down ?

Get all with both tokens answered 9,529 requests a second with no WebSocket client, and 3,997 with 3,662,564 clients connected and waiting. A client which waits costs memory ; its CPU is a ping a minute.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "How many WebSocket connections can API Maker hold on 8 shared vCPUs and 32 GB ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "3,662,564 clients were connected at the same time on this server, each with both tokens and a subscription of its own, with MongoDB, Redis and two sandboxes on the same machine. Memory is what ends first : a client costs about 8.8 KB of the server in all."
      }
    },
    {
      "@type": "Question",
      "name": "How much memory does a WebSocket client cost ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "About 8.8 KB : 3.2 KB in the API Maker process, 4.5 KB in the Linux kernel (its socket) and 1.1 KB in Redis (its subscription). Measured between 1,000,000 and 3,000,000 clients which wait, each connected with both tokens and one subscription."
      }
    },
    {
      "@type": "Question",
      "name": "How many clients can connect each second ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "10,939 clients a second connected with both tokens, subscribed and left, 100 at a time ; 24,719 a second without a subscription. With a can user connect code on the event : 9,280 a second."
      }
    },
    {
      "@type": "Question",
      "name": "How fast does a notification reach a client ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "At 1,000 notifications a second, each for one person among 10,000 : 0.94 ms from the HTTP call to the client (p50), 6.54 ms for 99 % of them. With as many calls as the server takes : 21,208 notifications a second."
      }
    },
    {
      "@type": "Question",
      "name": "Do connected WebSocket clients slow the APIs down ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Get all with both tokens answered 9,529 requests a second with no WebSocket client, and 3,997 with 3,662,564 clients connected and waiting. A client which waits costs memory ; its CPU is a ping a minute."
      }
    }
  ]
}
</script>
