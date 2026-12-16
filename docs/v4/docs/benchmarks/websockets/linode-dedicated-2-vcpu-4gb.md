---
title: "API Maker WebSocket benchmark : 2 vCPU, 4 GB RAM (Linode dedicated CPU)"
description: "API Maker WebSockets on 2 dedicated vCPUs, 4 GB (Linode) : 338,006 clients connected at once, 8 KB each, 3,464 new clients a second, with memory and outputs."
keywords: API Maker WebSocket benchmark, WebSocket connections, concurrent connections, 2 vCPU, 4 GB RAM, Linode dedicated CPU, memory per connection, notifications per second, can user connect code, emitEventWS, autocannon, real-time, Rust WebSocket server
---

<nav class="am-bench-switch" aria-label="WebSocket benchmark servers"><div class="am-bench-switch__row am-bench-switch__row--shared"><span class="am-bench-switch__group">Shared CPU</span><div class="am-bench-switch__items"><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html">1 vCPU<small>1 GB · 26k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html">2 vCPU<small>4 GB · 338k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html">4 vCPU<small>8 GB · 802k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html">8 vCPU<small>32 GB · 3.66M clients</small></a></div></div><div class="am-bench-switch__row am-bench-switch__row--dedicated"><span class="am-bench-switch__group">Dedicated CPU</span><div class="am-bench-switch__items"><a class="am-bench-switch__item is-current" href="/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html" aria-current="page">2 vCPU<small>4 GB · 338k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html">4 vCPU<small>8 GB · 796k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html">8 vCPU<small>16 GB · 1.73M clients</small></a></div></div><div class="am-bench-switch__row am-bench-switch__row--compare"><span class="am-bench-switch__group">Compare</span><div class="am-bench-switch__items"><a class="am-bench-switch__item am-bench-switch__item--all" href="/v4/docs/benchmarks/websockets/index.html">WebSockets<small>the answers</small></a><a class="am-bench-switch__item am-bench-switch__item--all" href="/v4/docs/benchmarks/websockets/summary.html">All results<small>every server side by side</small></a><a class="am-bench-switch__item am-bench-switch__item--all" href="/v4/docs/benchmarks/websockets/scaling.html">Scale to N users<small>one server or many</small></a></div></div></nav>

<div class="am-hero am-bench-hero">
    <div class="am-hero__eyebrow"><i></i> WebSocket benchmark · Linode (Akamai Cloud) · Dedicated CPU · 14 October 2026</div>
    <h1 class="am-hero__title">2 vCPU, 4 GB RAM : <span>338,006 WebSocket clients</span> connected at once.</h1>
    <p class="am-hero__lead">API Maker 4.0.0 on a Linode Dedicated 4 GB (g6-dedicated-2) : 2 dedicated vCPUs and 4 GB of RAM at $36 a month, its MongoDB and Redis on the same machine. A second server opened WebSocket clients, each with both tokens and a subscription of its own, until the memory of the server was full, while autocannon made the calls which notify them : every run 60 seconds, the memory and CPU of every part sampled each second.</p>
    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Clients connected</span>
            <span class="am-bench-kpi__value">338,006</span>
            <span class="am-bench-kpi__sub">the memory was full : 451 MB left</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Memory per client</span>
            <span class="am-bench-kpi__value">8.5<small>KB</small></span>
            <span class="am-bench-kpi__sub">API Maker 3.1 · kernel 4.3 · Redis 1.0</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">New clients / second</span>
            <span class="am-bench-kpi__value">3,464</span>
            <span class="am-bench-kpi__sub">both tokens and a subscription · 7,077 without one</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Notification delivered in</span>
            <span class="am-bench-kpi__value">1.74<small>ms</small></span>
            <span class="am-bench-kpi__sub">p50 at 1,000 a second · p99 3.70 ms</span>
        </div>
    </div>
</div>

## The server

<div class="am-facts" markdown>

| | |
|---|---|
| Server | Linode (Akamai Cloud), Dedicated 4 GB (g6-dedicated-2), dedicated cpu, $36 / month |
| CPU | AMD EPYC 7642 48-Core Processor, 2 dedicated vCPUs (KVM)<br><small>KVM guest, 1 thread per core · L1d 128 KiB (2 instances) · L2 1 MiB (2 instances) · L3 32 MiB (2 instances) · BogoMIPS 4600.00</small> |
| Memory | 4 GB (3,915 MB usable), swap 4.3 GB (496 MB of Linode + 3.8 GB made by the installer) |
| Disk, region | 80 GB SSD, Mumbai, India (ap-west) |
| System | Ubuntu 24.04.4 LTS, Linux 6.8.0-134, Docker 29.9.0 |
| API Maker | 4.0.0 : release build of api_maker_be_rust 423a34c with the new WebSocket core of 14 October 2026 (opt-level 3, fat LTO), installed by its installer (https://apimaker.dev/v4/install.sh), no reverse proxy |
| Settings | the defaults of the installer : one worker thread per vCPU, up to 1,048,576 open files for the service (`LimitNOFILE`), and the sandboxes kept running for the whole run (removeSandboxInactiveSinceMinutes 1440) |
| Network limits | as the installer sets them : 1,002,240 connections tracked by the firewall of Linux (`net.netfilter.nf_conntrack_max`), 16,384 waiting to be accepted (`net.core.somaxconn`). The memory of all its TCP connections together : raised by API Maker as the clients came, to 979 MB at the most (`net.ipv4.tcp_mem`, 25 % of the memory ; Linux gives 9 %) |
| Databases | MongoDB 8.0.10 (the MongoDB of API Maker, a replica set of one member, in Docker) · Redis 7.0.5 (the Redis of API Maker, in Docker) : on the same server. No other database runs |
| Sandboxes | TypeScript on Node.js 24.21.0 (an image of 404 MB built by API Maker), 2 sandboxes of the account (its sandbox count) |
| Load generator | Dedicated 8 GB (g6-dedicated-4) : AMD EPYC 7642 48-Core Processor, 4 dedicated vCPUs, Ubuntu 24.04.4 LTS. The WebSocket clients : am_ws_load, a program in Rust made for these benchmarks, a socket and a task per client, from 21 addresses of the load generator. The HTTP calls : Node.js 24.21.0, autocannon 8.0.0 |
| Network | A VLAN of the same data centre, round trip 0.42 ms (ping) |
| Date | 14 October 2026, 03:18 to 03:57 UTC |

</div>

Only what the run needs was running : API Maker and its two sandboxes, its MongoDB and its Redis. API Maker was restarted and the swap emptied before the run. How every number was taken : [How the WebSocket benchmarks are made](/v4/docs/benchmarks/websockets/methodology.html). Every server side by side : [All results](/v4/docs/benchmarks/websockets/summary.html). The APIs of this server : [2 vCPU · 4 GB, API benchmark](/v4/docs/benchmarks/linode-dedicated-2-vcpu-4gb.html).

## The data

- **The clients** connect to `ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>` : the token of an API user, and the token of a person, a row of the `customers` table of the [benchmark dataset](https://apimaker.dev/json/benchmark_dataset.json) (`https://apimaker.dev/json/benchmark_dataset.json`) made by a DB token generator. API Maker checks both.
- **A subscription** is one `REGISTER` for the custom WebSocket event `order-updates` with a condition of its own : `{ conditionType: 'RESPONSE', criteria: { recipientId: '<the number of the client>' } }`. It is the way [one notification reaches one person](/v4/docs/pages/web-socket-event-page.html).
- **A notification** for one person is 141 bytes ; a row of the dataset told to the clients of a table is 321 bytes.
- **The tables** are the ones of the [API benchmarks](/v4/docs/benchmarks/methodology.html#the-data), in MongoDB : ten rows of customers, ten columns each.

## Results at a glance

<figure class="am-bench-chart" aria-label="New clients per second">
    <figcaption class="am-bench-chart__head"><strong>New clients per second</strong></figcaption>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#connect-1-token">Connect : the token of the API user</a><small></small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:85.0%"></span><span class="am-bench-bar__value">7,417</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#connect-2-tokens">Connect : both tokens</a><small></small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:81.1%"></span><span class="am-bench-bar__value">7,077</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#subscribe">Connect with both tokens and subscribe</a><small></small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:39.7%"></span><span class="am-bench-bar__value">3,464</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#can-user-connect">Subscribe to an event with a can user connect code</a><small>the code ran in the server</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:33.1%"></span><span class="am-bench-bar__value">2,891</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#can-user-connect-database">Subscribe : the code reads the database</a><small>the code ran in the sandbox</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:15.7%"></span><span class="am-bench-bar__value">1,368</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#can-user-connect-sandbox">Subscribe : the code reads the clock</a><small>the code ran in the sandbox</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:29.2%"></span><span class="am-bench-bar__value">2,550</span></span></span></div>
    <p class="am-bench-chart__note">100 clients at a time connect, are let in and leave, for 60 seconds.</p>
</figure>

<figure class="am-bench-chart" aria-label="Notifications per second">
    <figcaption class="am-bench-chart__head"><strong>Notifications per second</strong></figcaption>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#one-person">A notification for one person</a><small>6,757 calls / second</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:8.1%"></span><span class="am-bench-bar__value">6,618</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#broadcast">A broadcast</a><small>71 calls / second</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:85.0%"></span><span class="am-bench-bar__value">69,874</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#insert">Rows inserted in a table</a><small>506 calls / second</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:60.0%"></span><span class="am-bench-bar__value">49,312</span></span></span></div>
    <p class="am-bench-chart__note">As many calls as the server takes : what the clients received each second.</p>
</figure>

## How many clients fit { #capacity }

Clients connect 2,000 a second, level after level, each with both tokens and a subscription of its own ; at each level they wait 30 seconds while the server is sampled (the level the run stops at, 60). The run stopped adding clients at **338,006** : the memory of the server was full. 430 MB of its 3,916 MB were still counted as available, and Linux had moved 240 MB to the swap since the clients began to connect, to make that room : 190 MB were left (the run stops when what is available, less what Linux moved to the swap since the clients began to connect, is under 5 % of the memory of the server).

<div class="am-diagram">
<svg viewBox="0 0 760 230" role="img" aria-label="The run of this server, second after second : the WebSocket clients connected, up to 338,006, and the memory the server used, up to 3,496 MB of 3,915 MB.">
<title>Clients connected and memory used during the run</title>
<path d="M52 200.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="203" text-anchor="end" class="am-d__x am-d__c--blue">0</text><text x="714" y="203" class="am-d__x am-d__c--green">0 MB</text><path d="M52 154.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="157" text-anchor="end" class="am-d__x am-d__c--blue">85k</text><text x="714" y="157" class="am-d__x am-d__c--green">979 MB</text><path d="M52 108.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="111" text-anchor="end" class="am-d__x am-d__c--blue">169k</text><text x="714" y="111" class="am-d__x am-d__c--green">1.9 GB</text><path d="M52 62.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="65" text-anchor="end" class="am-d__x am-d__c--blue">254k</text><text x="714" y="65" class="am-d__x am-d__c--green">2.9 GB</text><path d="M52 16.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="19" text-anchor="end" class="am-d__x am-d__c--blue">338k</text><text x="714" y="19" class="am-d__x am-d__c--green">3.8 GB</text>
<polyline points="52.0,163.5 54.0,164.1 56.0,163.9 58.0,163.9 60.0,164.0 62.1,161.2 64.1,160.6 66.1,160.2 68.1,159.9 70.1,160.7 72.1,160.1 74.1,160.1 76.1,159.7 78.2,159.3 80.2,159.6 82.2,159.6 84.2,160.8 86.2,160.1 88.2,159.5 90.2,158.9 92.2,158.3 94.3,158.0 96.3,158.2 98.3,158.5 100.3,158.6 102.3,158.5 104.3,158.6 106.3,158.6 108.3,158.9 110.4,158.7 112.4,158.8 114.4,158.7 116.4,159.2 118.4,158.9 120.4,159.0 122.4,159.2 124.4,159.1 126.5,159.1 128.5,159.1 130.5,159.2 132.5,159.1 134.5,158.9 136.5,159.0 138.5,159.2 140.5,159.3 142.6,159.5 144.6,159.3 146.6,159.3 148.6,159.2 150.6,159.0 152.6,159.7 154.6,159.6 156.6,159.4 158.7,159.1 160.7,159.1 162.7,159.3 164.7,160.0 166.7,159.9 168.7,159.8 170.7,152.8 172.7,152.4 174.7,152.2 176.8,151.7 178.8,152.1 180.8,152.0 182.8,151.9 184.8,152.2 186.8,152.1 188.8,152.1 190.8,152.1 192.9,152.1 194.9,152.0 196.9,151.8 198.9,151.6 200.9,152.2 202.9,151.8 204.9,151.7 206.9,151.6 209.0,152.1 211.0,152.1 213.0,152.1 215.0,148.3 217.0,148.3 219.0,148.3 221.0,148.3 223.0,148.3 225.1,146.9 227.1,148.2 229.1,148.2 231.1,148.3 233.1,148.6 235.1,148.6 237.1,148.6 239.1,148.2 241.2,148.2 243.2,148.2 245.2,148.4 247.2,148.1 249.2,146.5 251.2,147.4 253.2,147.3 255.2,147.1 257.3,147.0 259.3,147.2 261.3,147.2 263.3,147.4 265.3,147.4 267.3,147.6 269.3,147.6 271.3,147.2 273.3,146.8 275.4,147.1 277.4,147.0 279.4,147.3 281.4,147.5 283.4,147.5 285.4,147.6 287.4,147.5 289.4,147.5 291.5,147.5 293.5,147.5 295.5,147.0 297.5,147.0 299.5,147.0 301.5,147.0 303.5,147.3 305.5,147.3 307.6,147.2 309.6,147.3 311.6,147.4 313.6,147.4 315.6,147.3 317.6,147.3 319.6,147.5 321.6,147.5 323.7,147.4 325.7,147.9 327.7,147.9 329.7,147.2 331.7,147.2 333.7,147.1 335.7,147.1 337.7,147.1 339.8,147.1 341.8,147.1 343.8,146.2 345.8,146.2 347.8,146.0 349.8,145.8 351.8,145.7 353.8,145.5 355.9,146.3 357.9,146.0 359.9,145.9 361.9,145.7 363.9,146.2 365.9,146.4 367.9,146.0 369.9,141.5 372.0,141.7 374.0,141.8 376.0,141.8 378.0,141.8 380.0,139.6 382.0,133.9 384.0,132.5 386.0,132.9 388.0,133.0 390.1,132.9 392.1,132.3 394.1,131.7 396.1,130.9 398.1,129.9 400.1,129.5 402.1,129.3 404.1,128.5 406.2,128.7 408.2,128.9 410.2,129.0 412.2,129.5 414.2,128.1 416.2,127.8 418.2,127.8 420.2,127.8 422.3,128.1 424.3,129.6 426.3,129.6 428.3,129.6 430.3,130.0 432.3,129.9 434.3,130.2 436.3,129.4 438.4,125.1 440.4,120.0 442.4,114.1 444.4,113.2 446.4,113.2 448.4,113.0 450.4,112.9 452.4,113.1 454.5,108.6 456.5,103.0 458.5,97.6 460.5,94.9 462.5,94.7 464.5,94.7 466.5,94.8 468.5,95.0 470.6,92.2 472.6,86.6 474.6,81.3 476.6,78.0 478.6,77.9 480.6,77.9 482.6,77.7 484.6,77.7 486.7,74.8 488.7,70.6 490.7,62.5 492.7,58.9 494.7,58.1 496.7,58.6 498.7,58.5 500.7,58.6 502.7,57.1 504.8,51.7 506.8,46.7 508.8,43.2 510.8,42.0 512.8,44.8 514.8,43.8 516.8,44.0 518.8,43.9 520.9,42.0 522.9,38.7 524.9,35.7 526.9,35.9 528.9,35.8 530.9,37.1 532.9,37.5 534.9,37.4 537.0,37.9 539.0,37.9 541.0,37.9 543.0,46.1 545.0,44.7 547.0,45.2 549.0,45.5 551.0,45.8 553.1,45.8 555.1,45.5 557.1,45.3 559.1,45.8 561.1,46.0 563.1,45.7 565.1,45.8 567.1,45.3 569.2,45.4 571.2,45.4 573.2,45.2 575.2,45.0 577.2,45.4 579.2,45.3 581.2,45.3 583.2,45.0 585.3,45.2 587.3,45.3 589.3,44.8 591.3,43.6 593.3,43.5 595.3,43.3 597.3,43.3 599.3,42.5 601.3,42.4 603.4,43.3 605.4,42.5 607.4,41.9 609.4,41.8 611.4,43.4 613.4,43.4 615.4,57.6 617.4,58.1 619.5,59.8 621.5,65.6 623.5,65.9 625.5,65.9 627.5,56.6 629.5,52.5 631.5,50.2 633.5,88.5 635.6,154.2 637.6,135.5 639.6,128.5 641.6,108.7 643.6,103.9 645.6,92.8 647.6,77.1 649.6,74.2 651.7,71.2 653.7,68.7 655.7,68.5 657.7,64.7 659.7,65.2 661.7,65.3 663.7,65.4 665.7,66.0 667.8,66.1 669.8,65.7 671.8,67.0 673.8,67.9 675.8,69.0 677.8,69.1 679.8,69.1 681.8,70.3 683.9,70.2 685.9,70.1 687.9,70.3 689.9,70.6 691.9,70.3 693.9,70.0 695.9,70.0 697.9,70.0 700.0,70.0 702.0,70.0 704.0,70.3 706.0,54.1 708.0,51.8" class="am-d__wire am-d__wire--ok" stroke-width="1.6"/>
<polyline points="52.0,200.0 54.0,200.0 56.0,200.0 58.0,200.0 60.0,200.0 62.1,200.0 64.1,200.0 66.1,200.0 68.1,200.0 70.1,200.0 72.1,200.0 74.1,200.0 76.1,200.0 78.2,200.0 80.2,200.0 82.2,200.0 84.2,200.0 86.2,200.0 88.2,200.0 90.2,200.0 92.2,200.0 94.3,200.0 96.3,200.0 98.3,200.0 100.3,200.0 102.3,200.0 104.3,200.0 106.3,200.0 108.3,200.0 110.4,200.0 112.4,200.0 114.4,200.0 116.4,200.0 118.4,200.0 120.4,200.0 122.4,200.0 124.4,200.0 126.5,200.0 128.5,200.0 130.5,200.0 132.5,200.0 134.5,200.0 136.5,200.0 138.5,200.0 140.5,200.0 142.6,200.0 144.6,200.0 146.6,200.0 148.6,200.0 150.6,200.0 152.6,200.0 154.6,200.0 156.6,200.0 158.7,200.0 160.7,200.0 162.7,200.0 164.7,200.0 166.7,200.0 168.7,200.0 170.7,200.0 172.7,200.0 174.7,200.0 176.8,200.0 178.8,200.0 180.8,200.0 182.8,200.0 184.8,200.0 186.8,200.0 188.8,200.0 190.8,200.0 192.9,200.0 194.9,200.0 196.9,200.0 198.9,200.0 200.9,200.0 202.9,200.0 204.9,200.0 206.9,200.0 209.0,200.0 211.0,200.0 213.0,200.0 215.0,194.6 217.0,194.6 219.0,194.6 221.0,194.6 223.0,194.6 225.1,194.6 227.1,194.6 229.1,194.6 231.1,194.6 233.1,194.6 235.1,194.6 237.1,194.6 239.1,194.6 241.2,194.6 243.2,194.6 245.2,194.6 247.2,194.6 249.2,194.6 251.2,194.6 253.2,194.6 255.2,194.6 257.3,194.6 259.3,194.6 261.3,194.6 263.3,194.6 265.3,194.6 267.3,194.6 269.3,194.6 271.3,194.0 273.3,194.0 275.4,194.0 277.4,194.0 279.4,194.0 281.4,194.0 283.4,194.0 285.4,194.0 287.4,194.0 289.4,194.0 291.5,194.0 293.5,194.0 295.5,194.0 297.5,194.0 299.5,194.0 301.5,194.0 303.5,194.0 305.5,194.0 307.6,194.0 309.6,194.0 311.6,194.0 313.6,194.0 315.6,194.0 317.6,194.0 319.6,194.5 321.6,194.5 323.7,194.5 325.7,194.5 327.7,194.5 329.7,194.5 331.7,194.5 333.7,194.5 335.7,194.5 337.7,194.5 339.8,194.5 341.8,194.5 343.8,194.5 345.8,194.5 347.8,194.5 349.8,194.5 351.8,194.5 353.8,194.5 355.9,194.5 357.9,194.5 359.9,194.5 361.9,194.5 363.9,194.5 365.9,194.5 367.9,192.6 369.9,186.4 372.0,186.4 374.0,186.4 376.0,186.4 378.0,186.4 380.0,182.4 382.0,174.7 384.0,172.8 386.0,172.8 388.0,172.8 390.1,172.8 392.1,172.8 394.1,172.8 396.1,172.8 398.1,172.8 400.1,172.8 402.1,172.8 404.1,172.8 406.2,172.8 408.2,172.8 410.2,172.8 412.2,172.8 414.2,172.8 416.2,172.8 418.2,172.8 420.2,172.8 422.3,172.8 424.3,172.8 426.3,172.8 428.3,172.8 430.3,172.8 432.3,172.8 434.3,172.8 436.3,170.7 438.4,163.1 440.4,155.5 442.4,147.9 444.4,145.6 446.4,145.6 448.4,145.6 450.4,145.6 452.4,145.2 454.5,137.6 456.5,130.0 458.5,122.4 460.5,118.3 462.5,118.3 464.5,118.3 466.5,118.3 468.5,118.3 470.6,112.5 472.6,104.9 474.6,97.3 476.6,91.1 478.6,91.1 480.6,91.1 482.6,91.1 484.6,91.1 486.7,87.0 488.7,79.4 490.7,71.8 492.7,64.2 494.7,63.9 496.7,63.9 498.7,63.9 500.7,63.9 502.7,63.2 504.8,55.6 506.8,48.0 508.8,40.3 510.8,36.7 512.8,36.7 514.8,36.7 516.8,36.7 518.8,36.7 520.9,30.3 522.9,22.7 524.9,16.0 526.9,16.0 528.9,16.0 530.9,16.0 532.9,16.0 534.9,16.0 537.0,16.0 539.0,16.0 541.0,16.0 543.0,16.0 545.0,16.0 547.0,16.0 549.0,16.0 551.0,16.0 553.1,16.0 555.1,16.0 557.1,16.0 559.1,16.0 561.1,16.0 563.1,16.0 565.1,16.0 567.1,16.0 569.2,16.0 571.2,16.0 573.2,16.0 575.2,16.0 577.2,16.0 579.2,16.0 581.2,16.0 583.2,16.0 585.3,16.0 587.3,16.0 589.3,16.0 591.3,16.0 593.3,16.0 595.3,16.0 597.3,16.0 599.3,16.0 601.3,16.0 603.4,16.0 605.4,16.0 607.4,16.0 609.4,16.0 611.4,16.0 613.4,16.8 615.4,62.0 617.4,62.0 619.5,62.0 621.5,62.0 623.5,62.0 625.5,62.0 627.5,62.0 629.5,144.1 631.5,187.8 633.5,200.0 635.6,200.0 637.6,199.3 639.6,197.4 641.6,195.3 643.6,180.8 645.6,164.0 647.6,158.2 649.6,123.4 651.7,91.3 653.7,68.9 655.7,67.2 657.7,62.4 659.7,62.4 661.7,62.4 663.7,62.4 665.7,62.4 667.8,62.4 669.8,62.4 671.8,62.1 673.8,62.0 675.8,62.0 677.8,62.0 679.8,62.0 681.8,62.0 683.9,62.0 685.9,62.0 687.9,62.0 689.9,62.0 691.9,62.0 693.9,62.0 695.9,62.0 697.9,62.0 700.0,62.0 702.0,62.0 704.0,62.0 706.0,80.0 708.0,200.0" class="am-d__wire am-d__wire--req" stroke-width="1.8"/>
<text x="52.0" y="218" text-anchor="middle" class="am-d__x">0 min</text><text x="155.5" y="218" text-anchor="middle" class="am-d__x">6 min</text><text x="259.0" y="218" text-anchor="middle" class="am-d__x">12 min</text><text x="362.5" y="218" text-anchor="middle" class="am-d__x">18 min</text><text x="466.0" y="218" text-anchor="middle" class="am-d__x">24 min</text><text x="569.4" y="218" text-anchor="middle" class="am-d__x">30 min</text><text x="672.9" y="218" text-anchor="middle" class="am-d__x">36 min</text>
<text x="52" y="11" class="am-d__tag am-d__c--blue">clients connected</text>
<text x="708" y="11" text-anchor="end" class="am-d__tag am-d__c--green">memory used, of 3.8 GB</text>
</svg>
</div>

<div class="am-bench-stack-legend"><span><i class="am-bench-stack__seg--am"></i>API Maker</span><span><i class="am-bench-stack__seg--mongo"></i>MongoDB of API Maker</span><span><i class="am-bench-stack__seg--redis"></i>Redis</span><span><i class="am-bench-stack__seg--sandbox"></i>Sandboxes</span><span><i class="am-bench-stack__seg--os"></i>Linux : its sockets, Docker, the rest</span><span><i class="am-bench-stack__seg--free"></i>Available</span></div>

<div class="am-bench-mem"><span class="am-bench-mem__name">No client</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">at rest</span><div class="am-bench-stack" role="img" aria-label="No client : 767 MB of 3916 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:2.8%" title="API Maker : 109 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:3.1%" title="MongoDB of API Maker : 123 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.1%" title="Redis : 3 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:1.3%" title="Sandboxes : 51 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:12.3%" title="Linux : its sockets, Docker, the rest : 481 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">10,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="10,000 clients : 1,100 MB of 3916 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:3.8%" title="API Maker : 148 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:4.0%" title="MongoDB of API Maker : 155 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.3%" title="Redis : 13 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:5.6%" title="Sandboxes : 220 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:14.4%" title="Linux : its sockets, Docker, the rest : 563 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">25,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="25,000 clients : 1,239 MB of 3916 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:5.1%" title="API Maker : 200 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:4.8%" title="MongoDB of API Maker : 190 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:0.7%" title="Redis : 29 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:5.6%" title="Sandboxes : 220 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:15.3%" title="Linux : its sockets, Docker, the rest : 601 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">50,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="50,000 clients : 1,429 MB of 3916 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:7.1%" title="API Maker : 278 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:4.8%" title="MongoDB of API Maker : 186 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:1.4%" title="Redis : 55 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:5.6%" title="Sandboxes : 220 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:17.6%" title="Linux : its sockets, Docker, the rest : 690 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">100,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="100,000 clients : 1,852 MB of 3916 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:11.2%" title="API Maker : 438 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:4.8%" title="MongoDB of API Maker : 186 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:2.7%" title="Redis : 106 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:5.6%" title="Sandboxes : 219 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:23.0%" title="Linux : its sockets, Docker, the rest : 902 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">150,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="150,000 clients : 2,238 MB of 3916 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:15.4%" title="API Maker : 603 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:4.8%" title="MongoDB of API Maker : 187 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:4.2%" title="Redis : 163 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:5.6%" title="Sandboxes : 219 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:27.2%" title="Linux : its sockets, Docker, the rest : 1,066 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">200,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="200,000 clients : 2,600 MB of 3916 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:19.2%" title="API Maker : 753 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:4.8%" title="MongoDB of API Maker : 187 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:5.4%" title="Redis : 211 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:5.6%" title="Sandboxes : 219 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:31.4%" title="Linux : its sockets, Docker, the rest : 1,230 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">250,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="250,000 clients : 3,010 MB of 3916 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:22.8%" title="API Maker : 892 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:4.8%" title="MongoDB of API Maker : 186 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:6.6%" title="Redis : 259 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:5.6%" title="Sandboxes : 219 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:37.1%" title="Linux : its sockets, Docker, the rest : 1,454 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">300,000 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="300,000 clients : 3,331 MB of 3916 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:25.7%" title="API Maker : 1,008 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:4.0%" title="MongoDB of API Maker : 157 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:8.3%" title="Redis : 323 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:4.1%" title="Sandboxes : 159 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:43.0%" title="Linux : its sockets, Docker, the rest : 1,683 MB"></span></div></div></div>
<div class="am-bench-mem"><span class="am-bench-mem__name">338,006 clients</span><div class="am-bench-mem__bars"><span class="am-bench-mem__when">connected</span><div class="am-bench-stack" role="img" aria-label="338,006 clients : 3,465 MB of 3916 MB used"><span class="am-bench-stack__seg am-bench-stack__seg--am" style="width:28.3%" title="API Maker : 1,108 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--mongo" style="width:3.2%" title="MongoDB of API Maker : 125 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--redis" style="width:9.1%" title="Redis : 356 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--sandbox" style="width:2.5%" title="Sandboxes : 99 MB"></span><span class="am-bench-stack__seg am-bench-stack__seg--os" style="width:45.4%" title="Linux : its sockets, Docker, the rest : 1,778 MB"></span></div></div></div>

| Clients | API Maker | Redis | Kernel | MongoDB | Sandboxes | Server, used | Available | Swap | CPU busy |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| None (at rest) | 109 | 1 | 202 | 123 | 51 | **767** | 3,149 | 0 | 1.7 % |
| **10,000** | 148 | 12 | 271 | 155 | 220 | **1,100** | 2,816 | 0 | 1.7 % |
| **25,000** | 200 | 27 | 311 | 190 | 220 | **1,239** | 2,677 | 0 | 1.5 % |
| **50,000** | 278 | 52 | 414 | 186 | 220 | **1,429** | 2,488 | 0 | 2.9 % |
| **100,000** | 438 | 102 | 627 | 186 | 219 | **1,852** | 2,064 | 0 | 3.1 % |
| **150,000** | 603 | 157 | 838 | 187 | 219 | **2,238** | 1,678 | 0 | 5.1 % |
| **200,000** | 753 | 204 | 1,050 | 187 | 219 | **2,600** | 1,316 | 0 | 8.3 % |
| **250,000** | 892 | 250 | 1,264 | 186 | 219 | **3,010** | 906 | 0 | 10.9 % |
| **300,000** | 1,008 | 313 | 1,469 | 157 | 159 | **3,331** | 585 | 136 | 13.6 % |
| **338,006** | 1,108 | 347 | 1,627 | 125 | 99 | **3,465** | 451 | 270 | 13.8 % |

Memory in MB. API Maker is the resident memory of its process ; Redis is the memory of its data (`used_memory`) ; the kernel of Linux keeps every socket and every tracked connection in its slab ; a container is counted the way `docker stats` counts it. CPU busy is the whole server while the clients wait : the server pings every client once a minute, and each answers.

### Memory when the server is full { #memory-at-full }

With **338,006 clients** connected and waiting, of the 3,916 MB of the server :

| Part | At rest, no client | 338,006 clients | More |
|---|--:|--:|--:|
| **API Maker** (process) | 109 MB | **1,108 MB** | + 1,000 MB |
| Redis (container) | 3 MB | **356 MB** | + 353 MB |
| Linux kernel : sockets, tracked connections (slab) | 202 MB | **1,627 MB** | + 1,424 MB |
| MongoDB of API Maker (container) | 123 MB | **125 MB** | + 1 MB |
| Sandboxes (2 containers) | 51 MB | **99 MB** | + 48 MB |
| **Whole server**, used | 767 MB | **3,465 MB** | + 2,699 MB |
| Available | 3,149 MB | **451 MB** | |
| Swap used | 0 MB | **270 MB** | |
| Open files of API Maker | 27 | **338,034** | |
| Keys of Redis · channels it listens on | 13 · 5 | **676,028 · 338,011** | |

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
        <span class="am-bench-kpi__value">0.91<small>s</small></span>
        <span class="am-bench-kpi__sub">until the last client read it</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Half of them told after</span>
        <span class="am-bench-kpi__value">493<small>ms</small></span>
        <span class="am-bench-kpi__sub">the first after 172 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--purple">
        <span class="am-bench-kpi__label">Clients told / second</span>
        <span class="am-bench-kpi__value">54,802</span>
        <span class="am-bench-kpi__sub">one call, every client</span>
    </div>
</div>

| Broadcast | Clients told | The call answered after | The first client | Half of them | 99 % of them | The last one | Clients told a second |
|---|--:|--:|--:|--:|--:|--:|--:|
| 1 | 50,000 of 50,000 | 0.93 s | 179 ms | 534 ms | 904 ms | **916 ms** | 54,587 |
| 2 | 50,000 of 50,000 | 0.92 s | 172 ms | 493 ms | 898 ms | **912 ms** | 54,802 |
| 3 | 50,000 of 50,000 | 1.02 s | 168 ms | 579 ms | 998 ms | **1,013 ms** | 49,346 |

One call of the emit event WS API tells every client : API Maker asks Redis for the clients of the event, publishes the notification for each of them, and the server which holds a client sends it. The times are counted from the moment the call is written to the moment a client reads its notification.

| Memory, 50,000 clients | One subscription each | Two subscriptions each | A subscription more, per client |
|---|--:|--:|--:|
| API Maker | 278 MB | 300 MB | 0.5 KB |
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
        <span class="am-bench-kpi__value">7,417</span>
        <span class="am-bench-kpi__sub">445,467 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">7.34<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 7.34 ms · TCP 0.25 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">13.6<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 26.4 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.9 vCPU</b> · MongoDB <b>0.0 vCPU</b> · whole server busy <b>99 %</b> · load generator busy <b>60 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Connect : the token of the API user · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>"
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, leave

┌─────────────┬─────────┬──────────┬──────────┬──────────┬──────────┬─────────┬──────────┐
│ Stat        │ 2.5%    │ 50%      │ 97.5%    │ 99%      │ Avg      │ Stdev   │ Max      │
├─────────────┼─────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ TCP connect │ 0.18 ms │ 0.25 ms  │ 0.67 ms  │ 1.33 ms  │ 0.3 ms   │ 0.32 ms │ 11.53 ms │
├─────────────┼─────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ CONNECTED   │ 2.26 ms │ 7.34 ms  │ 12.43 ms │ 13.56 ms │ 7.25 ms  │ 2.76 ms │ 26.37 ms │
├─────────────┼─────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ Left        │ 7.39 ms │ 13.44 ms │ 19.87 ms │ 21.15 ms │ 13.45 ms │ 3.3 ms  │ 34.5 ms  │
└─────────────┴─────────┴──────────┴──────────┴──────────┴──────────┴─────────┴──────────┘
┌─────────────┬───────┬───────┬───────┬───────┬─────────┬────────┬───────┐
│ Stat        │ 1%    │ 2.5%  │ 50%   │ 97.5% │ Avg     │ Stdev  │ Min   │
├─────────────┼───────┼───────┼───────┼───────┼─────────┼────────┼───────┤
│ Clients/Sec │ 7,056 │ 7,181 │ 7,336 │ 7,836 │ 7,424.4 │ 215.76 │ 7,056 │
└─────────────┴───────┴───────┴───────┴───────┴─────────┴────────┴───────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

445k clients let in in 60.06s, 0 refused or lost
```

</div>

### Connect : both tokens { #connect-2-tokens }

A client connects with `x-am-authorization` and `x-am-user-authorization`, is told `CONNECTED`, and leaves. Both tokens are checked : the one of the API user, and the one of a person, made by the DB token generator of the account.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">7,077</span>
        <span class="am-bench-kpi__sub">425,048 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">7.76<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 7.76 ms · TCP 0.25 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">14.5<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 31.6 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.9 vCPU</b> · MongoDB <b>0.0 vCPU</b> · whole server busy <b>100 %</b> · load generator busy <b>58 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Connect : both tokens · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, leave

┌─────────────┬─────────┬──────────┬──────────┬──────────┬─────────┬─────────┬──────────┐
│ Stat        │ 2.5%    │ 50%      │ 97.5%    │ 99%      │ Avg     │ Stdev   │ Max      │
├─────────────┼─────────┼──────────┼──────────┼──────────┼─────────┼─────────┼──────────┤
│ TCP connect │ 0.18 ms │ 0.25 ms  │ 1.02 ms  │ 1.49 ms  │ 0.32 ms │ 0.31 ms │ 13.77 ms │
├─────────────┼─────────┼──────────┼──────────┼──────────┼─────────┼─────────┼──────────┤
│ CONNECTED   │ 2.41 ms │ 7.76 ms  │ 13.36 ms │ 14.49 ms │ 7.71 ms │ 2.93 ms │ 31.63 ms │
├─────────────┼─────────┼──────────┼──────────┼──────────┼─────────┼─────────┼──────────┤
│ Left        │ 7.62 ms │ 14.02 ms │ 21.2 ms  │ 22.64 ms │ 14.1 ms │ 3.54 ms │ 37.25 ms │
└─────────────┴─────────┴──────────┴──────────┴──────────┴─────────┴─────────┴──────────┘
┌─────────────┬───────┬───────┬───────┬───────┬─────────┬────────┬───────┐
│ Stat        │ 1%    │ 2.5%  │ 50%   │ 97.5% │ Avg     │ Stdev  │ Min   │
├─────────────┼───────┼───────┼───────┼───────┼─────────┼────────┼───────┤
│ Clients/Sec │ 6,437 │ 6,464 │ 7,111 │ 7,603 │ 7,084.1 │ 330.46 │ 6,437 │
└─────────────┴───────┴───────┴───────┴───────┴─────────┴────────┴───────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

425k clients let in in 60.06s, 0 refused or lost
```

</div>

### Connect with both tokens and subscribe { #subscribe }

The whole of what an application does : connect with both tokens, `CONNECTED`, one `REGISTER` for a custom WebSocket event with a condition of its own (`recipientId` : its user id), the answer, then leave. API Maker checks the groups and the auth provider of the event, keeps the subscription in Redis and listens on its channel ; when the client leaves, all of it is taken back.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">3,464</span>
        <span class="am-bench-kpi__sub">208,028 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">25.1<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 5.65 ms · TCP 0.23 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">35.0<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 46.3 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.5 vCPU</b> · Redis <b>0.2 vCPU</b> · whole server busy <b>100 %</b> · load generator busy <b>36 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Connect with both tokens and subscribe · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>" --register 'order-updates'
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, REGISTER, leave

┌─────────────┬──────────┬──────────┬──────────┬──────────┬──────────┬─────────┬──────────┐
│ Stat        │ 2.5%     │ 50%      │ 97.5%    │ 99%      │ Avg      │ Stdev   │ Max      │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ TCP connect │ 0.18 ms  │ 0.23 ms  │ 0.41 ms  │ 0.62 ms  │ 0.26 ms  │ 0.17 ms │ 11.2 ms  │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ CONNECTED   │ 1.78 ms  │ 5.65 ms  │ 10.66 ms │ 11.66 ms │ 5.79 ms  │ 2.32 ms │ 22.85 ms │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ REGISTER    │ 16.31 ms │ 25.15 ms │ 33.15 ms │ 35.04 ms │ 25.02 ms │ 4.22 ms │ 46.3 ms  │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ Left        │ 20.05 ms │ 28.83 ms │ 37.7 ms  │ 39.55 ms │ 28.85 ms │ 4.41 ms │ 52.58 ms │
└─────────────┴──────────┴──────────┴──────────┴──────────┴──────────┴─────────┴──────────┘
┌─────────────┬───────┬───────┬───────┬───────┬─────────┬───────┬───────┐
│ Stat        │ 1%    │ 2.5%  │ 50%   │ 97.5% │ Avg     │ Stdev │ Min   │
├─────────────┼───────┼───────┼───────┼───────┼─────────┼───────┼───────┤
│ Clients/Sec │ 3,378 │ 3,383 │ 3,463 │ 3,576 │ 3,467.1 │ 50.75 │ 3,378 │
└─────────────┴───────┴───────┴───────┴───────┴─────────┴───────┴───────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

208k clients let in in 60.06s, 0 refused or lost
```

</div>

### Subscribe to an event with a can user connect code { #can-user-connect }

The same, on an event whose *can user connect code* decides who may subscribe : it reads the person of `x-am-user-authorization` from `g.req.auth`. The code ran in the server itself (lean code, QuickJS).

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">2,891</span>
        <span class="am-bench-kpi__sub">173,650 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">30.1<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 6.26 ms · TCP 0.24 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">43.1<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 90.8 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.5 vCPU</b> · Redis <b>0.2 vCPU</b> · whole server busy <b>100 %</b> · load generator busy <b>32 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Subscribe to an event with a can user connect code · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>" --register 'checked-token'
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, REGISTER, leave

┌─────────────┬──────────┬──────────┬──────────┬──────────┬──────────┬─────────┬──────────┐
│ Stat        │ 2.5%     │ 50%      │ 97.5%    │ 99%      │ Avg      │ Stdev   │ Max      │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ TCP connect │ 0.19 ms  │ 0.24 ms  │ 0.49 ms  │ 0.73 ms  │ 0.27 ms  │ 0.19 ms │ 11.05 ms │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ CONNECTED   │ 2 ms     │ 6.26 ms  │ 11.59 ms │ 12.79 ms │ 6.4 ms   │ 2.52 ms │ 28.5 ms  │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ REGISTER    │ 19.94 ms │ 30.14 ms │ 40.38 ms │ 43.1 ms  │ 30.17 ms │ 5.36 ms │ 90.82 ms │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ Left        │ 24.14 ms │ 34.4 ms  │ 45.47 ms │ 48.48 ms │ 34.56 ms │ 5.62 ms │ 97.28 ms │
└─────────────┴──────────┴──────────┴──────────┴──────────┴──────────┴─────────┴──────────┘
┌─────────────┬───────┬───────┬───────┬───────┬─────────┬───────┬───────┐
│ Stat        │ 1%    │ 2.5%  │ 50%   │ 97.5% │ Avg     │ Stdev │ Min   │
├─────────────┼───────┼───────┼───────┼───────┼─────────┼───────┼───────┤
│ Clients/Sec │ 2,280 │ 2,790 │ 2,895 │ 3,022 │ 2,894.2 │ 96.02 │ 2,280 │
└─────────────┴───────┴───────┴───────┴───────┴─────────┴───────┴───────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

174k clients let in in 60.06s, 0 refused or lost
```

</div>

### Subscribe : the code reads the database { #can-user-connect-database }

The same, with a can user connect code which also reads the person from the database (`g.sys.db.getAll` with a `find`) before it answers : one read of MongoDB for every subscription. The code ran in a sandbox of the account.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">1,368</span>
        <span class="am-bench-kpi__sub">82,156 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">66.6<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 9.68 ms · TCP 0.25 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">93.1<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 114 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.7 vCPU</b> · Redis <b>0.1 vCPU</b> · MongoDB <b>0.3 vCPU</b> · sandboxes <b>0.7 vCPU</b> · whole server busy <b>100 %</b> · load generator busy <b>16 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Subscribe : the code reads the database · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>" --register 'checked-database'
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, REGISTER, leave

┌─────────────┬──────────┬──────────┬──────────┬───────────┬──────────┬──────────┬───────────┐
│ Stat        │ 2.5%     │ 50%      │ 97.5%    │ 99%       │ Avg      │ Stdev    │ Max       │
├─────────────┼──────────┼──────────┼──────────┼───────────┼──────────┼──────────┼───────────┤
│ TCP connect │ 0.19 ms  │ 0.25 ms  │ 0.41 ms  │ 0.5 ms    │ 0.26 ms  │ 0.1 ms   │ 5.93 ms   │
├─────────────┼──────────┼──────────┼──────────┼───────────┼──────────┼──────────┼───────────┤
│ CONNECTED   │ 2.96 ms  │ 9.68 ms  │ 18.5 ms  │ 20.14 ms  │ 9.94 ms  │ 4.02 ms  │ 29.7 ms   │
├─────────────┼──────────┼──────────┼──────────┼───────────┼──────────┼──────────┼───────────┤
│ REGISTER    │ 45.86 ms │ 66.56 ms │ 88.58 ms │ 93.12 ms  │ 66.62 ms │ 10.72 ms │ 114.11 ms │
├─────────────┼──────────┼──────────┼──────────┼───────────┼──────────┼──────────┼───────────┤
│ Left        │ 52.03 ms │ 73.02 ms │ 95.62 ms │ 100.48 ms │ 73.1 ms  │ 10.97 ms │ 125.82 ms │
└─────────────┴──────────┴──────────┴──────────┴───────────┴──────────┴──────────┴───────────┘
┌─────────────┬───────┬───────┬───────┬───────┬─────────┬───────┬───────┐
│ Stat        │ 1%    │ 2.5%  │ 50%   │ 97.5% │ Avg     │ Stdev │ Min   │
├─────────────┼───────┼───────┼───────┼───────┼─────────┼───────┼───────┤
│ Clients/Sec │ 1,314 │ 1,314 │ 1,375 │ 1,405 │ 1,369.3 │ 26.47 │ 1,314 │
└─────────────┴───────┴───────┴───────┴───────┴─────────┴───────┴───────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

82k clients let in in 60.06s, 0 refused or lost
```

</div>

### Subscribe : the code reads the clock { #can-user-connect-sandbox }

The same, with a can user connect code which reads the time of the machine (`Date.now()`) : code which is not lean, so API Maker runs it in a sandbox of the account. The code ran in a sandbox of the account.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients / second</span>
        <span class="am-bench-kpi__value">2,550</span>
        <span class="am-bench-kpi__sub">153,134 clients in 60 s, 100 at a time</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p50</span>
        <span class="am-bench-kpi__value">35.3<small>ms</small></span>
        <span class="am-bench-kpi__sub">connected 6.06 ms · TCP 0.24 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">Let in after, p99</span>
        <span class="am-bench-kpi__value">48.8<small>ms</small></span>
        <span class="am-bench-kpi__sub">max 76.8 ms</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Refused or lost</span>
        <span class="am-bench-kpi__value">0</span>
        <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
    </div>
</div>

<p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.3 vCPU</b> · Redis <b>0.2 vCPU</b> · sandboxes <b>0.3 vCPU</b> · whole server busy <b>100 %</b> · load generator busy <b>30 %</b></p>

<div class="am-term" markdown>
<div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · Subscribe : the code reads the clock · 60 s</span></div>

```text
$ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>" --register 'checked-sandbox'
Running 60s test @ ws://<server>:38246
100 clients at a time : connect, CONNECTED, REGISTER, leave

┌─────────────┬──────────┬──────────┬──────────┬──────────┬──────────┬─────────┬──────────┐
│ Stat        │ 2.5%     │ 50%      │ 97.5%    │ 99%      │ Avg      │ Stdev   │ Max      │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ TCP connect │ 0.18 ms  │ 0.24 ms  │ 0.42 ms  │ 0.62 ms  │ 0.26 ms  │ 0.17 ms │ 8.04 ms  │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ CONNECTED   │ 2.04 ms  │ 6.06 ms  │ 10.97 ms │ 12.02 ms │ 6.17 ms  │ 2.29 ms │ 22.59 ms │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ REGISTER    │ 23.97 ms │ 35.33 ms │ 46.34 ms │ 48.77 ms │ 35.24 ms │ 5.63 ms │ 76.8 ms  │
├─────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
│ Left        │ 27.81 ms │ 39.17 ms │ 50.82 ms │ 53.28 ms │ 39.2 ms  │ 5.79 ms │ 85.06 ms │
└─────────────┴──────────┴──────────┴──────────┴──────────┴──────────┴─────────┴──────────┘
┌─────────────┬───────┬───────┬───────┬───────┬─────────┬───────┬───────┐
│ Stat        │ 1%    │ 2.5%  │ 50%   │ 97.5% │ Avg     │ Stdev │ Min   │
├─────────────┼───────┼───────┼───────┼───────┼─────────┼───────┼───────┤
│ Clients/Sec │ 2,468 │ 2,469 │ 2,551 │ 2,632 │ 2,552.2 │ 38.28 │ 2,468 │
└─────────────┴───────┴───────┴───────┴───────┴─────────┴───────┴───────┘

Time from the start of the connection to each step. Clients counted once per second.
# of samples: 60

153k clients let in in 60.06s, 0 refused or lost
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
| No code | – | **3,464** | 25.1 ms | 35.0 ms | – |
| Reads the person of the token | the server (QuickJS) | **2,891** | 30.1 ms | 43.1 ms | 17 % fewer |
| Reads the person from the database | a sandbox of the account | **1,368** | 66.6 ms | 93.1 ms | 61 % fewer |
| Reads the clock | a sandbox of the account | **2,550** | 35.3 ms | 48.8 ms | 26 % fewer |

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
            <span class="am-bench-kpi__sub">60,006 calls in 60 s, 10 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">983</span>
            <span class="am-bench-kpi__sub">60,016 received by 10,000 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">1.74<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 1.79 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">3.70<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 7.91 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.3 vCPU</b> · Redis <b>0.0 vCPU</b> · whole server busy <b>19 %</b> · load generator busy <b>11 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, 1,000 a second</span></div>

    ```text
    $ autocannon -c 10 -d 60 -R 1000 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    10 connections

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬────────┬──────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev  │ Max  │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼────────┼──────┤
    │ Latency │ 1 ms │ 1 ms │ 3 ms  │ 3 ms │ 1.35 ms │ 0.6 ms │ 8 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴────────┴──────┘
    ┌───────────┬────────┬────────┬────────┬────────┬─────────┬───────┬────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%    │ 97.5%  │ Avg     │ Stdev │ Min    │
    ├───────────┼────────┼────────┼────────┼────────┼─────────┼───────┼────────┤
    │ Req/Sec   │ 997    │ 998    │ 1,000  │ 1,006  │ 1,000.1 │ 1.52  │ 997    │
    ├───────────┼────────┼────────┼────────┼────────┼─────────┼───────┼────────┤
    │ Bytes/Sec │ 356 kB │ 356 kB │ 357 kB │ 359 kB │ 357 kB  │ 526 B │ 356 kB │
    └───────────┴────────┴────────┴────────┴────────┴─────────┴───────┴────────┘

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
    │ 50         │ 1            │
    ├────────────┼──────────────┤
    │ 75         │ 2            │
    ├────────────┼──────────────┤
    │ 90         │ 2            │
    ├────────────┼──────────────┤
    │ 97.5       │ 3            │
    ├────────────┼──────────────┤
    │ 99         │ 3            │
    ├────────────┼──────────────┤
    │ 99.9       │ 5            │
    ├────────────┼──────────────┤
    │ 99.99      │ 7            │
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
    10,000 clients subscribed, 64.06s

    ┌──────────┬──────┬─────────┬─────────┬────────┬─────────┬─────────┬─────────┐
    │ Stat     │ 2.5% │ 50%     │ 97.5%   │ 99%    │ Avg     │ Stdev   │ Max     │
    ├──────────┼──────┼─────────┼─────────┼────────┼─────────┼─────────┼─────────┤
    │ Delivery │ 1 ms │ 1.74 ms │ 2.85 ms │ 3.7 ms │ 1.79 ms │ 0.51 ms │ 7.91 ms │
    └──────────┴──────┴─────────┴─────────┴────────┴─────────┴─────────┴─────────┘
    ┌───────────┬────┬──────┬───────┬───────┬───────┬────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%   │ 97.5% │ Avg   │ Stdev  │ Min │
    ├───────────┼────┼──────┼───────┼───────┼───────┼────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 1,000 │ 1,000 │ 951.9 │ 213.44 │ 0   │
    └───────────┴────┴──────┴───────┴───────┴───────┴────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    60k notifications received in 64.06s (60,016 of 60,006 expected), 10.7 MB read
    ```

    </div>

=== "As many as the server takes"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second</span>
            <span class="am-bench-kpi__value">6,757</span>
            <span class="am-bench-kpi__sub">405,367 calls in 60 s, 100 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">6,618</span>
            <span class="am-bench-kpi__sub">405,464 received by 10,000 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">14.7<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 14.6 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">21.5<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 39.4 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.6 vCPU</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>99 %</b> · load generator busy <b>39 %</b></p>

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
    │ Latency │ 9 ms │ 14 ms │ 20 ms │ 21 ms │ 14.26 ms │ 2.76 ms │ 52 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬────────┬─────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%  │ Avg     │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼────────┼─────────┼─────────┼─────────┤
    │ Req/Sec   │ 6,527   │ 6,555   │ 6,755   │ 6,991  │ 6,756.6 │ 96.88   │ 6,527   │
    ├───────────┼─────────┼─────────┼─────────┼────────┼─────────┼─────────┼─────────┤
    │ Bytes/Sec │ 2.33 MB │ 2.34 MB │ 2.41 MB │ 2.5 MB │ 2.41 MB │ 34.4 kB │ 2.33 MB │
    └───────────┴─────────┴─────────┴─────────┴────────┴─────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 240

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 3            │
    ├────────────┼──────────────┤
    │ 0.01       │ 4            │
    ├────────────┼──────────────┤
    │ 0.1        │ 5            │
    ├────────────┼──────────────┤
    │ 1          │ 7            │
    ├────────────┼──────────────┤
    │ 2.5        │ 9            │
    ├────────────┼──────────────┤
    │ 10         │ 11           │
    ├────────────┼──────────────┤
    │ 25         │ 13           │
    ├────────────┼──────────────┤
    │ 50         │ 14           │
    ├────────────┼──────────────┤
    │ 75         │ 16           │
    ├────────────┼──────────────┤
    │ 90         │ 18           │
    ├────────────┼──────────────┤
    │ 97.5       │ 20           │
    ├────────────┼──────────────┤
    │ 99         │ 21           │
    ├────────────┼──────────────┤
    │ 99.9       │ 25           │
    ├────────────┼──────────────┤
    │ 99.99      │ 40           │
    ├────────────┼──────────────┤
    │ 99.999     │ 48           │
    └────────────┴──────────────┘

    405k requests in 60.03s, 145 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    10,000 clients subscribed, 64.27s

    ┌──────────┬─────────┬──────────┬──────────┬──────────┬──────────┬─────────┬──────────┐
    │ Stat     │ 2.5%    │ 50%      │ 97.5%    │ 99%      │ Avg      │ Stdev   │ Max      │
    ├──────────┼─────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
    │ Delivery │ 9.09 ms │ 14.67 ms │ 20.14 ms │ 21.52 ms │ 14.63 ms │ 2.72 ms │ 39.39 ms │
    └──────────┴─────────┴──────────┴──────────┴──────────┴──────────┴─────────┴──────────┘
    ┌───────────┬────┬──────┬───────┬───────┬─────────┬─────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%   │ 97.5% │ Avg     │ Stdev   │ Min │
    ├───────────┼────┼──────┼───────┼───────┼─────────┼─────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 6,742 │ 6,908 │ 6,461.3 │ 1336.22 │ 0   │
    └───────────┴────┴──────┴───────┴───────┴─────────┴─────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    405k notifications received in 64.27s (405,464 of 405,367 expected), 72.6 MB read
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
            <span class="am-bench-kpi__value">4,930</span>
            <span class="am-bench-kpi__sub">301,000 received by 1,000 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">10.3<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 10.5 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">18.3<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 23.3 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.2 vCPU</b> · whole server busy <b>9 %</b> · load generator busy <b>8 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A broadcast to 1,000 clients, 5 a second</span></div>

    ```text
    $ autocannon -c 1 -d 60 -R 5 -l -m POST -b '{"name":"announcements","eventData":{"t":<now>,"type":"announcement","text":"Hello from API Maker"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    1 connections

    ┌─────────┬──────┬──────┬───────┬───────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%   │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼───────┼─────────┼─────────┼───────┤
    │ Latency │ 1 ms │ 9 ms │ 18 ms │ 19 ms │ 9.21 ms │ 5.09 ms │ 23 ms │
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
    │ 90         │ 16           │
    ├────────────┼──────────────┤
    │ 97.5       │ 18           │
    ├────────────┼──────────────┤
    │ 99         │ 19           │
    ├────────────┼──────────────┤
    │ 99.9       │ 21           │
    ├────────────┼──────────────┤
    │ 99.99      │ 23           │
    ├────────────┼──────────────┤
    │ 99.999     │ 23           │
    └────────────┴──────────────┘

    305 requests in 60.05s, 108 kB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    1,000 clients subscribed, 64.06s

    ┌──────────┬─────────┬──────────┬──────────┬──────────┬──────────┬─────────┬─────────┐
    │ Stat     │ 2.5%    │ 50%      │ 97.5%    │ 99%      │ Avg      │ Stdev   │ Max     │
    ├──────────┼─────────┼──────────┼──────────┼──────────┼──────────┼─────────┼─────────┤
    │ Delivery │ 3.91 ms │ 10.35 ms │ 17.71 ms │ 18.32 ms │ 10.46 ms │ 4.18 ms │ 23.3 ms │
    └──────────┴─────────┴──────────┴──────────┴──────────┴──────────┴─────────┴─────────┘
    ┌───────────┬────┬──────┬───────┬───────┬─────────┬─────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%   │ 97.5% │ Avg     │ Stdev   │ Min │
    ├───────────┼────┼──────┼───────┼───────┼─────────┼─────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 5,000 │ 5,000 │ 4,774.2 │ 1006.74 │ 0   │
    └───────────┴────┴──────┴───────┴───────┴─────────┴─────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    301k notifications received in 64.06s (301,000 of 300,000 expected), 46.2 MB read
    ```

    </div>

=== "As many as the server takes"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second</span>
            <span class="am-bench-kpi__value">71</span>
            <span class="am-bench-kpi__sub">4,266 calls in 60 s, 10 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">69,874</span>
            <span class="am-bench-kpi__sub">4,275,000 received by 1,000 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">126<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 124 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">207<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 270 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.8 vCPU</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>98 %</b> · load generator busy <b>54 %</b></p>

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
    │ Latency │ 71 ms │ 141 ms │ 209 ms │ 223 ms │ 139.88 ms │ 33.12 ms │ 343 ms │
    └─────────┴───────┴────────┴────────┴────────┴───────────┴──────────┴────────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬───────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev   │ Min   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼───────┤
    │ Req/Sec   │ 64      │ 64      │ 70      │ 88      │ 71.1    │ 5.11    │ 64    │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼───────┤
    │ Bytes/Sec │ 23.1 kB │ 23.1 kB │ 25.2 kB │ 31.7 kB │ 25.6 kB │ 1.84 kB │ 23 kB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴───────┘

    Req/Bytes counts sampled once per second.
    # of samples: 120

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 27           │
    ├────────────┼──────────────┤
    │ 0.01       │ 27           │
    ├────────────┼──────────────┤
    │ 0.1        │ 40           │
    ├────────────┼──────────────┤
    │ 1          │ 58           │
    ├────────────┼──────────────┤
    │ 2.5        │ 71           │
    ├────────────┼──────────────┤
    │ 10         │ 98           │
    ├────────────┼──────────────┤
    │ 25         │ 121          │
    ├────────────┼──────────────┤
    │ 50         │ 141          │
    ├────────────┼──────────────┤
    │ 75         │ 158          │
    ├────────────┼──────────────┤
    │ 90         │ 180          │
    ├────────────┼──────────────┤
    │ 97.5       │ 209          │
    ├────────────┼──────────────┤
    │ 99         │ 223          │
    ├────────────┼──────────────┤
    │ 99.9       │ 266          │
    ├────────────┼──────────────┤
    │ 99.99      │ 343          │
    ├────────────┼──────────────┤
    │ 99.999     │ 343          │
    └────────────┴──────────────┘

    4k requests in 60.02s, 1.54 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    1,000 clients subscribed, 64.19s

    ┌──────────┬─────────┬──────────┬───────────┬───────────┬───────────┬──────────┬───────────┐
    │ Stat     │ 2.5%    │ 50%      │ 97.5%     │ 99%       │ Avg       │ Stdev    │ Max       │
    ├──────────┼─────────┼──────────┼───────────┼───────────┼───────────┼──────────┼───────────┤
    │ Delivery │ 56.9 ms │ 125.5 ms │ 190.72 ms │ 206.59 ms │ 124.16 ms │ 32.88 ms │ 270.34 ms │
    └──────────┴─────────┴──────────┴───────────┴───────────┴───────────┴──────────┴───────────┘
    ┌───────────┬────┬──────┬────────┬────────┬──────────┬──────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%    │ 97.5%  │ Avg      │ Stdev    │ Min │
    ├───────────┼────┼──────┼────────┼────────┼──────────┼──────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 69,793 │ 89,366 │ 68,154.5 │ 14561.23 │ 0   │
    └───────────┴────┴──────┴────────┴────────┴──────────┴──────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    4.28M notifications received in 64.19s (4,275,000 of 4,266,000 expected), 655.9 MB read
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
            <span class="am-bench-kpi__value">4,970</span>
            <span class="am-bench-kpi__sub">301,000 received by 100 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">35.1<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 34.3 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">54.8<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 63.4 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.2 vCPU</b> · Redis <b>0.0 vCPU</b> · MongoDB <b>0.0 vCPU</b> · whole server busy <b>13 %</b> · load generator busy <b>11 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · Inserts told to 100 clients, 50 inserts a second</span></div>

    ```text
    $ autocannon -c 10 -d 60 -R 50 -l -m POST -b '{"customer_id":1,"first_name":"BENCH","last_name":"INSERT","phone":<now>,"last_update":"2006-02-15T04:34:00.330Z","pincode":111111,"shipping_id":2,"dob":"2022-10-30T03:25:03.000Z","country":"India"}' -H "content-type: application/json" "http://<server>:38246/api/schema/bench/mongodb/am_bench/inserts_public/save-single-or-multiple"
    Running 60s test @ http://<server>:38246/api/schema/bench/mongodb/am_bench/inserts_public/save-single-or-multiple
    10 connections

    ┌─────────┬──────┬───────┬───────┬───────┬─────────┬────────┬───────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg     │ Stdev  │ Max   │
    ├─────────┼──────┼───────┼───────┼───────┼─────────┼────────┼───────┤
    │ Latency │ 1 ms │ 10 ms │ 27 ms │ 30 ms │ 11.2 ms │ 7.3 ms │ 41 ms │
    └─────────┴──────┴───────┴───────┴───────┴─────────┴────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬───────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼───────┼─────────┤
    │ Req/Sec   │ 50      │ 50      │ 50      │ 50      │ 50      │ 0     │ 50      │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼───────┼─────────┤
    │ Bytes/Sec │ 30.2 kB │ 30.2 kB │ 30.3 kB │ 30.3 kB │ 30.2 kB │ 4 B   │ 30.2 kB │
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
    │ 10         │ 2            │
    ├────────────┼──────────────┤
    │ 25         │ 5            │
    ├────────────┼──────────────┤
    │ 50         │ 10           │
    ├────────────┼──────────────┤
    │ 75         │ 16           │
    ├────────────┼──────────────┤
    │ 90         │ 21           │
    ├────────────┼──────────────┤
    │ 97.5       │ 27           │
    ├────────────┼──────────────┤
    │ 99         │ 30           │
    ├────────────┼──────────────┤
    │ 99.9       │ 35           │
    ├────────────┼──────────────┤
    │ 99.99      │ 39           │
    ├────────────┼──────────────┤
    │ 99.999     │ 41           │
    └────────────┴──────────────┘

    3k requests in 60.06s, 1.81 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    100 clients subscribed, 63.57s

    ┌──────────┬─────────┬──────────┬──────────┬──────────┬──────────┬─────────┬──────────┐
    │ Stat     │ 2.5%    │ 50%      │ 97.5%    │ 99%      │ Avg      │ Stdev   │ Max      │
    ├──────────┼─────────┼──────────┼──────────┼──────────┼──────────┼─────────┼──────────┤
    │ Delivery │ 12.6 ms │ 35.07 ms │ 51.74 ms │ 54.75 ms │ 34.27 ms │ 9.91 ms │ 63.42 ms │
    └──────────┴─────────┴──────────┴──────────┴──────────┴──────────┴─────────┴──────────┘
    ┌───────────┬────┬──────┬───────┬───────┬─────────┬─────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%   │ 97.5% │ Avg     │ Stdev   │ Min │
    ├───────────┼────┼──────┼───────┼───────┼─────────┼─────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 5,000 │ 5,000 │ 4,774.2 │ 1006.74 │ 0   │
    └───────────┴────┴──────┴───────┴───────┴─────────┴─────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    301k notifications received in 63.57s (301,000 of 300,000 expected), 94.4 MB read
    ```

    </div>

=== "As many as the server takes"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second</span>
            <span class="am-bench-kpi__value">506</span>
            <span class="am-bench-kpi__sub">30,386 calls in 60 s, 100 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">49,312</span>
            <span class="am-bench-kpi__sub">3,046,100 received by 100 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">693<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 674 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">845<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 999 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.4 vCPU</b> · Redis <b>0.1 vCPU</b> · MongoDB <b>0.3 vCPU</b> · whole server busy <b>98 %</b> · load generator busy <b>39 %</b></p>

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
    │ Latency │ 105 ms │ 196 ms │ 294 ms │ 322 ms │ 196.7 ms │ 47.66 ms │ 462 ms │
    └─────────┴────────┴────────┴────────┴────────┴──────────┴──────────┴────────┘
    ┌───────────┬────────┬────────┬────────┬────────┬────────┬─────────┬────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%    │ 97.5%  │ Avg    │ Stdev   │ Min    │
    ├───────────┼────────┼────────┼────────┼────────┼────────┼─────────┼────────┤
    │ Req/Sec   │ 445    │ 446    │ 483    │ 641    │ 506.44 │ 56.91   │ 445    │
    ├───────────┼────────┼────────┼────────┼────────┼────────┼─────────┼────────┤
    │ Bytes/Sec │ 269 kB │ 270 kB │ 292 kB │ 388 kB │ 306 kB │ 34.4 kB │ 269 kB │
    └───────────┴────────┴────────┴────────┴────────┴────────┴─────────┴────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 240

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 23           │
    ├────────────┼──────────────┤
    │ 0.01       │ 32           │
    ├────────────┼──────────────┤
    │ 0.1        │ 50           │
    ├────────────┼──────────────┤
    │ 1          │ 87           │
    ├────────────┼──────────────┤
    │ 2.5        │ 105          │
    ├────────────┼──────────────┤
    │ 10         │ 138          │
    ├────────────┼──────────────┤
    │ 25         │ 165          │
    ├────────────┼──────────────┤
    │ 50         │ 196          │
    ├────────────┼──────────────┤
    │ 75         │ 227          │
    ├────────────┼──────────────┤
    │ 90         │ 255          │
    ├────────────┼──────────────┤
    │ 97.5       │ 294          │
    ├────────────┼──────────────┤
    │ 99         │ 322          │
    ├────────────┼──────────────┤
    │ 99.9       │ 397          │
    ├────────────┼──────────────┤
    │ 99.99      │ 430          │
    ├────────────┼──────────────┤
    │ 99.999     │ 462          │
    └────────────┴──────────────┘

    30k requests in 60.03s, 18.4 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    100 clients subscribed, 64.78s

    ┌──────────┬───────────┬───────────┬───────────┬───────────┬───────────┬──────────┬───────────┐
    │ Stat     │ 2.5%      │ 50%       │ 97.5%     │ 99%       │ Avg       │ Stdev    │ Max       │
    ├──────────┼───────────┼───────────┼───────────┼───────────┼───────────┼──────────┼───────────┤
    │ Delivery │ 494.85 ms │ 693.25 ms │ 820.74 ms │ 845.31 ms │ 673.74 ms │ 94.63 ms │ 998.91 ms │
    └──────────┴───────────┴───────────┴───────────┴───────────┴───────────┴──────────┴───────────┘
    ┌───────────┬────┬──────┬────────┬────────┬──────────┬──────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%    │ 97.5%  │ Avg      │ Stdev    │ Min │
    ├───────────┼────┼──────┼────────┼────────┼──────────┼──────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 48,312 │ 63,866 │ 48,140.6 │ 11758.63 │ 0   │
    └───────────┴────┴──────┴────────┴────────┴──────────┴──────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 65

    3.05M notifications received in 64.78s (3,046,100 of 3,038,600 expected), 955.4 MB read
    ```

    </div>


## With every client connected { #full }

The same runs once more, with 338,006 clients connected and waiting : what a server which is full of WebSocket clients still does.

| | No client, or 10,000 | 338,006 clients connected |
|---|--:|--:|
| A notification for one person, 1,000 a second : delivery p50 | 1.74 ms | **1.76 ms** |
| … p99 | 3.70 ms | **3.03 ms** |
| A notification for one person, as many as the server takes | 6,618 / s | **5,705 / s** |
| Get all with both tokens, 100 connections (autocannon) | 3,058 req/s | **2,614 req/s** |
| … latency p50 / p99 | 32 ms / 55 ms | **33 ms / 170 ms** |

=== "Notification, 1,000 a second"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second (paced)</span>
            <span class="am-bench-kpi__value">1,000</span>
            <span class="am-bench-kpi__sub">60,005 calls in 60 s, 10 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">983</span>
            <span class="am-bench-kpi__sub">60,015 received by 338,006 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">1.76<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 1.79 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">3.03<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 41.1 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.4 vCPU</b> · Redis <b>0.0 vCPU</b> · whole server busy <b>28 %</b> · load generator busy <b>19 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, 1,000 a second, every client connected</span></div>

    ```text
    $ autocannon -c 10 -d 60 -R 1000 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    10 connections

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼───────┤
    │ Latency │ 1 ms │ 1 ms │ 3 ms  │ 5 ms │ 1.46 ms │ 1.79 ms │ 41 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴───────┘
    ┌───────────┬────────┬────────┬────────┬────────┬──────────┬───────┬────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%    │ 97.5%  │ Avg      │ Stdev │ Min    │
    ├───────────┼────────┼────────┼────────┼────────┼──────────┼───────┼────────┤
    │ Req/Sec   │ 998    │ 999    │ 1,000  │ 1,002  │ 1,000.09 │ 0.62  │ 998    │
    ├───────────┼────────┼────────┼────────┼────────┼──────────┼───────┼────────┤
    │ Bytes/Sec │ 356 kB │ 357 kB │ 357 kB │ 358 kB │ 357 kB   │ 207 B │ 356 kB │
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
    │ 1          │ 1            │
    ├────────────┼──────────────┤
    │ 2.5        │ 1            │
    ├────────────┼──────────────┤
    │ 10         │ 1            │
    ├────────────┼──────────────┤
    │ 25         │ 1            │
    ├────────────┼──────────────┤
    │ 50         │ 1            │
    ├────────────┼──────────────┤
    │ 75         │ 2            │
    ├────────────┼──────────────┤
    │ 90         │ 2            │
    ├────────────┼──────────────┤
    │ 97.5       │ 3            │
    ├────────────┼──────────────┤
    │ 99         │ 5            │
    ├────────────┼──────────────┤
    │ 99.9       │ 32           │
    ├────────────┼──────────────┤
    │ 99.99      │ 40           │
    ├────────────┼──────────────┤
    │ 99.999     │ 41           │
    └────────────┴──────────────┘

    61k requests in 60.04s, 21.4 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    338,006 clients subscribed, 64.05s

    ┌──────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬──────────┐
    │ Stat     │ 2.5%    │ 50%     │ 97.5%   │ 99%     │ Avg     │ Stdev   │ Max      │
    ├──────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼──────────┤
    │ Delivery │ 1.01 ms │ 1.76 ms │ 2.71 ms │ 3.03 ms │ 1.79 ms │ 0.54 ms │ 41.06 ms │
    └──────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴──────────┘
    ┌───────────┬────┬──────┬───────┬───────┬───────┬────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%   │ 97.5% │ Avg   │ Stdev  │ Min │
    ├───────────┼────┼──────┼───────┼───────┼───────┼────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 1,000 │ 1,000 │ 951.9 │ 213.52 │ 0   │
    └───────────┴────┴──────┴───────┴───────┴───────┴────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    60k notifications received in 64.05s (60,015 of 60,005 expected), 10.8 MB read
    ```

    </div>

=== "Notification, as many as the server takes"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second</span>
            <span class="am-bench-kpi__value">5,791</span>
            <span class="am-bench-kpi__sub">347,446 calls in 60 s, 100 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">5,705</span>
            <span class="am-bench-kpi__sub">347,546 received by 338,006 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">15.1<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 17.1 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">64.8<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 263 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.6 vCPU</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>100 %</b> · load generator busy <b>45 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, as many as the server takes, every client connected</span></div>

    ```text
    $ autocannon -c 100 -d 60 -w 4 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    100 connections
    4 workers

    ┌─────────┬──────┬───────┬───────┬───────┬──────────┬──────────┬────────┐
    │ Stat    │ 2.5% │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev    │ Max    │
    ├─────────┼──────┼───────┼───────┼───────┼──────────┼──────────┼────────┤
    │ Latency │ 9 ms │ 15 ms │ 42 ms │ 66 ms │ 16.73 ms │ 11.86 ms │ 263 ms │
    └─────────┴──────┴───────┴───────┴───────┴──────────┴──────────┴────────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Req/Sec   │ 5,239   │ 5,379   │ 5,759   │ 6,279   │ 5,791   │ 221.85  │ 5,239   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Bytes/Sec │ 1.87 MB │ 1.92 MB │ 2.06 MB │ 2.24 MB │ 2.07 MB │ 79.2 kB │ 1.87 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 240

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
    │ 10         │ 11           │
    ├────────────┼──────────────┤
    │ 25         │ 13           │
    ├────────────┼──────────────┤
    │ 50         │ 15           │
    ├────────────┼──────────────┤
    │ 75         │ 17           │
    ├────────────┼──────────────┤
    │ 90         │ 20           │
    ├────────────┼──────────────┤
    │ 97.5       │ 42           │
    ├────────────┼──────────────┤
    │ 99         │ 66           │
    ├────────────┼──────────────┤
    │ 99.9       │ 162          │
    ├────────────┼──────────────┤
    │ 99.99      │ 235          │
    ├────────────┼──────────────┤
    │ 99.999     │ 260          │
    └────────────┴──────────────┘

    348k requests in 60.03s, 124 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    338,006 clients subscribed, 63.93s

    ┌──────────┬─────────┬──────────┬──────────┬─────────┬──────────┬──────────┬───────────┐
    │ Stat     │ 2.5%    │ 50%      │ 97.5%    │ 99%     │ Avg      │ Stdev    │ Max       │
    ├──────────┼─────────┼──────────┼──────────┼─────────┼──────────┼──────────┼───────────┤
    │ Delivery │ 9.13 ms │ 15.12 ms │ 41.76 ms │ 64.8 ms │ 17.06 ms │ 11.71 ms │ 263.42 ms │
    └──────────┴─────────┴──────────┴──────────┴─────────┴──────────┴──────────┴───────────┘
    ┌───────────┬────┬──────┬───────┬───────┬─────────┬─────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%   │ 97.5% │ Avg     │ Stdev   │ Min │
    ├───────────┼────┼──────┼───────┼───────┼─────────┼─────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 5,738 │ 6,268 │ 5,559.6 │ 1058.35 │ 0   │
    └───────────┴────┴──────┴───────┴───────┴─────────┴─────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    348k notifications received in 63.93s (347,546 of 347,446 expected), 62.9 MB read
    ```

    </div>

=== "Get all with both tokens"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Requests / second</span>
            <span class="am-bench-kpi__value">2,614</span>
            <span class="am-bench-kpi__sub">156,776 requests in 60 s</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p50</span>
            <span class="am-bench-kpi__value">33<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 37.77 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Latency p99</span>
            <span class="am-bench-kpi__value">170<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 413 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Errors</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">non-2xx, errors, timeouts</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>1.1 vCPU</b> · Redis <b>0.0 vCPU</b> · MongoDB <b>0.6 vCPU</b> · whole server busy <b>100 %</b> · load generator busy <b>34 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · get all with both tokens · 338,006 WebSocket clients connected</span></div>

    ```text
    $ autocannon -c 100 -d 60 -w 4 -l -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" "http://<server>:38246/api/schema/bench/mongodb/am_bench/customers"
    Running 60s test @ http://<server>:38246/api/schema/bench/mongodb/am_bench/customers
    100 connections
    4 workers

    ┌─────────┬───────┬───────┬────────┬────────┬──────────┬──────────┬────────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5%  │ 99%    │ Avg      │ Stdev    │ Max    │
    ├─────────┼───────┼───────┼────────┼────────┼──────────┼──────────┼────────┤
    │ Latency │ 14 ms │ 33 ms │ 103 ms │ 170 ms │ 37.77 ms │ 27.63 ms │ 413 ms │
    └─────────┴───────┴───────┴────────┴────────┴──────────┴──────────┴────────┘
    ┌───────────┬─────────┬────────┬─────────┬─────────┬──────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%   │ 50%     │ 97.5%   │ Avg      │ Stdev  │ Min     │
    ├───────────┼─────────┼────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Req/Sec   │ 2,459   │ 2,523  │ 2,607   │ 2,765   │ 2,613.47 │ 64.5   │ 2,459   │
    ├───────────┼─────────┼────────┼─────────┼─────────┼──────────┼────────┼─────────┤
    │ Bytes/Sec │ 6.73 MB │ 6.9 MB │ 7.13 MB │ 7.57 MB │ 7.15 MB  │ 176 kB │ 6.73 MB │
    └───────────┴─────────┴────────┴─────────┴─────────┴──────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 240

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 0            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 3            │
    ├────────────┼──────────────┤
    │ 1          │ 10           │
    ├────────────┼──────────────┤
    │ 2.5        │ 14           │
    ├────────────┼──────────────┤
    │ 10         │ 21           │
    ├────────────┼──────────────┤
    │ 25         │ 27           │
    ├────────────┼──────────────┤
    │ 50         │ 33           │
    ├────────────┼──────────────┤
    │ 75         │ 40           │
    ├────────────┼──────────────┤
    │ 90         │ 49           │
    ├────────────┼──────────────┤
    │ 97.5       │ 103          │
    ├────────────┼──────────────┤
    │ 99         │ 170          │
    ├────────────┼──────────────┤
    │ 99.9       │ 322          │
    ├────────────┼──────────────┤
    │ 99.99      │ 383          │
    ├────────────┼──────────────┤
    │ 99.999     │ 413          │
    └────────────┴──────────────┘

    157k requests in 60.04s, 429 MB read
    ```

    </div>


## A restart { #restart }

API Maker was restarted (`systemctl restart api_maker_be`) with 253,504 clients connected : the newest left first, down to 75 % of the 338,006 it held. Every client of a restarted server comes back within the same seconds and waits for its turn with its request in the kernel, about 4 KB each : a server needs that room. It takes what Redis keeps of them out first, then closes every client with the code `1001` (*Server is going away*) ; each client waits one to five seconds, as an application does, connects again with the same tokens and sends its `REGISTER` again. The server which comes back lets 256 clients in at a time and handles the messages of 256 at a time, the others wait for their turn : its memory comes back to what it was, not higher.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--amber">
        <span class="am-bench-kpi__label">Clients dropped</span>
        <span class="am-bench-kpi__value">253,504</span>
        <span class="am-bench-kpi__sub">of 253,504 connected</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">All back after</span>
        <span class="am-bench-kpi__value">159.1<small>s</small></span>
        <span class="am-bench-kpi__sub">the restart itself : 29.6 s</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">A client was away, p50</span>
        <span class="am-bench-kpi__value">68.7<small>s</small></span>
        <span class="am-bench-kpi__sub">its own wait of 1 to 5 s counted</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">A client was away, p99</span>
        <span class="am-bench-kpi__value">96.5<small>s</small></span>
        <span class="am-bench-kpi__sub">the longest : 154 s</span>
    </div>
</div>

After the restart, with the 253,504 clients back : API Maker 945 MB (1,108 MB before it), 1,125 MB of memory available. They were then told again, each for itself, 1,000 notifications a second for 60 seconds : **all 60,000 arrived**, in 1.75 ms (p50) and 2.94 ms (p99). A client whose subscription had not come back with it would have been told nothing.

### Every client leaves at once { #leave }

At the end of the run, the 253,504 clients closed their connection in the same second, as when a network or a load balancer in front of the server goes. The server had closed every one of their sockets after **15.1 s**, and Redis held nothing of them any more after **16.1 s**. A socket is closed at once, and Redis is told behind it.

## Questions

### How many WebSocket connections can API Maker hold on 2 dedicated vCPUs and 4 GB ?

338,006 clients were connected at the same time on this server, each with both tokens and a subscription of its own, with MongoDB, Redis and two sandboxes on the same machine. Memory is what ends first : a client costs about 8.5 KB of the server in all.

### How much memory does a WebSocket client cost ?

About 8.5 KB : 3.1 KB in the API Maker process, 4.3 KB in the Linux kernel (its socket) and 1.0 KB in Redis (its subscription). Measured between 100,000 and 250,000 clients which wait, each connected with both tokens and one subscription.

### How many clients can connect each second ?

3,464 clients a second connected with both tokens, subscribed and left, 100 at a time ; 7,077 a second without a subscription. With a can user connect code on the event : 2,891 a second.

### How fast does a notification reach a client ?

At 1,000 notifications a second, each for one person among 10,000 : 1.74 ms from the HTTP call to the client (p50), 3.70 ms for 99 % of them. With as many calls as the server takes : 6,618 notifications a second.

### Do connected WebSocket clients slow the APIs down ?

Get all with both tokens answered 3,058 requests a second with no WebSocket client, and 2,614 with 338,006 clients connected and waiting. A client which waits costs memory ; its CPU is a ping a minute.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "How many WebSocket connections can API Maker hold on 2 dedicated vCPUs and 4 GB ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "338,006 clients were connected at the same time on this server, each with both tokens and a subscription of its own, with MongoDB, Redis and two sandboxes on the same machine. Memory is what ends first : a client costs about 8.5 KB of the server in all."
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
        "text": "3,464 clients a second connected with both tokens, subscribed and left, 100 at a time ; 7,077 a second without a subscription. With a can user connect code on the event : 2,891 a second."
      }
    },
    {
      "@type": "Question",
      "name": "How fast does a notification reach a client ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "At 1,000 notifications a second, each for one person among 10,000 : 1.74 ms from the HTTP call to the client (p50), 3.70 ms for 99 % of them. With as many calls as the server takes : 6,618 notifications a second."
      }
    },
    {
      "@type": "Question",
      "name": "Do connected WebSocket clients slow the APIs down ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Get all with both tokens answered 3,058 requests a second with no WebSocket client, and 2,614 with 338,006 clients connected and waiting. A client which waits costs memory ; its CPU is a ping a minute."
      }
    }
  ]
}
</script>
