---
title: "API Maker WebSocket benchmark : 4 vCPU, 8 GB RAM (Linode dedicated CPU)"
description: "API Maker WebSockets on 4 dedicated vCPUs, 8 GB (Linode) : 795,888 clients connected at once, 9 KB each, 6,627 new clients a second, with memory and outputs."
keywords: API Maker WebSocket benchmark, WebSocket connections, concurrent connections, 4 vCPU, 8 GB RAM, Linode dedicated CPU, memory per connection, notifications per second, can user connect code, emitEventWS, autocannon, real-time, Rust WebSocket server
---

<nav class="am-bench-switch" aria-label="WebSocket benchmark servers"><div class="am-bench-switch__row am-bench-switch__row--shared"><span class="am-bench-switch__group">Shared CPU</span><div class="am-bench-switch__items"><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html">1 vCPU<small>1 GB · 26k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html">2 vCPU<small>4 GB · 338k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html">4 vCPU<small>8 GB · 802k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html">8 vCPU<small>32 GB · 3.66M clients</small></a></div></div><div class="am-bench-switch__row am-bench-switch__row--dedicated"><span class="am-bench-switch__group">Dedicated CPU</span><div class="am-bench-switch__items"><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html">2 vCPU<small>4 GB · 338k clients</small></a><a class="am-bench-switch__item is-current" href="/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html" aria-current="page">4 vCPU<small>8 GB · 796k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html">8 vCPU<small>16 GB · 1.73M clients</small></a></div></div><div class="am-bench-switch__row am-bench-switch__row--compare"><span class="am-bench-switch__group">Compare</span><div class="am-bench-switch__items"><a class="am-bench-switch__item am-bench-switch__item--all" href="/v4/docs/benchmarks/websockets/index.html">WebSockets<small>the answers</small></a><a class="am-bench-switch__item am-bench-switch__item--all" href="/v4/docs/benchmarks/websockets/summary.html">All results<small>every server side by side</small></a><a class="am-bench-switch__item am-bench-switch__item--all" href="/v4/docs/benchmarks/websockets/scaling.html">Scale to N users<small>one server or many</small></a></div></div></nav>

<div class="am-hero am-bench-hero">
    <div class="am-hero__eyebrow"><i></i> WebSocket benchmark · Linode (Akamai Cloud) · Dedicated CPU · 14 October 2026</div>
    <h1 class="am-hero__title">4 vCPU, 8 GB RAM : <span>795,888 WebSocket clients</span> connected at once.</h1>
    <p class="am-hero__lead">API Maker 4.0.0 on a Linode Dedicated 8 GB (g6-dedicated-4) : 4 dedicated vCPUs and 8 GB of RAM at $72 a month, its MongoDB and Redis on the same machine. A second server opened WebSocket clients, each with both tokens and a subscription of its own, until the memory of the server was full, while autocannon made the calls which notify them : every run 60 seconds, the memory and CPU of every part sampled each second.</p>
    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Clients connected</span>
            <span class="am-bench-kpi__value">795,888</span>
            <span class="am-bench-kpi__sub">the memory was full : 1,024 MB left</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Memory per client</span>
            <span class="am-bench-kpi__value">8.7<small>KB</small></span>
            <span class="am-bench-kpi__sub">API Maker 3.3 · kernel 4.4 · Redis 1.1</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">New clients / second</span>
            <span class="am-bench-kpi__value">6,627</span>
            <span class="am-bench-kpi__sub">both tokens and a subscription · 12,535 without one</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Notification delivered in</span>
            <span class="am-bench-kpi__value">1.04<small>ms</small></span>
            <span class="am-bench-kpi__sub">p50 at 1,000 a second · p99 2.03 ms</span>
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
| API Maker | 4.0.0 : release build of api_maker_be_rust 423a34c with the new WebSocket core of 14 October 2026 (opt-level 3, fat LTO), installed by its installer (https://apimaker.dev/v4/install.sh), no reverse proxy |
| Settings | the defaults of the installer : one worker thread per vCPU, up to 2,032,896 open files for the service (`LimitNOFILE`), and the sandboxes kept running for the whole run (removeSandboxInactiveSinceMinutes 1440) |
| Network limits | as the installer sets them : 2,032,896 connections tracked by the firewall of Linux (`net.netfilter.nf_conntrack_max`), 16,384 waiting to be accepted (`net.core.somaxconn`). The memory of all its TCP connections together : raised by API Maker as the clients came, to 1.9 GB at the most (`net.ipv4.tcp_mem`, 25 % of the memory ; Linux gives 9 %) |
| Databases | MongoDB 8.0.10 (the MongoDB of API Maker, a replica set of one member, in Docker) · Redis 7.0.5 (the Redis of API Maker, in Docker) : on the same server. No other database runs |
| Sandboxes | TypeScript on Node.js 24.21.0 (an image of 404 MB built by API Maker), 2 sandboxes of the account (its sandbox count) |
| Load generator | Dedicated 16 GB (g6-dedicated-8) : AMD EPYC 7642 48-Core Processor, 8 dedicated vCPUs, Ubuntu 24.04.4 LTS. The WebSocket clients : am_ws_load, a program in Rust made for these benchmarks, a socket and a task per client, from 41 addresses of the load generator. The HTTP calls : Node.js 24.21.0, autocannon 8.0.0 |
| Network | A VLAN of the same data centre, round trip 0.38 ms (ping) |
| Date | 14 October 2026, 03:18 to 03:58 UTC |

</div>

Only what the run needs was running : API Maker and its two sandboxes, its MongoDB and its Redis. API Maker was restarted and the swap emptied before the run. How every number was taken : [How the WebSocket benchmarks are made](/v4/docs/benchmarks/websockets/methodology.html). Every server side by side : [All results](/v4/docs/benchmarks/websockets/summary.html). The APIs of this server : [4 vCPU · 8 GB, API benchmark](/v4/docs/benchmarks/linode-dedicated-4-vcpu-8gb.html).

## The data

- **The clients** connect to `ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>` : the token of an API user, and the token of a person, a row of the `customers` table of the [benchmark dataset](https://apimaker.dev/json/benchmark_dataset.json) (`https://apimaker.dev/json/benchmark_dataset.json`) made by a DB token generator. API Maker checks both.
- **A subscription** is one `REGISTER` for the custom WebSocket event `order-updates` with a condition of its own : `{ conditionType: 'RESPONSE', criteria: { recipientId: '<the number of the client>' } }`. It is the way [one notification reaches one person](/v4/docs/pages/web-socket-event-page.html).
- **A notification** for one person is 141 bytes ; a row of the dataset told to the clients of a table is 321 bytes.
- **The tables** are the ones of the [API benchmarks](/v4/docs/benchmarks/methodology.html#the-data), in MongoDB : ten rows of customers, ten columns each.

## Results at a glance

<figure class="am-bench-chart" aria-label="New clients per second">
    <figcaption class="am-bench-chart__head"><strong>New clients per second</strong></figcaption>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#connect-1-token">Connect : the token of the API user</a><small></small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:85.0%"></span><span class="am-bench-bar__value">13,849</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#connect-2-tokens">Connect : both tokens</a><small></small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:76.9%"></span><span class="am-bench-bar__value">12,535</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#subscribe">Connect with both tokens and subscribe</a><small></small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:40.7%"></span><span class="am-bench-bar__value">6,627</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#can-user-connect">Subscribe to an event with a can user connect code</a><small>the code ran in the server</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:34.0%"></span><span class="am-bench-bar__value">5,533</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#can-user-connect-database">Subscribe : the code reads the database</a><small>the code ran in the sandbox</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:12.6%"></span><span class="am-bench-bar__value">2,046</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#can-user-connect-sandbox">Subscribe : the code reads the clock</a><small>the code ran in the sandbox</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:27.6%"></span><span class="am-bench-bar__value">4,505</span></span></span></div>
    <p class="am-bench-chart__note">100 clients at a time connect, are let in and leave, for 60 seconds.</p>
</figure>

<figure class="am-bench-chart" aria-label="Notifications per second">
    <figcaption class="am-bench-chart__head"><strong>Notifications per second</strong></figcaption>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#one-person">A notification for one person</a><small>13,049 calls / second</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:9.2%"></span><span class="am-bench-bar__value">12,791</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#broadcast">A broadcast</a><small>120 calls / second</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:85.0%"></span><span class="am-bench-bar__value">117,698</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#insert">Rows inserted in a table</a><small>779 calls / second</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:55.3%"></span><span class="am-bench-bar__value">76,505</span></span></span></div>
    <p class="am-bench-chart__note">As many calls as the server takes : what the clients received each second.</p>
</figure>

## How many clients fit { #capacity }

Clients connect 4,000 a second, level after level, each with both tokens and a subscription of its own ; at each level they wait 30 seconds while the server is sampled (the level the run stops at, 60). The run stopped adding clients at **795,888** : the memory of the server was full. 922 MB of its 7,941 MB were still counted as available, and Linux had moved 537 MB to the swap since the clients began to connect, to make that room : 385 MB were left (the run stops when what is available, less what Linux moved to the swap since the clients began to connect, is under 5 % of the memory of the server).

<div class="am-diagram">
<svg viewBox="0 0 760 230" role="img" aria-label="The run of this server, second after second : the WebSocket clients connected, up to 795,888, and the memory the server used, up to 7,040 MB of 7,941 MB.">
<title>Clients connected and memory used during the run</title>
<path d="M52 200.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="203" text-anchor="end" class="am-d__x am-d__c--blue">0</text><text x="714" y="203" class="am-d__x am-d__c--green">0 MB</text><path d="M52 154.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="157" text-anchor="end" class="am-d__x am-d__c--blue">199k</text><text x="714" y="157" class="am-d__x am-d__c--green">1.9 GB</text><path d="M52 108.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="111" text-anchor="end" class="am-d__x am-d__c--blue">398k</text><text x="714" y="111" class="am-d__x am-d__c--green">3.9 GB</text><path d="M52 62.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="65" text-anchor="end" class="am-d__x am-d__c--blue">597k</text><text x="714" y="65" class="am-d__x am-d__c--green">5.8 GB</text><path d="M52 16.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="19" text-anchor="end" class="am-d__x am-d__c--blue">796k</text><text x="714" y="19" class="am-d__x am-d__c--green">7.8 GB</text>
<polyline points="52.0,180.0 53.9,180.4 55.8,180.3 57.8,180.3 59.7,180.2 61.6,178.8 63.5,178.6 65.5,178.6 67.4,178.5 69.3,178.5 71.2,178.5 73.2,178.4 75.1,178.6 77.0,178.4 78.9,178.2 80.9,178.2 82.8,178.0 84.7,177.7 86.6,177.2 88.6,176.7 90.5,176.3 92.4,176.0 94.3,175.9 96.2,176.2 98.2,176.1 100.1,176.1 102.0,176.1 103.9,176.0 105.9,176.0 107.8,175.9 109.7,176.1 111.6,176.1 113.6,176.0 115.5,176.0 117.4,176.1 119.3,176.1 121.3,176.1 123.2,176.0 125.1,176.0 127.0,176.1 129.0,176.3 130.9,176.5 132.8,176.7 134.7,176.7 136.6,176.9 138.6,177.0 140.5,177.0 142.4,177.0 144.3,177.2 146.3,177.1 148.2,177.3 150.1,177.5 152.0,177.5 154.0,177.4 155.9,177.6 157.8,177.5 159.7,177.5 161.7,177.4 163.6,177.2 165.5,169.4 167.4,168.7 169.3,168.8 171.3,169.2 173.2,169.2 175.1,168.9 177.0,168.3 179.0,168.2 180.9,168.2 182.8,168.2 184.7,168.2 186.7,168.1 188.6,168.1 190.5,168.0 192.4,167.8 194.4,167.6 196.3,167.5 198.2,167.4 200.1,167.4 202.1,167.4 204.0,167.4 205.9,167.2 207.8,166.2 209.7,166.2 211.7,166.2 213.6,166.2 215.5,165.8 217.4,165.9 219.4,166.8 221.3,166.8 223.2,166.7 225.1,167.1 227.1,167.1 229.0,167.1 230.9,167.1 232.8,167.0 234.8,167.0 236.7,167.0 238.6,166.8 240.5,166.7 242.5,166.7 244.4,166.6 246.3,166.5 248.2,166.4 250.1,166.4 252.1,166.4 254.0,166.3 255.9,166.3 257.8,166.4 259.8,166.4 261.7,166.2 263.6,166.3 265.5,166.3 267.5,166.2 269.4,166.2 271.3,166.4 273.2,166.4 275.2,166.5 277.1,166.2 279.0,166.1 280.9,166.1 282.9,166.3 284.8,166.5 286.7,166.7 288.6,166.7 290.5,166.7 292.5,166.7 294.4,166.7 296.3,166.6 298.2,166.7 300.2,166.6 302.1,166.7 304.0,166.7 305.9,167.0 307.9,166.9 309.8,166.9 311.7,166.9 313.6,166.9 315.6,166.9 317.5,166.8 319.4,166.9 321.3,166.7 323.2,166.7 325.2,166.8 327.1,166.8 329.0,166.5 330.9,166.3 332.9,166.3 334.8,166.2 336.7,166.2 338.6,166.1 340.6,165.9 342.5,165.7 344.4,165.7 346.3,165.6 348.3,165.5 350.2,165.5 352.1,165.5 354.0,160.7 356.0,158.9 357.9,158.9 359.8,158.9 361.7,158.8 363.6,158.2 365.6,154.0 367.5,150.4 369.4,149.8 371.3,149.8 373.3,149.8 375.2,149.8 377.1,149.4 379.0,148.9 381.0,147.9 382.9,147.4 384.8,147.5 386.7,147.2 388.7,147.2 390.6,147.2 392.5,145.9 394.4,146.4 396.4,145.8 398.3,146.2 400.2,146.2 402.1,146.6 404.0,146.7 406.0,146.3 407.9,147.2 409.8,147.5 411.7,147.9 413.7,148.2 415.6,148.2 417.5,148.2 419.4,145.6 421.4,140.0 423.3,134.5 425.2,130.7 427.1,130.6 429.1,130.6 431.0,130.3 432.9,130.4 434.8,128.1 436.8,122.8 438.7,117.3 440.6,110.3 442.5,112.0 444.4,112.0 446.4,112.0 448.3,112.0 450.2,110.8 452.1,106.0 454.1,102.7 456.0,97.4 457.9,95.8 459.8,95.8 461.8,95.8 463.7,95.7 465.6,94.9 467.5,91.4 469.5,86.4 471.4,79.6 473.3,77.4 475.2,77.4 477.1,77.2 479.1,77.1 481.0,77.1 482.9,73.4 484.8,67.8 486.8,63.0 488.7,58.4 490.6,57.9 492.5,58.0 494.5,57.8 496.4,57.5 498.3,55.6 500.2,51.2 502.2,46.5 504.1,42.2 506.0,42.0 507.9,42.1 509.9,42.0 511.8,45.0 513.7,50.9 515.6,46.0 517.5,42.9 519.5,38.8 521.4,37.1 523.3,36.9 525.2,36.9 527.2,37.4 529.1,37.1 531.0,42.9 532.9,42.9 534.9,42.9 536.8,43.1 538.7,44.0 540.6,43.9 542.6,43.9 544.5,43.9 546.4,44.0 548.3,43.9 550.3,43.9 552.2,43.9 554.1,43.9 556.0,43.8 557.9,43.8 559.9,43.8 561.8,43.9 563.7,43.9 565.6,43.8 567.6,44.1 569.5,44.1 571.4,44.1 573.3,44.1 575.3,44.1 577.2,43.7 579.1,43.5 581.0,43.5 583.0,43.5 584.9,42.9 586.8,42.9 588.7,42.6 590.7,42.5 592.6,42.5 594.5,42.7 596.4,42.6 598.3,42.5 600.3,42.6 602.2,42.5 604.1,42.6 606.0,40.8 608.0,54.1 609.9,61.0 611.8,68.5 613.7,69.5 615.7,70.8 617.6,71.1 619.5,59.5 621.4,63.1 623.4,80.2 627.2,81.4 631.0,173.7 633.0,161.9 634.9,162.2 636.8,149.5 638.7,135.2 640.7,129.5 642.6,114.5 644.5,109.3 646.4,106.6 648.4,103.7 650.3,97.1 652.2,90.5 654.1,87.4 656.1,87.5 658.0,87.3 659.9,87.0 661.8,86.4 663.8,87.3 665.7,77.6 667.6,69.8 669.5,67.3 671.4,66.7 673.4,66.8 675.3,66.8 677.2,66.5 679.1,66.3 681.1,66.4 683.0,66.7 684.9,66.8 686.8,66.8 688.8,66.6 690.7,66.6 692.6,66.7 694.5,67.0 696.5,67.0 698.4,67.0 700.3,66.9 702.2,50.2 704.2,50.6 706.1,47.3 708.0,102.2" class="am-d__wire am-d__wire--ok" stroke-width="1.6"/>
<polyline points="52.0,200.0 53.9,200.0 55.8,200.0 57.8,200.0 59.7,200.0 61.6,200.0 63.5,200.0 65.5,200.0 67.4,200.0 69.3,200.0 71.2,200.0 73.2,200.0 75.1,200.0 77.0,200.0 78.9,200.0 80.9,200.0 82.8,200.0 84.7,200.0 86.6,200.0 88.6,200.0 90.5,200.0 92.4,200.0 94.3,200.0 96.2,200.0 98.2,200.0 100.1,200.0 102.0,200.0 103.9,200.0 105.9,200.0 107.8,200.0 109.7,200.0 111.6,200.0 113.6,200.0 115.5,200.0 117.4,200.0 119.3,200.0 121.3,200.0 123.2,200.0 125.1,200.0 127.0,200.0 129.0,200.0 130.9,200.0 132.8,200.0 134.7,200.0 136.6,200.0 138.6,200.0 140.5,200.0 142.4,200.0 144.3,200.0 146.3,200.0 148.2,200.0 150.1,200.0 152.0,200.0 154.0,200.0 155.9,200.0 157.8,200.0 159.7,200.0 161.7,200.0 163.6,200.0 165.5,200.0 167.4,200.0 169.3,200.0 171.3,200.0 173.2,200.0 175.1,200.0 177.0,200.0 179.0,200.0 180.9,200.0 182.8,200.0 184.7,200.0 186.7,200.0 188.6,200.0 190.5,200.0 192.4,200.0 194.4,200.0 196.3,200.0 198.2,200.0 200.1,200.0 202.1,200.0 204.0,200.0 205.9,199.8 207.8,197.7 209.7,197.7 211.7,197.7 213.6,197.7 215.5,197.7 217.4,197.7 219.4,197.7 221.3,197.7 223.2,197.7 225.1,197.7 227.1,197.7 229.0,197.7 230.9,197.7 232.8,197.7 234.8,197.7 236.7,197.7 238.6,197.7 240.5,197.7 242.5,197.7 244.4,197.7 246.3,197.7 248.2,197.7 250.1,197.7 252.1,197.7 254.0,197.7 255.9,197.7 257.8,197.7 259.8,197.7 261.7,197.5 263.6,197.5 265.5,197.5 267.5,197.5 269.4,197.5 271.3,197.5 273.2,197.5 275.2,197.5 277.1,197.5 279.0,197.5 280.9,197.5 282.9,197.5 284.8,197.5 286.7,197.5 288.6,197.5 290.5,197.5 292.5,197.5 294.4,197.5 296.3,197.5 298.2,197.5 300.2,197.5 302.1,197.5 304.0,197.5 305.9,197.7 307.9,197.7 309.8,197.7 311.7,197.7 313.6,197.7 315.6,197.7 317.5,197.7 319.4,197.7 321.3,197.7 323.2,197.7 325.2,197.7 327.1,197.7 329.0,197.7 330.9,197.7 332.9,197.7 334.8,197.7 336.7,197.7 338.6,197.7 340.6,197.7 342.5,197.7 344.4,197.7 346.3,197.7 348.3,197.7 350.2,197.7 352.1,197.7 354.0,191.6 356.0,188.4 357.9,188.4 359.8,188.4 361.7,188.4 363.6,188.4 365.6,183.0 367.5,176.9 369.4,176.9 371.3,176.9 373.3,176.9 375.2,176.9 377.1,176.9 379.0,176.9 381.0,176.9 382.9,176.9 384.8,176.9 386.7,176.9 388.7,176.9 390.6,176.9 392.5,176.9 394.4,176.9 396.4,176.9 398.3,176.9 400.2,176.9 402.1,176.9 404.0,176.9 406.0,176.9 407.9,176.9 409.8,176.9 411.7,176.9 413.7,176.9 415.6,176.9 417.5,176.9 419.4,173.1 421.4,166.7 423.3,160.2 425.2,153.8 427.1,153.8 429.1,153.8 431.0,153.8 432.9,153.8 434.8,151.5 436.8,145.0 438.7,138.5 440.6,132.2 442.5,130.6 444.4,130.6 446.4,130.6 448.3,130.6 450.2,130.1 452.1,123.6 454.1,117.1 456.0,110.6 457.9,107.5 459.8,107.5 461.8,107.5 463.7,107.5 465.6,107.5 467.5,102.0 469.5,95.6 471.4,89.2 473.3,84.4 475.2,84.4 477.1,84.4 479.1,84.4 481.0,84.4 482.9,80.8 484.8,74.4 486.8,68.0 488.7,61.5 490.6,61.3 492.5,61.3 494.5,61.3 496.4,61.3 498.3,59.5 500.2,53.0 502.2,46.5 504.1,40.1 506.0,38.2 507.9,38.2 509.9,38.2 511.8,38.2 513.7,38.2 515.6,32.1 517.5,25.7 519.5,19.2 521.4,16.0 523.3,16.0 525.2,16.0 527.2,16.0 529.1,16.0 531.0,16.0 532.9,16.0 534.9,16.0 536.8,16.0 538.7,16.0 540.6,16.0 542.6,16.0 544.5,16.0 546.4,16.0 548.3,16.0 550.3,16.0 552.2,16.0 554.1,16.0 556.0,16.0 557.9,16.0 559.9,16.0 561.8,16.0 563.7,16.0 565.6,16.0 567.6,16.0 569.5,16.0 571.4,16.0 573.3,16.0 575.3,16.0 577.2,16.0 579.1,16.0 581.0,16.0 583.0,16.0 584.9,16.0 586.8,16.0 588.7,16.0 590.7,16.0 592.6,16.0 594.5,16.0 596.4,16.0 598.3,16.0 600.3,16.0 602.2,16.0 604.1,16.0 606.0,30.6 608.0,62.0 609.9,62.0 611.8,62.0 613.7,62.0 615.7,62.0 617.6,62.0 619.5,62.0 621.4,62.0 623.4,95.0 627.2,146.2 631.0,194.2 633.0,200.0 634.9,199.8 636.8,199.0 638.7,197.9 640.7,178.8 642.6,177.9 644.5,162.9 646.4,138.2 648.4,113.7 650.3,109.2 652.2,105.7 654.1,90.6 656.1,90.6 658.0,90.6 659.9,90.6 661.8,90.6 663.8,90.6 665.7,89.5 667.6,88.6 669.5,69.8 671.4,62.0 673.4,62.0 675.3,62.0 677.2,62.0 679.1,62.0 681.1,62.0 683.0,62.0 684.9,62.0 686.8,62.0 688.8,62.0 690.7,62.0 692.6,62.0 694.5,62.0 696.5,62.0 698.4,62.0 700.3,62.0 702.2,62.6 704.2,168.2 706.1,200.0 708.0,200.0" class="am-d__wire am-d__wire--req" stroke-width="1.8"/>
<text x="52.0" y="218" text-anchor="middle" class="am-d__x">0 min</text><text x="167.4" y="218" text-anchor="middle" class="am-d__x">7 min</text><text x="282.9" y="218" text-anchor="middle" class="am-d__x">14 min</text><text x="398.3" y="218" text-anchor="middle" class="am-d__x">21 min</text><text x="513.7" y="218" text-anchor="middle" class="am-d__x">28 min</text><text x="629.1" y="218" text-anchor="middle" class="am-d__x">35 min</text>
<text x="52" y="11" class="am-d__tag am-d__c--blue">clients connected</text>
<text x="708" y="11" text-anchor="end" class="am-d__tag am-d__c--green">memory used, of 7.8 GB</text>
</svg>
</div>

<div class="am-bench-stack-legend"><span><i class="am-bench-stack__seg--am"></i>API Maker</span><span><i class="am-bench-stack__seg--mongo"></i>MongoDB of API Maker</span><span><i class="am-bench-stack__seg--redis"></i>Redis</span><span><i class="am-bench-stack__seg--sandbox"></i>Sandboxes</span><span><i class="am-bench-stack__seg--os"></i>Linux : its sockets, Docker, the rest</span><span><i class="am-bench-stack__seg--free"></i>Available</span></div>

<div class="am-bench-mem"><span class="am-bench-mem__name">No client</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">at rest</span><div class="am-bench-stack" role="img" aria-label="No client : 852 MB of 7941 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:1.5%" title="API Maker : 118 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:1.5%" title="MongoDB of API Maker : 123 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.0%" title="Redis : 3 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:0.7%" title="Sandboxes : 55 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:7.0%" title="Linux : its sockets, Docker, the rest : 553 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">10,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="10,000 clients : 1,457 MB of 7941 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:2.0%" title="API Maker : 156 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:2.0%" title="MongoDB of API Maker : 158 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.2%" title="Redis : 13 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:6.0%" title="Sandboxes : 480 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:8.2%" title="Linux : its sockets, Docker, the rest : 650 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">50,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="50,000 clients : 1,775 MB of 7941 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:3.6%" title="API Maker : 286 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:2.6%" title="MongoDB of API Maker : 206 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.7%" title="Redis : 54 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:6.0%" title="Sandboxes : 479 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:9.4%" title="Linux : its sockets, Docker, the rest : 750 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">100,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="100,000 clients : 2,164 MB of 7941 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:5.5%" title="API Maker : 440 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:2.6%" title="MongoDB of API Maker : 203 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:1.3%" title="Redis : 107 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:6.0%" title="Sandboxes : 479 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:11.8%" title="Linux : its sockets, Docker, the rest : 935 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">200,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="200,000 clients : 3,001 MB of 7941 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:9.6%" title="API Maker : 766 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:2.6%" title="MongoDB of API Maker : 203 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:2.6%" title="Redis : 209 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:6.0%" title="Sandboxes : 479 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:16.9%" title="Linux : its sockets, Docker, the rest : 1,344 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">300,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="300,000 clients : 3,798 MB of 7941 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:13.7%" title="API Maker : 1,086 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:2.6%" title="MongoDB of API Maker : 203 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:4.1%" title="Redis : 323 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:6.0%" title="Sandboxes : 479 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:21.5%" title="Linux : its sockets, Docker, the rest : 1,707 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">400,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="400,000 clients : 4,499 MB of 7941 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:17.5%" title="API Maker : 1,389 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:2.6%" title="MongoDB of API Maker : 203 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:5.3%" title="Redis : 418 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:6.0%" title="Sandboxes : 479 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:25.3%" title="Linux : its sockets, Docker, the rest : 2,010 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">500,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="500,000 clients : 5,299 MB of 7941 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:21.8%" title="API Maker : 1,732 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:2.6%" title="MongoDB of API Maker : 203 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:6.5%" title="Redis : 514 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:6.0%" title="Sandboxes : 479 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:29.9%" title="Linux : its sockets, Docker, the rest : 2,371 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">600,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="600,000 clients : 6,135 MB of 7941 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:25.6%" title="API Maker : 2,031 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:2.6%" title="MongoDB of API Maker : 203 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:8.1%" title="Redis : 643 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:6.0%" title="Sandboxes : 479 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:35.0%" title="Linux : its sockets, Docker, the rest : 2,779 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">700,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="700,000 clients : 6,758 MB of 7941 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:29.0%" title="API Maker : 2,300 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:2.3%" title="MongoDB of API Maker : 183 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:9.3%" title="Redis : 736 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:4.9%" title="Sandboxes : 386 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:39.7%" title="Linux : its sockets, Docker, the rest : 3,152 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">795,888 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="795,888 clients : 6,917 MB of 7941 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:31.2%" title="API Maker : 2,474 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:0.8%" title="MongoDB of API Maker : 66 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:10.1%" title="Redis : 802 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:2.6%" title="Sandboxes : 203 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:42.5%" title="Linux : its sockets, Docker, the rest : 3,372 MB"></span></div></div></div>

| Clients | API Maker | Redis | Kernel | MongoDB | Sandboxes | Server, used | Available | Swap | CPU busy |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| None (at rest) | 118 | 1 | 224 | 123 | 55 | **852** | 7,090 | 0 | 0.8 % |
| **10,000** | 156 | 12 | 322 | 158 | 480 | **1,457** | 6,485 | 0 | 1.6 % |
| **50,000** | 286 | 52 | 457 | 206 | 479 | **1,775** | 6,166 | 0 | 1.4 % |
| **100,000** | 440 | 103 | 681 | 203 | 479 | **2,164** | 5,777 | 0 | 2.8 % |
| **200,000** | 766 | 203 | 1,129 | 203 | 479 | **3,001** | 4,940 | 0 | 4.1 % |
| **300,000** | 1,086 | 313 | 1,579 | 203 | 479 | **3,798** | 4,143 | 0 | 5.7 % |
| **400,000** | 1,389 | 406 | 2,007 | 203 | 479 | **4,499** | 3,442 | 0 | 10.1 % |
| **500,000** | 1,732 | 498 | 2,430 | 203 | 479 | **5,299** | 2,643 | 0 | 13.0 % |
| **600,000** | 2,031 | 625 | 2,848 | 203 | 479 | **6,135** | 1,806 | 0 | 16.6 % |
| **700,000** | 2,300 | 716 | 3,276 | 183 | 386 | **6,758** | 1,184 | 124 | 18.8 % |
| **795,888** | 2,474 | 806 | 3,691 | 66 | 203 | **6,917** | 1,024 | 594 | 19.3 % |

Memory in MB. API Maker is the resident memory of its process ; Redis is the memory of its data (`used_memory`) ; the kernel of Linux keeps every socket and every tracked connection in its slab ; a container is counted the way `docker stats` counts it. CPU busy is the whole server while the clients wait : the server pings every client once a minute, and each answers.

### Memory when the server is full { #memory-at-full }

With **795,888 clients** connected and waiting, of the 7,941 MB of the server :

| Part | At rest, no client | 795,888 clients | More |
|---|--:|--:|--:|
| **API Maker** (process) | 118 MB | **2,474 MB** | + 2,356 MB |
| Redis (container) | 3 MB | **802 MB** | + 799 MB |
| Linux kernel : sockets, tracked connections (slab) | 224 MB | **3,691 MB** | + 3,467 MB |
| MongoDB of API Maker (container) | 123 MB | **66 MB** | − 57 MB |
| Sandboxes (2 containers) | 55 MB | **203 MB** | + 148 MB |
| **Whole server**, used | 852 MB | **6,917 MB** | + 6,066 MB |
| Available | 7,090 MB | **1,024 MB** | |
| Swap used | 0 MB | **594 MB** | |
| Open files of API Maker | 28 | **795,920** | |
| Keys of Redis · channels it listens on | 13 · 5 | **1,591,792 · 795,893** | |

MongoDB and the sandboxes grew during the runs before this one (the inserts, the code of the events), not with the clients.

### What a client costs { #per-client }

Between 200,000 and 600,000 clients (5 levels), each client more cost the server **8.7 KB** :

| Where | Per client | What it is |
|---|--:|---|
| **API Maker** | **3.3 KB** | The client itself : its socket and the one task which reads it, its tokens and what they said, its subscription and the channel it is told on. |
| Linux kernel | 4.4 KB | The TCP socket, and the entry of the connection in the table of the firewall (Docker makes Linux track every connection). |
| Redis | 1.1 KB | The subscription : its key, its place in the list of its condition, and the channel API Maker listens on. |
| **In all** | **8.7 KB** | 120,250 clients per GB of memory. |

Measured over the levels at which nothing was in the swap. The memory the whole server had available went down by 8.0 KB per client : MongoDB, the sandboxes and the cache of files give some back while the clients take theirs.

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
        <span class="am-bench-kpi__value">1.39<small>s</small></span>
        <span class="am-bench-kpi__sub">until the last client read it</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Half of them told after</span>
        <span class="am-bench-kpi__value">889<small>ms</small></span>
        <span class="am-bench-kpi__sub">the first after 376 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--purple">
        <span class="am-bench-kpi__label">Clients told / second</span>
        <span class="am-bench-kpi__value">72,124</span>
        <span class="am-bench-kpi__sub">one call, every client</span>
    </div>
</div>

| Broadcast | Clients told | The call answered after | The first client | Half of them | 99 % of them | The last one | Clients told a second |
|---|--:|--:|--:|--:|--:|--:|--:|
| 1 | 100,000 of 100,000 | 1.45 s | 453 ms | 942 ms | 1,435 ms | **1,447 ms** | 69,113 |
| 2 | 100,000 of 100,000 | 1.39 s | 376 ms | 889 ms | 1,373 ms | **1,387 ms** | 72,124 |
| 3 | 100,000 of 100,000 | 1.40 s | 365 ms | 861 ms | 1,390 ms | **1,402 ms** | 71,334 |

One call of the emit event WS API tells every client : API Maker asks Redis for the clients of the event, publishes the notification for each of them, and the server which holds a client sends it. The times are counted from the moment the call is written to the moment a client reads its notification.

| Memory, 100,000 clients | One subscription each | Two subscriptions each | A subscription more, per client |
|---|--:|--:|--:|
| API Maker | 440 MB | 484 MB | 0.5 KB |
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
        <span class="am-bench-kpi__value">13,849</span>
        <span class="am-bench-kpi__sub">831,768 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">4.28<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 4.28 ms · TCP 0.28 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">8.27<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 30.5 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.8 vCPU</b> · MongoDB <b>0.0 vCPU</b> · whole server busy <b>97 %</b> · load generator busy <b>59 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Connect : the token of the API user · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>"
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, leave

┌─────────────┬─────────┬─────────┬─────────┬──────────┬─────────┬─────────┬──────────┐
│ Stat        │ 2.5%    │ 50%     │ 97.5%   │ 99%      │ Avg     │ Stdev   │ Max      │
├─────────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┼──────────┤
│ TCP connect │ 0.19 ms │ 0.28 ms │ 1.02 ms │ 1.96 ms  │ 0.36 ms │ 0.44 ms │ 20.85 ms │
├─────────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┼──────────┤
│ CONNECTED   │ 1.5 ms  │ 4.28 ms │ 7.49 ms │ 8.27 ms  │ 4.31 ms │ 1.61 ms │ 30.5 ms  │
├─────────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┼──────────┤
│ Left        │ 3.82 ms │ 7.06 ms │ 11.2 ms │ 12.21 ms │ 7.18 ms │ 1.95 ms │ 38.56 ms │
└─────────────┴─────────┴─────────┴─────────┴──────────┴─────────┴─────────┴──────────┘
┌─────────────┬────────┬────────┬────────┬────────┬──────────┬────────┬────────┐
│ Stat        │ 1%     │ 2.5%   │ 50%    │ 97.5%  │ Avg      │ Stdev  │ Min    │
├─────────────┼────────┼────────┼────────┼────────┼──────────┼────────┼────────┤
│ Clients/Sec │ 13,166 │ 13,341 │ 13,865 │ 14,464 │ 13,862.8 │ 261.17 │ 13,166 │
└─────────────┴────────┴────────┴────────┴────────┴──────────┴────────┴────────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

832k clients let in in 60.06s, 0 refused or lost
```

</div>

### Connect : both tokens { #connect-2-tokens }

A client connects with `x-am-authorization` and `x-am-user-authorization`, is told `CONNECTED`, and leaves. Both tokens are checked : the one of the API user, and the one of a person, made by the DB token generator of the account.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">12,535</span>
        <span class="am-bench-kpi__sub">752,875 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">4.73<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 4.73 ms · TCP 0.28 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">9.16<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 26.4 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.8 vCPU</b> · MongoDB <b>0.0 vCPU</b> · whole server busy <b>98 %</b> · load generator busy <b>54 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Connect : both tokens · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, leave

┌─────────────┬─────────┬─────────┬──────────┬──────────┬─────────┬─────────┬──────────┐
│ Stat        │ 2.5%    │ 50%     │ 97.5%    │ 99%      │ Avg     │ Stdev   │ Max      │
├─────────────┼─────────┼─────────┼──────────┼──────────┼─────────┼─────────┼──────────┤
│ TCP connect │ 0.19 ms │ 0.28 ms │ 0.86 ms  │ 1.58 ms  │ 0.34 ms │ 0.36 ms │ 14.77 ms │
├─────────────┼─────────┼─────────┼──────────┼──────────┼─────────┼─────────┼──────────┤
│ CONNECTED   │ 1.61 ms │ 4.73 ms │ 8.38 ms  │ 9.16 ms  │ 4.75 ms │ 1.8 ms  │ 26.37 ms │
├─────────────┼─────────┼─────────┼──────────┼──────────┼─────────┼─────────┼──────────┤
│ Left        │ 4.15 ms │ 7.83 ms │ 12.35 ms │ 13.34 ms │ 7.94 ms │ 2.13 ms │ 27.84 ms │
└─────────────┴─────────┴─────────┴──────────┴──────────┴─────────┴─────────┴──────────┘
┌─────────────┬────────┬────────┬────────┬────────┬──────────┬────────┬────────┐
│ Stat        │ 1%     │ 2.5%   │ 50%    │ 97.5%  │ Avg      │ Stdev  │ Min    │
├─────────────┼────────┼────────┼────────┼────────┼──────────┼────────┼────────┤
│ Clients/Sec │ 12,056 │ 12,143 │ 12,502 │ 13,387 │ 12,547.9 │ 364.66 │ 12,056 │
└─────────────┴────────┴────────┴────────┴────────┴──────────┴────────┴────────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

753k clients let in in 60.06s, 0 refused or lost
```

</div>

### Connect with both tokens and subscribe { #subscribe }

The whole of what an application does : connect with both tokens, `CONNECTED`, one `REGISTER` for a custom WebSocket event with a condition of its own (`recipientId` : its user id), the answer, then leave. API Maker checks the groups and the auth provider of the event, keeps the subscription in Redis and listens on its channel ; when the client leaves, all of it is taken back.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">6,627</span>
        <span class="am-bench-kpi__sub">397,988 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">13.4<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 3.13 ms · TCP 0.25 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">19.3<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 27.6 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.0 vCPU</b> · Redis <b>0.4 vCPU</b> · MongoDB <b>0.0 vCPU</b> · whole server busy <b>96 %</b> · load generator busy <b>34 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Connect with both tokens and subscribe · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>" --register 'order-updates'
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, REGISTER, leave

┌─────────────┬──────────┬──────────┬──────────┬──────────┬──────────┬─────────┬──────────┐
│ Stat        │ 2.5%     │ 50%      │ 97.5%    │ 99%      │ Avg      │ Stdev   │ Max      │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ TCP connect │ 0.18 ms  │ 0.25 ms  │ 0.49 ms  │ 0.65 ms  │ 0.27 ms  │ 0.17 ms │ 10.91 ms │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ CONNECTED   │ 0.93 ms  │ 3.13 ms  │ 6.56 ms  │ 7.28 ms  │ 3.3 ms   │ 1.5 ms  │ 16.78 ms │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ REGISTER    │ 8.33 ms  │ 13.37 ms │ 18.22 ms │ 19.34 ms │ 13.33 ms │ 2.46 ms │ 27.58 ms │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ Left        │ 10.11 ms │ 14.97 ms │ 20.46 ms │ 21.66 ms │ 15.06 ms │ 2.59 ms │ 32.61 ms │
└─────────────┴──────────┴──────────┴──────────┴──────────┴──────────┴─────────┴──────────┘
┌─────────────┬───────┬───────┬───────┬───────┬─────────┬────────┬───────┐
│ Stat        │ 1%    │ 2.5%  │ 50%   │ 97.5% │ Avg     │ Stdev  │ Min   │
├─────────────┼───────┼───────┼───────┼───────┼─────────┼────────┼───────┤
│ Clients/Sec │ 6,382 │ 6,399 │ 6,618 │ 6,907 │ 6,633.1 │ 126.97 │ 6,382 │
└─────────────┴───────┴───────┴───────┴───────┴─────────┴────────┴───────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

398k clients let in in 60.06s, 0 refused or lost
```

</div>

### Subscribe to an event with a can user connect code { #can-user-connect }

The same, on an event whose *can user connect code* decides who may subscribe : it reads the person of `x-am-user-authorization` from `g.req.auth`. The code ran in the server itself (lean code, QuickJS).

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">5,533</span>
        <span class="am-bench-kpi__sub">332,290 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">16.0<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 3.53 ms · TCP 0.24 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">23.1<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 37.8 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.1 vCPU</b> · Redis <b>0.3 vCPU</b> · MongoDB <b>0.0 vCPU</b> · whole server busy <b>98 %</b> · load generator busy <b>30 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Subscribe to an event with a can user connect code · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>" --register 'checked-token'
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, REGISTER, leave

┌─────────────┬──────────┬──────────┬──────────┬──────────┬──────────┬─────────┬──────────┐
│ Stat        │ 2.5%     │ 50%      │ 97.5%    │ 99%      │ Avg      │ Stdev   │ Max      │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ TCP connect │ 0.18 ms  │ 0.24 ms  │ 0.78 ms  │ 2.11 ms  │ 0.31 ms  │ 0.46 ms │ 18.22 ms │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ CONNECTED   │ 1.1 ms   │ 3.53 ms  │ 7.36 ms  │ 8.39 ms  │ 3.71 ms  │ 1.69 ms │ 28.42 ms │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ REGISTER    │ 9.98 ms  │ 16.03 ms │ 21.78 ms │ 23.12 ms │ 15.98 ms │ 2.96 ms │ 37.76 ms │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ Left        │ 12.13 ms │ 17.98 ms │ 24.29 ms │ 25.78 ms │ 18.05 ms │ 3.06 ms │ 43.42 ms │
└─────────────┴──────────┴──────────┴──────────┴──────────┴──────────┴─────────┴──────────┘
┌─────────────┬───────┬───────┬───────┬───────┬─────────┬───────┬───────┐
│ Stat        │ 1%    │ 2.5%  │ 50%   │ 97.5% │ Avg     │ Stdev │ Min   │
├─────────────┼───────┼───────┼───────┼───────┼─────────┼───────┼───────┤
│ Clients/Sec │ 5,375 │ 5,376 │ 5,524 │ 5,724 │ 5,538.2 │ 94.33 │ 5,375 │
└─────────────┴───────┴───────┴───────┴───────┴─────────┴───────┴───────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

332k clients let in in 60.06s, 0 refused or lost
```

</div>

### Subscribe : the code reads the database { #can-user-connect-database }

The same, with a can user connect code which also reads the person from the database (`g.sys.db.getAll` with a `find`) before it answers : one read of MongoDB for every subscription. The code ran in a sandbox of the account.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">2,046</span>
        <span class="am-bench-kpi__sub">122,868 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">45.0<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 6.05 ms · TCP 0.23 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">69.3<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 109 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.4 vCPU</b> · Redis <b>0.2 vCPU</b> · MongoDB <b>0.6 vCPU</b> · sandboxes <b>1.6 vCPU</b> · whole server busy <b>99 %</b> · load generator busy <b>11 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Subscribe : the code reads the database · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>" --register 'checked-database'
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, REGISTER, leave

┌─────────────┬──────────┬──────────┬──────────┬──────────┬──────────┬─────────┬───────────┐
│ Stat        │ 2.5%     │ 50%      │ 97.5%    │ 99%      │ Avg      │ Stdev   │ Max       │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼───────────┤
│ TCP connect │ 0.17 ms  │ 0.23 ms  │ 0.46 ms  │ 0.57 ms  │ 0.26 ms  │ 0.3 ms  │ 35.62 ms  │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼───────────┤
│ CONNECTED   │ 1.78 ms  │ 6.05 ms  │ 13.03 ms │ 14.74 ms │ 6.4 ms   │ 2.95 ms │ 44.93 ms  │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼───────────┤
│ REGISTER    │ 29.15 ms │ 45.02 ms │ 64.86 ms │ 69.31 ms │ 45.53 ms │ 9.11 ms │ 108.86 ms │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼───────────┤
│ Left        │ 32.11 ms │ 48.35 ms │ 68.54 ms │ 73.28 ms │ 48.86 ms │ 9.32 ms │ 120.7 ms  │
└─────────────┴──────────┴──────────┴──────────┴──────────┴──────────┴─────────┴───────────┘
┌─────────────┬───────┬───────┬───────┬───────┬─────────┬───────┬───────┐
│ Stat        │ 1%    │ 2.5%  │ 50%   │ 97.5% │ Avg     │ Stdev │ Min   │
├─────────────┼───────┼───────┼───────┼───────┼─────────┼───────┼───────┤
│ Clients/Sec │ 1,940 │ 1,946 │ 2,049 │ 2,157 │ 2,047.8 │ 50.61 │ 1,940 │
└─────────────┴───────┴───────┴───────┴───────┴─────────┴───────┴───────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

123k clients let in in 60.06s, 0 refused or lost
```

</div>

### Subscribe : the code reads the clock { #can-user-connect-sandbox }

The same, with a can user connect code which reads the time of the machine (`Date.now()`) : code which is not lean, so API Maker runs it in a sandbox of the account. The code ran in a sandbox of the account.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">4,505</span>
        <span class="am-bench-kpi__sub">270,567 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">20.1<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 3.48 ms · TCP 0.23 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">30.7<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 45.7 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.5 vCPU</b> · Redis <b>0.3 vCPU</b> · MongoDB <b>0.0 vCPU</b> · sandboxes <b>0.8 vCPU</b> · whole server busy <b>98 %</b> · load generator busy <b>23 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Subscribe : the code reads the clock · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>" --register 'checked-sandbox'
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, REGISTER, leave

┌─────────────┬──────────┬──────────┬──────────┬──────────┬──────────┬─────────┬──────────┐
│ Stat        │ 2.5%     │ 50%      │ 97.5%    │ 99%      │ Avg      │ Stdev   │ Max      │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ TCP connect │ 0.17 ms  │ 0.23 ms  │ 0.5 ms   │ 0.82 ms  │ 0.27 ms  │ 0.25 ms │ 12.62 ms │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ CONNECTED   │ 1.19 ms  │ 3.48 ms  │ 7.08 ms  │ 8.01 ms  │ 3.64 ms  │ 1.55 ms │ 21.76 ms │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ REGISTER    │ 12.63 ms │ 20.13 ms │ 28.72 ms │ 30.69 ms │ 20.26 ms │ 4.05 ms │ 45.7 ms  │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ Left        │ 14.56 ms │ 21.97 ms │ 30.88 ms │ 32.77 ms │ 22.17 ms │ 4.13 ms │ 48.45 ms │
└─────────────┴──────────┴──────────┴──────────┴──────────┴──────────┴─────────┴──────────┘
┌─────────────┬───────┬───────┬───────┬───────┬─────────┬────────┬───────┐
│ Stat        │ 1%    │ 2.5%  │ 50%   │ 97.5% │ Avg     │ Stdev  │ Min   │
├─────────────┼───────┼───────┼───────┼───────┼─────────┼────────┼───────┤
│ Clients/Sec │ 4,270 │ 4,281 │ 4,533 │ 4,746 │ 4,509.4 │ 136.13 │ 4,270 │
└─────────────┴───────┴───────┴───────┴───────┴─────────┴────────┴───────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

271k clients let in in 60.06s, 0 refused or lost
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
| No code | – | **6,627** | 13.4 ms | 19.3 ms | – |
| Reads the person of the token | the server (QuickJS) | **5,533** | 16.0 ms | 23.1 ms | 17 % fewer |
| Reads the person from the database | a sandbox of the account | **2,046** | 45.0 ms | 69.3 ms | 69 % fewer |
| Reads the clock | a sandbox of the account | **4,505** | 20.1 ms | 30.7 ms | 32 % fewer |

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
            <span class="am-bench-kpi__value">1.04<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 1.09 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">2.03<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 6.07 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.3 vCPU</b> · Redis <b>0.0 vCPU</b> · whole server busy <b>10 %</b> · load generator busy <b>8 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, 1,000 a second</span></div>

    ```text
    $ autocannon -c 10 -d 60 -R 1000 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    10 connections

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬──────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max  │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼──────┤
    │ Latency │ 0 ms │ 1 ms │ 2 ms  │ 2 ms │ 0.84 ms │ 0.47 ms │ 7 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴──────┘
    ┌───────────┬────────┬────────┬────────┬────────┬────────┬───────┬────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%    │ 97.5%  │ Avg    │ Stdev │ Min    │
    ├───────────┼────────┼────────┼────────┼────────┼────────┼───────┼────────┤
    │ Req/Sec   │ 995    │ 1,000  │ 1,000  │ 1,000  │ 1,000  │ 0.92  │ 995    │
    ├───────────┼────────┼────────┼────────┼────────┼────────┼───────┼────────┤
    │ Bytes/Sec │ 355 kB │ 357 kB │ 357 kB │ 357 kB │ 357 kB │ 327 B │ 355 kB │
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
    │ 99.999     │ 7            │
    └────────────┴──────────────┘

    61k requests in 60.05s, 21.4 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    10,000 clients subscribed, 63.57s

    ┌──────────┬─────────┬─────────┬─────────┬─────────┬─────────┬────────┬─────────┐
    │ Stat     │ 2.5%    │ 50%     │ 97.5%   │ 99%     │ Avg     │ Stdev  │ Max     │
    ├──────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Delivery │ 0.69 ms │ 1.04 ms │ 1.81 ms │ 2.03 ms │ 1.09 ms │ 0.3 ms │ 6.07 ms │
    └──────────┴─────────┴─────────┴─────────┴─────────┴─────────┴────────┴─────────┘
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
            <span class="am-bench-kpi__value">13,049</span>
            <span class="am-bench-kpi__sub">782,930 calls in 60 s, 100 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">12,791</span>
            <span class="am-bench-kpi__sub">783,029 received by 10,000 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">7.43<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 7.48 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">11.6<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 25.8 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.3 vCPU</b> · Redis <b>0.2 vCPU</b> · MongoDB <b>0.0 vCPU</b> · whole server busy <b>96 %</b> · load generator busy <b>32 %</b></p>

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
    │ Latency │ 4 ms │ 7 ms │ 10 ms │ 11 ms │ 7.13 ms │ 1.56 ms │ 25 ms │
    └─────────┴──────┴──────┴───────┴───────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Req/Sec   │ 10,983  │ 12,495  │ 13,071  │ 13,567  │ 13,048.94 │ 359.71 │ 10,982  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Bytes/Sec │ 3.92 MB │ 4.46 MB │ 4.67 MB │ 4.85 MB │ 4.66 MB   │ 128 kB │ 3.92 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴───────────┴────────┴─────────┘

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
    │ 75         │ 8            │
    ├────────────┼──────────────┤
    │ 90         │ 9            │
    ├────────────┼──────────────┤
    │ 97.5       │ 10           │
    ├────────────┼──────────────┤
    │ 99         │ 11           │
    ├────────────┼──────────────┤
    │ 99.9       │ 15           │
    ├────────────┼──────────────┤
    │ 99.99      │ 20           │
    ├────────────┼──────────────┤
    │ 99.999     │ 23           │
    └────────────┴──────────────┘

    783k requests in 60.02s, 280 MB read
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
    │ Delivery │ 4.62 ms │ 7.43 ms │ 10.66 ms │ 11.55 ms │ 7.48 ms │ 1.52 ms │ 25.84 ms │
    └──────────┴─────────┴─────────┴──────────┴──────────┴─────────┴─────────┴──────────┘
    ┌───────────┬────┬──────┬────────┬────────┬──────────┬─────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%    │ 97.5%  │ Avg      │ Stdev   │ Min │
    ├───────────┼────┼──────┼────────┼────────┼──────────┼─────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 13,067 │ 14,016 │ 12,508.3 │ 2475.61 │ 0   │
    └───────────┴────┴──────┴────────┴────────┴──────────┴─────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    783k notifications received in 64.22s (783,029 of 782,930 expected), 140.2 MB read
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
            <span class="am-bench-kpi__value">4,972</span>
            <span class="am-bench-kpi__sub">301,000 received by 1,000 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">8.00<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 8.50 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">17.3<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 35.4 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.1 vCPU</b> · Redis <b>0.0 vCPU</b> · whole server busy <b>5 %</b> · load generator busy <b>6 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A broadcast to 1,000 clients, 5 a second</span></div>

    ```text
    $ autocannon -c 1 -d 60 -R 5 -l -m POST -b '{"name":"announcements","eventData":{"t":<now>,"type":"announcement","text":"Hello from API Maker"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    1 connections

    ┌─────────┬──────┬──────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 1 ms │ 8 ms │ 16 ms │ 18 ms │ 7.74 ms │ 4.46 ms │ 35 ms │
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
    │ 75         │ 11           │
    ├────────────┼──────────────┤
    │ 90         │ 13           │
    ├────────────┼──────────────┤
    │ 97.5       │ 16           │
    ├────────────┼──────────────┤
    │ 99         │ 18           │
    ├────────────┼──────────────┤
    │ 99.9       │ 31           │
    ├────────────┼──────────────┤
    │ 99.99      │ 35           │
    ├────────────┼──────────────┤
    │ 99.999     │ 35           │
    └────────────┴──────────────┘

    305 requests in 60.04s, 108 kB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    1,000 clients subscribed, 63.55s

    ┌──────────┬────────┬──────┬──────────┬──────────┬────────┬─────────┬──────────┐
    │ Stat     │ 2.5%   │ 50%  │ 97.5%    │ 99%      │ Avg    │ Stdev   │ Max      │
    ├──────────┼────────┼──────┼──────────┼──────────┼────────┼─────────┼──────────┤
    │ Delivery │ 3.9 ms │ 8 ms │ 15.35 ms │ 17.25 ms │ 8.5 ms │ 3.36 ms │ 35.42 ms │
    └──────────┴────────┴──────┴──────────┴──────────┴────────┴─────────┴──────────┘
    ┌───────────┬────┬──────┬───────┬───────┬─────────┬─────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%   │ 97.5% │ Avg     │ Stdev   │ Min │
    ├───────────┼────┼──────┼───────┼───────┼─────────┼─────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 5,000 │ 5,000 │ 4,774.2 │ 1006.74 │ 0   │
    └───────────┴────┴──────┴───────┴───────┴─────────┴─────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    301k notifications received in 63.55s (301,000 of 300,000 expected), 46.2 MB read
    ```

    </div>

=== "As many as the server takes"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second</span>
            <span class="am-bench-kpi__value">120</span>
            <span class="am-bench-kpi__sub">7,196 calls in 60 s, 10 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">117,698</span>
            <span class="am-bench-kpi__sub">7,205,000 received by 1,000 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">73.4<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 72.6 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">114<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 150 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.4 vCPU</b> · Redis <b>0.2 vCPU</b> · MongoDB <b>0.0 vCPU</b> · whole server busy <b>94 %</b> · load generator busy <b>41 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A broadcast to 1,000 clients, as many as the server takes</span></div>

    ```text
    $ autocannon -c 10 -d 60 -w 5 -l -m POST -b '{"name":"announcements","eventData":{"t":<now>,"type":"announcement","text":"Hello from API Maker"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    10 connections
    5 workers

    ┌─────────┬───────┬───────┬────────┬────────┬──────────┬──────────┬────────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5%  │ 99%    │ Avg      │ Stdev    │ Max    │
    ├─────────┼───────┼───────┼────────┼────────┼──────────┼──────────┼────────┤
    │ Latency │ 48 ms │ 83 ms │ 116 ms │ 125 ms │ 82.75 ms │ 16.48 ms │ 278 ms │
    └─────────┴───────┴───────┴────────┴────────┴──────────┴──────────┴────────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Req/Sec   │ 109     │ 110     │ 118     │ 143     │ 119.94  │ 9.62    │ 109     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Bytes/Sec │ 39.3 kB │ 39.6 kB │ 42.5 kB │ 51.5 kB │ 43.2 kB │ 3.46 kB │ 39.2 kB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 300

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 21           │
    ├────────────┼──────────────┤
    │ 0.01       │ 21           │
    ├────────────┼──────────────┤
    │ 0.1        │ 28           │
    ├────────────┼──────────────┤
    │ 1          │ 42           │
    ├────────────┼──────────────┤
    │ 2.5        │ 48           │
    ├────────────┼──────────────┤
    │ 10         │ 62           │
    ├────────────┼──────────────┤
    │ 25         │ 74           │
    ├────────────┼──────────────┤
    │ 50         │ 83           │
    ├────────────┼──────────────┤
    │ 75         │ 92           │
    ├────────────┼──────────────┤
    │ 90         │ 102          │
    ├────────────┼──────────────┤
    │ 97.5       │ 116          │
    ├────────────┼──────────────┤
    │ 99         │ 125          │
    ├────────────┼──────────────┤
    │ 99.9       │ 145          │
    ├────────────┼──────────────┤
    │ 99.99      │ 278          │
    ├────────────┼──────────────┤
    │ 99.999     │ 278          │
    └────────────┴──────────────┘

    7k requests in 60.03s, 2.59 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    1,000 clients subscribed, 64.22s

    ┌──────────┬─────────┬──────────┬───────────┬───────────┬──────────┬──────────┬───────────┐
    │ Stat     │ 2.5%    │ 50%      │ 97.5%     │ 99%       │ Avg      │ Stdev    │ Max       │
    ├──────────┼─────────┼──────────┼───────────┼───────────┼──────────┼──────────┼───────────┤
    │ Delivery │ 38.4 ms │ 73.41 ms │ 106.37 ms │ 114.24 ms │ 72.62 ms │ 16.71 ms │ 150.02 ms │
    └──────────┴─────────┴──────────┴───────────┴───────────┴──────────┴──────────┴───────────┘
    ┌───────────┬────┬──────┬─────────┬─────────┬───────────┬──────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%     │ 97.5%   │ Avg       │ Stdev    │ Min │
    ├───────────┼────┼──────┼─────────┼─────────┼───────────┼──────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 117,405 │ 156,280 │ 114,703.7 │ 25239.61 │ 0   │
    └───────────┴────┴──────┴─────────┴─────────┴───────────┴──────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    7.21M notifications received in 64.22s (7,205,000 of 7,196,000 expected), 1105.5 MB read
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
            <span class="am-bench-kpi__value">20.7<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 20.6 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">34.5<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 43.2 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.2 vCPU</b> · Redis <b>0.0 vCPU</b> · MongoDB <b>0.1 vCPU</b> · whole server busy <b>7 %</b> · load generator busy <b>7 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · Inserts told to 100 clients, 50 inserts a second</span></div>

    ```text
    $ autocannon -c 10 -d 60 -R 50 -l -m POST -b '{"customer_id":1,"first_name":"BENCH","last_name":"INSERT","phone":<now>,"last_update":"2006-02-15T04:34:00.330Z","pincode":111111,"shipping_id":2,"dob":"2022-10-30T03:25:03.000Z","country":"India"}' -H "content-type: application/json" "http://<server>:38246/api/schema/bench/mongodb/am_bench/inserts_public/save-single-or-multiple"
    Running 60s test @ http://<server>:38246/api/schema/bench/mongodb/am_bench/inserts_public/save-single-or-multiple
    10 connections

    ┌─────────┬──────┬──────┬───────┬───────┬──────┬────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg  │ Stdev  │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼──────┼────────┼───────┤
    │ Latency │ 1 ms │ 6 ms │ 17 ms │ 19 ms │ 7 ms │ 4.5 ms │ 30 ms │
    └─────────┴──────┴──────┴───────┴───────┴──────┴────────┴───────┘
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
    │ 25         │ 3            │
    ├────────────┼──────────────┤
    │ 50         │ 6            │
    ├────────────┼──────────────┤
    │ 75         │ 10           │
    ├────────────┼──────────────┤
    │ 90         │ 13           │
    ├────────────┼──────────────┤
    │ 97.5       │ 17           │
    ├────────────┼──────────────┤
    │ 99         │ 19           │
    ├────────────┼──────────────┤
    │ 99.9       │ 24           │
    ├────────────┼──────────────┤
    │ 99.99      │ 29           │
    ├────────────┼──────────────┤
    │ 99.999     │ 30           │
    └────────────┴──────────────┘

    3k requests in 60.04s, 1.81 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    100 clients subscribed, 64.06s

    ┌──────────┬─────────┬─────────┬──────────┬──────────┬──────────┬─────────┬──────────┐
    │ Stat     │ 2.5%    │ 50%     │ 97.5%    │ 99%      │ Avg      │ Stdev   │ Max      │
    ├──────────┼─────────┼─────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
    │ Delivery │ 9.04 ms │ 20.7 ms │ 31.92 ms │ 34.53 ms │ 20.58 ms │ 5.76 ms │ 43.23 ms │
    └──────────┴─────────┴─────────┴──────────┴──────────┴──────────┴─────────┴──────────┘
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
            <span class="am-bench-kpi__value">779</span>
            <span class="am-bench-kpi__sub">46,735 calls in 60 s, 100 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">76,505</span>
            <span class="am-bench-kpi__sub">4,683,200 received by 100 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">443<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 442 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">519<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 610 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.7 vCPU</b> · Redis <b>0.2 vCPU</b> · MongoDB <b>0.6 vCPU</b> · whole server busy <b>95 %</b> · load generator busy <b>28 %</b></p>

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
    │ Latency │ 86 ms │ 127 ms │ 172 ms │ 184 ms │ 127.72 ms │ 21.77 ms │ 267 ms │
    └─────────┴───────┴────────┴────────┴────────┴───────────┴──────────┴────────┘
    ┌───────────┬────────┬────────┬────────┬────────┬────────┬─────────┬────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%    │ 97.5%  │ Avg    │ Stdev   │ Min    │
    ├───────────┼────────┼────────┼────────┼────────┼────────┼─────────┼────────┤
    │ Req/Sec   │ 736    │ 741    │ 777    │ 820    │ 778.92 │ 23.31   │ 736    │
    ├───────────┼────────┼────────┼────────┼────────┼────────┼─────────┼────────┤
    │ Bytes/Sec │ 445 kB │ 448 kB │ 470 kB │ 496 kB │ 471 kB │ 14.1 kB │ 445 kB │
    └───────────┴────────┴────────┴────────┴────────┴────────┴─────────┴────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 300

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 13           │
    ├────────────┼──────────────┤
    │ 0.01       │ 16           │
    ├────────────┼──────────────┤
    │ 0.1        │ 30           │
    ├────────────┼──────────────┤
    │ 1          │ 72           │
    ├────────────┼──────────────┤
    │ 2.5        │ 86           │
    ├────────────┼──────────────┤
    │ 10         │ 103          │
    ├────────────┼──────────────┤
    │ 25         │ 115          │
    ├────────────┼──────────────┤
    │ 50         │ 127          │
    ├────────────┼──────────────┤
    │ 75         │ 141          │
    ├────────────┼──────────────┤
    │ 90         │ 154          │
    ├────────────┼──────────────┤
    │ 97.5       │ 172          │
    ├────────────┼──────────────┤
    │ 99         │ 184          │
    ├────────────┼──────────────┤
    │ 99.9       │ 210          │
    ├────────────┼──────────────┤
    │ 99.99      │ 236          │
    ├────────────┼──────────────┤
    │ 99.999     │ 267          │
    └────────────┴──────────────┘

    47k requests in 60.02s, 28.3 MB read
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
    │ Delivery │ 375.81 ms │ 443.39 ms │ 506.11 ms │ 519.17 ms │ 442.17 ms │ 37.29 ms │ 609.79 ms │
    └──────────┴───────────┴───────────┴───────────┴───────────┴───────────┴──────────┴───────────┘
    ┌───────────┬────┬──────┬────────┬────────┬──────────┬──────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%    │ 97.5%  │ Avg      │ Stdev    │ Min │
    ├───────────┼────┼──────┼────────┼────────┼──────────┼──────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 77,587 │ 80,735 │ 74,832.3 │ 13950.32 │ 0   │
    └───────────┴────┴──────┴────────┴────────┴──────────┴──────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    4.68M notifications received in 64.22s (4,683,200 of 4,673,500 expected), 1468.9 MB read
    ```

    </div>


## With every client connected { #full }

The same runs once more, with 795,888 clients connected and waiting : what a server which is full of WebSocket clients still does.

| | No client, or 10,000 | 795,888 clients connected |
|---|--:|--:|
| A notification for one person, 1,000 a second : delivery p50 | 1.04 ms | **1.03 ms** |
| … p99 | 2.03 ms | **1.99 ms** |
| A notification for one person, as many as the server takes | 12,791 / s | **9,745 / s** |
| Get all with both tokens, 100 connections (autocannon) | 5,268 req/s | **4,185 req/s** |
| … latency p50 / p99 | 18 ms / 34 ms | **19 ms / 148 ms** |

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
            <span class="am-bench-kpi__sub">60,006 received by 795,888 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">1.03<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 1.08 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">1.99<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 7.35 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.9 vCPU</b> · Redis <b>0.0 vCPU</b> · whole server busy <b>26 %</b> · load generator busy <b>11 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, 1,000 a second, every client connected</span></div>

    ```text
    $ autocannon -c 10 -d 60 -R 1000 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    10 connections

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬──────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max  │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼──────┤
    │ Latency │ 0 ms │ 1 ms │ 2 ms  │ 2 ms │ 0.83 ms │ 0.49 ms │ 7 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴──────┘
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
    │ 99.99      │ 7            │
    ├────────────┼──────────────┤
    │ 99.999     │ 7            │
    └────────────┴──────────────┘

    61k requests in 60.06s, 21.4 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    795,888 clients subscribed, 63.57s

    ┌──────────┬────────┬─────────┬─────────┬─────────┬─────────┬────────┬─────────┐
    │ Stat     │ 2.5%   │ 50%     │ 97.5%   │ 99%     │ Avg     │ Stdev  │ Max     │
    ├──────────┼────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Delivery │ 0.7 ms │ 1.03 ms │ 1.77 ms │ 1.99 ms │ 1.08 ms │ 0.3 ms │ 7.35 ms │
    └──────────┴────────┴─────────┴─────────┴─────────┴─────────┴────────┴─────────┘
    ┌───────────┬────┬──────┬───────┬───────┬───────┬────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%   │ 97.5% │ Avg   │ Stdev  │ Min │
    ├───────────┼────┼──────┼───────┼───────┼───────┼────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 1,000 │ 1,000 │ 951.7 │ 214.15 │ 0   │
    └───────────┴────┴──────┴───────┴───────┴───────┴────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    60k notifications received in 63.57s (60,006 of 60,000 expected), 10.8 MB read
    ```

    </div>

=== "Notification, as many as the server takes"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second</span>
            <span class="am-bench-kpi__value">9,875</span>
            <span class="am-bench-kpi__sub">592,472 calls in 60 s, 100 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">9,745</span>
            <span class="am-bench-kpi__sub">592,572 received by 795,888 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">8.11<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 9.93 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">56.1<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 226 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>3.4 vCPU</b> · Redis <b>0.2 vCPU</b> · MongoDB <b>0.0 vCPU</b> · whole server busy <b>97 %</b> · load generator busy <b>39 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, as many as the server takes, every client connected</span></div>

    ```text
    $ autocannon -c 100 -d 60 -w 5 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    100 connections
    5 workers

    ┌─────────┬──────┬──────┬───────┬───────┬─────────┬──────────┬────────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg     │ Stdev    │ Max    │
    ├─────────┼──────┼──────┼───────┼───────┼─────────┼──────────┼────────┤
    │ Latency │ 5 ms │ 8 ms │ 35 ms │ 56 ms │ 9.59 ms │ 11.77 ms │ 233 ms │
    └─────────┴──────┴──────┴───────┴───────┴─────────┴──────────┴────────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 7,263   │ 9,111   │ 9,911   │ 10,415  │ 9,874.97 │ 487.03 │ 7,260   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 2.59 MB │ 3.25 MB │ 3.54 MB │ 3.72 MB │ 3.53 MB  │ 174 kB │ 2.59 MB │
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
    │ 97.5       │ 35           │
    ├────────────┼──────────────┤
    │ 99         │ 56           │
    ├────────────┼──────────────┤
    │ 99.9       │ 161          │
    ├────────────┼──────────────┤
    │ 99.99      │ 194          │
    ├────────────┼──────────────┤
    │ 99.999     │ 222          │
    └────────────┴──────────────┘

    593k requests in 60.02s, 212 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    795,888 clients subscribed, 63.81s

    ┌──────────┬─────────┬─────────┬──────────┬──────────┬─────────┬──────────┬───────────┐
    │ Stat     │ 2.5%    │ 50%     │ 97.5%    │ 99%      │ Avg     │ Stdev    │ Max       │
    ├──────────┼─────────┼─────────┼──────────┼──────────┼─────────┼──────────┼───────────┤
    │ Delivery │ 4.98 ms │ 8.11 ms │ 35.52 ms │ 56.06 ms │ 9.93 ms │ 11.69 ms │ 225.79 ms │
    └──────────┴─────────┴─────────┴──────────┴──────────┴─────────┴──────────┴───────────┘
    ┌───────────┬────┬──────┬───────┬────────┬─────────┬─────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%   │ 97.5%  │ Avg     │ Stdev   │ Min │
    ├───────────┼────┼──────┼───────┼────────┼─────────┼─────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 9,928 │ 10,631 │ 9,505.1 │ 1827.11 │ 0   │
    └───────────┴────┴──────┴───────┴────────┴─────────┴─────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    593k notifications received in 63.81s (592,572 of 592,472 expected), 107.1 MB read
    ```

    </div>

=== "Get all with both tokens"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">4,185</span>
            <span class="am-bench-kpi__sub">251,102 requests in 60 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">19<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 23.4 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">148<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 339 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>2.4 vCPU</b> · Redis <b>0.1 vCPU</b> · MongoDB <b>1.0 vCPU</b> · whole server busy <b>99 %</b> · load generator busy <b>23 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · get all with both tokens · 795,888 WebSocket clients connected</span></div>

    ```text
    $ autocannon -c 100 -d 60 -w 5 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://<server>:38246/api/schema/bench/mongodb/am_bench/customers"
    Running 60s test @ http://<server>:38246/api/schema/bench/mongodb/am_bench/customers
    100 connections
    5 workers

    ┌─────────┬──────┬───────┬───────┬────────┬─────────┬──────────┬────────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%    │ Avg     │ Stdev    │ Max    │
    ├─────────┼──────┼───────┼───────┼────────┼─────────┼──────────┼────────┤
    │ Latency │ 8 ms │ 19 ms │ 67 ms │ 148 ms │ 23.4 ms │ 22.51 ms │ 339 ms │
    └─────────┴──────┴───────┴───────┴────────┴─────────┴──────────┴────────┘
    ┌───────────┬─────────┬─────────┬─────────┬───────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5% │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼───────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 3,523   │ 3,793   │ 4,175   │ 4,403 │ 4,185.45 │ 157.74 │ 3,523   │
    ├───────────┼─────────┼─────────┼─────────┼───────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 9.64 MB │ 10.4 MB │ 11.4 MB │ 12 MB │ 11.4 MB  │ 430 kB │ 9.64 MB │
    └───────────┴─────────┴─────────┴─────────┴───────┴──────────┴────────┴─────────┘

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
    │ 1          │ 6            │
    ├────────────┼──────────────┤
    │ 2.5        │ 8            │
    ├────────────┼──────────────┤
    │ 10         │ 12           │
    ├────────────┼──────────────┤
    │ 25         │ 15           │
    ├────────────┼──────────────┤
    │ 50         │ 19           │
    ├────────────┼──────────────┤
    │ 75         │ 24           │
    ├────────────┼──────────────┤
    │ 90         │ 31           │
    ├────────────┼──────────────┤
    │ 97.5       │ 67           │
    ├────────────┼──────────────┤
    │ 99         │ 148          │
    ├────────────┼──────────────┤
    │ 99.9       │ 270          │
    ├────────────┼──────────────┤
    │ 99.99      │ 309          │
    ├────────────┼──────────────┤
    │ 99.999     │ 326          │
    └────────────┴──────────────┘

    251k requests in 60.02s, 687 MB read
    ```

    </div>


## A restart { #restart }

API Maker was restarted (`systemctl restart api_maker_be`) with 596,916 clients connected : the newest left first, down to 75 % of the 795,888 it held. Every client of a restarted server comes back within the same seconds and waits for its turn with its request in the kernel, about 4 KB each : a server needs that room. It takes what Redis keeps of them out first, then closes every client with the code `1001` (*Server is going away*) ; each client waits one to five seconds, as an application does, connects again with the same tokens and sends its `REGISTER` again. The server which comes back lets 256 clients in at a time and handles the messages of 256 at a time, the others wait for their turn : its memory comes back to what it was, not higher.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--amber">
        <span class="am-bench-kpi__label">Clients dropped</span>
        <span class="am-bench-kpi__value">596,916</span>
        <span class="am-bench-kpi__sub">of 596,916 connected</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">All back after</span>
        <span class="am-bench-kpi__value">189.1<small>s</small></span>
        <span class="am-bench-kpi__sub">the restart itself : 46.1 s</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">A client was away, p50</span>
        <span class="am-bench-kpi__value">79.1<small>s</small></span>
        <span class="am-bench-kpi__sub">its own wait of 1 to 5 s counted</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">A client was away, p99</span>
        <span class="am-bench-kpi__value">172.5<small>s</small></span>
        <span class="am-bench-kpi__sub">the longest : 177 s</span>
    </div>
</div>

After the restart, with the 596,916 clients back : API Maker 2,039 MB (2,474 MB before it), 2,188 MB of memory available. They were then told again, each for itself, 1,000 notifications a second for 60 seconds : **all 60,000 arrived**, in 1.04 ms (p50) and 2.14 ms (p99). A client whose subscription had not come back with it would have been told nothing.

### Every client leaves at once { #leave }

At the end of the run, the 596,916 clients closed their connection in the same second, as when a network or a load balancer in front of the server goes. The server had closed every one of their sockets after **23.4 s**, and Redis held nothing of them any more after **29.1 s**. A socket is closed at once, and Redis is told behind it.

## Questions

### How many WebSocket connections can API Maker hold on 4 dedicated vCPUs and 8 GB ?

795,888 clients were connected at the same time on this server, each with both tokens and a subscription of its own, with MongoDB, Redis and two sandboxes on the same machine. Memory is what ends first : a client costs about 8.7 KB of the server in all.

### How much memory does a WebSocket client cost ?

About 8.7 KB : 3.3 KB in the API Maker process, 4.4 KB in the Linux kernel (its socket) and 1.1 KB in Redis (its subscription). Measured between 200,000 and 600,000 clients which wait, each connected with both tokens and one subscription.

### How many clients can connect each second ?

6,627 clients a second connected with both tokens, subscribed and left, 100 at a time ; 12,535 a second without a subscription. With a can user connect code on the event : 5,533 a second.

### How fast does a notification reach a client ?

At 1,000 notifications a second, each for one person among 10,000 : 1.04 ms from the HTTP call to the client (p50), 2.03 ms for 99 % of them. With as many calls as the server takes : 12,791 notifications a second.

### Do connected WebSocket clients slow the APIs down ?

Get all with both tokens answered 5,268 requests a second with no WebSocket client, and 4,185 with 795,888 clients connected and waiting. A client which waits costs memory ; its CPU is a ping a minute.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "How many WebSocket connections can API Maker hold on 4 dedicated vCPUs and 8 GB ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "795,888 clients were connected at the same time on this server, each with both tokens and a subscription of its own, with MongoDB, Redis and two sandboxes on the same machine. Memory is what ends first : a client costs about 8.7 KB of the server in all."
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
        "text": "6,627 clients a second connected with both tokens, subscribed and left, 100 at a time ; 12,535 a second without a subscription. With a can user connect code on the event : 5,533 a second."
      }
    },
    {
      "@type": "Question",
      "name": "How fast does a notification reach a client ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "At 1,000 notifications a second, each for one person among 10,000 : 1.04 ms from the HTTP call to the client (p50), 2.03 ms for 99 % of them. With as many calls as the server takes : 12,791 notifications a second."
      }
    },
    {
      "@type": "Question",
      "name": "Do connected WebSocket clients slow the APIs down ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Get all with both tokens answered 5,268 requests a second with no WebSocket client, and 4,185 with 795,888 clients connected and waiting. A client which waits costs memory ; its CPU is a ping a minute."
      }
    }
  ]
}
</script>
