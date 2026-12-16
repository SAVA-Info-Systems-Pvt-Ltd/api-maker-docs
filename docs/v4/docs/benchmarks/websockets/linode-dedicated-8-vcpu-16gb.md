---
title: "API Maker WebSocket benchmark : 8 vCPU, 16 GB RAM (Linode dedicated CPU)"
description: "API Maker WebSockets on 8 dedicated vCPUs, 16 GB (Linode) - 1,732,035 clients connected at once, 9 KB each, 10,093 new clients a second."
keywords: API Maker WebSocket benchmark, WebSocket connections, concurrent connections, 8 vCPU, 16 GB RAM, Linode dedicated CPU, memory per connection, notifications per second, can user connect code, emitEventWS, autocannon, real-time, Rust WebSocket server
---

<nav class="am-bench-switch" aria-label="WebSocket benchmark servers"><div class="am-bench-switch__row am-bench-switch__row--shared"><span class="am-bench-switch__group">Shared CPU</span><div class="am-bench-switch__items"><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html">1 vCPU<small>1 GB · 26k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html">2 vCPU<small>4 GB · 338k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html">4 vCPU<small>8 GB · 802k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html">8 vCPU<small>32 GB · 3.66M clients</small></a></div></div><div class="am-bench-switch__row am-bench-switch__row--dedicated"><span class="am-bench-switch__group">Dedicated CPU</span><div class="am-bench-switch__items"><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html">2 vCPU<small>4 GB · 338k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html">4 vCPU<small>8 GB · 796k clients</small></a><a class="am-bench-switch__item is-current" href="/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html" aria-current="page">8 vCPU<small>16 GB · 1.73M clients</small></a></div></div><div class="am-bench-switch__row am-bench-switch__row--compare"><span class="am-bench-switch__group">Compare</span><div class="am-bench-switch__items"><a class="am-bench-switch__item am-bench-switch__item--all" href="/v4/docs/benchmarks/websockets/index.html">WebSockets<small>the answers</small></a><a class="am-bench-switch__item am-bench-switch__item--all" href="/v4/docs/benchmarks/websockets/summary.html">All results<small>every server side by side</small></a><a class="am-bench-switch__item am-bench-switch__item--all" href="/v4/docs/benchmarks/websockets/scaling.html">Scale to N users<small>one server or many</small></a></div></div></nav>

<div class="am-hero am-bench-hero">
    <div class="am-hero__eyebrow"><i></i> WebSocket benchmark · Linode (Akamai Cloud) · Dedicated CPU · 14 October 2026</div>
    <h1 class="am-hero__title">8 vCPU, 16 GB RAM : <span>1,732,035 WebSocket clients</span> connected at once.</h1>
    <p class="am-hero__lead">API Maker 4.0.0 on a Linode Dedicated 16 GB (g6-dedicated-8) : 8 dedicated vCPUs and 16 GB of RAM at $144 a month, its MongoDB and Redis on the same machine. A second server opened WebSocket clients, each with both tokens and a subscription of its own, until the memory of the server was full, while autocannon made the calls which notify them : every run 60 seconds, the memory and CPU of every part sampled each second.</p>
    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Clients connected</span>
            <span class="am-bench-kpi__value">1,732,035</span>
            <span class="am-bench-kpi__sub">the memory was full : 2,050 MB left</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Memory per client</span>
            <span class="am-bench-kpi__value">8.8<small>KB</small></span>
            <span class="am-bench-kpi__sub">API Maker 3.2 · kernel 4.5 · Redis 1.1</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">New clients / second</span>
            <span class="am-bench-kpi__value">10,093</span>
            <span class="am-bench-kpi__sub">both tokens and a subscription · 19,391 without one</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Notification delivered in</span>
            <span class="am-bench-kpi__value">0.83<small>ms</small></span>
            <span class="am-bench-kpi__sub">p50 at 1,000 a second · p99 1.27 ms</span>
        </div>
    </div>
</div>

## The server

<div class="am-facts" markdown>

| | |
|---|---|
| Server | Linode (Akamai Cloud), Dedicated 16 GB (g6-dedicated-8), dedicated cpu, $144 / month |
| CPU | AMD EPYC 7642 48-Core Processor, 8 dedicated vCPUs (KVM)<br><small>KVM guest, 1 thread per core · L1d 512 KiB (8 instances) · L2 4 MiB (8 instances) · L3 128 MiB (8 instances) · BogoMIPS 4600.00</small> |
| Memory | 16 GB (15,991 MB usable), swap 8.5 GB (496 MB of Linode + 8 GB made by the installer) |
| Disk, region | 320 GB SSD, Mumbai, India (ap-west) |
| System | Ubuntu 24.04.4 LTS, Linux 6.8.0-134, Docker 29.9.0 |
| API Maker | 4.0.0 : release build of api_maker_be_rust 423a34c with the new WebSocket core of 14 October 2026 (opt-level 3, fat LTO), installed by its installer (https://apimaker.dev/v4/install.sh), no reverse proxy |
| Settings | the defaults of the installer : one worker thread per vCPU, up to 4,093,696 open files for the service (`LimitNOFILE`), and the sandboxes kept running for the whole run (removeSandboxInactiveSinceMinutes 1440) |
| Network limits | as the installer sets them : 4,093,696 connections tracked by the firewall of Linux (`net.netfilter.nf_conntrack_max`), 16,384 waiting to be accepted (`net.core.somaxconn`). The memory of all its TCP connections together : raised by API Maker as the clients came, to 3.9 GB at the most (`net.ipv4.tcp_mem`, 25 % of the memory ; Linux gives 9 %) |
| Databases | MongoDB 8.0.10 (the MongoDB of API Maker, a replica set of one member, in Docker) · Redis 7.0.5 (the Redis of API Maker, in Docker) : on the same server. No other database runs |
| Sandboxes | TypeScript on Node.js 24.21.0 (an image of 404 MB built by API Maker), 2 sandboxes of the account (its sandbox count) |
| Load generator | Dedicated 32 GB (g6-dedicated-16) : AMD EPYC 7642 48-Core Processor, 16 dedicated vCPUs, Ubuntu 24.04.4 LTS. The WebSocket clients : am_ws_load, a program in Rust made for these benchmarks, a socket and a task per client, from 101 addresses of the load generator. The HTTP calls : Node.js 24.21.0, autocannon 8.0.0 |
| Network | A VLAN of the same data centre, round trip 0.21 ms (ping) |
| Date | 14 October 2026, 03:18 to 04:18 UTC |

</div>

Only what the run needs was running : API Maker and its two sandboxes, its MongoDB and its Redis. API Maker was restarted and the swap emptied before the run. How every number was taken : [How the WebSocket benchmarks are made](/v4/docs/benchmarks/websockets/methodology.html). Every server side by side : [All results](/v4/docs/benchmarks/websockets/summary.html). The APIs of this server : [8 vCPU · 16 GB, API benchmark](/v4/docs/benchmarks/linode-dedicated-8-vcpu-16gb.html).

## The data

- **The clients** connect to `ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>` : the token of an API user, and the token of a person, a row of the `customers` table of the [benchmark dataset](https://apimaker.dev/json/benchmark_dataset.json) (`https://apimaker.dev/json/benchmark_dataset.json`) made by a DB token generator. API Maker checks both.
- **A subscription** is one `REGISTER` for the custom WebSocket event `order-updates` with a condition of its own : `{ conditionType: 'RESPONSE', criteria: { recipientId: '<the number of the client>' } }`. It is the way [one notification reaches one person](/v4/docs/pages/web-socket-event-page.html).
- **A notification** for one person is 141 bytes ; a row of the dataset told to the clients of a table is 321 bytes.
- **The tables** are the ones of the [API benchmarks](/v4/docs/benchmarks/methodology.html#the-data), in MongoDB : ten rows of customers, ten columns each.

## Results at a glance

<figure class="am-bench-chart" aria-label="New clients per second">
    <figcaption class="am-bench-chart__head"><strong>New clients per second</strong></figcaption>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#connect-1-token">Connect : the token of the API user</a><small></small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:85.0%"></span><span class="am-bench-bar__value">21,780</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#connect-2-tokens">Connect : both tokens</a><small></small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:75.7%"></span><span class="am-bench-bar__value">19,391</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#subscribe">Connect with both tokens and subscribe</a><small></small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:39.4%"></span><span class="am-bench-bar__value">10,093</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#can-user-connect">Subscribe to an event with a can user connect code</a><small>the code ran in the server</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:35.0%"></span><span class="am-bench-bar__value">8,963</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#can-user-connect-database">Subscribe : the code reads the database</a><small>the code ran in the sandbox</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:15.3%"></span><span class="am-bench-bar__value">3,919</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#can-user-connect-sandbox">Subscribe : the code reads the clock</a><small>the code ran in the sandbox</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:29.4%"></span><span class="am-bench-bar__value">7,543</span></span></span></div>
    <p class="am-bench-chart__note">100 clients at a time connect, are let in and leave, for 60 seconds.</p>
</figure>

<figure class="am-bench-chart" aria-label="Notifications per second">
    <figcaption class="am-bench-chart__head"><strong>Notifications per second</strong></figcaption>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#one-person">A notification for one person</a><small>21,252 calls / second</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:8.6%"></span><span class="am-bench-bar__value">21,001</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#broadcast">A broadcast</a><small>209 calls / second</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:85.0%"></span><span class="am-bench-bar__value">206,570</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#insert">Rows inserted in a table</a><small>1,350 calls / second</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:54.5%"></span><span class="am-bench-bar__value">132,499</span></span></span></div>
    <p class="am-bench-chart__note">As many calls as the server takes : what the clients received each second.</p>
</figure>

## How many clients fit { #capacity }

Clients connect 8,000 a second, level after level, each with both tokens and a subscription of its own ; at each level they wait 30 seconds while the server is sampled (the level the run stops at, 60). The run stopped adding clients at **1,732,035** : the memory of the server was full. 1,964 MB of its 15,992 MB were still counted as available, and Linux had moved 1,187 MB to the swap since the clients began to connect, to make that room : 777 MB were left (the run stops when what is available, less what Linux moved to the swap since the clients began to connect, is under 5 % of the memory of the server).

<div class="am-diagram">
<svg viewBox="0 0 760 230" role="img" aria-label="The run of this server, second after second : the WebSocket clients connected, up to 1,732,035, and the memory the server used, up to 14,469 MB of 15,991 MB.">
<title>Clients connected and memory used during the run</title>
<path d="M52 200.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="203" text-anchor="end" class="am-d__x am-d__c--blue">0</text><text x="714" y="203" class="am-d__x am-d__c--green">0 MB</text><path d="M52 154.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="157" text-anchor="end" class="am-d__x am-d__c--blue">433k</text><text x="714" y="157" class="am-d__x am-d__c--green">3.9 GB</text><path d="M52 108.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="111" text-anchor="end" class="am-d__x am-d__c--blue">866k</text><text x="714" y="111" class="am-d__x am-d__c--green">7.8 GB</text><path d="M52 62.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="65" text-anchor="end" class="am-d__x am-d__c--blue">1.30M</text><text x="714" y="65" class="am-d__x am-d__c--green">11.7 GB</text><path d="M52 16.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="19" text-anchor="end" class="am-d__x am-d__c--blue">1.73M</text><text x="714" y="19" class="am-d__x am-d__c--green">15.6 GB</text>
<polyline points="52.0,188.8 54.0,188.9 56.0,188.9 58.0,188.4 60.0,188.3 62.0,188.2 64.0,188.2 66.0,188.3 68.0,188.2 70.0,188.1 72.0,188.0 74.0,187.2 76.0,186.6 78.0,186.0 80.0,185.8 82.0,185.9 84.0,185.8 86.0,185.9 88.0,185.9 90.0,186.0 92.0,186.2 94.0,186.1 96.0,186.1 98.0,186.3 100.0,186.2 102.0,186.2 104.0,186.9 106.0,187.1 108.0,187.1 110.0,187.1 112.0,187.1 114.0,187.0 116.0,187.0 118.0,187.3 120.0,187.3 122.0,187.2 124.0,187.2 126.0,187.0 128.0,178.9 130.0,178.3 132.0,178.5 134.0,178.5 136.0,178.3 138.0,177.9 140.0,177.8 142.0,177.6 144.0,177.6 146.0,177.5 148.0,177.3 150.0,177.5 152.0,177.4 154.0,177.0 156.0,177.1 158.0,177.1 160.0,176.6 162.0,177.2 164.0,177.4 166.0,177.3 168.0,177.9 170.0,177.9 172.0,177.8 174.0,177.8 176.0,177.7 178.0,177.6 180.0,177.4 182.0,177.4 184.0,177.4 186.0,177.4 188.0,177.3 190.0,177.2 192.0,177.3 194.0,177.2 196.0,177.4 198.0,177.3 200.0,177.5 202.0,177.6 204.0,177.7 206.0,177.5 208.0,177.5 210.0,177.5 212.0,177.5 214.0,177.5 216.0,177.5 218.0,177.5 220.0,177.6 222.0,177.6 224.0,177.5 226.0,177.5 228.0,177.5 230.0,177.5 232.0,177.5 234.0,177.4 236.0,177.2 238.0,177.0 240.0,176.9 242.0,176.8 244.0,176.6 246.0,176.5 248.0,176.4 250.0,176.4 252.0,171.3 254.0,168.7 256.0,168.7 258.0,168.7 260.0,163.2 262.0,159.5 264.0,159.7 266.0,159.8 268.0,159.2 270.0,157.7 272.0,156.9 274.0,156.9 276.0,156.9 278.0,155.6 280.0,156.2 282.0,156.5 284.0,156.5 286.0,156.6 288.0,157.2 290.0,157.7 292.0,158.3 294.0,158.2 296.0,154.1 298.0,146.5 300.0,141.4 302.0,141.3 304.0,141.3 306.0,138.7 308.0,130.4 310.0,121.9 312.0,122.7 314.0,122.9 316.0,121.8 318.0,114.7 320.0,107.1 322.0,106.0 324.0,106.0 326.0,106.0 328.0,99.2 330.0,90.4 332.0,87.1 334.0,86.9 336.0,87.2 338.0,81.8 340.0,73.7 342.0,69.1 344.0,68.8 346.0,68.5 348.0,65.6 350.0,58.4 352.0,52.0 354.0,51.7 356.0,51.7 358.0,51.0 360.0,41.8 362.0,40.0 364.0,39.8 366.0,39.9 368.0,39.8 370.0,39.9 372.0,38.3 374.0,38.0 376.0,40.4 378.0,40.2 380.0,40.5 382.0,40.0 384.0,40.4 386.0,40.2 388.0,40.2 390.0,40.2 392.0,40.0 394.0,40.2 396.0,40.2 398.0,39.9 400.0,39.5 402.0,39.6 404.0,39.7 406.0,39.4 408.0,39.4 410.0,39.5 412.0,39.5 414.0,39.1 416.0,39.0 418.0,39.0 420.0,39.2 422.0,39.0 424.0,39.2 426.0,39.6 428.0,38.6 430.0,52.9 432.0,48.4 434.0,60.0 436.0,63.0 438.0,53.1 440.0,57.0 442.0,75.6 444.0,76.0 446.0,139.5 448.0,172.1 452.0,155.3 454.0,140.3 456.0,129.4 458.0,115.7 460.0,112.1 462.0,89.2 464.0,84.2 466.0,82.3 468.0,81.3 470.0,80.4 472.0,66.7 474.0,64.4 476.0,62.2 478.0,74.2 480.0,62.3 482.0,68.1 484.0,53.6 486.0,54.2 488.0,51.8 490.0,51.0 492.0,50.4 494.0,38.6 496.0,42.3 498.0,56.2 500.0,53.2 502.0,44.3 504.0,49.9 506.0,45.0 508.0,46.2 510.0,45.4 512.0,43.4 514.0,41.7 516.0,33.5 518.0,46.7 520.0,57.7 522.0,42.3 524.0,68.4 526.0,52.7 530.0,58.4 532.0,57.2 534.0,55.0 536.0,53.1 538.0,48.8 540.0,38.3 542.0,51.9 544.0,37.9 546.0,54.1 548.0,39.8 550.0,52.1 552.0,55.2 554.0,52.8 556.0,50.9 558.0,48.9 560.0,45.4 562.0,34.4 564.0,64.2 566.0,67.4 568.0,64.8 570.0,68.7 572.0,61.7 574.0,60.7 576.0,59.6 578.0,58.3 580.0,55.9 582.0,53.5 584.0,38.5 586.0,54.2 588.0,39.5 590.0,60.3 592.0,57.8 594.0,59.7 596.0,54.0 598.0,60.7 600.0,57.5 602.0,55.0 604.0,52.6 606.0,47.7 608.0,52.6 610.0,44.9 612.0,55.8 614.0,57.5 616.0,57.6 618.0,57.9 620.0,56.4 622.0,55.5 624.0,52.7 626.0,50.6 628.0,42.5 630.0,51.5 632.0,54.4 634.0,54.6 636.0,54.3 638.0,53.0 640.0,51.0 642.0,55.2 644.0,54.3 646.0,51.8 648.0,49.4 650.0,47.1 652.0,50.1 654.0,44.9 656.0,52.4 658.0,49.3 660.0,51.6 662.0,53.6 664.0,53.7 666.0,53.1 668.0,50.8 670.0,48.4 672.0,44.0 674.0,44.3 676.0,48.5 678.0,47.3 680.0,51.4 682.0,51.4 684.0,50.2 686.0,46.3 688.0,51.2 690.0,49.3 692.0,46.8 694.0,43.5 696.0,48.4 698.0,44.6 700.0,49.4 702.0,52.5 704.0,52.3 706.0,52.2 708.0,54.6" class="am-d__wire am-d__wire--ok" stroke-width="1.6"/>
<polyline points="52.0,200.0 54.0,200.0 56.0,200.0 58.0,200.0 60.0,200.0 62.0,200.0 64.0,200.0 66.0,200.0 68.0,200.0 70.0,200.0 72.0,200.0 74.0,200.0 76.0,200.0 78.0,200.0 80.0,200.0 82.0,200.0 84.0,200.0 86.0,200.0 88.0,200.0 90.0,200.0 92.0,200.0 94.0,200.0 96.0,200.0 98.0,200.0 100.0,200.0 102.0,200.0 104.0,200.0 106.0,200.0 108.0,200.0 110.0,200.0 112.0,200.0 114.0,200.0 116.0,200.0 118.0,200.0 120.0,200.0 122.0,200.0 124.0,200.0 126.0,200.0 128.0,200.0 130.0,200.0 132.0,200.0 134.0,200.0 136.0,200.0 138.0,200.0 140.0,200.0 142.0,200.0 144.0,200.0 146.0,200.0 148.0,200.0 150.0,200.0 152.0,200.0 154.0,198.9 156.0,198.9 158.0,198.9 160.0,198.9 162.0,198.9 164.0,198.9 166.0,198.9 168.0,198.9 170.0,198.9 172.0,198.9 174.0,198.9 176.0,198.9 178.0,198.9 180.0,198.9 182.0,198.9 184.0,198.9 186.0,198.9 188.0,198.9 190.0,198.8 192.0,198.8 194.0,198.8 196.0,198.8 198.0,198.8 200.0,198.8 202.0,198.8 204.0,198.8 206.0,198.8 208.0,198.8 210.0,198.8 212.0,198.8 214.0,198.8 216.0,198.8 218.0,198.8 220.0,198.9 222.0,198.9 224.0,198.9 226.0,198.9 228.0,198.9 230.0,198.9 232.0,198.9 234.0,198.9 236.0,198.9 238.0,198.9 240.0,198.9 242.0,198.9 244.0,198.9 246.0,198.9 248.0,198.9 250.0,198.9 252.0,192.5 254.0,189.4 256.0,189.4 258.0,189.4 260.0,183.0 262.0,178.8 264.0,178.8 266.0,178.8 268.0,178.8 270.0,178.8 272.0,178.8 274.0,178.8 276.0,178.8 278.0,178.8 280.0,178.8 282.0,178.8 284.0,178.8 286.0,178.8 288.0,178.8 290.0,178.8 292.0,178.8 294.0,178.8 296.0,172.9 298.0,163.6 300.0,157.5 302.0,157.5 304.0,157.5 306.0,153.8 308.0,144.5 310.0,136.3 312.0,136.3 314.0,136.3 316.0,135.0 318.0,125.7 320.0,116.3 322.0,115.0 324.0,115.0 326.0,115.0 328.0,106.6 330.0,97.3 332.0,93.8 334.0,93.8 336.0,93.8 338.0,87.9 340.0,78.5 342.0,72.5 344.0,72.5 346.0,72.5 348.0,68.8 350.0,59.5 352.0,51.3 354.0,51.3 356.0,51.3 358.0,50.3 360.0,40.9 362.0,31.6 364.0,30.0 366.0,30.0 368.0,30.0 370.0,22.2 372.0,16.0 374.0,16.0 376.0,16.0 378.0,16.0 380.0,16.0 382.0,16.0 384.0,16.0 386.0,16.0 388.0,16.0 390.0,16.0 392.0,16.0 394.0,16.0 396.0,16.0 398.0,16.0 400.0,16.0 402.0,16.0 404.0,16.0 406.0,16.0 408.0,16.0 410.0,16.0 412.0,16.0 414.0,16.0 416.0,16.0 418.0,16.0 420.0,16.0 422.0,16.0 424.0,16.0 426.0,16.0 428.0,22.6 430.0,62.0 432.0,62.0 434.0,62.0 436.0,62.0 438.0,62.0 440.0,62.0 442.0,85.6 444.0,109.5 446.0,136.2 448.0,173.9 452.0,200.0 454.0,199.9 456.0,199.9 458.0,199.8 460.0,199.8 462.0,199.7 464.0,199.7 466.0,199.6 468.0,199.6 470.0,199.5 472.0,199.5 474.0,199.5 476.0,199.5 478.0,199.5 480.0,199.5 482.0,199.5 484.0,199.5 486.0,199.5 488.0,199.4 490.0,199.4 492.0,199.3 494.0,199.3 496.0,199.3 498.0,199.3 500.0,199.3 502.0,199.3 504.0,199.3 506.0,199.3 508.0,199.3 510.0,199.3 512.0,199.3 514.0,199.3 516.0,199.3 518.0,199.3 520.0,199.3 522.0,199.3 524.0,199.3 526.0,199.3 530.0,199.3 532.0,199.3 534.0,199.3 536.0,199.3 538.0,199.2 540.0,199.2 542.0,199.2 544.0,199.2 546.0,199.2 548.0,199.2 550.0,199.2 552.0,199.2 554.0,199.2 556.0,199.2 558.0,199.2 560.0,199.2 562.0,199.2 564.0,199.2 566.0,199.2 568.0,199.2 570.0,199.2 572.0,199.2 574.0,199.2 576.0,199.2 578.0,199.2 580.0,199.2 582.0,199.2 584.0,199.2 586.0,199.2 588.0,199.2 590.0,199.2 592.0,199.2 594.0,199.2 596.0,199.2 598.0,199.2 600.0,199.2 602.0,199.2 604.0,199.1 606.0,199.1 608.0,199.1 610.0,199.1 612.0,199.1 614.0,199.1 616.0,199.1 618.0,199.1 620.0,199.1 622.0,199.1 624.0,199.1 626.0,199.1 628.0,199.1 630.0,199.1 632.0,199.1 634.0,199.1 636.0,199.1 638.0,199.1 640.0,199.1 642.0,199.1 644.0,199.1 646.0,199.1 648.0,199.1 650.0,199.1 652.0,199.1 654.0,199.1 656.0,199.1 658.0,199.1 660.0,199.1 662.0,199.1 664.0,199.1 666.0,199.1 668.0,199.1 670.0,199.0 672.0,199.0 674.0,199.0 676.0,199.0 678.0,199.0 680.0,199.0 682.0,199.0 684.0,199.0 686.0,199.0 688.0,199.0 690.0,199.0 692.0,199.0 694.0,199.0 696.0,199.0 698.0,199.0 700.0,199.0 702.0,199.0 704.0,199.0 706.0,199.0 708.0,199.0" class="am-d__wire am-d__wire--req" stroke-width="1.8"/>
<text x="52.0" y="218" text-anchor="middle" class="am-d__x">0 min</text><text x="161.1" y="218" text-anchor="middle" class="am-d__x">10 min</text><text x="270.2" y="218" text-anchor="middle" class="am-d__x">20 min</text><text x="379.3" y="218" text-anchor="middle" class="am-d__x">30 min</text><text x="488.4" y="218" text-anchor="middle" class="am-d__x">40 min</text><text x="597.5" y="218" text-anchor="middle" class="am-d__x">50 min</text><text x="706.5" y="218" text-anchor="middle" class="am-d__x">60 min</text>
<text x="52" y="11" class="am-d__tag am-d__c--blue">clients connected</text>
<text x="708" y="11" text-anchor="end" class="am-d__tag am-d__c--green">memory used, of 15.6 GB</text>
</svg>
</div>

<div class="am-bench-stack-legend"><span><i class="am-bench-stack__seg--am"></i>API Maker</span><span><i class="am-bench-stack__seg--mongo"></i>MongoDB of API Maker</span><span><i class="am-bench-stack__seg--redis"></i>Redis</span><span><i class="am-bench-stack__seg--sandbox"></i>Sandboxes</span><span><i class="am-bench-stack__seg--os"></i>Linux : its sockets, Docker, the rest</span><span><i class="am-bench-stack__seg--free"></i>Available</span></div>

<div class="am-bench-mem"><span class="am-bench-mem__name">No client</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">at rest</span><div class="am-bench-stack" role="img" aria-label="No client : 964 MB of 15992 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:0.7%" title="API Maker : 117 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:0.8%" title="MongoDB of API Maker : 124 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.0%" title="Redis : 3 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:0.3%" title="Sandboxes : 55 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:4.2%" title="Linux : its sockets, Docker, the rest : 665 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">10,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="10,000 clients : 1,994 MB of 15992 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:1.1%" title="API Maker : 171 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:1.0%" title="MongoDB of API Maker : 162 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.1%" title="Redis : 14 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:5.6%" title="Sandboxes : 901 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:4.7%" title="Linux : its sockets, Docker, the rest : 747 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">100,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="100,000 clients : 2,721 MB of 15992 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:2.8%" title="API Maker : 452 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:1.5%" title="MongoDB of API Maker : 243 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.7%" title="Redis : 106 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:5.6%" title="Sandboxes : 900 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:6.4%" title="Linux : its sockets, Docker, the rest : 1,021 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">200,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="200,000 clients : 3,503 MB of 15992 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:4.8%" title="API Maker : 765 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:1.5%" title="MongoDB of API Maker : 239 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:1.3%" title="Redis : 211 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:5.6%" title="Sandboxes : 900 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:8.7%" title="Linux : its sockets, Docker, the rest : 1,387 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">400,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="400,000 clients : 5,096 MB of 15992 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:8.8%" title="API Maker : 1,413 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:1.5%" title="MongoDB of API Maker : 239 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:2.6%" title="Redis : 416 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:5.6%" title="Sandboxes : 900 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:13.3%" title="Linux : its sockets, Docker, the rest : 2,129 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">600,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="600,000 clients : 6,720 MB of 15992 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:12.9%" title="API Maker : 2,067 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:1.5%" title="MongoDB of API Maker : 239 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:4.1%" title="Redis : 650 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:5.6%" title="Sandboxes : 900 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:17.9%" title="Linux : its sockets, Docker, the rest : 2,864 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">800,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="800,000 clients : 8,167 MB of 15992 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:16.6%" title="API Maker : 2,660 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:1.5%" title="MongoDB of API Maker : 239 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:5.2%" title="Redis : 834 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:5.6%" title="Sandboxes : 900 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:22.1%" title="Linux : its sockets, Docker, the rest : 3,533 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">1,000,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="1,000,000 clients : 9,810 MB of 15992 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:21.0%" title="API Maker : 3,361 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:1.5%" title="MongoDB of API Maker : 239 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:6.4%" title="Redis : 1,025 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:5.6%" title="Sandboxes : 900 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:26.8%" title="Linux : its sockets, Docker, the rest : 4,284 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">1,200,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="1,200,000 clients : 11,403 MB of 15992 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:24.8%" title="API Maker : 3,970 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:1.5%" title="MongoDB of API Maker : 239 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:8.0%" title="Redis : 1,283 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:5.6%" title="Sandboxes : 900 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:31.3%" title="Linux : its sockets, Docker, the rest : 5,011 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">1,400,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="1,400,000 clients : 12,886 MB of 15992 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:28.5%" title="API Maker : 4,566 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:1.5%" title="MongoDB of API Maker : 239 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:9.2%" title="Redis : 1,467 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:5.6%" title="Sandboxes : 900 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:35.7%" title="Linux : its sockets, Docker, the rest : 5,714 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">1,600,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="1,600,000 clients : 13,924 MB of 15992 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:32.2%" title="API Maker : 5,143 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:1.1%" title="MongoDB of API Maker : 178 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:10.3%" title="Redis : 1,654 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:3.9%" title="Sandboxes : 625 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:39.5%" title="Linux : its sockets, Docker, the rest : 6,323 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">1,732,035 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="1,732,035 clients : 13,942 MB of 15992 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:32.4%" title="API Maker : 5,179 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:0.3%" title="MongoDB of API Maker : 52 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:10.2%" title="Redis : 1,633 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:2.1%" title="Sandboxes : 334 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:42.2%" title="Linux : its sockets, Docker, the rest : 6,743 MB"></span></div></div></div>

| Clients | API Maker | Redis | Kernel | MongoDB | Sandboxes | Server, used | Available | Swap | CPU busy |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| None (at rest) | 117 | 1 | 245 | 124 | 55 | **964** | 15,028 | 0 | 0.5 % |
| **10,000** | 171 | 12 | 375 | 162 | 901 | **1,994** | 13,998 | 0 | 0.6 % |
| **100,000** | 452 | 103 | 699 | 243 | 900 | **2,721** | 13,271 | 0 | 1.0 % |
| **200,000** | 765 | 204 | 1,146 | 239 | 900 | **3,503** | 12,490 | 0 | 2.4 % |
| **400,000** | 1,413 | 404 | 2,039 | 239 | 900 | **5,096** | 10,895 | 0 | 3.7 % |
| **600,000** | 2,067 | 625 | 2,928 | 239 | 900 | **6,720** | 9,272 | 0 | 6.8 % |
| **800,000** | 2,660 | 810 | 3,819 | 239 | 900 | **8,167** | 7,825 | 0 | 9.8 % |
| **1,000,000** | 3,361 | 995 | 4,711 | 239 | 900 | **9,810** | 6,182 | 0 | 12.6 % |
| **1,200,000** | 3,970 | 1,249 | 5,588 | 239 | 900 | **11,403** | 4,589 | 0 | 14.6 % |
| **1,400,000** | 4,566 | 1,430 | 6,429 | 239 | 900 | **12,886** | 3,106 | 0 | 13.7 % |
| **1,600,000** | 5,143 | 1,619 | 7,281 | 178 | 625 | **13,924** | 2,068 | 322 | 16.5 % |
| **1,732,035** | 5,179 | 1,736 | 7,839 | 52 | 334 | **13,942** | 2,050 | 1,525 | 21.8 % |

Memory in MB. API Maker is the resident memory of its process ; Redis is the memory of its data (`used_memory`) ; the kernel of Linux keeps every socket and every tracked connection in its slab ; a container is counted the way `docker stats` counts it. CPU busy is the whole server while the clients wait : the server pings every client once a minute, and each answers.

### Memory when the server is full { #memory-at-full }

With **1,732,035 clients** connected and waiting, of the 15,992 MB of the server :

| Part | At rest, no client | 1,732,035 clients | More |
|---|--:|--:|--:|
| **API Maker** (process) | 117 MB | **5,179 MB** | + 5,062 MB |
| Redis (container) | 3 MB | **1,633 MB** | + 1,630 MB |
| Linux kernel : sockets, tracked connections (slab) | 245 MB | **7,839 MB** | + 7,594 MB |
| MongoDB of API Maker (container) | 124 MB | **52 MB** | − 71 MB |
| Sandboxes (2 containers) | 55 MB | **334 MB** | + 279 MB |
| **Whole server**, used | 964 MB | **13,942 MB** | + 12,978 MB |
| Available | 15,028 MB | **2,050 MB** | |
| Swap used | 0 MB | **1,525 MB** | |
| Open files of API Maker | 28 | **1,732,075** | |
| Keys of Redis · channels it listens on | 13 · 5 | **3,464,086 · 1,732,040** | |

MongoDB and the sandboxes grew during the runs before this one (the inserts, the code of the events), not with the clients.

### What a client costs { #per-client }

Between 400,000 and 1,400,000 clients (6 levels), each client more cost the server **8.8 KB** :

| Where | Per client | What it is |
|---|--:|---|
| **API Maker** | **3.2 KB** | The client itself : its socket and the one task which reads it, its tokens and what they said, its subscription and the channel it is told on. |
| Linux kernel | 4.5 KB | The TCP socket, and the entry of the connection in the table of the firewall (Docker makes Linux track every connection). |
| Redis | 1.1 KB | The subscription : its key, its place in the list of its condition, and the channel API Maker listens on. |
| **In all** | **8.8 KB** | 118,886 clients per GB of memory. |

Measured over the levels at which nothing was in the swap. The memory the whole server had available went down by 8.0 KB per client : MongoDB, the sandboxes and the cache of files give some back while the clients take theirs.

## One more subscription, and a broadcast to everybody { #everyone }

With 200,000 clients connected, every client sent a second `REGISTER`, for an event without a condition (`announcements`), 8,000 of them a second : 200,000 were taken in 25.0 s. They waited 30 seconds with two subscriptions each, were told 3 broadcasts, one call of the emit event WS API each, and took the subscription back with `UNREGISTER`.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--amber">
        <span class="am-bench-kpi__label">One subscription more</span>
        <span class="am-bench-kpi__value">1.2<small>KB</small></span>
        <span class="am-bench-kpi__sub">per client : API Maker 0.5 KB · Redis 0.8 KB</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">A broadcast to 200k clients</span>
        <span class="am-bench-kpi__value">1.79<small>s</small></span>
        <span class="am-bench-kpi__sub">until the last client read it</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Half of them told after</span>
        <span class="am-bench-kpi__value">1,230<small>ms</small></span>
        <span class="am-bench-kpi__sub">the first after 698 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--purple">
        <span class="am-bench-kpi__label">Clients told / second</span>
        <span class="am-bench-kpi__value">111,544</span>
        <span class="am-bench-kpi__sub">one call, every client</span>
    </div>
</div>

| Broadcast | Clients told | The call answered after | The first client | Half of them | 99 % of them | The last one | Clients told a second |
|---|--:|--:|--:|--:|--:|--:|--:|
| 1 | 200,000 of 200,000 | 1.80 s | 698 ms | 1,230 ms | 1,777 ms | **1,793 ms** | 111,544 |
| 2 | 200,000 of 200,000 | 1.83 s | 667 ms | 1,238 ms | 1,792 ms | **1,828 ms** | 109,419 |
| 3 | 200,000 of 200,000 | 1.84 s | 698 ms | 1,252 ms | 1,822 ms | **1,837 ms** | 108,870 |

One call of the emit event WS API tells every client : API Maker asks Redis for the clients of the event, publishes the notification for each of them, and the server which holds a client sends it. The times are counted from the moment the call is written to the moment a client reads its notification.

| Memory, 200,000 clients | One subscription each | Two subscriptions each | A subscription more, per client |
|---|--:|--:|--:|
| API Maker | 765 MB | 855 MB | 0.5 KB |
| Redis (its data) | 204 MB | 349 MB | 0.8 KB |
| Keys of Redis · channels | 400,016 · 200,005 | 600,017 · 400,005 | |
| **Whole server**, less available | | | **1.2 KB** |

## New clients per second { #connect }

How many clients a second the server lets in : 100 clients at a time connect, are let in and leave, one after the other, for 60 seconds (after 5 seconds which are not counted). It is what a server faces when its clients all come back, after a deployment or a network cut. The times are counted from the start of the TCP connection.

### Connect : the token of the API user { #connect-1-token }

A client connects with `x-am-authorization` alone, is told `CONNECTED`, and leaves. API Maker checks the token of the API user and finds its groups : what every WebSocket client costs before it asks for anything.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">21,780</span>
        <span class="am-bench-kpi__sub">1,308,117 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">2.89<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 2.89 ms · TCP 0.25 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">5.26<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 18.6 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>7.0 vCPU</b> · MongoDB <b>0.0 vCPU</b> · whole server busy <b>92 %</b> · load generator busy <b>38 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Connect : the token of the API user · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>"
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, leave

┌─────────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬──────────┐
│ Stat        │ 2.5%    │ 50%     │ 97.5%   │ 99%     │ Avg     │ Stdev   │ Max      │
├─────────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼──────────┤
│ TCP connect │ 0.18 ms │ 0.25 ms │ 0.47 ms │ 0.61 ms │ 0.28 ms │ 0.22 ms │ 14.88 ms │
├─────────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼──────────┤
│ CONNECTED   │ 1.19 ms │ 2.89 ms │ 4.74 ms │ 5.26 ms │ 2.91 ms │ 0.91 ms │ 18.64 ms │
├─────────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼──────────┤
│ Left        │ 2.62 ms │ 4.49 ms │ 6.92 ms │ 7.52 ms │ 4.56 ms │ 1.14 ms │ 24.67 ms │
└─────────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴──────────┘
┌─────────────┬────────┬────────┬────────┬────────┬──────────┬────────┬────────┐
│ Stat        │ 1%     │ 2.5%   │ 50%    │ 97.5%  │ Avg      │ Stdev  │ Min    │
├─────────────┼────────┼────────┼────────┼────────┼──────────┼────────┼────────┤
│ Clients/Sec │ 20,954 │ 21,051 │ 21,733 │ 22,688 │ 21,802.0 │ 452.42 │ 20,954 │
└─────────────┴────────┴────────┴────────┴────────┴──────────┴────────┴────────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

1.31M clients let in in 60.06s, 0 refused or lost
```

</div>

### Connect : both tokens { #connect-2-tokens }

A client connects with `x-am-authorization` and `x-am-user-authorization`, is told `CONNECTED`, and leaves. Both tokens are checked : the one of the API user, and the one of a person, made by the DB token generator of the account.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">19,391</span>
        <span class="am-bench-kpi__sub">1,164,622 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">3.24<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 3.24 ms · TCP 0.26 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">5.98<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 18.1 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>7.0 vCPU</b> · MongoDB <b>0.0 vCPU</b> · whole server busy <b>92 %</b> · load generator busy <b>35 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Connect : both tokens · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, leave

┌─────────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬──────────┐
│ Stat        │ 2.5%    │ 50%     │ 97.5%   │ 99%     │ Avg     │ Stdev   │ Max      │
├─────────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼──────────┤
│ TCP connect │ 0.18 ms │ 0.26 ms │ 0.49 ms │ 0.69 ms │ 0.28 ms │ 0.21 ms │ 12.37 ms │
├─────────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼──────────┤
│ CONNECTED   │ 1.29 ms │ 3.24 ms │ 5.4 ms  │ 5.98 ms │ 3.26 ms │ 1.03 ms │ 18.11 ms │
├─────────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼──────────┤
│ Left        │ 2.91 ms │ 5.05 ms │ 7.81 ms │ 8.46 ms │ 5.13 ms │ 1.28 ms │ 20.78 ms │
└─────────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴──────────┘
┌─────────────┬────────┬────────┬────────┬────────┬──────────┬────────┬────────┐
│ Stat        │ 1%     │ 2.5%   │ 50%    │ 97.5%  │ Avg      │ Stdev  │ Min    │
├─────────────┼────────┼────────┼────────┼────────┼──────────┼────────┼────────┤
│ Clients/Sec │ 18,577 │ 18,669 │ 19,382 │ 20,074 │ 19,410.4 │ 399.06 │ 18,577 │
└─────────────┴────────┴────────┴────────┴────────┴──────────┴────────┴────────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

1.16M clients let in in 60.06s, 0 refused or lost
```

</div>

### Connect with both tokens and subscribe { #subscribe }

The whole of what an application does : connect with both tokens, `CONNECTED`, one `REGISTER` for a custom WebSocket event with a condition of its own (`recipientId` : its user id), the answer, then leave. API Maker checks the groups and the auth provider of the event, keeps the subscription in Redis and listens on its channel ; when the client leaves, all of it is taken back.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">10,093</span>
        <span class="am-bench-kpi__sub">606,180 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">8.85<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 2.26 ms · TCP 0.24 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">12.8<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 22.1 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>5.5 vCPU</b> · Redis <b>0.5 vCPU</b> · MongoDB <b>0.0 vCPU</b> · whole server busy <b>85 %</b> · load generator busy <b>21 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Connect with both tokens and subscribe · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>" --register 'order-updates'
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, REGISTER, leave

┌─────────────┬─────────┬─────────┬──────────┬──────────┬─────────┬─────────┬──────────┐
│ Stat        │ 2.5%    │ 50%     │ 97.5%    │ 99%      │ Avg     │ Stdev   │ Max      │
├─────────────┼─────────┼─────────┼──────────┼──────────┼─────────┼─────────┼──────────┤
│ TCP connect │ 0.18 ms │ 0.24 ms │ 0.43 ms  │ 0.55 ms  │ 0.26 ms │ 0.16 ms │ 11.2 ms  │
├─────────────┼─────────┼─────────┼──────────┼──────────┼─────────┼─────────┼──────────┤
│ CONNECTED   │ 0.72 ms │ 2.26 ms │ 4.52 ms  │ 5.03 ms  │ 2.34 ms │ 1.03 ms │ 15.46 ms │
├─────────────┼─────────┼─────────┼──────────┼──────────┼─────────┼─────────┼──────────┤
│ REGISTER    │ 5.66 ms │ 8.85 ms │ 12.02 ms │ 12.75 ms │ 8.84 ms │ 1.59 ms │ 22.1 ms  │
├─────────────┼─────────┼─────────┼──────────┼──────────┼─────────┼─────────┼──────────┤
│ Left        │ 6.69 ms │ 9.8 ms  │ 13.45 ms │ 14.25 ms │ 9.88 ms │ 1.71 ms │ 22.43 ms │
└─────────────┴─────────┴─────────┴──────────┴──────────┴─────────┴─────────┴──────────┘
┌─────────────┬───────┬───────┬────────┬────────┬──────────┬────────┬───────┐
│ Stat        │ 1%    │ 2.5%  │ 50%    │ 97.5%  │ Avg      │ Stdev  │ Min   │
├─────────────┼───────┼───────┼────────┼────────┼──────────┼────────┼───────┤
│ Clients/Sec │ 9,831 │ 9,845 │ 10,079 │ 10,385 │ 10,103.0 │ 132.36 │ 9,831 │
└─────────────┴───────┴───────┴────────┴────────┴──────────┴────────┴───────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

606k clients let in in 60.06s, 0 refused or lost
```

</div>

### Subscribe to an event with a can user connect code { #can-user-connect }

The same, on an event whose *can user connect code* decides who may subscribe : it reads the person of `x-am-user-authorization` from `g.req.auth`. The code ran in the server itself (lean code, QuickJS).

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">8,963</span>
        <span class="am-bench-kpi__sub">538,318 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">10.0<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 2.45 ms · TCP 0.24 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">14.5<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 29.3 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>5.8 vCPU</b> · Redis <b>0.5 vCPU</b> · whole server busy <b>87 %</b> · load generator busy <b>17 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Subscribe to an event with a can user connect code · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>" --register 'checked-token'
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, REGISTER, leave

┌─────────────┬─────────┬──────────┬──────────┬──────────┬──────────┬─────────┬──────────┐
│ Stat        │ 2.5%    │ 50%      │ 97.5%    │ 99%      │ Avg      │ Stdev   │ Max      │
├─────────────┼─────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ TCP connect │ 0.18 ms │ 0.24 ms  │ 0.42 ms  │ 0.52 ms  │ 0.26 ms  │ 0.16 ms │ 12.3 ms  │
├─────────────┼─────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ CONNECTED   │ 0.74 ms │ 2.45 ms  │ 4.87 ms  │ 5.39 ms  │ 2.53 ms  │ 1.11 ms │ 15.63 ms │
├─────────────┼─────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ REGISTER    │ 6.12 ms │ 10.04 ms │ 13.58 ms │ 14.46 ms │ 9.98 ms  │ 1.84 ms │ 29.31 ms │
├─────────────┼─────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ Left        │ 7.32 ms │ 11.09 ms │ 15.12 ms │ 16.06 ms │ 11.13 ms │ 1.95 ms │ 33.44 ms │
└─────────────┴─────────┴──────────┴──────────┴──────────┴──────────┴─────────┴──────────┘
┌─────────────┬───────┬───────┬───────┬───────┬─────────┬────────┬───────┐
│ Stat        │ 1%    │ 2.5%  │ 50%   │ 97.5% │ Avg     │ Stdev  │ Min   │
├─────────────┼───────┼───────┼───────┼───────┼─────────┼────────┼───────┤
│ Clients/Sec │ 8,456 │ 8,762 │ 8,969 │ 9,225 │ 8,972.0 │ 133.80 │ 8,456 │
└─────────────┴───────┴───────┴───────┴───────┴─────────┴────────┴───────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

538k clients let in in 60.06s, 0 refused or lost
```

</div>

### Subscribe : the code reads the database { #can-user-connect-database }

The same, with a can user connect code which also reads the person from the database (`g.sys.db.getAll` with a `find`) before it answers : one read of MongoDB for every subscription. The code ran in a sandbox of the account.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">3,919</span>
        <span class="am-bench-kpi__sub">235,367 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">23.7<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 3.11 ms · TCP 0.22 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">38.4<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 57.0 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.7 vCPU</b> · Redis <b>0.3 vCPU</b> · MongoDB <b>1.2 vCPU</b> · sandboxes <b>3.0 vCPU</b> · whole server busy <b>95 %</b> · load generator busy <b>7 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Subscribe : the code reads the database · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>" --register 'checked-database'
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, REGISTER, leave

┌─────────────┬──────────┬──────────┬──────────┬──────────┬──────────┬─────────┬──────────┐
│ Stat        │ 2.5%     │ 50%      │ 97.5%    │ 99%      │ Avg      │ Stdev   │ Max      │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ TCP connect │ 0.17 ms  │ 0.22 ms  │ 0.43 ms  │ 0.48 ms  │ 0.24 ms  │ 0.15 ms │ 9.89 ms  │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ CONNECTED   │ 1.05 ms  │ 3.11 ms  │ 7.47 ms  │ 8.56 ms  │ 3.41 ms  │ 1.67 ms │ 17.39 ms │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ REGISTER    │ 14.49 ms │ 23.74 ms │ 35.65 ms │ 38.4 ms  │ 24.05 ms │ 5.42 ms │ 56.99 ms │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ Left        │ 15.73 ms │ 25.17 ms │ 37.28 ms │ 39.97 ms │ 25.49 ms │ 5.51 ms │ 57.57 ms │
└─────────────┴──────────┴──────────┴──────────┴──────────┴──────────┴─────────┴──────────┘
┌─────────────┬───────┬───────┬───────┬───────┬─────────┬───────┬───────┐
│ Stat        │ 1%    │ 2.5%  │ 50%   │ 97.5% │ Avg     │ Stdev │ Min   │
├─────────────┼───────┼───────┼───────┼───────┼─────────┼───────┼───────┤
│ Clients/Sec │ 3,813 │ 3,815 │ 3,909 │ 4,043 │ 3,922.8 │ 67.84 │ 3,813 │
└─────────────┴───────┴───────┴───────┴───────┴─────────┴───────┴───────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

235k clients let in in 60.06s, 0 refused or lost
```

</div>

### Subscribe : the code reads the clock { #can-user-connect-sandbox }

The same, with a can user connect code which reads the time of the machine (`Date.now()`) : code which is not lean, so API Maker runs it in a sandbox of the account. The code ran in a sandbox of the account.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">7,543</span>
        <span class="am-bench-kpi__sub">453,034 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">12.0<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 2.20 ms · TCP 0.22 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">19.4<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 31.7 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>4.9 vCPU</b> · Redis <b>0.4 vCPU</b> · MongoDB <b>0.0 vCPU</b> · sandboxes <b>1.4 vCPU</b> · whole server busy <b>92 %</b> · load generator busy <b>16 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Subscribe : the code reads the clock · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>" --register 'checked-sandbox'
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, REGISTER, leave

┌─────────────┬─────────┬──────────┬──────────┬──────────┬──────────┬─────────┬──────────┐
│ Stat        │ 2.5%    │ 50%      │ 97.5%    │ 99%      │ Avg      │ Stdev   │ Max      │
├─────────────┼─────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ TCP connect │ 0.17 ms │ 0.22 ms  │ 0.36 ms  │ 0.42 ms  │ 0.24 ms  │ 0.11 ms │ 9.95 ms  │
├─────────────┼─────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ CONNECTED   │ 0.83 ms │ 2.2 ms   │ 4.54 ms  │ 5.1 ms   │ 2.32 ms  │ 0.98 ms │ 14.98 ms │
├─────────────┼─────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ REGISTER    │ 7.51 ms │ 11.99 ms │ 17.95 ms │ 19.39 ms │ 12.17 ms │ 2.63 ms │ 31.71 ms │
├─────────────┼─────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ Left        │ 8.57 ms │ 13.01 ms │ 19.17 ms │ 20.54 ms │ 13.23 ms │ 2.7 ms  │ 32.93 ms │
└─────────────┴─────────┴──────────┴──────────┴──────────┴──────────┴─────────┴──────────┘
┌─────────────┬───────┬───────┬───────┬───────┬─────────┬────────┬───────┐
│ Stat        │ 1%    │ 2.5%  │ 50%   │ 97.5% │ Avg     │ Stdev  │ Min   │
├─────────────┼───────┼───────┼───────┼───────┼─────────┼────────┼───────┤
│ Clients/Sec │ 7,328 │ 7,341 │ 7,556 │ 7,762 │ 7,550.6 │ 107.76 │ 7,328 │
└─────────────┴───────┴───────┴───────┴───────┴─────────┴────────┴───────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

453k clients let in in 60.06s, 0 refused or lost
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
| No code | – | **10,093** | 8.85 ms | 12.8 ms | – |
| Reads the person of the token | the server (QuickJS) | **8,963** | 10.0 ms | 14.5 ms | 11 % fewer |
| Reads the person from the database | a sandbox of the account | **3,919** | 23.7 ms | 38.4 ms | 61 % fewer |
| Reads the clock | a sandbox of the account | **7,543** | 12.0 ms | 19.4 ms | 25 % fewer |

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
            <span class="am-bench-kpi__sub">60,001 calls in 60 s, 10 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">983</span>
            <span class="am-bench-kpi__sub">60,011 received by 10,000 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">0.83<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 0.85 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">1.27<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 4.99 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.4 vCPU</b> · Redis <b>0.0 vCPU</b> · whole server busy <b>6 %</b> · load generator busy <b>3 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, 1,000 a second</span></div>

    ```text
    $ autocannon -c 10 -d 60 -R 1000 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    10 connections

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬──────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max  │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼──────┤
    │ Latency │ 0 ms │ 0 ms │ 1 ms  │ 1 ms │ 0.42 ms │ 0.51 ms │ 5 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴──────┘
    ┌───────────┬────────┬────────┬────────┬────────┬──────────┬───────┬────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%    │ 97.5%  │ Avg      │ Stdev │ Min    │
    ├───────────┼────────┼────────┼────────┼────────┼──────────┼───────┼────────┤
    │ Req/Sec   │ 993    │ 994    │ 1,000  │ 1,006  │ 1,000.02 │ 2.34  │ 993    │
    ├───────────┼────────┼────────┼────────┼────────┼──────────┼───────┼────────┤
    │ Bytes/Sec │ 355 kB │ 355 kB │ 357 kB │ 359 kB │ 357 kB   │ 822 B │ 355 kB │
    └───────────┴────────┴────────┴────────┴────────┴──────────┴───────┴────────┘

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
    │ 50         │ 0            │
    ├────────────┼──────────────┤
    │ 75         │ 1            │
    ├────────────┼──────────────┤
    │ 90         │ 1            │
    ├────────────┼──────────────┤
    │ 97.5       │ 1            │
    ├────────────┼──────────────┤
    │ 99         │ 1            │
    ├────────────┼──────────────┤
    │ 99.9       │ 2            │
    ├────────────┼──────────────┤
    │ 99.99      │ 5            │
    ├────────────┼──────────────┤
    │ 99.999     │ 5            │
    └────────────┴──────────────┘

    61k requests in 60.03s, 21.4 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    10,000 clients subscribed, 64.04s

    ┌──────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┐
    │ Stat     │ 2.5%    │ 50%     │ 97.5%   │ 99%     │ Avg     │ Stdev   │ Max     │
    ├──────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Delivery │ 0.68 ms │ 0.83 ms │ 1.13 ms │ 1.27 ms │ 0.85 ms │ 0.13 ms │ 4.99 ms │
    └──────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┘
    ┌───────────┬────┬──────┬───────┬───────┬───────┬────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%   │ 97.5% │ Avg   │ Stdev  │ Min │
    ├───────────┼────┼──────┼───────┼───────┼───────┼────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 1,000 │ 1,000 │ 951.8 │ 213.80 │ 0   │
    └───────────┴────┴──────┴───────┴───────┴───────┴────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    60k notifications received in 64.04s (60,011 of 60,001 expected), 10.7 MB read
    ```

    </div>

=== "As many as the server takes"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second</span>
            <span class="am-bench-kpi__value">21,252</span>
            <span class="am-bench-kpi__sub">1,275,084 calls in 60 s, 100 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">21,001</span>
            <span class="am-bench-kpi__sub">1,275,184 received by 10,000 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">4.50<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 4.53 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">6.80<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 15.5 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>6.5 vCPU</b> · Redis <b>0.3 vCPU</b> · whole server busy <b>91 %</b> · load generator busy <b>24 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, as many as the server takes</span></div>

    ```text
    $ autocannon -c 100 -d 60 -w 10 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    100 connections
    10 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼───────┤
    │ Latency │ 3 ms │ 4 ms │ 6 ms  │ 6 ms │ 4.18 ms │ 0.91 ms │ 16 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴───────┘
    ┌───────────┬────────┬─────────┬─────────┬────────┬───────────┬────────┬────────┐
    │ Stat      │ 1%     │ 2.5%    │ 50%     │ 97.5%  │ Avg       │ Stdev  │ Min    │
    ├───────────┼────────┼─────────┼─────────┼────────┼───────────┼────────┼────────┤
    │ Req/Sec   │ 19,903 │ 20,511  │ 21,247  │ 21,855 │ 21,252.27 │ 296.68 │ 19,890 │
    ├───────────┼────────┼─────────┼─────────┼────────┼───────────┼────────┼────────┤
    │ Bytes/Sec │ 7.1 MB │ 7.32 MB │ 7.59 MB │ 7.8 MB │ 7.59 MB   │ 106 kB │ 7.1 MB │
    └───────────┴────────┴─────────┴─────────┴────────┴───────────┴────────┴────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 600

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 2            │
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
    │ 90         │ 5            │
    ├────────────┼──────────────┤
    │ 97.5       │ 6            │
    ├────────────┼──────────────┤
    │ 99         │ 6            │
    ├────────────┼──────────────┤
    │ 99.9       │ 8            │
    ├────────────┼──────────────┤
    │ 99.99      │ 10           │
    ├────────────┼──────────────┤
    │ 99.999     │ 13           │
    └────────────┴──────────────┘

    1275k requests in 60.01s, 455 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    10,000 clients subscribed, 63.72s

    ┌──────────┬─────────┬────────┬─────────┬────────┬─────────┬─────────┬──────────┐
    │ Stat     │ 2.5%    │ 50%    │ 97.5%   │ 99%    │ Avg     │ Stdev   │ Max      │
    ├──────────┼─────────┼────────┼─────────┼────────┼─────────┼─────────┼──────────┤
    │ Delivery │ 2.98 ms │ 4.5 ms │ 6.32 ms │ 6.8 ms │ 4.53 ms │ 0.85 ms │ 15.47 ms │
    └──────────┴─────────┴────────┴─────────┴────────┴─────────┴─────────┴──────────┘
    ┌───────────┬────┬──────┬────────┬────────┬──────────┬─────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%    │ 97.5%  │ Avg      │ Stdev   │ Min │
    ├───────────┼────┼──────┼────────┼────────┼──────────┼─────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 21,244 │ 21,802 │ 20,386.6 │ 3954.42 │ 0   │
    └───────────┴────┴──────┴────────┴────────┴──────────┴─────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    1.28M notifications received in 63.72s (1,275,184 of 1,275,084 expected), 228.4 MB read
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
            <span class="am-bench-kpi__value">6.53<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 7.08 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">14.0<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 29.9 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.1 vCPU</b> · whole server busy <b>2 %</b> · load generator busy <b>3 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A broadcast to 1,000 clients, 5 a second</span></div>

    ```text
    $ autocannon -c 1 -d 60 -R 5 -l -m POST -b '{"name":"announcements","eventData":{"t":<now>,"type":"announcement","text":"Hello from API Maker"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    1 connections

    ┌─────────┬──────┬──────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 1 ms │ 6 ms │ 13 ms │ 14 ms │ 6.58 ms │ 3.64 ms │ 17 ms │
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
    │ 25         │ 3            │
    ├────────────┼──────────────┤
    │ 50         │ 6            │
    ├────────────┼──────────────┤
    │ 75         │ 9            │
    ├────────────┼──────────────┤
    │ 90         │ 12           │
    ├────────────┼──────────────┤
    │ 97.5       │ 13           │
    ├────────────┼──────────────┤
    │ 99         │ 14           │
    ├────────────┼──────────────┤
    │ 99.9       │ 16           │
    ├────────────┼──────────────┤
    │ 99.99      │ 17           │
    ├────────────┼──────────────┤
    │ 99.999     │ 17           │
    └────────────┴──────────────┘

    305 requests in 60.04s, 108 kB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    1,000 clients subscribed, 64.05s

    ┌──────────┬────────┬─────────┬──────────┬──────────┬─────────┬─────────┬──────────┐
    │ Stat     │ 2.5%   │ 50%     │ 97.5%    │ 99%      │ Avg     │ Stdev   │ Max      │
    ├──────────┼────────┼─────────┼──────────┼──────────┼─────────┼─────────┼──────────┤
    │ Delivery │ 3.5 ms │ 6.53 ms │ 12.94 ms │ 13.98 ms │ 7.08 ms │ 2.61 ms │ 29.95 ms │
    └──────────┴────────┴─────────┴──────────┴──────────┴─────────┴─────────┴──────────┘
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
            <span class="am-bench-kpi__value">209</span>
            <span class="am-bench-kpi__sub">12,537 calls in 60 s, 10 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">206,570</span>
            <span class="am-bench-kpi__sub">12,545,000 received by 1,000 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">38.9<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 39.0 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">60.3<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 92.2 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>6.3 vCPU</b> · Redis <b>0.3 vCPU</b> · whole server busy <b>87 %</b> · load generator busy <b>29 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A broadcast to 1,000 clients, as many as the server takes</span></div>

    ```text
    $ autocannon -c 10 -d 60 -w 10 -l -m POST -b '{"name":"announcements","eventData":{"t":<now>,"type":"announcement","text":"Hello from API Maker"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    10 connections
    10 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 31 ms │ 47 ms │ 63 ms │ 67 ms │ 47.27 ms │ 7.76 ms │ 92 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Req/Sec   │ 194     │ 196     │ 207     │ 224     │ 208.95  │ 9.92    │ 194     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Bytes/Sec │ 69.9 kB │ 70.6 kB │ 74.6 kB │ 80.7 kB │ 75.2 kB │ 3.57 kB │ 69.8 kB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 600

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 14           │
    ├────────────┼──────────────┤
    │ 0.01       │ 14           │
    ├────────────┼──────────────┤
    │ 0.1        │ 22           │
    ├────────────┼──────────────┤
    │ 1          │ 28           │
    ├────────────┼──────────────┤
    │ 2.5        │ 31           │
    ├────────────┼──────────────┤
    │ 10         │ 38           │
    ├────────────┼──────────────┤
    │ 25         │ 43           │
    ├────────────┼──────────────┤
    │ 50         │ 47           │
    ├────────────┼──────────────┤
    │ 75         │ 52           │
    ├────────────┼──────────────┤
    │ 90         │ 57           │
    ├────────────┼──────────────┤
    │ 97.5       │ 63           │
    ├────────────┼──────────────┤
    │ 99         │ 67           │
    ├────────────┼──────────────┤
    │ 99.9       │ 75           │
    ├────────────┼──────────────┤
    │ 99.99      │ 85           │
    ├────────────┼──────────────┤
    │ 99.999     │ 92           │
    └────────────┴──────────────┘

    13k requests in 60.01s, 4.51 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    1,000 clients subscribed, 63.73s

    ┌──────────┬──────────┬──────────┬──────────┬──────────┬──────────┬────────┬──────────┐
    │ Stat     │ 2.5%     │ 50%      │ 97.5%    │ 99%      │ Avg      │ Stdev  │ Max      │
    ├──────────┼──────────┼──────────┼──────────┼──────────┼──────────┼────────┼──────────┤
    │ Delivery │ 22.11 ms │ 38.94 ms │ 56.22 ms │ 60.32 ms │ 38.98 ms │ 8.4 ms │ 92.16 ms │
    └──────────┴──────────┴──────────┴──────────┴──────────┴──────────┴────────┴──────────┘
    ┌───────────┬────┬──────┬─────────┬─────────┬───────────┬──────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%     │ 97.5%   │ Avg       │ Stdev    │ Min │
    ├───────────┼────┼──────┼─────────┼─────────┼───────────┼──────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 206,810 │ 242,904 │ 201,118.4 │ 38561.08 │ 0   │
    └───────────┴────┴──────┴─────────┴─────────┴───────────┴──────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    12.54M notifications received in 63.73s (12,545,000 of 12,537,000 expected), 1924.8 MB read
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
            <span class="am-bench-kpi__value">12.9<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 12.8 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">19.8<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 23.6 ms</span>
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
    │ Latency │ 1 ms │ 4 ms │ 9 ms  │ 10 ms │ 4.17 ms │ 2.46 ms │ 16 ms │
    └─────────┴──────┴──────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬───────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼───────┼─────────┤
    │ Req/Sec   │ 50      │ 50      │ 50      │ 50      │ 50      │ 0     │ 50      │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼───────┼─────────┤
    │ Bytes/Sec │ 30.3 kB │ 30.3 kB │ 30.3 kB │ 30.3 kB │ 30.2 kB │ 0 B   │ 30.2 kB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴───────┴─────────┘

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
    │ 75         │ 6            │
    ├────────────┼──────────────┤
    │ 90         │ 8            │
    ├────────────┼──────────────┤
    │ 97.5       │ 9            │
    ├────────────┼──────────────┤
    │ 99         │ 10           │
    ├────────────┼──────────────┤
    │ 99.9       │ 13           │
    ├────────────┼──────────────┤
    │ 99.99      │ 15           │
    ├────────────┼──────────────┤
    │ 99.999     │ 16           │
    └────────────┴──────────────┘

    3k requests in 60.04s, 1.81 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    100 clients subscribed, 64.05s

    ┌──────────┬─────────┬──────────┬─────────┬──────────┬──────────┬────────┬──────────┐
    │ Stat     │ 2.5%    │ 50%      │ 97.5%   │ 99%      │ Avg      │ Stdev  │ Max      │
    ├──────────┼─────────┼──────────┼─────────┼──────────┼──────────┼────────┼──────────┤
    │ Delivery │ 6.44 ms │ 12.86 ms │ 18.8 ms │ 19.84 ms │ 12.77 ms │ 3.1 ms │ 23.65 ms │
    └──────────┴─────────┴──────────┴─────────┴──────────┴──────────┴────────┴──────────┘
    ┌───────────┬────┬──────┬───────┬───────┬─────────┬─────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%   │ 97.5% │ Avg     │ Stdev   │ Min │
    ├───────────┼────┼──────┼───────┼───────┼─────────┼─────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 5,000 │ 5,000 │ 4,774.2 │ 1006.74 │ 0   │
    └───────────┴────┴──────┴───────┴───────┴─────────┴─────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    301k notifications received in 64.05s (301,000 of 300,000 expected), 94.4 MB read
    ```

    </div>

=== "As many as the server takes"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second</span>
            <span class="am-bench-kpi__value">1,350</span>
            <span class="am-bench-kpi__sub">81,024 calls in 60 s, 100 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">132,499</span>
            <span class="am-bench-kpi__sub">8,112,100 received by 100 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">257<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 256 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">299<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 339 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>5.2 vCPU</b> · Redis <b>0.2 vCPU</b> · MongoDB <b>1.1 vCPU</b> · whole server busy <b>88 %</b> · load generator busy <b>20 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · Inserts told to 100 clients, as many as the server takes</span></div>

    ```text
    $ autocannon -c 100 -d 60 -w 10 -l -m POST -b '{"customer_id":1,"first_name":"BENCH","last_name":"INSERT","phone":<now>,"last_update":"2006-02-15T04:34:00.330Z","pincode":111111,"shipping_id":2,"dob":"2022-10-30T03:25:03.000Z","country":"India"}' -H "content-type: application/json" "http://<server>:38246/api/schema/bench/mongodb/am_bench/inserts_public/save-single-or-multiple"
    Running 60s test @ http://<server>:38246/api/schema/bench/mongodb/am_bench/inserts_public/save-single-or-multiple
    100 connections
    10 workers

    ┌─────────┬───────┬───────┬───────┬────────┬──────────┬──────────┬────────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%    │ Avg      │ Stdev    │ Max    │
    ├─────────┼───────┼───────┼───────┼────────┼──────────┼──────────┼────────┤
    │ Latency │ 52 ms │ 73 ms │ 97 ms │ 103 ms │ 73.47 ms │ 11.58 ms │ 148 ms │
    └─────────┴───────┴───────┴───────┴────────┴──────────┴──────────┴────────┘
    ┌───────────┬────────┬────────┬────────┬────────┬─────────┬─────────┬────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%    │ 97.5%  │ Avg     │ Stdev   │ Min    │
    ├───────────┼────────┼────────┼────────┼────────┼─────────┼─────────┼────────┤
    │ Req/Sec   │ 1,303  │ 1,303  │ 1,344  │ 1,545  │ 1,350.4 │ 42.45   │ 1,303  │
    ├───────────┼────────┼────────┼────────┼────────┼─────────┼─────────┼────────┤
    │ Bytes/Sec │ 788 kB │ 788 kB │ 813 kB │ 935 kB │ 817 kB  │ 25.7 kB │ 788 kB │
    └───────────┴────────┴────────┴────────┴────────┴─────────┴─────────┴────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 600

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 4            │
    ├────────────┼──────────────┤
    │ 0.01       │ 6            │
    ├────────────┼──────────────┤
    │ 0.1        │ 17           │
    ├────────────┼──────────────┤
    │ 1          │ 45           │
    ├────────────┼──────────────┤
    │ 2.5        │ 52           │
    ├────────────┼──────────────┤
    │ 10         │ 60           │
    ├────────────┼──────────────┤
    │ 25         │ 66           │
    ├────────────┼──────────────┤
    │ 50         │ 73           │
    ├────────────┼──────────────┤
    │ 75         │ 80           │
    ├────────────┼──────────────┤
    │ 90         │ 88           │
    ├────────────┼──────────────┤
    │ 97.5       │ 97           │
    ├────────────┼──────────────┤
    │ 99         │ 103          │
    ├────────────┼──────────────┤
    │ 99.9       │ 118          │
    ├────────────┼──────────────┤
    │ 99.99      │ 131          │
    ├────────────┼──────────────┤
    │ 99.999     │ 148          │
    └────────────┴──────────────┘

    81k requests in 60.02s, 49 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    100 clients subscribed, 64.23s

    ┌──────────┬───────────┬───────────┬───────────┬───────────┬───────────┬──────────┬───────────┐
    │ Stat     │ 2.5%      │ 50%       │ 97.5%     │ 99%       │ Avg       │ Stdev    │ Max       │
    ├──────────┼───────────┼───────────┼───────────┼───────────┼───────────┼──────────┼───────────┤
    │ Delivery │ 219.78 ms │ 257.15 ms │ 291.58 ms │ 298.75 ms │ 256.47 ms │ 20.55 ms │ 338.94 ms │
    └──────────┴───────────┴───────────┴───────────┴───────────┴───────────┴──────────┴───────────┘
    ┌───────────┬────┬──────┬─────────┬─────────┬───────────┬──────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%     │ 97.5%   │ Avg       │ Stdev    │ Min │
    ├───────────┼────┼──────┼─────────┼─────────┼───────────┼──────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 134,114 │ 139,317 │ 129,375.4 │ 25107.08 │ 0   │
    └───────────┴────┴──────┴─────────┴─────────┴───────────┴──────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    8.11M notifications received in 64.23s (8,112,100 of 8,102,400 expected), 2544.4 MB read
    ```

    </div>


## With every client connected { #full }

The same runs once more, with 1,732,035 clients connected and waiting : what a server which is full of WebSocket clients still does.

| | No client, or 10,000 | 1,732,035 clients connected |
|---|--:|--:|
| A notification for one person, 1,000 a second : delivery p50 | 0.83 ms | **0.87 ms** |
| … p99 | 1.27 ms | **1.47 ms** |
| A notification for one person, as many as the server takes | 21,001 / s | **15,938 / s** |
| Get all with both tokens, 100 connections (autocannon) | 9,672 req/s | **7,305 req/s** |
| … latency p50 / p99 | 10 ms / 19 ms | **10 ms / 92 ms** |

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
            <span class="am-bench-kpi__sub">60,010 received by 1,732,035 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">0.87<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 0.90 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">1.47<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 10.7 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.7 vCPU</b> · Redis <b>0.0 vCPU</b> · whole server busy <b>23 %</b> · load generator busy <b>10 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, 1,000 a second, every client connected</span></div>

    ```text
    $ autocannon -c 10 -d 60 -R 1000 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    10 connections

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼───────┤
    │ Latency │ 0 ms │ 1 ms │ 1 ms  │ 1 ms │ 0.55 ms │ 0.57 ms │ 10 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴───────┘
    ┌───────────┬────────┬────────┬────────┬────────┬────────┬───────┬────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%    │ 97.5%  │ Avg    │ Stdev │ Min    │
    ├───────────┼────────┼────────┼────────┼────────┼────────┼───────┼────────┤
    │ Req/Sec   │ 996    │ 998    │ 1,000  │ 1,003  │ 1,000  │ 0.9   │ 996    │
    ├───────────┼────────┼────────┼────────┼────────┼────────┼───────┼────────┤
    │ Bytes/Sec │ 356 kB │ 356 kB │ 357 kB │ 358 kB │ 357 kB │ 331 B │ 356 kB │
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
    │ 90         │ 1            │
    ├────────────┼──────────────┤
    │ 97.5       │ 1            │
    ├────────────┼──────────────┤
    │ 99         │ 1            │
    ├────────────┼──────────────┤
    │ 99.9       │ 5            │
    ├────────────┼──────────────┤
    │ 99.99      │ 10           │
    ├────────────┼──────────────┤
    │ 99.999     │ 10           │
    └────────────┴──────────────┘

    61k requests in 60.02s, 21.4 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    1,732,035 clients subscribed, 64.03s

    ┌──────────┬────────┬─────────┬─────────┬─────────┬────────┬─────────┬──────────┐
    │ Stat     │ 2.5%   │ 50%     │ 97.5%   │ 99%     │ Avg    │ Stdev   │ Max      │
    ├──────────┼────────┼─────────┼─────────┼─────────┼────────┼─────────┼──────────┤
    │ Delivery │ 0.7 ms │ 0.87 ms │ 1.28 ms │ 1.47 ms │ 0.9 ms │ 0.21 ms │ 10.72 ms │
    └──────────┴────────┴─────────┴─────────┴─────────┴────────┴─────────┴──────────┘
    ┌───────────┬────┬──────┬───────┬───────┬───────┬────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%   │ 97.5% │ Avg   │ Stdev  │ Min │
    ├───────────┼────┼──────┼───────┼───────┼───────┼────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 1,000 │ 1,000 │ 951.8 │ 213.87 │ 0   │
    └───────────┴────┴──────┴───────┴───────┴───────┴────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    60k notifications received in 64.03s (60,010 of 60,000 expected), 10.8 MB read
    ```

    </div>

=== "Notification, as many as the server takes"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second</span>
            <span class="am-bench-kpi__value">16,124</span>
            <span class="am-bench-kpi__sub">967,389 calls in 60 s, 100 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">15,938</span>
            <span class="am-bench-kpi__sub">967,489 received by 1,732,035 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">4.78<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 6.02 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">50.5<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 209 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>6.6 vCPU</b> · Redis <b>0.3 vCPU</b> · MongoDB <b>0.0 vCPU</b> · whole server busy <b>92 %</b> · load generator busy <b>34 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, as many as the server takes, every client connected</span></div>

    ```text
    $ autocannon -c 100 -d 60 -w 10 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    100 connections
    10 workers

    ┌─────────┬──────┬──────┬───────┬───────┬─────────┬──────────┬────────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg     │ Stdev    │ Max    │
    ├─────────┼──────┼──────┼───────┼───────┼─────────┼──────────┼────────┤
    │ Latency │ 3 ms │ 4 ms │ 8 ms  │ 50 ms │ 5.67 ms │ 10.29 ms │ 208 ms │
    └─────────┴──────┴──────┴───────┴───────┴─────────┴──────────┴────────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Req/Sec   │ 15,231  │ 15,391  │ 16,167  │ 16,703  │ 16,123.74 │ 306.25 │ 15,231  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Bytes/Sec │ 5.44 MB │ 5.49 MB │ 5.77 MB │ 5.96 MB │ 5.76 MB   │ 109 kB │ 5.44 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴───────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 600

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 2            │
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
    │ 97.5       │ 8            │
    ├────────────┼──────────────┤
    │ 99         │ 50           │
    ├────────────┼──────────────┤
    │ 99.9       │ 150          │
    ├────────────┼──────────────┤
    │ 99.99      │ 189          │
    ├────────────┼──────────────┤
    │ 99.999     │ 207          │
    └────────────┴──────────────┘

    967k requests in 60.01s, 345 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    1,732,035 clients subscribed, 63.71s

    ┌──────────┬─────────┬─────────┬─────────┬──────────┬─────────┬──────────┬───────────┐
    │ Stat     │ 2.5%    │ 50%     │ 97.5%   │ 99%      │ Avg     │ Stdev    │ Max       │
    ├──────────┼─────────┼─────────┼─────────┼──────────┼─────────┼──────────┼───────────┤
    │ Delivery │ 3.14 ms │ 4.78 ms │ 7.91 ms │ 50.53 ms │ 6.02 ms │ 10.27 ms │ 208.64 ms │
    └──────────┴─────────┴─────────┴─────────┴──────────┴─────────┴──────────┴───────────┘
    ┌───────────┬────┬──────┬────────┬────────┬──────────┬─────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%    │ 97.5%  │ Avg      │ Stdev   │ Min │
    ├───────────┼────┼──────┼────────┼────────┼──────────┼─────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 16,180 │ 16,626 │ 15,520.3 │ 2928.12 │ 0   │
    └───────────┴────┴──────┴────────┴────────┴──────────┴─────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    967k notifications received in 63.71s (967,489 of 967,389 expected), 175.4 MB read
    ```

    </div>

=== "Get all with both tokens"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">7,305</span>
            <span class="am-bench-kpi__sub">438,273 requests in 60 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">10<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 13.19 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">92<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 289 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>4.9 vCPU</b> · Redis <b>0.1 vCPU</b> · MongoDB <b>1.9 vCPU</b> · whole server busy <b>96 %</b> · load generator busy <b>23 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · get all with both tokens · 1,732,035 WebSocket clients connected</span></div>

    ```text
    $ autocannon -c 100 -d 60 -w 10 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://<server>:38246/api/schema/bench/mongodb/am_bench/customers"
    Running 60s test @ http://<server>:38246/api/schema/bench/mongodb/am_bench/customers
    100 connections
    10 workers

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬──────────┬────────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev    │ Max    │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼──────────┼────────┤
    │ Latency │ 5 ms │ 10 ms │ 43 ms │ 92 ms │ 13.19 ms │ 15.85 ms │ 289 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴──────────┴────────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 6,475   │ 6,631   │ 7,351   │ 7,555   │ 7,305.07 │ 218.23 │ 6,473   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 17.7 MB │ 18.1 MB │ 20.1 MB │ 20.7 MB │ 20 MB    │ 596 kB │ 17.7 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 600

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
    │ 25         │ 8            │
    ├────────────┼──────────────┤
    │ 50         │ 10           │
    ├────────────┼──────────────┤
    │ 75         │ 13           │
    ├────────────┼──────────────┤
    │ 90         │ 17           │
    ├────────────┼──────────────┤
    │ 97.5       │ 43           │
    ├────────────┼──────────────┤
    │ 99         │ 92           │
    ├────────────┼──────────────┤
    │ 99.9       │ 198          │
    ├────────────┼──────────────┤
    │ 99.99      │ 236          │
    ├────────────┼──────────────┤
    │ 99.999     │ 273          │
    └────────────┴──────────────┘

    438k requests in 60.02s, 1.2 GB read
    ```

    </div>


## Questions

### How many WebSocket connections can API Maker hold on 8 dedicated vCPUs and 16 GB ?

1,732,035 clients were connected at the same time on this server, each with both tokens and a subscription of its own, with MongoDB, Redis and two sandboxes on the same machine. Memory is what ends first : a client costs about 8.8 KB of the server in all.

### How much memory does a WebSocket client cost ?

About 8.8 KB : 3.2 KB in the API Maker process, 4.5 KB in the Linux kernel (its socket) and 1.1 KB in Redis (its subscription). Measured between 400,000 and 1,400,000 clients which wait, each connected with both tokens and one subscription.

### How many clients can connect each second ?

10,093 clients a second connected with both tokens, subscribed and left, 100 at a time ; 19,391 a second without a subscription. With a can user connect code on the event : 8,963 a second.

### How fast does a notification reach a client ?

At 1,000 notifications a second, each for one person among 10,000 : 0.83 ms from the HTTP call to the client (p50), 1.27 ms for 99 % of them. With as many calls as the server takes : 21,001 notifications a second.

### Do connected WebSocket clients slow the APIs down ?

Get all with both tokens answered 9,672 requests a second with no WebSocket client, and 7,305 with 1,732,035 clients connected and waiting. A client which waits costs memory ; its CPU is a ping a minute.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "How many WebSocket connections can API Maker hold on 8 dedicated vCPUs and 16 GB ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "1,732,035 clients were connected at the same time on this server, each with both tokens and a subscription of its own, with MongoDB, Redis and two sandboxes on the same machine. Memory is what ends first : a client costs about 8.8 KB of the server in all."
      }
    },
    {
      "@type": "Question",
      "name": "How much memory does a WebSocket client cost ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "About 8.8 KB : 3.2 KB in the API Maker process, 4.5 KB in the Linux kernel (its socket) and 1.1 KB in Redis (its subscription). Measured between 400,000 and 1,400,000 clients which wait, each connected with both tokens and one subscription."
      }
    },
    {
      "@type": "Question",
      "name": "How many clients can connect each second ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "10,093 clients a second connected with both tokens, subscribed and left, 100 at a time ; 19,391 a second without a subscription. With a can user connect code on the event : 8,963 a second."
      }
    },
    {
      "@type": "Question",
      "name": "How fast does a notification reach a client ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "At 1,000 notifications a second, each for one person among 10,000 : 0.83 ms from the HTTP call to the client (p50), 1.27 ms for 99 % of them. With as many calls as the server takes : 21,001 notifications a second."
      }
    },
    {
      "@type": "Question",
      "name": "Do connected WebSocket clients slow the APIs down ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Get all with both tokens answered 9,672 requests a second with no WebSocket client, and 7,305 with 1,732,035 clients connected and waiting. A client which waits costs memory ; its CPU is a ping a minute."
      }
    }
  ]
}
</script>
