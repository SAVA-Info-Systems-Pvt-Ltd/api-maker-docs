---
title: "API Maker WebSocket benchmark : 4 vCPU, 8 GB RAM (Linode shared CPU)"
description: "API Maker WebSockets on 4 shared vCPUs, 8 GB (Linode) : 801,972 clients connected at once, 9 KB each, 7,009 new clients a second, with memory and outputs."
keywords: API Maker WebSocket benchmark, WebSocket connections, concurrent connections, 4 vCPU, 8 GB RAM, Linode shared CPU, memory per connection, notifications per second, can user connect code, emitEventWS, autocannon, real-time, Rust WebSocket server
---

<nav class="am-bench-switch" aria-label="WebSocket benchmark servers"><div class="am-bench-switch__row am-bench-switch__row--shared"><span class="am-bench-switch__group">Shared CPU</span><div class="am-bench-switch__items"><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html">1 vCPU<small>1 GB · 26k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html">2 vCPU<small>4 GB · 338k clients</small></a><a class="am-bench-switch__item is-current" href="/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html" aria-current="page">4 vCPU<small>8 GB · 802k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html">8 vCPU<small>32 GB · 3.66M clients</small></a></div></div><div class="am-bench-switch__row am-bench-switch__row--dedicated"><span class="am-bench-switch__group">Dedicated CPU</span><div class="am-bench-switch__items"><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html">2 vCPU<small>4 GB · 338k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html">4 vCPU<small>8 GB · 796k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html">8 vCPU<small>16 GB · 1.73M clients</small></a></div></div><div class="am-bench-switch__row am-bench-switch__row--compare"><span class="am-bench-switch__group">Compare</span><div class="am-bench-switch__items"><a class="am-bench-switch__item am-bench-switch__item--all" href="/v4/docs/benchmarks/websockets/index.html">WebSockets<small>the answers</small></a><a class="am-bench-switch__item am-bench-switch__item--all" href="/v4/docs/benchmarks/websockets/summary.html">All results<small>every server side by side</small></a><a class="am-bench-switch__item am-bench-switch__item--all" href="/v4/docs/benchmarks/websockets/scaling.html">Scale to N users<small>one server or many</small></a></div></div></nav>

<div class="am-hero am-bench-hero">
    <div class="am-hero__eyebrow"><i></i> WebSocket benchmark · Linode (Akamai Cloud) · Shared CPU · 14 October 2026</div>
    <h1 class="am-hero__title">4 vCPU, 8 GB RAM : <span>801,972 WebSocket clients</span> connected at once.</h1>
    <p class="am-hero__lead">API Maker 4.0.0 on a Linode 8 GB (g6-standard-4) : 4 shared vCPUs and 8 GB of RAM at $48 a month, its MongoDB and Redis on the same machine. A second server opened WebSocket clients, each with both tokens and a subscription of its own, until the memory of the server was full, while autocannon made the calls which notify them : every run 60 seconds, the memory and CPU of every part sampled each second.</p>
    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Clients connected</span>
            <span class="am-bench-kpi__value">801,972</span>
            <span class="am-bench-kpi__sub">the memory was full : 1,005 MB left</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Memory per client</span>
            <span class="am-bench-kpi__value">8.7<small>KB</small></span>
            <span class="am-bench-kpi__sub">API Maker 3.3 · kernel 4.4 · Redis 1.1</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">New clients / second</span>
            <span class="am-bench-kpi__value">7,009</span>
            <span class="am-bench-kpi__sub">both tokens and a subscription · 12,826 without one</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Notification delivered in</span>
            <span class="am-bench-kpi__value">1.06<small>ms</small></span>
            <span class="am-bench-kpi__sub">p50 at 1,000 a second · p99 2.03 ms</span>
        </div>
    </div>
</div>

## The server

<div class="am-facts" markdown>

| | |
|---|---|
| Server | Linode (Akamai Cloud), Linode 8 GB (g6-standard-4), shared cpu, $48 / month |
| CPU | AMD EPYC 7642 48-Core Processor, 4 shared vCPUs (KVM)<br><small>KVM guest, 1 thread per core · L1d 256 KiB (4 instances) · L2 2 MiB (4 instances) · L3 64 MiB (4 instances) · BogoMIPS 4600.00</small> |
| Memory | 8 GB (7,941 MB usable), swap 8.3 GB (496 MB of Linode + 7.8 GB made by the installer) |
| Disk, region | 160 GB SSD, Mumbai, India (ap-west) |
| System | Ubuntu 24.04.4 LTS, Linux 6.8.0-134, Docker 29.9.0 |
| API Maker | 4.0.0 : release build of api_maker_be_rust 423a34c with the new WebSocket core of 14 October 2026 (opt-level 3, fat LTO), installed by its installer (https://apimaker.dev/v4/install.sh), no reverse proxy |
| Settings | the defaults of the installer : one worker thread per vCPU, up to 2,032,896 open files for the service (`LimitNOFILE`), and the sandboxes kept running for the whole run (removeSandboxInactiveSinceMinutes 1440) |
| Network limits | as the installer sets them : 2,032,896 connections tracked by the firewall of Linux (`net.netfilter.nf_conntrack_max`), 16,384 waiting to be accepted (`net.core.somaxconn`). The memory of all its TCP connections together : raised by API Maker as the clients came, to 1.9 GB at the most (`net.ipv4.tcp_mem`, 25 % of the memory ; Linux gives 9 %) |
| Databases | MongoDB 8.0.10 (the MongoDB of API Maker, a replica set of one member, in Docker) · Redis 7.0.5 (the Redis of API Maker, in Docker) : on the same server. No other database runs |
| Sandboxes | TypeScript on Node.js 24.21.0 (an image of 404 MB built by API Maker), 2 sandboxes of the account (its sandbox count) |
| Load generator | Dedicated 16 GB (g6-dedicated-8) : AMD EPYC 7642 48-Core Processor, 8 dedicated vCPUs, Ubuntu 24.04.4 LTS. The WebSocket clients : am_ws_load, a program in Rust made for these benchmarks, a socket and a task per client, from 41 addresses of the load generator. The HTTP calls : Node.js 24.21.0, autocannon 8.0.0 |
| Network | A VLAN of the same data centre, round trip 0.30 ms (ping) |
| Date | 14 October 2026, 03:17 to 03:58 UTC |

</div>

Only what the run needs was running : API Maker and its two sandboxes, its MongoDB and its Redis. API Maker was restarted and the swap emptied before the run. How every number was taken : [How the WebSocket benchmarks are made](/v4/docs/benchmarks/websockets/methodology.html). Every server side by side : [All results](/v4/docs/benchmarks/websockets/summary.html). The APIs of this server : [4 vCPU · 8 GB, API benchmark](/v4/docs/benchmarks/linode-shared-4-vcpu-8gb.html).

## The data

- **The clients** connect to `ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>` : the token of an API user, and the token of a person, a row of the `customers` table of the [benchmark dataset](https://apimaker.dev/json/benchmark_dataset.json) (`https://apimaker.dev/json/benchmark_dataset.json`) made by a DB token generator. API Maker checks both.
- **A subscription** is one `REGISTER` for the custom WebSocket event `order-updates` with a condition of its own : `{ conditionType: 'RESPONSE', criteria: { recipientId: '<the number of the client>' } }`. It is the way [one notification reaches one person](/v4/docs/pages/web-socket-event-page.html).
- **A notification** for one person is 141 bytes ; a row of the dataset told to the clients of a table is 321 bytes.
- **The tables** are the ones of the [API benchmarks](/v4/docs/benchmarks/methodology.html#the-data), in MongoDB : ten rows of customers, ten columns each.

## Results at a glance

<figure class="am-bench-chart" aria-label="New clients per second">
    <figcaption class="am-bench-chart__head"><strong>New clients per second</strong></figcaption>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#connect-1-token">Connect : the token of the API user</a><small></small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:85.0%"></span><span class="am-bench-bar__value">15,228</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#connect-2-tokens">Connect : both tokens</a><small></small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:71.6%"></span><span class="am-bench-bar__value">12,826</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#subscribe">Connect with both tokens and subscribe</a><small></small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:39.1%"></span><span class="am-bench-bar__value">7,009</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#can-user-connect">Subscribe to an event with a can user connect code</a><small>the code ran in the server</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:33.0%"></span><span class="am-bench-bar__value">5,916</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#can-user-connect-database">Subscribe : the code reads the database</a><small>the code ran in the sandbox</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:15.3%"></span><span class="am-bench-bar__value">2,735</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#can-user-connect-sandbox">Subscribe : the code reads the clock</a><small>the code ran in the sandbox</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:29.3%"></span><span class="am-bench-bar__value">5,243</span></span></span></div>
    <p class="am-bench-chart__note">100 clients at a time connect, are let in and leave, for 60 seconds.</p>
</figure>

<figure class="am-bench-chart" aria-label="Notifications per second">
    <figcaption class="am-bench-chart__head"><strong>Notifications per second</strong></figcaption>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#one-person">A notification for one person</a><small>13,711 calls / second</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:7.7%"></span><span class="am-bench-bar__value">13,441</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#broadcast">A broadcast</a><small>150 calls / second</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:85.0%"></span><span class="am-bench-bar__value">147,974</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#insert">Rows inserted in a table</a><small>932 calls / second</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:53.0%"></span><span class="am-bench-bar__value">92,279</span></span></span></div>
    <p class="am-bench-chart__note">As many calls as the server takes : what the clients received each second.</p>
</figure>

## How many clients fit { #capacity }

Clients connect 4,000 a second, level after level, each with both tokens and a subscription of its own ; at each level they wait 30 seconds while the server is sampled (the level the run stops at, 60). The run stopped adding clients at **801,972** : the memory of the server was full. 996 MB of its 7,941 MB were still counted as available, and Linux had moved 606 MB to the swap since the clients began to connect, to make that room : 390 MB were left (the run stops when what is available, less what Linux moved to the swap since the clients began to connect, is under 5 % of the memory of the server).

<div class="am-diagram">
<svg viewBox="0 0 760 230" role="img" aria-label="The run of this server, second after second : the WebSocket clients connected, up to 801,972, and the memory the server used, up to 6,972 MB of 7,941 MB.">
<title>Clients connected and memory used during the run</title>
<path d="M52 200.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="203" text-anchor="end" class="am-d__x am-d__c--blue">0</text><text x="714" y="203" class="am-d__x am-d__c--green">0 MB</text><path d="M52 154.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="157" text-anchor="end" class="am-d__x am-d__c--blue">200k</text><text x="714" y="157" class="am-d__x am-d__c--green">1.9 GB</text><path d="M52 108.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="111" text-anchor="end" class="am-d__x am-d__c--blue">401k</text><text x="714" y="111" class="am-d__x am-d__c--green">3.9 GB</text><path d="M52 62.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="65" text-anchor="end" class="am-d__x am-d__c--blue">601k</text><text x="714" y="65" class="am-d__x am-d__c--green">5.8 GB</text><path d="M52 16.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="19" text-anchor="end" class="am-d__x am-d__c--blue">802k</text><text x="714" y="19" class="am-d__x am-d__c--green">7.8 GB</text>
<polyline points="53.9,179.4 55.8,179.5 57.7,179.7 59.6,179.9 61.5,178.9 63.4,178.7 65.3,178.4 67.2,178.3 69.1,178.5 71.0,178.4 72.9,178.3 74.8,178.2 76.6,178.3 78.5,178.1 80.4,178.0 82.3,177.6 84.2,177.0 86.1,177.0 88.0,176.4 89.9,175.9 91.8,175.6 93.7,175.5 95.6,175.5 97.5,175.4 99.4,175.5 101.3,175.5 103.2,175.7 105.1,175.6 107.0,175.7 108.9,175.7 110.8,175.8 112.7,175.9 114.6,175.8 116.5,175.8 118.4,175.8 120.3,176.6 122.2,176.7 124.0,176.6 125.9,176.5 127.8,176.4 129.7,176.5 131.6,176.5 133.5,176.6 135.4,176.8 137.3,176.8 139.2,177.5 141.1,177.5 143.0,177.4 144.9,177.3 146.8,177.3 148.7,177.3 150.6,177.3 152.5,177.3 154.4,177.4 156.3,177.8 158.2,177.9 160.1,177.8 162.0,177.8 163.9,170.3 165.8,169.3 167.7,169.2 169.5,169.3 171.4,168.3 173.3,167.9 175.2,167.9 177.1,167.9 179.0,167.9 180.9,167.9 182.8,167.9 184.7,167.8 186.6,167.7 188.5,167.8 190.4,167.5 192.3,167.3 194.2,167.3 196.1,167.0 198.0,167.2 199.9,167.1 201.8,167.1 203.7,167.3 205.6,165.8 207.5,165.8 209.4,165.8 211.3,165.8 213.2,165.6 215.1,165.7 216.9,166.6 218.8,166.6 220.7,166.4 222.6,166.4 224.5,167.0 226.4,167.0 228.3,167.0 230.2,166.9 232.1,166.9 234.0,166.9 235.9,166.7 237.8,167.2 239.7,167.2 241.6,167.1 243.5,167.1 245.4,167.0 247.3,167.0 249.2,166.9 251.1,166.7 253.0,166.6 254.9,166.6 256.8,166.6 258.7,166.3 260.6,166.5 262.5,166.4 264.3,166.4 266.2,166.4 268.1,166.3 270.0,166.4 271.9,166.4 273.8,166.4 275.7,166.4 277.6,166.3 279.5,166.3 281.4,166.5 283.3,166.6 285.2,166.7 287.1,166.7 289.0,166.6 290.9,166.7 292.8,166.7 294.7,166.7 296.6,166.7 298.5,166.7 300.4,166.7 302.3,166.7 304.2,167.0 306.1,166.9 308.0,166.9 309.8,166.9 311.7,167.0 313.6,167.0 315.5,167.1 317.4,167.1 319.3,167.1 321.2,167.1 323.1,167.0 325.0,166.8 326.9,166.7 328.8,166.5 330.7,166.5 332.6,166.0 334.5,165.9 336.4,165.7 338.3,165.6 340.2,165.5 342.1,165.4 344.0,165.2 345.9,165.3 347.8,165.3 349.7,160.9 351.6,158.6 353.5,158.6 355.4,158.7 357.2,158.6 359.1,158.7 361.0,154.2 362.9,149.8 364.8,149.4 366.7,149.4 368.6,149.5 370.5,149.4 372.4,149.0 374.3,148.3 376.2,147.6 378.1,147.0 380.0,146.8 381.9,146.5 383.8,146.5 385.7,146.5 387.6,145.8 389.5,145.8 391.4,145.8 393.3,145.9 395.2,145.9 397.1,145.9 399.0,146.2 400.9,146.2 402.8,146.5 404.6,146.9 406.5,147.1 408.4,147.6 410.3,147.5 412.2,147.8 414.1,145.7 416.0,141.1 417.9,135.8 419.8,131.1 421.7,131.0 423.6,130.2 425.5,130.2 427.4,130.3 429.3,128.5 431.2,123.6 433.1,118.1 435.0,111.1 436.9,112.0 438.8,112.0 440.7,112.0 442.6,111.9 444.5,111.1 446.4,106.6 448.3,103.1 450.2,98.3 452.0,95.6 453.9,95.5 455.8,95.5 457.7,95.5 459.6,95.5 461.5,92.0 463.4,87.1 465.3,81.1 467.2,77.6 469.1,77.3 471.0,77.4 472.9,77.3 474.8,77.3 476.7,75.0 478.6,69.0 480.5,64.4 482.4,59.6 484.3,59.3 486.2,59.4 488.1,59.1 490.0,58.9 491.9,57.7 493.8,53.0 495.7,47.9 497.5,43.4 499.4,41.9 501.3,41.8 503.2,41.8 505.1,44.3 507.0,44.3 508.9,48.1 510.8,43.8 512.7,41.9 514.6,39.3 516.5,39.1 518.4,39.3 520.3,39.2 522.2,40.1 524.1,39.4 526.0,39.4 527.9,39.1 529.8,39.5 531.7,39.4 533.6,39.2 535.5,39.2 537.4,39.3 539.3,39.1 541.2,39.3 543.1,39.2 544.9,39.1 546.8,39.1 548.7,39.2 550.6,39.4 552.5,39.2 554.4,39.2 556.3,39.4 558.2,39.7 560.1,39.4 562.0,39.3 563.9,39.2 565.8,39.0 567.7,39.0 569.6,39.1 571.5,39.2 573.4,39.2 575.3,39.3 577.2,39.1 579.1,39.1 581.0,38.9 582.9,38.7 584.8,38.7 586.7,38.5 588.6,38.5 590.5,38.5 592.3,39.2 594.2,40.0 596.1,39.5 598.0,39.8 599.9,39.7 601.8,39.9 603.7,40.0 605.6,39.8 607.5,40.8 609.4,64.8 611.3,65.4 613.2,66.0 615.1,67.1 617.0,67.5 618.9,67.6 620.8,55.9 622.7,68.2 624.6,73.8 626.5,76.9 630.3,108.4 634.1,161.2 636.0,157.0 637.8,138.5 639.7,128.4 641.6,122.6 643.5,109.3 645.4,105.8 647.3,103.7 649.2,102.9 651.1,97.8 653.0,92.5 654.9,92.5 656.8,92.5 658.7,92.6 660.6,92.5 662.5,90.6 664.4,91.7 666.3,80.0 668.2,71.8 670.1,67.9 672.0,66.4 673.9,66.5 675.8,66.4 677.7,66.3 679.6,66.2 681.5,67.1 683.4,67.1 685.2,67.1 687.1,67.2 689.0,67.0 690.9,66.9 692.8,66.9 694.7,66.9 696.6,67.0 698.5,66.9 700.4,71.4 702.3,61.5 704.2,50.9 706.1,60.0 708.0,108.2" class="am-d__wire am-d__wire--ok" stroke-width="1.6"/>
<polyline points="53.9,200.0 55.8,200.0 57.7,200.0 59.6,200.0 61.5,200.0 63.4,200.0 65.3,200.0 67.2,200.0 69.1,200.0 71.0,200.0 72.9,200.0 74.8,200.0 76.6,200.0 78.5,200.0 80.4,200.0 82.3,200.0 84.2,200.0 86.1,200.0 88.0,200.0 89.9,200.0 91.8,200.0 93.7,200.0 95.6,200.0 97.5,200.0 99.4,200.0 101.3,200.0 103.2,200.0 105.1,200.0 107.0,200.0 108.9,200.0 110.8,200.0 112.7,200.0 114.6,200.0 116.5,200.0 118.4,200.0 120.3,200.0 122.2,200.0 124.0,200.0 125.9,200.0 127.8,200.0 129.7,200.0 131.6,200.0 133.5,200.0 135.4,200.0 137.3,200.0 139.2,200.0 141.1,200.0 143.0,200.0 144.9,200.0 146.8,200.0 148.7,200.0 150.6,200.0 152.5,200.0 154.4,200.0 156.3,200.0 158.2,200.0 160.1,200.0 162.0,200.0 163.9,200.0 165.8,200.0 167.7,200.0 169.5,200.0 171.4,200.0 173.3,200.0 175.2,200.0 177.1,200.0 179.0,200.0 180.9,200.0 182.8,200.0 184.7,200.0 186.6,200.0 188.5,200.0 190.4,200.0 192.3,200.0 194.2,200.0 196.1,200.0 198.0,200.0 199.9,200.0 201.8,200.0 203.7,199.8 205.6,197.7 207.5,197.7 209.4,197.7 211.3,197.7 213.2,197.7 215.1,197.7 216.9,197.7 218.8,197.7 220.7,197.7 222.6,197.7 224.5,197.7 226.4,197.7 228.3,197.7 230.2,197.7 232.1,197.7 234.0,197.7 235.9,197.7 237.8,197.7 239.7,197.7 241.6,197.7 243.5,197.7 245.4,197.7 247.3,197.7 249.2,197.7 251.1,197.7 253.0,197.7 254.9,197.7 256.8,197.7 258.7,197.5 260.6,197.5 262.5,197.5 264.3,197.5 266.2,197.5 268.1,197.5 270.0,197.5 271.9,197.5 273.8,197.5 275.7,197.5 277.6,197.5 279.5,197.5 281.4,197.5 283.3,197.5 285.2,197.5 287.1,197.5 289.0,197.5 290.9,197.5 292.8,197.5 294.7,197.5 296.6,197.5 298.5,197.5 300.4,197.5 302.3,197.7 304.2,197.7 306.1,197.7 308.0,197.7 309.8,197.7 311.7,197.7 313.6,197.7 315.5,197.7 317.4,197.7 319.3,197.7 321.2,197.7 323.1,197.7 325.0,197.7 326.9,197.7 328.8,197.7 330.7,197.7 332.6,197.7 334.5,197.7 336.4,197.7 338.3,197.7 340.2,197.7 342.1,197.7 344.0,197.7 345.9,197.7 347.8,197.7 349.7,191.5 351.6,188.5 353.5,188.5 355.4,188.5 357.2,188.5 359.1,188.5 361.0,183.1 362.9,177.1 364.8,177.1 366.7,177.1 368.6,177.1 370.5,177.1 372.4,177.1 374.3,177.1 376.2,177.1 378.1,177.1 380.0,177.1 381.9,177.1 383.8,177.1 385.7,177.1 387.6,177.1 389.5,177.1 391.4,177.1 393.3,177.1 395.2,177.1 397.1,177.1 399.0,177.1 400.9,177.1 402.8,177.1 404.6,177.1 406.5,177.1 408.4,177.1 410.3,177.1 412.2,177.1 414.1,173.4 416.0,167.0 417.9,160.6 419.8,154.1 421.7,154.1 423.6,154.1 425.5,154.1 427.4,154.1 429.3,151.9 431.2,145.5 433.1,139.0 435.0,132.6 436.9,131.2 438.8,131.2 440.7,131.2 442.6,131.2 444.5,130.7 446.4,124.3 448.3,117.8 450.2,111.4 452.0,108.2 453.9,108.2 455.8,108.2 457.7,108.2 459.6,108.2 461.5,102.9 463.4,96.5 465.3,90.1 467.2,85.3 469.1,85.3 471.0,85.3 472.9,85.3 474.8,85.3 476.7,81.8 478.6,75.4 480.5,69.0 482.4,62.6 484.3,62.3 486.2,62.3 488.1,62.3 490.0,62.3 491.9,60.5 493.8,54.1 495.7,47.7 497.5,41.3 499.4,39.4 501.3,39.4 503.2,39.4 505.1,39.4 507.0,39.4 508.9,33.4 510.8,27.0 512.7,20.5 514.6,16.5 516.5,16.5 518.4,16.5 520.3,16.5 522.2,16.5 524.1,16.0 526.0,16.0 527.9,16.0 529.8,16.0 531.7,16.0 533.6,16.0 535.5,16.0 537.4,16.0 539.3,16.0 541.2,16.0 543.1,16.0 544.9,16.0 546.8,16.0 548.7,16.0 550.6,16.0 552.5,16.0 554.4,16.0 556.3,16.0 558.2,16.0 560.1,16.0 562.0,16.0 563.9,16.0 565.8,16.0 567.7,16.0 569.6,16.0 571.5,16.0 573.4,16.0 575.3,16.0 577.2,16.0 579.1,16.0 581.0,16.0 582.9,16.0 584.8,16.0 586.7,16.0 588.6,16.0 590.5,16.0 592.3,16.0 594.2,16.0 596.1,16.0 598.0,16.0 599.9,16.0 601.8,16.0 603.7,16.0 605.6,16.0 607.5,46.8 609.4,62.0 611.3,62.0 613.2,62.0 615.1,62.0 617.0,62.0 618.9,62.0 620.8,62.0 622.7,62.5 624.6,105.4 626.5,136.4 630.3,191.4 634.1,200.0 636.0,199.3 637.8,197.9 639.7,188.3 641.6,171.4 643.5,165.4 645.4,142.7 647.3,119.8 649.2,111.9 651.1,111.5 653.0,96.7 654.9,96.4 656.8,96.4 658.7,96.4 660.6,96.4 662.5,96.4 664.4,96.4 666.3,95.0 668.2,91.1 670.1,68.7 672.0,62.0 673.9,62.0 675.8,62.0 677.7,62.0 679.6,62.0 681.5,62.0 683.4,62.0 685.2,62.0 687.1,62.0 689.0,62.0 690.9,62.0 692.8,62.0 694.7,62.0 696.6,62.0 698.5,62.0 700.4,62.0 702.3,64.5 704.2,168.4 706.1,200.0 708.0,200.0" class="am-d__wire am-d__wire--req" stroke-width="1.8"/>
<text x="52.0" y="218" text-anchor="middle" class="am-d__x">0 min</text><text x="165.8" y="218" text-anchor="middle" class="am-d__x">7 min</text><text x="279.5" y="218" text-anchor="middle" class="am-d__x">14 min</text><text x="393.3" y="218" text-anchor="middle" class="am-d__x">21 min</text><text x="507.0" y="218" text-anchor="middle" class="am-d__x">28 min</text><text x="620.8" y="218" text-anchor="middle" class="am-d__x">35 min</text>
<text x="52" y="11" class="am-d__tag am-d__c--blue">clients connected</text>
<text x="708" y="11" text-anchor="end" class="am-d__tag am-d__c--green">memory used, of 7.8 GB</text>
</svg>
</div>

<div class="am-bench-stack-legend"><span><i class="am-bench-stack__seg--am"></i>API Maker</span><span><i class="am-bench-stack__seg--mongo"></i>MongoDB of API Maker</span><span><i class="am-bench-stack__seg--redis"></i>Redis</span><span><i class="am-bench-stack__seg--sandbox"></i>Sandboxes</span><span><i class="am-bench-stack__seg--os"></i>Linux : its sockets, Docker, the rest</span><span><i class="am-bench-stack__seg--free"></i>Available</span></div>

<div class="am-bench-mem"><span class="am-bench-mem__name">No client</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">at rest</span><div class="am-bench-stack" role="img" aria-label="No client : 879 MB of 7941 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:1.5%" title="API Maker : 118 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:1.5%" title="MongoDB of API Maker : 123 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.0%" title="Redis : 3 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:0.7%" title="Sandboxes : 57 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:7.3%" title="Linux : its sockets, Docker, the rest : 578 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">10,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="10,000 clients : 1,474 MB of 7941 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:2.0%" title="API Maker : 158 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:2.0%" title="MongoDB of API Maker : 158 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.2%" title="Redis : 14 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:6.1%" title="Sandboxes : 482 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:8.3%" title="Linux : its sockets, Docker, the rest : 662 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">50,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="50,000 clients : 1,786 MB of 7941 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:3.6%" title="API Maker : 283 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:2.7%" title="MongoDB of API Maker : 217 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.7%" title="Redis : 54 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:6.1%" title="Sandboxes : 482 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:9.4%" title="Linux : its sockets, Docker, the rest : 750 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">100,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="100,000 clients : 2,180 MB of 7941 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:5.5%" title="API Maker : 437 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:2.7%" title="MongoDB of API Maker : 214 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:1.3%" title="Redis : 107 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:6.1%" title="Sandboxes : 482 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:11.9%" title="Linux : its sockets, Docker, the rest : 942 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">200,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="200,000 clients : 3,006 MB of 7941 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:9.6%" title="API Maker : 765 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:2.7%" title="MongoDB of API Maker : 214 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:2.6%" title="Redis : 209 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:6.1%" title="Sandboxes : 481 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:16.8%" title="Linux : its sockets, Docker, the rest : 1,337 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">300,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="300,000 clients : 3,799 MB of 7941 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:13.7%" title="API Maker : 1,086 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:2.7%" title="MongoDB of API Maker : 214 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:4.1%" title="Redis : 323 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:6.1%" title="Sandboxes : 481 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:21.3%" title="Linux : its sockets, Docker, the rest : 1,695 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">400,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="400,000 clients : 4,508 MB of 7941 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:17.5%" title="API Maker : 1,389 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:2.7%" title="MongoDB of API Maker : 214 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:5.3%" title="Redis : 419 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:6.1%" title="Sandboxes : 481 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:25.3%" title="Linux : its sockets, Docker, the rest : 2,006 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">500,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="500,000 clients : 5,294 MB of 7941 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:21.8%" title="API Maker : 1,733 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:2.7%" title="MongoDB of API Maker : 214 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:6.5%" title="Redis : 514 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:6.1%" title="Sandboxes : 481 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:29.6%" title="Linux : its sockets, Docker, the rest : 2,353 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">600,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="600,000 clients : 6,082 MB of 7941 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:25.6%" title="API Maker : 2,030 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:2.7%" title="MongoDB of API Maker : 214 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:8.1%" title="Redis : 643 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:6.1%" title="Sandboxes : 481 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:34.2%" title="Linux : its sockets, Docker, the rest : 2,714 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">700,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="700,000 clients : 6,795 MB of 7941 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:29.1%" title="API Maker : 2,313 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:2.6%" title="MongoDB of API Maker : 203 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:9.2%" title="Redis : 734 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:5.4%" title="Sandboxes : 428 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:39.2%" title="Linux : its sockets, Docker, the rest : 3,117 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">800,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="800,000 clients : 6,935 MB of 7941 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:31.4%" title="API Maker : 2,497 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:0.8%" title="MongoDB of API Maker : 67 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:10.2%" title="Redis : 812 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:2.6%" title="Sandboxes : 208 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:42.2%" title="Linux : its sockets, Docker, the rest : 3,352 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">801,972 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="801,972 clients : 6,937 MB of 7941 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:31.4%" title="API Maker : 2,495 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:0.8%" title="MongoDB of API Maker : 64 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:10.2%" title="Redis : 808 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:2.6%" title="Sandboxes : 206 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:42.4%" title="Linux : its sockets, Docker, the rest : 3,364 MB"></span></div></div></div>

| Clients | API Maker | Redis | Kernel | MongoDB | Sandboxes | Server, used | Available | Swap | CPU busy |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| None (at rest) | 118 | 1 | 229 | 123 | 57 | **879** | 7,063 | 0 | 0.9 % |
| **10,000** | 158 | 12 | 327 | 158 | 482 | **1,474** | 6,467 | 0 | 1.5 % |
| **50,000** | 283 | 52 | 458 | 217 | 482 | **1,786** | 6,155 | 0 | 1.2 % |
| **100,000** | 437 | 103 | 682 | 214 | 482 | **2,180** | 5,761 | 0 | 2.3 % |
| **200,000** | 765 | 203 | 1,130 | 214 | 481 | **3,006** | 4,935 | 0 | 3.2 % |
| **300,000** | 1,086 | 313 | 1,580 | 214 | 481 | **3,799** | 4,143 | 0 | 4.6 % |
| **400,000** | 1,389 | 406 | 2,008 | 214 | 481 | **4,508** | 3,433 | 0 | 8.1 % |
| **500,000** | 1,733 | 498 | 2,430 | 214 | 481 | **5,294** | 2,647 | 0 | 10.2 % |
| **600,000** | 2,030 | 625 | 2,850 | 214 | 481 | **6,082** | 1,859 | 0 | 12.4 % |
| **700,000** | 2,313 | 716 | 3,276 | 203 | 428 | **6,795** | 1,146 | 68 | 15.0 % |
| **800,000** | 2,497 | 810 | 3,712 | 67 | 208 | **6,935** | 1,006 | 567 | 15.3 % |
| **801,972** | 2,495 | 812 | 3,715 | 64 | 206 | **6,937** | 1,005 | 609 | 12.9 % |

Memory in MB. API Maker is the resident memory of its process ; Redis is the memory of its data (`used_memory`) ; the kernel of Linux keeps every socket and every tracked connection in its slab ; a container is counted the way `docker stats` counts it. CPU busy is the whole server while the clients wait : the server pings every client once a minute, and each answers.

### Memory when the server is full { #memory-at-full }

With **801,972 clients** connected and waiting, of the 7,941 MB of the server :

| Part | At rest, no client | 801,972 clients | More |
|---|--:|--:|--:|
| **API Maker** (process) | 118 MB | **2,495 MB** | + 2,377 MB |
| Redis (container) | 3 MB | **808 MB** | + 805 MB |
| Linux kernel : sockets, tracked connections (slab) | 229 MB | **3,715 MB** | + 3,486 MB |
| MongoDB of API Maker (container) | 123 MB | **64 MB** | − 59 MB |
| Sandboxes (2 containers) | 57 MB | **206 MB** | + 149 MB |
| **Whole server**, used | 879 MB | **6,937 MB** | + 6,058 MB |
| Available | 7,063 MB | **1,005 MB** | |
| Swap used | 0 MB | **609 MB** | |
| Open files of API Maker | 28 | **802,004** | |
| Keys of Redis · channels it listens on | 13 · 5 | **1,603,960 · 801,977** | |

MongoDB and the sandboxes grew during the runs before this one (the inserts, the code of the events), not with the clients.

### What a client costs { #per-client }

Between 200,000 and 600,000 clients (5 levels), each client more cost the server **8.7 KB** :

| Where | Per client | What it is |
|---|--:|---|
| **API Maker** | **3.3 KB** | The client itself : its socket and the one task which reads it, its tokens and what they said, its subscription and the channel it is told on. |
| Linux kernel | 4.4 KB | The TCP socket, and the entry of the connection in the table of the firewall (Docker makes Linux track every connection). |
| Redis | 1.1 KB | The subscription : its key, its place in the list of its condition, and the channel API Maker listens on. |
| **In all** | **8.7 KB** | 120,250 clients per GB of memory. |

Measured over the levels at which nothing was in the swap. The memory the whole server had available went down by 7.8 KB per client : MongoDB, the sandboxes and the cache of files give some back while the clients take theirs.

## One more subscription, and a broadcast to everybody { #everyone }

With 100,000 clients connected, every client sent a second `REGISTER`, for an event without a condition (`announcements`), 4,000 of them a second : 100,000 were taken in 25.0 s. They waited 30 seconds with two subscriptions each, were told 3 broadcasts, one call of the emit event WS API each, and took the subscription back with `UNREGISTER`.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--amber">
        <span class="am-bench-kpi__label">One subscription more</span>
        <span class="am-bench-kpi__value">1.2<small>KB</small></span>
        <span class="am-bench-kpi__sub">per client : API Maker 0.5 KB · Redis 0.8 KB</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">A broadcast to 100k clients</span>
        <span class="am-bench-kpi__value">1.09<small>s</small></span>
        <span class="am-bench-kpi__sub">until the last client read it</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Half of them told after</span>
        <span class="am-bench-kpi__value">706<small>ms</small></span>
        <span class="am-bench-kpi__sub">the first after 358 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--purple">
        <span class="am-bench-kpi__label">Clients told / second</span>
        <span class="am-bench-kpi__value">91,869</span>
        <span class="am-bench-kpi__sub">one call, every client</span>
    </div>
</div>

| Broadcast | Clients told | The call answered after | The first client | Half of them | 99 % of them | The last one | Clients told a second |
|---|--:|--:|--:|--:|--:|--:|--:|
| 1 | 100,000 of 100,000 | 1.09 s | 358 ms | 706 ms | 1,079 ms | **1,089 ms** | 91,869 |
| 2 | 100,000 of 100,000 | 1.25 s | 358 ms | 796 ms | 1,243 ms | **1,253 ms** | 79,784 |
| 3 | 100,000 of 100,000 | 1.20 s | 323 ms | 781 ms | 1,184 ms | **1,195 ms** | 83,681 |

One call of the emit event WS API tells every client : API Maker asks Redis for the clients of the event, publishes the notification for each of them, and the server which holds a client sends it. The times are counted from the moment the call is written to the moment a client reads its notification.

| Memory, 100,000 clients | One subscription each | Two subscriptions each | A subscription more, per client |
|---|--:|--:|--:|
| API Maker | 437 MB | 484 MB | 0.5 KB |
| Redis (its data) | 103 MB | 175 MB | 0.8 KB |
| Keys of Redis · channels | 200,016 · 100,005 | 300,017 · 200,005 | |
| **Whole server**, less available | | | **1.2 KB** |

## New clients per second { #connect }

How many clients a second the server lets in : 100 clients at a time connect, are let in and leave, one after the other, for 60 seconds (after 5 seconds which are not counted). It is what a server faces when its clients all come back, after a deployment or a network cut. The times are counted from the start of the TCP connection.

### Connect : the token of the API user { #connect-1-token }

A client connects with `x-am-authorization` alone, is told `CONNECTED`, and leaves. API Maker checks the token of the API user and finds its groups : what every WebSocket client costs before it asks for anything.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">15,228</span>
        <span class="am-bench-kpi__sub">914,609 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">3.89<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 3.89 ms · TCP 0.24 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">7.84<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 43.4 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.7 vCPU</b> · MongoDB <b>0.0 vCPU</b> · whole server busy <b>96 %</b> · load generator busy <b>61 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Connect : the token of the API user · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>"
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, leave

┌─────────────┬─────────┬─────────┬──────────┬──────────┬─────────┬─────────┬──────────┐
│ Stat        │ 2.5%    │ 50%     │ 97.5%    │ 99%      │ Avg     │ Stdev   │ Max      │
├─────────────┼─────────┼─────────┼──────────┼──────────┼─────────┼─────────┼──────────┤
│ TCP connect │ 0.16 ms │ 0.24 ms │ 0.51 ms  │ 0.87 ms  │ 0.27 ms │ 0.28 ms │ 24.51 ms │
├─────────────┼─────────┼─────────┼──────────┼──────────┼─────────┼─────────┼──────────┤
│ CONNECTED   │ 1.38 ms │ 3.89 ms │ 6.92 ms  │ 7.84 ms  │ 3.94 ms │ 1.51 ms │ 43.42 ms │
├─────────────┼─────────┼─────────┼──────────┼──────────┼─────────┼─────────┼──────────┤
│ Left        │ 3.51 ms │ 6.38 ms │ 10.43 ms │ 11.63 ms │ 6.53 ms │ 1.87 ms │ 48.51 ms │
└─────────────┴─────────┴─────────┴──────────┴──────────┴─────────┴─────────┴──────────┘
┌─────────────┬───────┬────────┬────────┬────────┬──────────┬─────────┬───────┐
│ Stat        │ 1%    │ 2.5%   │ 50%    │ 97.5%  │ Avg      │ Stdev   │ Min   │
├─────────────┼───────┼────────┼────────┼────────┼──────────┼─────────┼───────┤
│ Clients/Sec │ 9,300 │ 12,263 │ 15,347 │ 16,567 │ 15,243.5 │ 1194.82 │ 9,300 │
└─────────────┴───────┴────────┴────────┴────────┴──────────┴─────────┴───────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

915k clients let in in 60.06s, 0 refused or lost
```

</div>

### Connect : both tokens { #connect-2-tokens }

A client connects with `x-am-authorization` and `x-am-user-authorization`, is told `CONNECTED`, and leaves. Both tokens are checked : the one of the API user, and the one of a person, made by the DB token generator of the account.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">12,826</span>
        <span class="am-bench-kpi__sub">770,333 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">4.63<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 4.63 ms · TCP 0.23 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">9.04<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 23.1 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.7 vCPU</b> · MongoDB <b>0.0 vCPU</b> · whole server busy <b>96 %</b> · load generator busy <b>48 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Connect : both tokens · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, leave

┌─────────────┬─────────┬─────────┬──────────┬──────────┬─────────┬─────────┬──────────┐
│ Stat        │ 2.5%    │ 50%     │ 97.5%    │ 99%      │ Avg     │ Stdev   │ Max      │
├─────────────┼─────────┼─────────┼──────────┼──────────┼─────────┼─────────┼──────────┤
│ TCP connect │ 0.16 ms │ 0.23 ms │ 0.47 ms  │ 0.88 ms  │ 0.26 ms │ 0.23 ms │ 11.46 ms │
├─────────────┼─────────┼─────────┼──────────┼──────────┼─────────┼─────────┼──────────┤
│ CONNECTED   │ 1.56 ms │ 4.63 ms │ 8.2 ms   │ 9.04 ms  │ 4.66 ms │ 1.74 ms │ 23.15 ms │
├─────────────┼─────────┼─────────┼──────────┼──────────┼─────────┼─────────┼──────────┤
│ Left        │ 4.11 ms │ 7.62 ms │ 12.26 ms │ 13.36 ms │ 7.77 ms │ 2.12 ms │ 31.97 ms │
└─────────────┴─────────┴─────────┴──────────┴──────────┴─────────┴─────────┴──────────┘
┌─────────────┬───────┬────────┬────────┬────────┬──────────┬────────┬───────┐
│ Stat        │ 1%    │ 2.5%   │ 50%    │ 97.5%  │ Avg      │ Stdev  │ Min   │
├─────────────┼───────┼────────┼────────┼────────┼──────────┼────────┼───────┤
│ Clients/Sec │ 9,778 │ 11,855 │ 12,652 │ 14,414 │ 12,838.9 │ 797.52 │ 9,778 │
└─────────────┴───────┴────────┴────────┴────────┴──────────┴────────┴───────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

770k clients let in in 60.06s, 0 refused or lost
```

</div>

### Connect with both tokens and subscribe { #subscribe }

The whole of what an application does : connect with both tokens, `CONNECTED`, one `REGISTER` for a custom WebSocket event with a condition of its own (`recipientId` : its user id), the answer, then leave. API Maker checks the groups and the auth provider of the event, keeps the subscription in Redis and listens on its channel ; when the client leaves, all of it is taken back.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">7,009</span>
        <span class="am-bench-kpi__sub">420,960 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">12.5<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 2.97 ms · TCP 0.22 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">18.9<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 30.3 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.0 vCPU</b> · Redis <b>0.3 vCPU</b> · whole server busy <b>95 %</b> · load generator busy <b>31 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Connect with both tokens and subscribe · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>" --register 'order-updates'
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, REGISTER, leave

┌─────────────┬─────────┬──────────┬──────────┬─────────┬──────────┬─────────┬──────────┐
│ Stat        │ 2.5%    │ 50%      │ 97.5%    │ 99%     │ Avg      │ Stdev   │ Max      │
├─────────────┼─────────┼──────────┼──────────┼─────────┼──────────┼─────────┼──────────┤
│ TCP connect │ 0.16 ms │ 0.22 ms  │ 0.38 ms  │ 0.46 ms │ 0.23 ms  │ 0.11 ms │ 12.13 ms │
├─────────────┼─────────┼──────────┼──────────┼─────────┼──────────┼─────────┼──────────┤
│ CONNECTED   │ 0.91 ms │ 2.97 ms  │ 6.11 ms  │ 6.8 ms  │ 3.11 ms  │ 1.37 ms │ 18.26 ms │
├─────────────┼─────────┼──────────┼──────────┼─────────┼──────────┼─────────┼──────────┤
│ REGISTER    │ 7.79 ms │ 12.53 ms │ 17.74 ms │ 18.9 ms │ 12.59 ms │ 2.5 ms  │ 30.26 ms │
├─────────────┼─────────┼──────────┼──────────┼─────────┼──────────┼─────────┼──────────┤
│ Left        │ 9.38 ms │ 14.1 ms  │ 19.86 ms │ 21.1 ms │ 14.24 ms │ 2.64 ms │ 32.99 ms │
└─────────────┴─────────┴──────────┴──────────┴─────────┴──────────┴─────────┴──────────┘
┌─────────────┬───────┬───────┬───────┬───────┬─────────┬────────┬───────┐
│ Stat        │ 1%    │ 2.5%  │ 50%   │ 97.5% │ Avg     │ Stdev  │ Min   │
├─────────────┼───────┼───────┼───────┼───────┼─────────┼────────┼───────┤
│ Clients/Sec │ 6,048 │ 6,353 │ 6,988 │ 7,985 │ 7,016.0 │ 440.19 │ 6,048 │
└─────────────┴───────┴───────┴───────┴───────┴─────────┴────────┴───────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

421k clients let in in 60.06s, 0 refused or lost
```

</div>

### Subscribe to an event with a can user connect code { #can-user-connect }

The same, on an event whose *can user connect code* decides who may subscribe : it reads the person of `x-am-user-authorization` from `g.req.auth`. The code ran in the server itself (lean code, QuickJS).

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">5,916</span>
        <span class="am-bench-kpi__sub">355,319 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">14.9<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 3.34 ms · TCP 0.21 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">22.5<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 36.8 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.1 vCPU</b> · Redis <b>0.3 vCPU</b> · whole server busy <b>97 %</b> · load generator busy <b>26 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Subscribe to an event with a can user connect code · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>" --register 'checked-token'
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, REGISTER, leave

┌─────────────┬──────────┬──────────┬──────────┬──────────┬──────────┬─────────┬──────────┐
│ Stat        │ 2.5%     │ 50%      │ 97.5%    │ 99%      │ Avg      │ Stdev   │ Max      │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ TCP connect │ 0.16 ms  │ 0.21 ms  │ 0.39 ms  │ 0.65 ms  │ 0.24 ms  │ 0.21 ms │ 10.03 ms │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ CONNECTED   │ 1.05 ms  │ 3.34 ms  │ 6.76 ms  │ 7.6 ms   │ 3.48 ms  │ 1.51 ms │ 19.09 ms │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ REGISTER    │ 9.36 ms  │ 14.89 ms │ 20.88 ms │ 22.48 ms │ 14.93 ms │ 2.91 ms │ 36.83 ms │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ Left        │ 11.23 ms │ 16.74 ms │ 23.36 ms │ 25.12 ms │ 16.88 ms │ 3.07 ms │ 43.01 ms │
└─────────────┴──────────┴──────────┴──────────┴──────────┴──────────┴─────────┴──────────┘
┌─────────────┬───────┬───────┬───────┬───────┬─────────┬────────┬───────┐
│ Stat        │ 1%    │ 2.5%  │ 50%   │ 97.5% │ Avg     │ Stdev  │ Min   │
├─────────────┼───────┼───────┼───────┼───────┼─────────┼────────┼───────┤
│ Clients/Sec │ 4,907 │ 5,040 │ 5,848 │ 6,689 │ 5,922.0 │ 390.79 │ 4,907 │
└─────────────┴───────┴───────┴───────┴───────┴─────────┴────────┴───────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

355k clients let in in 60.06s, 0 refused or lost
```

</div>

### Subscribe : the code reads the database { #can-user-connect-database }

The same, with a can user connect code which also reads the person from the database (`g.sys.db.getAll` with a `find`) before it answers : one read of MongoDB for every subscription. The code ran in a sandbox of the account.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">2,735</span>
        <span class="am-bench-kpi__sub">164,297 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">33.6<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 4.63 ms · TCP 0.21 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">52.0<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 83.5 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.4 vCPU</b> · Redis <b>0.2 vCPU</b> · MongoDB <b>0.7 vCPU</b> · sandboxes <b>1.4 vCPU</b> · whole server busy <b>99 %</b> · load generator busy <b>11 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Subscribe : the code reads the database · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>" --register 'checked-database'
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, REGISTER, leave

┌─────────────┬──────────┬──────────┬──────────┬──────────┬──────────┬─────────┬──────────┐
│ Stat        │ 2.5%     │ 50%      │ 97.5%    │ 99%      │ Avg      │ Stdev   │ Max      │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ TCP connect │ 0.16 ms  │ 0.21 ms  │ 0.37 ms  │ 0.42 ms  │ 0.22 ms  │ 0.06 ms │ 4.6 ms   │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ CONNECTED   │ 1.45 ms  │ 4.63 ms  │ 9.85 ms  │ 11.06 ms │ 4.89 ms  │ 2.18 ms │ 20.78 ms │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ REGISTER    │ 21.47 ms │ 33.63 ms │ 48.7 ms  │ 52.03 ms │ 34.01 ms │ 6.96 ms │ 83.52 ms │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ Left        │ 23.74 ms │ 36.16 ms │ 51.65 ms │ 55.04 ms │ 36.53 ms │ 7.12 ms │ 88.77 ms │
└─────────────┴──────────┴──────────┴──────────┴──────────┴──────────┴─────────┴──────────┘
┌─────────────┬───────┬───────┬───────┬───────┬─────────┬────────┬───────┐
│ Stat        │ 1%    │ 2.5%  │ 50%   │ 97.5% │ Avg     │ Stdev  │ Min   │
├─────────────┼───────┼───────┼───────┼───────┼─────────┼────────┼───────┤
│ Clients/Sec │ 2,404 │ 2,565 │ 2,701 │ 3,152 │ 2,738.3 │ 148.15 │ 2,404 │
└─────────────┴───────┴───────┴───────┴───────┴─────────┴────────┴───────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

164k clients let in in 60.06s, 0 refused or lost
```

</div>

### Subscribe : the code reads the clock { #can-user-connect-sandbox }

The same, with a can user connect code which reads the time of the machine (`Date.now()`) : code which is not lean, so API Maker runs it in a sandbox of the account. The code ran in a sandbox of the account.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">5,243</span>
        <span class="am-bench-kpi__sub">314,867 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">17.2<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 3.03 ms · TCP 0.21 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">26.5<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 44.0 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.6 vCPU</b> · Redis <b>0.3 vCPU</b> · sandboxes <b>0.6 vCPU</b> · whole server busy <b>97 %</b> · load generator busy <b>23 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Subscribe : the code reads the clock · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>" --register 'checked-sandbox'
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, REGISTER, leave

┌─────────────┬──────────┬──────────┬──────────┬──────────┬──────────┬─────────┬──────────┐
│ Stat        │ 2.5%     │ 50%      │ 97.5%    │ 99%      │ Avg      │ Stdev   │ Max      │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ TCP connect │ 0.16 ms  │ 0.21 ms  │ 0.38 ms  │ 0.46 ms  │ 0.23 ms  │ 0.15 ms │ 9.84 ms  │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ CONNECTED   │ 1.05 ms  │ 3.03 ms  │ 6.05 ms  │ 6.8 ms   │ 3.16 ms  │ 1.31 ms │ 20.16 ms │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ REGISTER    │ 10.99 ms │ 17.18 ms │ 24.72 ms │ 26.51 ms │ 17.34 ms │ 3.45 ms │ 43.97 ms │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ Left        │ 12.67 ms │ 18.83 ms │ 26.7 ms  │ 28.58 ms │ 19.05 ms │ 3.56 ms │ 47.26 ms │
└─────────────┴──────────┴──────────┴──────────┴──────────┴──────────┴─────────┴──────────┘
┌─────────────┬───────┬───────┬───────┬───────┬─────────┬────────┬───────┐
│ Stat        │ 1%    │ 2.5%  │ 50%   │ 97.5% │ Avg     │ Stdev  │ Min   │
├─────────────┼───────┼───────┼───────┼───────┼─────────┼────────┼───────┤
│ Clients/Sec │ 4,310 │ 4,498 │ 5,231 │ 5,553 │ 5,247.8 │ 222.86 │ 4,310 │
└─────────────┴───────┴───────┴───────┴───────┴─────────┴────────┴───────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

315k clients let in in 60.06s, 0 refused or lost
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
| No code | – | **7,009** | 12.5 ms | 18.9 ms | – |
| Reads the person of the token | the server (QuickJS) | **5,916** | 14.9 ms | 22.5 ms | 16 % fewer |
| Reads the person from the database | a sandbox of the account | **2,735** | 33.6 ms | 52.0 ms | 61 % fewer |
| Reads the clock | a sandbox of the account | **5,243** | 17.2 ms | 26.5 ms | 25 % fewer |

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
            <span class="am-bench-kpi__sub">60,003 calls in 60 s, 10 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">983</span>
            <span class="am-bench-kpi__sub">60,013 received by 10,000 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">1.06<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 1.11 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">2.03<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 8.62 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.3 vCPU</b> · Redis <b>0.0 vCPU</b> · whole server busy <b>10 %</b> · load generator busy <b>6 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, 1,000 a second</span></div>

    ```text
    $ autocannon -c 10 -d 60 -R 1000 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    10 connections

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬──────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max  │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼──────┤
    │ Latency │ 0 ms │ 1 ms │ 2 ms  │ 2 ms │ 0.84 ms │ 0.48 ms │ 8 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴──────┘
    ┌───────────┬────────┬────────┬────────┬────────┬──────────┬───────┬────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%    │ 97.5%  │ Avg      │ Stdev │ Min    │
    ├───────────┼────────┼────────┼────────┼────────┼──────────┼───────┼────────┤
    │ Req/Sec   │ 997    │ 997    │ 1,000  │ 1,002  │ 1,000.05 │ 1.09  │ 997    │
    ├───────────┼────────┼────────┼────────┼────────┼──────────┼───────┼────────┤
    │ Bytes/Sec │ 356 kB │ 356 kB │ 357 kB │ 358 kB │ 357 kB   │ 383 B │ 356 kB │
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
    │ 25         │ 1            │
    ├────────────┼──────────────┤
    │ 50         │ 1            │
    ├────────────┼──────────────┤
    │ 75         │ 1            │
    ├────────────┼──────────────┤
    │ 90         │ 1            │
    ├────────────┼──────────────┤
    │ 97.5       │ 2            │
    ├────────────┼──────────────┤
    │ 99         │ 2            │
    ├────────────┼──────────────┤
    │ 99.9       │ 4            │
    ├────────────┼──────────────┤
    │ 99.99      │ 6            │
    ├────────────┼──────────────┤
    │ 99.999     │ 8            │
    └────────────┴──────────────┘

    61k requests in 60.04s, 21.4 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    10,000 clients subscribed, 64.05s

    ┌──────────┬─────────┬─────────┬────────┬─────────┬─────────┬─────────┬─────────┐
    │ Stat     │ 2.5%    │ 50%     │ 97.5%  │ 99%     │ Avg     │ Stdev   │ Max     │
    ├──────────┼─────────┼─────────┼────────┼─────────┼─────────┼─────────┼─────────┤
    │ Delivery │ 0.67 ms │ 1.06 ms │ 1.8 ms │ 2.03 ms │ 1.11 ms │ 0.32 ms │ 8.62 ms │
    └──────────┴─────────┴─────────┴────────┴─────────┴─────────┴─────────┴─────────┘
    ┌───────────┬────┬──────┬───────┬───────┬───────┬────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%   │ 97.5% │ Avg   │ Stdev  │ Min │
    ├───────────┼────┼──────┼───────┼───────┼───────┼────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 1,000 │ 1,000 │ 951.8 │ 213.66 │ 0   │
    └───────────┴────┴──────┴───────┴───────┴───────┴────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    60k notifications received in 64.05s (60,013 of 60,003 expected), 10.7 MB read
    ```

    </div>

=== "As many as the server takes"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second</span>
            <span class="am-bench-kpi__value">13,711</span>
            <span class="am-bench-kpi__sub">822,630 calls in 60 s, 100 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">13,441</span>
            <span class="am-bench-kpi__sub">822,727 received by 10,000 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">7.07<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 7.12 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">10.9<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 22.1 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.4 vCPU</b> · Redis <b>0.2 vCPU</b> · whole server busy <b>96 %</b> · load generator busy <b>31 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, as many as the server takes</span></div>

    ```text
    $ autocannon -c 100 -d 60 -w 5 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    100 connections
    5 workers

    ┌─────────┬──────┬──────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 4 ms │ 7 ms │ 10 ms │ 11 ms │ 6.76 ms │ 1.47 ms │ 26 ms │
    └─────────┴──────┴──────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Req/Sec   │ 11,431  │ 13,071  │ 13,767  │ 14,607  │ 13,710.67 │ 471.67 │ 11,431  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Bytes/Sec │ 4.08 MB │ 4.67 MB │ 4.92 MB │ 5.22 MB │ 4.89 MB   │ 168 kB │ 4.08 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴───────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 300

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 2            │
    ├────────────┼──────────────┤
    │ 0.1        │ 3            │
    ├────────────┼──────────────┤
    │ 1          │ 4            │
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
    │ 99         │ 11           │
    ├────────────┼──────────────┤
    │ 99.9       │ 13           │
    ├────────────┼──────────────┤
    │ 99.99      │ 17           │
    ├────────────┼──────────────┤
    │ 99.999     │ 22           │
    └────────────┴──────────────┘

    823k requests in 60.02s, 294 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    10,000 clients subscribed, 64.22s

    ┌──────────┬─────────┬─────────┬──────────┬──────────┬─────────┬─────────┬──────────┐
    │ Stat     │ 2.5%    │ 50%     │ 97.5%    │ 99%      │ Avg     │ Stdev   │ Max      │
    ├──────────┼─────────┼─────────┼──────────┼──────────┼─────────┼─────────┼──────────┤
    │ Delivery │ 4.44 ms │ 7.07 ms │ 10.14 ms │ 10.91 ms │ 7.12 ms │ 1.43 ms │ 22.11 ms │
    └──────────┴─────────┴─────────┴──────────┴──────────┴─────────┴─────────┴──────────┘
    ┌───────────┬────┬──────┬────────┬────────┬──────────┬─────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%    │ 97.5%  │ Avg      │ Stdev   │ Min │
    ├───────────┼────┼──────┼────────┼────────┼──────────┼─────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 13,766 │ 14,522 │ 13,100.1 │ 2759.19 │ 0   │
    └───────────┴────┴──────┴────────┴────────┴──────────┴─────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    823k notifications received in 64.22s (822,727 of 822,630 expected), 147.3 MB read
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
            <span class="am-bench-kpi__value">4,997</span>
            <span class="am-bench-kpi__sub">300,000 received by 1,000 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">7.56<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 8.06 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">16.4<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 23.2 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.1 vCPU</b> · Redis <b>0.0 vCPU</b> · whole server busy <b>4 %</b> · load generator busy <b>5 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A broadcast to 1,000 clients, 5 a second</span></div>

    ```text
    $ autocannon -c 1 -d 60 -R 5 -l -m POST -b '{"name":"announcements","eventData":{"t":<now>,"type":"announcement","text":"Hello from API Maker"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    1 connections

    ┌─────────┬──────┬──────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 1 ms │ 7 ms │ 16 ms │ 17 ms │ 7.57 ms │ 4.31 ms │ 23 ms │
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
    │ 50         │ 7            │
    ├────────────┼──────────────┤
    │ 75         │ 11           │
    ├────────────┼──────────────┤
    │ 90         │ 13           │
    ├────────────┼──────────────┤
    │ 97.5       │ 16           │
    ├────────────┼──────────────┤
    │ 99         │ 17           │
    ├────────────┼──────────────┤
    │ 99.9       │ 21           │
    ├────────────┼──────────────┤
    │ 99.99      │ 23           │
    ├────────────┼──────────────┤
    │ 99.999     │ 23           │
    └────────────┴──────────────┘

    305 requests in 60.03s, 108 kB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    1,000 clients subscribed, 63.04s

    ┌──────────┬─────────┬─────────┬──────────┬─────────┬─────────┬───────┬──────────┐
    │ Stat     │ 2.5%    │ 50%     │ 97.5%    │ 99%     │ Avg     │ Stdev │ Max      │
    ├──────────┼─────────┼─────────┼──────────┼─────────┼─────────┼───────┼──────────┤
    │ Delivery │ 3.78 ms │ 7.56 ms │ 15.03 ms │ 16.4 ms │ 8.06 ms │ 3 ms  │ 23.18 ms │
    └──────────┴─────────┴─────────┴──────────┴─────────┴─────────┴───────┴──────────┘
    ┌───────────┬────┬──────┬───────┬───────┬─────────┬────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%   │ 97.5% │ Avg     │ Stdev  │ Min │
    ├───────────┼────┼──────┼───────┼───────┼─────────┼────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 5,000 │ 5,000 │ 4,836.1 │ 890.39 │ 0   │
    └───────────┴────┴──────┴───────┴───────┴─────────┴────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 63

    300k notifications received in 63.04s (300,000 of 300,000 expected), 46.0 MB read
    ```

    </div>

=== "As many as the server takes"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second</span>
            <span class="am-bench-kpi__value">150</span>
            <span class="am-bench-kpi__sub">8,977 calls in 60 s, 10 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">147,974</span>
            <span class="am-bench-kpi__sub">8,985,000 received by 1,000 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">58.5<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 58.5 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">93.6<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 134 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.4 vCPU</b> · Redis <b>0.2 vCPU</b> · whole server busy <b>94 %</b> · load generator busy <b>47 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A broadcast to 1,000 clients, as many as the server takes</span></div>

    ```text
    $ autocannon -c 10 -d 60 -w 5 -l -m POST -b '{"name":"announcements","eventData":{"t":<now>,"type":"announcement","text":"Hello from API Maker"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    10 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬────────┬──────────┬──────────┬────────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%    │ Avg      │ Stdev    │ Max    │
    ├─────────┼───────┼───────┼───────┼────────┼──────────┼──────────┼────────┤
    │ Latency │ 41 ms │ 66 ms │ 94 ms │ 101 ms │ 66.24 ms │ 12.82 ms │ 133 ms │
    └─────────┴───────┴───────┴───────┴────────┴──────────┴──────────┴────────┘
    ┌───────────┬───────┬───────┬─────────┬─────────┬─────────┬─────────┬───────┐
    │ Stat      │ 1%    │ 2.5%  │ 50%     │ 97.5%   │ Avg     │ Stdev   │ Min   │
    ├───────────┼───────┼───────┼─────────┼─────────┼─────────┼─────────┼───────┤
    │ Req/Sec   │ 136   │ 136   │ 149     │ 162     │ 149.62  │ 7.18    │ 136   │
    ├───────────┼───────┼───────┼─────────┼─────────┼─────────┼─────────┼───────┤
    │ Bytes/Sec │ 49 kB │ 49 kB │ 53.7 kB │ 58.3 kB │ 53.9 kB │ 2.58 kB │ 49 kB │
    └───────────┴───────┴───────┴─────────┴─────────┴─────────┴─────────┴───────┘

    Req/Bytes counts sampled once per second.
    # of samples: 300

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 21           │
    ├────────────┼──────────────┤
    │ 0.01       │ 21           │
    ├────────────┼──────────────┤
    │ 0.1        │ 25           │
    ├────────────┼──────────────┤
    │ 1          │ 36           │
    ├────────────┼──────────────┤
    │ 2.5        │ 41           │
    ├────────────┼──────────────┤
    │ 10         │ 51           │
    ├────────────┼──────────────┤
    │ 25         │ 59           │
    ├────────────┼──────────────┤
    │ 50         │ 66           │
    ├────────────┼──────────────┤
    │ 75         │ 73           │
    ├────────────┼──────────────┤
    │ 90         │ 82           │
    ├────────────┼──────────────┤
    │ 97.5       │ 94           │
    ├────────────┼──────────────┤
    │ 99         │ 101          │
    ├────────────┼──────────────┤
    │ 99.9       │ 117          │
    ├────────────┼──────────────┤
    │ 99.99      │ 133          │
    ├────────────┼──────────────┤
    │ 99.999     │ 133          │
    └────────────┴──────────────┘

    9k requests in 60.02s, 3.23 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    1,000 clients subscribed, 63.72s

    ┌──────────┬──────────┬─────────┬──────────┬──────────┬─────────┬──────────┬───────────┐
    │ Stat     │ 2.5%     │ 50%     │ 97.5%    │ 99%      │ Avg     │ Stdev    │ Max       │
    ├──────────┼──────────┼─────────┼──────────┼──────────┼─────────┼──────────┼───────────┤
    │ Delivery │ 31.55 ms │ 58.5 ms │ 86.46 ms │ 93.57 ms │ 58.5 ms │ 13.25 ms │ 133.76 ms │
    └──────────┴──────────┴─────────┴──────────┴──────────┴─────────┴──────────┴───────────┘
    ┌───────────┬────┬──────┬─────────┬─────────┬───────────┬──────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%     │ 97.5%   │ Avg       │ Stdev    │ Min │
    ├───────────┼────┼──────┼─────────┼─────────┼───────────┼──────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 148,920 │ 169,436 │ 143,677.4 │ 28365.51 │ 0   │
    └───────────┴────┴──────┴─────────┴─────────┴───────────┴──────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    8.98M notifications received in 63.72s (8,985,000 of 8,977,000 expected), 1378.6 MB read
    ```

    </div>


### Rows inserted in a table { #insert }

100 clients subscribe to the insert API of a table (`SCHEMA_POST_BULK_INSERT` on `inserts_public`, `getEventData: true`) ; autocannon inserts rows of the [dataset](https://apimaker.dev/json/benchmark_dataset.json) through the [insert API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-save-single-or-multiple-api.html), and every row saved is told to each of the 100 clients, with its columns.

=== "50 calls a second"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second (paced)</span>
            <span class="am-bench-kpi__value">50</span>
            <span class="am-bench-kpi__sub">3,002 calls in 60 s, 10 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">4,933</span>
            <span class="am-bench-kpi__sub">301,100 received by 100 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">18.1<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 18.1 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">30.0<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 39.1 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.2 vCPU</b> · Redis <b>0.0 vCPU</b> · MongoDB <b>0.0 vCPU</b> · whole server busy <b>6 %</b> · load generator busy <b>5 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · Inserts told to 100 clients, 50 inserts a second</span></div>

    ```text
    $ autocannon -c 10 -d 60 -R 50 -l -m POST -b '{"customer_id":1,"first_name":"BENCH","last_name":"INSERT","phone":<now>,"last_update":"2006-02-15T04:34:00.330Z","pincode":111111,"shipping_id":2,"dob":"2022-10-30T03:25:03.000Z","country":"India"}' -H "content-type: application/json" "http://<server>:38246/api/schema/bench/mongodb/am_bench/inserts_public/save-single-or-multiple"
    Running 60s test @ http://<server>:38246/api/schema/bench/mongodb/am_bench/inserts_public/save-single-or-multiple
    10 connections

    ┌─────────┬──────┬──────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 1 ms │ 5 ms │ 15 ms │ 17 ms │ 6.14 ms │ 3.94 ms │ 30 ms │
    └─────────┴──────┴──────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Req/Sec   │ 45      │ 45      │ 50      │ 56      │ 50.04   │ 1.97    │ 45      │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Bytes/Sec │ 27.2 kB │ 27.2 kB │ 30.3 kB │ 33.9 kB │ 30.3 kB │ 1.19 kB │ 27.2 kB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┘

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
    │ 25         │ 3            │
    ├────────────┼──────────────┤
    │ 50         │ 5            │
    ├────────────┼──────────────┤
    │ 75         │ 9            │
    ├────────────┼──────────────┤
    │ 90         │ 12           │
    ├────────────┼──────────────┤
    │ 97.5       │ 15           │
    ├────────────┼──────────────┤
    │ 99         │ 17           │
    ├────────────┼──────────────┤
    │ 99.9       │ 21           │
    ├────────────┼──────────────┤
    │ 99.99      │ 28           │
    ├────────────┼──────────────┤
    │ 99.999     │ 30           │
    └────────────┴──────────────┘

    3k requests in 60.03s, 1.82 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    100 clients subscribed, 64.05s

    ┌──────────┬─────────┬──────────┬──────────┬──────────┬──────────┬─────────┬──────────┐
    │ Stat     │ 2.5%    │ 50%      │ 97.5%    │ 99%      │ Avg      │ Stdev   │ Max      │
    ├──────────┼─────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
    │ Delivery │ 7.84 ms │ 18.08 ms │ 28.05 ms │ 30.02 ms │ 18.13 ms │ 5.05 ms │ 39.14 ms │
    └──────────┴─────────┴──────────┴──────────┴──────────┴──────────┴─────────┴──────────┘
    ┌───────────┬────┬──────┬───────┬───────┬─────────┬─────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%   │ 97.5% │ Avg     │ Stdev   │ Min │
    ├───────────┼────┼──────┼───────┼───────┼─────────┼─────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 5,000 │ 5,000 │ 4,775.8 │ 1000.76 │ 0   │
    └───────────┴────┴──────┴───────┴───────┴─────────┴─────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    301k notifications received in 64.05s (301,100 of 300,200 expected), 94.4 MB read
    ```

    </div>

=== "As many as the server takes"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second</span>
            <span class="am-bench-kpi__value">932</span>
            <span class="am-bench-kpi__sub">55,919 calls in 60 s, 100 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">92,279</span>
            <span class="am-bench-kpi__sub">5,601,600 received by 100 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">370<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 370 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">448<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 518 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.7 vCPU</b> · Redis <b>0.1 vCPU</b> · MongoDB <b>0.6 vCPU</b> · whole server busy <b>95 %</b> · load generator busy <b>37 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · Inserts told to 100 clients, as many as the server takes</span></div>

    ```text
    $ autocannon -c 100 -d 60 -w 5 -l -m POST -b '{"customer_id":1,"first_name":"BENCH","last_name":"INSERT","phone":<now>,"last_update":"2006-02-15T04:34:00.330Z","pincode":111111,"shipping_id":2,"dob":"2022-10-30T03:25:03.000Z","country":"India"}' -H "content-type: application/json" "http://<server>:38246/api/schema/bench/mongodb/am_bench/inserts_public/save-single-or-multiple"
    Running 60s test @ http://<server>:38246/api/schema/bench/mongodb/am_bench/inserts_public/save-single-or-multiple
    100 connections
    5 workers

    ┌─────────┬───────┬────────┬────────┬────────┬───────────┬──────────┬────────┐
    │ Stat    │ 2.5%  │ 50%    │ 97.5%  │ 99%    │ Avg       │ Stdev    │ Max    │
    ├─────────┼───────┼────────┼────────┼────────┼───────────┼──────────┼────────┤
    │ Latency │ 70 ms │ 106 ms │ 147 ms │ 158 ms │ 106.68 ms │ 19.24 ms │ 229 ms │
    └─────────┴───────┴────────┴────────┴────────┴───────────┴──────────┴────────┘
    ┌───────────┬────────┬────────┬────────┬────────┬────────┬─────────┬────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%    │ 97.5%  │ Avg    │ Stdev   │ Min    │
    ├───────────┼────────┼────────┼────────┼────────┼────────┼─────────┼────────┤
    │ Req/Sec   │ 851    │ 856    │ 928    │ 1,004  │ 931.99 │ 45.19   │ 851    │
    ├───────────┼────────┼────────┼────────┼────────┼────────┼─────────┼────────┤
    │ Bytes/Sec │ 515 kB │ 518 kB │ 562 kB │ 608 kB │ 564 kB │ 27.3 kB │ 515 kB │
    └───────────┴────────┴────────┴────────┴────────┴────────┴─────────┴────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 300

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 15           │
    ├────────────┼──────────────┤
    │ 0.01       │ 20           │
    ├────────────┼──────────────┤
    │ 0.1        │ 34           │
    ├────────────┼──────────────┤
    │ 1          │ 60           │
    ├────────────┼──────────────┤
    │ 2.5        │ 70           │
    ├────────────┼──────────────┤
    │ 10         │ 84           │
    ├────────────┼──────────────┤
    │ 25         │ 95           │
    ├────────────┼──────────────┤
    │ 50         │ 106          │
    ├────────────┼──────────────┤
    │ 75         │ 118          │
    ├────────────┼──────────────┤
    │ 90         │ 130          │
    ├────────────┼──────────────┤
    │ 97.5       │ 147          │
    ├────────────┼──────────────┤
    │ 99         │ 158          │
    ├────────────┼──────────────┤
    │ 99.9       │ 190          │
    ├────────────┼──────────────┤
    │ 99.99      │ 213          │
    ├────────────┼──────────────┤
    │ 99.999     │ 229          │
    └────────────┴──────────────┘

    56k requests in 60.03s, 33.8 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    100 clients subscribed, 63.71s

    ┌──────────┬──────────┬───────────┬───────────┬───────────┬───────────┬──────────┬──────────┐
    │ Stat     │ 2.5%     │ 50%       │ 97.5%     │ 99%       │ Avg       │ Stdev    │ Max      │
    ├──────────┼──────────┼───────────┼───────────┼───────────┼───────────┼──────────┼──────────┤
    │ Delivery │ 311.3 ms │ 369.66 ms │ 432.64 ms │ 447.74 ms │ 369.67 ms │ 32.95 ms │ 518.4 ms │
    └──────────┴──────────┴───────────┴───────────┴───────────┴───────────┴──────────┴──────────┘
    ┌───────────┬────┬──────┬────────┬────────┬──────────┬──────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%    │ 97.5%  │ Avg      │ Stdev    │ Min │
    ├───────────┼────┼──────┼────────┼────────┼──────────┼──────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 92,569 │ 98,851 │ 89,871.0 │ 16776.83 │ 0   │
    └───────────┴────┴──────┴────────┴────────┴──────────┴──────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    5.60M notifications received in 63.71s (5,601,600 of 5,591,900 expected), 1756.9 MB read
    ```

    </div>


## With every client connected { #full }

The same runs once more, with 801,972 clients connected and waiting : what a server which is full of WebSocket clients still does.

| | No client, or 10,000 | 801,972 clients connected |
|---|--:|--:|
| A notification for one person, 1,000 a second : delivery p50 | 1.06 ms | **1.22 ms** |
| … p99 | 2.03 ms | **2.44 ms** |
| A notification for one person, as many as the server takes | 13,441 / s | **10,799 / s** |
| Get all with both tokens, 100 connections (autocannon) | 6,072 req/s | **4,767 req/s** |
| … latency p50 / p99 | 16 ms / 30 ms | **18 ms / 105 ms** |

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
            <span class="am-bench-kpi__sub">60,010 received by 801,972 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">1.22<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 1.27 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">2.44<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 6.45 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.8 vCPU</b> · Redis <b>0.0 vCPU</b> · whole server busy <b>25 %</b> · load generator busy <b>13 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, 1,000 a second, every client connected</span></div>

    ```text
    $ autocannon -c 10 -d 60 -R 1000 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    10 connections

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬──────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max  │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼──────┤
    │ Latency │ 0 ms │ 1 ms │ 2 ms  │ 2 ms │ 0.97 ms │ 0.46 ms │ 6 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴──────┘
    ┌───────────┬────────┬────────┬────────┬────────┬────────┬────────┬────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%    │ 97.5%  │ Avg    │ Stdev  │ Min    │
    ├───────────┼────────┼────────┼────────┼────────┼────────┼────────┼────────┤
    │ Req/Sec   │ 999    │ 999    │ 1,000  │ 1,001  │ 1,000  │ 0.26   │ 999    │
    ├───────────┼────────┼────────┼────────┼────────┼────────┼────────┼────────┤
    │ Bytes/Sec │ 357 kB │ 357 kB │ 357 kB │ 357 kB │ 357 kB │ 66.1 B │ 357 kB │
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
    │ 10         │ 0            │
    ├────────────┼──────────────┤
    │ 25         │ 1            │
    ├────────────┼──────────────┤
    │ 50         │ 1            │
    ├────────────┼──────────────┤
    │ 75         │ 1            │
    ├────────────┼──────────────┤
    │ 90         │ 1            │
    ├────────────┼──────────────┤
    │ 97.5       │ 2            │
    ├────────────┼──────────────┤
    │ 99         │ 2            │
    ├────────────┼──────────────┤
    │ 99.9       │ 4            │
    ├────────────┼──────────────┤
    │ 99.99      │ 5            │
    ├────────────┼──────────────┤
    │ 99.999     │ 6            │
    └────────────┴──────────────┘

    61k requests in 60.02s, 21.4 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    801,972 clients subscribed, 64.03s

    ┌──────────┬────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┐
    │ Stat     │ 2.5%   │ 50%     │ 97.5%   │ 99%     │ Avg     │ Stdev   │ Max     │
    ├──────────┼────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Delivery │ 0.7 ms │ 1.22 ms │ 2.14 ms │ 2.44 ms │ 1.27 ms │ 0.38 ms │ 6.45 ms │
    └──────────┴────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┘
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
            <span class="am-bench-kpi__value">10,925</span>
            <span class="am-bench-kpi__sub">655,468 calls in 60 s, 100 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">10,799</span>
            <span class="am-bench-kpi__sub">655,568 received by 801,972 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">7.66<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 8.97 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">43.7<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 173 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.4 vCPU</b> · Redis <b>0.2 vCPU</b> · whole server busy <b>97 %</b> · load generator busy <b>41 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, as many as the server takes, every client connected</span></div>

    ```text
    $ autocannon -c 100 -d 60 -w 5 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    100 connections
    5 workers

    ┌─────────┬──────┬──────┬───────┬───────┬─────────┬─────────┬────────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max    │
    ├─────────┼──────┼──────┼───────┼───────┼─────────┼─────────┼────────┤
    │ Latency │ 4 ms │ 7 ms │ 26 ms │ 43 ms │ 8.62 ms │ 8.63 ms │ 173 ms │
    └─────────┴──────┴──────┴───────┴───────┴─────────┴─────────┴────────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 8,639   │ 8,927   │ 10,903  │ 12,279  │ 10,924.8 │ 669.48 │ 8,635   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 3.08 MB │ 3.18 MB │ 3.89 MB │ 4.38 MB │ 3.9 MB   │ 239 kB │ 3.08 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 300

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 3            │
    ├────────────┼──────────────┤
    │ 1          │ 4            │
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
    │ 97.5       │ 26           │
    ├────────────┼──────────────┤
    │ 99         │ 43           │
    ├────────────┼──────────────┤
    │ 99.9       │ 130          │
    ├────────────┼──────────────┤
    │ 99.99      │ 161          │
    ├────────────┼──────────────┤
    │ 99.999     │ 172          │
    └────────────┴──────────────┘

    656k requests in 60.02s, 234 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    801,972 clients subscribed, 63.71s

    ┌──────────┬─────────┬─────────┬──────────┬──────────┬─────────┬─────────┬───────────┐
    │ Stat     │ 2.5%    │ 50%     │ 97.5%    │ 99%      │ Avg     │ Stdev   │ Max       │
    ├──────────┼─────────┼─────────┼──────────┼──────────┼─────────┼─────────┼───────────┤
    │ Delivery │ 4.69 ms │ 7.66 ms │ 26.29 ms │ 43.68 ms │ 8.97 ms │ 8.56 ms │ 173.44 ms │
    └──────────┴─────────┴─────────┴──────────┴──────────┴─────────┴─────────┴───────────┘
    ┌───────────┬────┬──────┬────────┬────────┬──────────┬─────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%    │ 97.5%  │ Avg      │ Stdev   │ Min │
    ├───────────┼────┼──────┼────────┼────────┼──────────┼─────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 10,884 │ 11,952 │ 10,492.8 │ 2091.47 │ 0   │
    └───────────┴────┴──────┴────────┴────────┴──────────┴─────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    656k notifications received in 63.71s (655,568 of 655,468 expected), 118.5 MB read
    ```

    </div>

=== "Get all with both tokens"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">4,767</span>
            <span class="am-bench-kpi__sub">285,971 requests in 60 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">18<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 20.48 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">105<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 296 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.3 vCPU</b> · Redis <b>0.2 vCPU</b> · MongoDB <b>1.1 vCPU</b> · whole server busy <b>99 %</b> · load generator busy <b>23 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · get all with both tokens · 801,972 WebSocket clients connected</span></div>

    ```text
    $ autocannon -c 100 -d 60 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://<server>:38246/api/schema/bench/mongodb/am_bench/customers"
    Running 60s test @ http://<server>:38246/api/schema/bench/mongodb/am_bench/customers
    100 connections
    5 workers

    ┌─────────┬──────┬───────┬───────┬────────┬──────────┬──────────┬────────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%    │ Avg      │ Stdev    │ Max    │
    ├─────────┼──────┼───────┼───────┼────────┼──────────┼──────────┼────────┤
    │ Latency │ 7 ms │ 18 ms │ 49 ms │ 105 ms │ 20.48 ms │ 17.06 ms │ 296 ms │
    └─────────┴──────┴───────┴───────┴────────┴──────────┴──────────┴────────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 3,613   │ 3,835   │ 4,851   │ 5,159   │ 4,766.67 │ 342.97 │ 3,613   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 9.89 MB │ 10.5 MB │ 13.3 MB │ 14.1 MB │ 13 MB    │ 938 kB │ 9.88 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 300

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
    │ 10         │ 11           │
    ├────────────┼──────────────┤
    │ 25         │ 14           │
    ├────────────┼──────────────┤
    │ 50         │ 18           │
    ├────────────┼──────────────┤
    │ 75         │ 22           │
    ├────────────┼──────────────┤
    │ 90         │ 29           │
    ├────────────┼──────────────┤
    │ 97.5       │ 49           │
    ├────────────┼──────────────┤
    │ 99         │ 105          │
    ├────────────┼──────────────┤
    │ 99.9       │ 220          │
    ├────────────┼──────────────┤
    │ 99.99      │ 263          │
    ├────────────┼──────────────┤
    │ 99.999     │ 279          │
    └────────────┴──────────────┘

    286k requests in 60.02s, 782 MB read
    ```

    </div>


## A restart { #restart }

API Maker was restarted (`systemctl restart api_maker_be`) with 601,479 clients connected : the newest left first, down to 75 % of the 801,972 it held. Every client of a restarted server comes back within the same seconds and waits for its turn with its request in the kernel, about 4 KB each : a server needs that room. It takes what Redis keeps of them out first, then closes every client with the code `1001` (*Server is going away*) ; each client waits one to five seconds, as an application does, connects again with the same tokens and sends its `REGISTER` again. The server which comes back lets 256 clients in at a time and handles the messages of 256 at a time, the others wait for their turn : its memory comes back to what it was, not higher.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--amber">
        <span class="am-bench-kpi__label">Clients dropped</span>
        <span class="am-bench-kpi__value">601,479</span>
        <span class="am-bench-kpi__sub">of 601,479 connected</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">All back after</span>
        <span class="am-bench-kpi__value">189.1<small>s</small></span>
        <span class="am-bench-kpi__sub">the restart itself : 45.7 s</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">A client was away, p50</span>
        <span class="am-bench-kpi__value">76.7<small>s</small></span>
        <span class="am-bench-kpi__sub">its own wait of 1 to 5 s counted</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">A client was away, p99</span>
        <span class="am-bench-kpi__value">173.1<small>s</small></span>
        <span class="am-bench-kpi__sub">the longest : 177 s</span>
    </div>
</div>

After the restart, with the 601,479 clients back : API Maker 2,055 MB (2,495 MB before it), 2,174 MB of memory available. They were then told again, each for itself, 1,000 notifications a second for 60 seconds : **all 60,005 arrived**, in 1.27 ms (p50) and 2.66 ms (p99). A client whose subscription had not come back with it would have been told nothing.

### Every client leaves at once { #leave }

At the end of the run, the 601,479 clients closed their connection in the same second, as when a network or a load balancer in front of the server goes. The server had closed every one of their sockets after **18.0 s**, and Redis held nothing of them any more after **26.9 s**. A socket is closed at once, and Redis is told behind it.

## Questions

### How many WebSocket connections can API Maker hold on 4 shared vCPUs and 8 GB ?

801,972 clients were connected at the same time on this server, each with both tokens and a subscription of its own, with MongoDB, Redis and two sandboxes on the same machine. Memory is what ends first : a client costs about 8.7 KB of the server in all.

### How much memory does a WebSocket client cost ?

About 8.7 KB : 3.3 KB in the API Maker process, 4.4 KB in the Linux kernel (its socket) and 1.1 KB in Redis (its subscription). Measured between 200,000 and 600,000 clients which wait, each connected with both tokens and one subscription.

### How many clients can connect each second ?

7,009 clients a second connected with both tokens, subscribed and left, 100 at a time ; 12,826 a second without a subscription. With a can user connect code on the event : 5,916 a second.

### How fast does a notification reach a client ?

At 1,000 notifications a second, each for one person among 10,000 : 1.06 ms from the HTTP call to the client (p50), 2.03 ms for 99 % of them. With as many calls as the server takes : 13,441 notifications a second.

### Do connected WebSocket clients slow the APIs down ?

Get all with both tokens answered 6,072 requests a second with no WebSocket client, and 4,767 with 801,972 clients connected and waiting. A client which waits costs memory ; its CPU is a ping a minute.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "How many WebSocket connections can API Maker hold on 4 shared vCPUs and 8 GB ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "801,972 clients were connected at the same time on this server, each with both tokens and a subscription of its own, with MongoDB, Redis and two sandboxes on the same machine. Memory is what ends first : a client costs about 8.7 KB of the server in all."
      }
    },
    {
      "@type": "Question",
      "name": "How much memory does a WebSocket client cost ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "About 8.7 KB : 3.3 KB in the API Maker process, 4.4 KB in the Linux kernel (its socket) and 1.1 KB in Redis (its subscription). Measured between 200,000 and 600,000 clients which wait, each connected with both tokens and one subscription."
      }
    },
    {
      "@type": "Question",
      "name": "How many clients can connect each second ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "7,009 clients a second connected with both tokens, subscribed and left, 100 at a time ; 12,826 a second without a subscription. With a can user connect code on the event : 5,916 a second."
      }
    },
    {
      "@type": "Question",
      "name": "How fast does a notification reach a client ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "At 1,000 notifications a second, each for one person among 10,000 : 1.06 ms from the HTTP call to the client (p50), 2.03 ms for 99 % of them. With as many calls as the server takes : 13,441 notifications a second."
      }
    },
    {
      "@type": "Question",
      "name": "Do connected WebSocket clients slow the APIs down ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Get all with both tokens answered 6,072 requests a second with no WebSocket client, and 4,767 with 801,972 clients connected and waiting. A client which waits costs memory ; its CPU is a ping a minute."
      }
    }
  ]
}
</script>
