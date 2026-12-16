---
title: "Scale API Maker WebSockets to N users : one big server or several small ones"
description: "How API Maker serves N WebSocket users - servers behind a load balancer sharing one Redis, how many you need, and one big server against several small ones."
keywords: scale WebSockets, WebSocket architecture, WebSocket load balancing, concurrent WebSocket connections, one big server or many small servers, Redis pub/sub, sticky sessions, WebSocket capacity planning, API Maker, real-time
---

<nav class="am-bench-switch" aria-label="WebSocket benchmark servers"><div class="am-bench-switch__row am-bench-switch__row--shared"><span class="am-bench-switch__group">Shared CPU</span><div class="am-bench-switch__items"><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-shared-1-vcpu-1gb.html">1 vCPU<small>1 GB · 26k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-shared-2-vcpu-4gb.html">2 vCPU<small>4 GB · 338k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-shared-4-vcpu-8gb.html">4 vCPU<small>8 GB · 802k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-shared-8-vcpu-32gb.html">8 vCPU<small>32 GB · 3.66M clients</small></a></div></div><div class="am-bench-switch__row am-bench-switch__row--dedicated"><span class="am-bench-switch__group">Dedicated CPU</span><div class="am-bench-switch__items"><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-dedicated-2-vcpu-4gb.html">2 vCPU<small>4 GB · 338k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-dedicated-4-vcpu-8gb.html">4 vCPU<small>8 GB · 796k clients</small></a><a class="am-bench-switch__item" href="/v4/docs/benchmarks/websockets/linode-dedicated-8-vcpu-16gb.html">8 vCPU<small>16 GB · 1.73M clients</small></a></div></div><div class="am-bench-switch__row am-bench-switch__row--compare"><span class="am-bench-switch__group">Compare</span><div class="am-bench-switch__items"><a class="am-bench-switch__item am-bench-switch__item--all" href="/v4/docs/benchmarks/websockets/index.html">WebSockets<small>the answers</small></a><a class="am-bench-switch__item am-bench-switch__item--all" href="/v4/docs/benchmarks/websockets/summary.html">All results<small>every server side by side</small></a><a class="am-bench-switch__item am-bench-switch__item--all is-current" href="/v4/docs/benchmarks/websockets/scaling.html" aria-current="page">Scale to N users<small>one server or many</small></a></div></div></nav>

<div class="am-hero am-bench-hero">
    <div class="am-hero__eyebrow"><i></i> WebSocket benchmarks · Scaling · API Maker 4.0.0 · 14 October 2026</div>
    <h1 class="am-hero__title">Scale WebSockets to N users : <span>add servers, they share one Redis.</span></h1>
    <p class="am-hero__lead">A WebSocket stays on the server it reached, and a notification can come from any server : Redis carries it to the one which holds the client. So N users are a matter of memory, spread over as many servers as it takes. Measured on 3 clusters of the same price : the same 8 dedicated vCPUs and 16 GB for API Maker as one server, two, and four, with MongoDB and Redis on a server of their own.</p>
    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Clients on 1 server</span>
            <span class="am-bench-kpi__value">2,022,026</span>
            <span class="am-bench-kpi__sub">1 × 8 vCPU · 16 GB, one Redis</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--amber">
            <span class="am-bench-kpi__label">Memory per client</span>
            <span class="am-bench-kpi__value">8.5 to 8.8<small>KB</small></span>
            <span class="am-bench-kpi__sub">the whole of it : API Maker, the kernel, Redis</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Servers for N users</span>
            <span class="am-bench-kpi__value">N ÷ C + 1</span>
            <span class="am-bench-kpi__sub">C : the clients one server holds, by its memory</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">One server of four stops</span>
            <span class="am-bench-kpi__value">25 %</span>
            <span class="am-bench-kpi__sub">of the clients dropped, back after 38.0 s</span>
        </div>
    </div>
</div>

<!-- am-video: scale-out -->

## The picture { #architecture }

<div class="am-diagram">
<svg viewBox="0 0 760 392" role="img" aria-label="How API Maker serves N WebSocket users : the clients keep a WebSocket open to a load balancer, which passes each one to an API Maker server ; every server holds the clients which reached it, about 8 to 9 KB each ; all the servers share one Redis, which keeps a key and a channel per subscription and carries every notification to the server which holds the client, and one MongoDB. More users : more servers.">
<title>N WebSocket users : a load balancer, API Maker servers which each hold their clients, one Redis they share</title>
<defs>
    <marker id="wsn-arr" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0.5 L8 4 L0 7.5 Z" class="am-d__arrow am-d__arrow--req"/></marker>
    <marker id="wsn-arr-ok" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0.5 L8 4 L0 7.5 Z" class="am-d__arrow am-d__arrow--ok"/></marker>
    <marker id="wsn-arr-your" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0.5 L8 4 L0 7.5 Z" class="am-d__arrow am-d__arrow--your"/></marker>
</defs>

<!-- the users -->
<rect x="150" y="10" width="458" height="44" rx="9" class="am-d__node am-d__node--req"/><text x="379" y="28" text-anchor="middle" class="am-d__t">N users : browsers, mobile apps, devices</text><text x="379" y="41" text-anchor="middle" class="am-d__x">each keeps one WebSocket open : wss://ws.example.com/?x-am-authorization=…&x-am-user-authorization=…</text>
<path d="M379 54 V78" class="am-d__wire am-d__wire--req am-d__flow" marker-end="url(#wsn-arr)"/>

<!-- the load balancer -->
<rect x="150" y="78" width="458" height="44" rx="9" class="am-d__node "/><text x="379" y="96" text-anchor="middle" class="am-d__t">Load balancer : Caddy, HAProxy, or the one of your cloud</text><text x="379" y="109" text-anchor="middle" class="am-d__x">ends TLS, hands each WebSocket to one server. No sticky session : a WebSocket stays where it connected</text>

<!-- the servers -->
<rect x="140" y="136" width="478" height="100" rx="12" class="am-d__node am-d__node--am"/>
<rect x="150" y="150" width="142" height="74" rx="9" class="am-d__node am-d__node--raised"/><text x="221" y="168" text-anchor="middle" class="am-d__t">API Maker server 1</text><text x="221" y="181" text-anchor="middle" class="am-d__x">holds the clients which</text><text x="221" y="194" text-anchor="middle" class="am-d__x">reached it : a socket,</text><text x="221" y="207" text-anchor="middle" class="am-d__x am-d__c--blue">about 8 to 9 KB each</text>
<path d="M221 122 V150" class="am-d__wire am-d__wire--req am-d__flow" marker-end="url(#wsn-arr)"/>
<path d="M221 224 V262" class="am-d__wire am-d__wire--ok am-d__flow am-d__flow--back" marker-start="url(#wsn-arr-ok)"/>
<rect x="308" y="150" width="142" height="74" rx="9" class="am-d__node am-d__node--raised"/><text x="379" y="168" text-anchor="middle" class="am-d__t">API Maker server 2</text><text x="379" y="181" text-anchor="middle" class="am-d__x">holds the clients which</text><text x="379" y="194" text-anchor="middle" class="am-d__x">reached it : a socket,</text><text x="379" y="207" text-anchor="middle" class="am-d__x am-d__c--blue">about 8 to 9 KB each</text>
<path d="M379 122 V150" class="am-d__wire am-d__wire--req am-d__flow" marker-end="url(#wsn-arr)"/>
<path d="M379 224 V262" class="am-d__wire am-d__wire--ok am-d__flow am-d__flow--back" marker-start="url(#wsn-arr-ok)"/>
<rect x="466" y="150" width="142" height="74" rx="9" class="am-d__node am-d__node--raised"/><text x="537" y="168" text-anchor="middle" class="am-d__t">API Maker server 3</text><text x="537" y="181" text-anchor="middle" class="am-d__x">holds the clients which</text><text x="537" y="194" text-anchor="middle" class="am-d__x">reached it : a socket,</text><text x="537" y="207" text-anchor="middle" class="am-d__x am-d__c--blue">about 8 to 9 KB each</text>
<path d="M537 122 V150" class="am-d__wire am-d__wire--req am-d__flow" marker-end="url(#wsn-arr)"/>
<path d="M537 224 V262" class="am-d__wire am-d__wire--ok am-d__flow am-d__flow--back" marker-start="url(#wsn-arr-ok)"/>
<text x="458" y="147" text-anchor="middle" class="am-d__tag am-d__c--blue">API Maker servers</text>

<!-- one more -->
<rect x="632" y="150" width="116" height="74" rx="9" class="am-d__node am-d__node--your am-d__fill--your"/>
<text x="690" y="170" text-anchor="middle" class="am-d__t am-d__c--purple">+ 1 server</text>
<text x="690" y="185" text-anchor="middle" class="am-d__x">+ 26k to 3.66M clients,</text>
<text x="690" y="198" text-anchor="middle" class="am-d__x">by its memory.</text>
<text x="690" y="211" text-anchor="middle" class="am-d__x">Nothing else changes</text>

<!-- redis and mongodb -->
<rect x="150" y="262" width="300" height="62" rx="9" class="am-d__node am-d__node--ok am-d__fill--ok"/><text x="300" y="280" text-anchor="middle" class="am-d__t">Redis of API Maker (internal)</text><text x="300" y="293" text-anchor="middle" class="am-d__x">a key and a channel for every subscription :</text><text x="300" y="306" text-anchor="middle" class="am-d__x am-d__c--green">about 1.0 to 1.1 KB per client · carries every notification</text><text x="300" y="319" text-anchor="middle" class="am-d__x">to the server which holds the client</text>
<rect x="466" y="262" width="142" height="62" rx="9" class="am-d__node "/><text x="537" y="280" text-anchor="middle" class="am-d__t">MongoDB of API Maker</text><text x="537" y="293" text-anchor="middle" class="am-d__x">accounts, events, groups,</text><text x="537" y="306" text-anchor="middle" class="am-d__x">the can user connect code</text><text x="537" y="319" text-anchor="middle" class="am-d__x">(read once, then kept)</text>

<!-- what notifies -->
<rect x="12" y="150" width="116" height="74" rx="9" class="am-d__node am-d__node--your am-d__fill--your"/><text x="70" y="168" text-anchor="middle" class="am-d__t am-d__c--purple">What notifies</text><text x="70" y="181" text-anchor="middle" class="am-d__x">an API call which</text><text x="70" y="194" text-anchor="middle" class="am-d__x">succeeds, on any server,</text><text x="70" y="207" text-anchor="middle" class="am-d__code">or emitEventWS(…)</text>
<path d="M70 224 V293 H150" class="am-d__wire am-d__wire--your am-d__flow" marker-end="url(#wsn-arr-your)"/>
<text x="76" y="252" class="am-d__x am-d__c--purple">publish</text>

<!-- the rule -->
<rect x="12" y="338" width="736" height="44" rx="9" class="am-d__node"/>
<text x="24" y="356" class="am-d__t">Servers = N ÷ clients one server holds, + 1 spare.</text>
<text x="24" y="371" class="am-d__x">Memory of the API servers : N × 8 to 9 KB, over the servers. Memory of Redis : N × 1.0 to 1.1 KB per subscription. Measured : 1,915,960 clients on 2 servers, 1,619,372 on 4.</text>
</svg>
</div>

- **The clients** connect to one address, `wss://ws.example.com`, with their tokens in the query string.
- **A load balancer** ends TLS and hands each WebSocket to one API Maker server : Caddy (the installer writes its line), HAProxy, or the load balancer of your cloud. It needs no sticky session, a WebSocket stays on the server it reached.
- **Each API Maker server** checks the tokens, keeps its clients and their subscriptions, and pings them. Its clients cost it memory, about 8.5 to 8.8 KB each, and almost no CPU while they wait.
- **One Redis**, the internal Redis of API Maker, is shared by the servers : a key and a channel for every subscription. The server which answers an API call, or runs `emitEventWS`, publishes the notification there ; the server which holds the client hears it and sends it.
- **MongoDB** keeps the accounts, the events and their can user connect code : read when a client subscribes, then kept by each server.

## Count the servers { #sizing }

1. **Memory.** Users connected at once × the memory of a client (8.5 to 8.8 KB with both tokens and one subscription ; more subscriptions cost a little more each). It is spread over the API servers ; Redis takes 1.0 to 1.1 KB of it per subscription.
2. **Servers.** That memory ÷ what one server has left once API Maker, its sandboxes and Linux have theirs : the [page of each server](/v4/docs/benchmarks/websockets/summary.html#capacity) gives the clients it held. Add one server, so that the others can take the clients of one which stops.
3. **The rest follows.** New clients a second and notifications a second grow with the vCPUs : the [results](/v4/docs/benchmarks/websockets/summary.html#connect) of each server size say how many.

| Users connected at once | Memory they take, in all | Servers of 16 GB (1,732,035 clients each) | Memory of Redis |
|--:|--:|--:|--:|
| **10,000** | 86 MB | 1 + 1 spare | 10 MB |
| **100,000** | 861 MB | 1 + 1 spare | 104 MB |
| **500,000** | 4.2 GB | 1 + 1 spare | 522 MB |
| **1,000,000** | 8.4 GB | 1 + 1 spare | 1 GB |
| **5,000,000** | 42.1 GB | 3 + 1 spare | 5.1 GB |

The open files of the service and the table of the firewall follow the memory of the server (the installer, 256 for each MB) : the memory is what ends, on every server measured.

## One big server or several small ones { #big-or-small }

The same 8 dedicated vCPUs and 16 GB of memory for API Maker, at the same price a month, as **one** server, **two**, and **four**. Each time, MongoDB and Redis run on a server of their own, the clients go to the API servers in turn, and autocannon calls every API server at once.

<figure class="am-bench-chart" aria-label="Clients connected at once, for the same price">
    <figcaption class="am-bench-chart__head"><strong>Clients connected at once, for the same price</strong></figcaption>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#cluster-1x8">1 × 8 vCPU · 16 GB</a><small>$144 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:85.0%"></span><span class="am-bench-bar__value">2,022,026</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#cluster-2x4">2 × 4 vCPU · 8 GB</a><small>$144 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:80.5%"></span><span class="am-bench-bar__value">1,915,960</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#cluster-4x2">4 × 2 vCPU · 4 GB</a><small>$144 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--dedicated"><span class="am-bench-bar__fill" style="width:68.1%"></span><span class="am-bench-bar__value">1,619,372</span></span></span></div>
</figure>

<figure class="am-bench-chart" aria-label="New clients per second : both tokens and a subscription">
    <figcaption class="am-bench-chart__head"><strong>New clients per second : both tokens and a subscription</strong></figcaption>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#cluster-1x8">1 × 8 vCPU · 16 GB</a><small>$144 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:83.1%"></span><span class="am-bench-bar__value">12,412</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#cluster-2x4">2 × 4 vCPU · 8 GB</a><small>$144 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:85.0%"></span><span class="am-bench-bar__value">12,696</span></span></span></div>
    <div class="am-bench-row"><span class="am-bench-row__label"><a href="#cluster-4x2">4 × 2 vCPU · 4 GB</a><small>$144 / month</small></span><span class="am-bench-row__bars"><span class="am-bench-bar am-bench-bar--mongodb"><span class="am-bench-bar__fill" style="width:68.9%"></span><span class="am-bench-bar__value">10,297</span></span></span></div>
</figure>

| | [1 × 8 vCPU · 16 GB](/v4/docs/benchmarks/websockets/scaling.html#cluster-1x8) | [2 × 4 vCPU · 8 GB](/v4/docs/benchmarks/websockets/scaling.html#cluster-2x4) | [4 × 2 vCPU · 4 GB](/v4/docs/benchmarks/websockets/scaling.html#cluster-4x2) |
|---|--:|--:|--:|
| Clients connected at once | **2,022,026** | **1,915,960** | **1,619,372** |
| … on each server | 2,022,026 | 957,980 | 404,843 |
| Memory per client, in all | 8.8 KB | 8.8 KB | 8.6 KB |
| New clients a second (both tokens, a subscription) | **12,412** | **12,696** | **10,297** |
| … connect only, both tokens | 19,917 | 21,417 | 17,882 |
| A notification for one person : delivery p50 | 1.01 ms | 1.18 ms | 1.37 ms |
| … p99 | 1.72 ms | 1.80 ms | 2.51 ms |
| Notifications a second, one person each | 24,305 | 24,977 | 25,566 |
| Notifications a second, broadcast | 217,711 | 228,910 | 272,609 |
| One server stops : clients dropped | 1,516,519 of 1,516,519 (100 %) | 383,192 of 766,384 (50 %) | 242,906 of 971,623 (25 %) |
| … all back after | 221 s | 68.0 s | 38.0 s |

- **They hold about the same.** Every server keeps some memory for itself (API Maker at rest, two sandboxes, Linux, Docker), so four small servers hold a little less than one big one.
- **They let in about as many clients a second**, and tell as many : the work is the same, spread over the same vCPUs, and Redis does its part on its own server.
- **A server which stops takes its share of the clients with it** : all of them on one big server, a quarter on four. The clients come back by themselves, in 68.0 s on 2 × 4 vCPU · 8 GB and 38.0 s on 4 × 2 vCPU · 4 GB ; on one server they wait for it to start again, 221 s in all.
- **Several servers can be restarted one at a time** : a new version of API Maker, or of your code, without every client going away at once.

**So : one server while everything fits on it, several as soon as the clients must not all drop together.** Keep the other servers under 75 % full with four of them (50 % with two) : they then have room for the clients of the one which stops.

## What ends first { #limits }

| Limit | Where | What it is |
|---|---|---|
| **Memory** | Each API server | 8.5 to 8.8 KB per client. The first limit on every server measured. |
| Open files | Each API server | A client is one open file. The installer lets the service open as many as the firewall tracks connections, 256 for each MB of memory and 1,048,576 at the least (`LimitNOFILE`, and `fs.nr_open` with it) : API Maker keeps a few for itself, and a sixteenth of its connections (4,096 at the most) for the calls of the APIs : without them, a server whose clients held every connection would answer no API call for as long as they stay. One more client is answered `503`. |
| Tracked connections | Each API server | Docker makes Linux track every connection, and Linux drops new ones once its table is full (`nf_conntrack: table full`). As Linux sets it up, the table holds 262,144 connections on 4 GB or more, and a closed connection stays in it two minutes : the installer gives it room for 256 connections per MB of memory (twice the clients the memory holds, for the ones which come back after a restart while their old connections are still in it), and API Maker says at its start when the table is what limits it. |
| Memory of the network | Each API server | A socket which holds something unread, or something its client has not acknowledged yet, keeps a page of the memory Linux gives all its TCP connections together (`net.ipv4.tcp_mem` : about 9 % of the memory of the server, as Linux sets it up). Past it, Linux slows every connection of the server down, the ones to its databases too : it happens when every client of a full server does something in the same second (they all come back, they all leave, they are all told). API Maker raises that memory as its clients come, two pages for each connection and never more than a quarter of the memory of the server (`tcpMemoryPercent`), and closes a socket without waiting for anything else : 601,479 clients which left in the same second were closed after 18.0 s. |
| Ports of a proxy | The load balancer | A proxy reaches one port of one server from one address about 64,000 times (28,000 as Linux sets it up). More clients per server behind a proxy need more addresses on the proxy, or a load balancer which passes the connections on without opening its own. |
| Redis | The data server | One key and one channel per subscription, in memory ; one thread carries every notification. With 2,022,026 clients it held 2,010 MB. |
| Tokens | Your application | A client is closed when its token runs out : give tokens different lifetimes, or the clients all come back in the same second. |

## The clusters, one by one { #clusters }

### 1 × 8 vCPU · 16 GB { #cluster-1x8 }

<div class="am-facts" markdown>

| | |
|---|---|
| API servers | 1 × Dedicated 16 GB (g6-dedicated-8) : 8 dedicated vCPUs and 16 GB each, $144 a month in all. API Maker and its two sandboxes on each, attached to the data server by the installer (`--secondary`) |
| Data server | Dedicated 8 GB (g6-dedicated-4) : AMD EPYC 7642 48-Core Processor, 4 dedicated vCPUs (KVM). MongoDB 8.0.10 and Redis 7.0.5 of API Maker, in Docker ; its own API Maker stopped |
| CPU | AMD EPYC 7642 48-Core Processor |
| System | Ubuntu 24.04.4 LTS, Linux 6.8.0-134, Docker 29.9.0 |
| API Maker | 4.0.0 : release build of api_maker_be_rust 423a34c with the new WebSocket core of 14 October 2026 (opt-level 3, fat LTO), installed by its installer (https://apimaker.dev/v4/install.sh), no reverse proxy |
| Network limits | as the installer sets them, on every API server : 4,093,696 connections tracked (`net.netfilter.nf_conntrack_max`), 16,384 waiting to be accepted, 4,093,696 open files. The memory of all its TCP connections together : raised by API Maker as the clients came, to 3.9 GB at the most (`net.ipv4.tcp_mem`, 25 % of the memory ; Linux gives 9 %) |
| Load generator | Dedicated 32 GB (g6-dedicated-16) : AMD EPYC 7642 48-Core Processor, 16 dedicated vCPUs. The clients go to the API servers in turn, as a load balancer hands them out ; autocannon calls every API server at the same time |
| Network | A VLAN of the same data centre, round trip 0.33 ms (ping) |
| Date | 14 October 2026, 03:19 to 04:02 UTC |

</div>

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients connected</span>
        <span class="am-bench-kpi__value">2,022,026</span>
        <span class="am-bench-kpi__sub">2,022,026 on each of 1 server</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--amber">
        <span class="am-bench-kpi__label">Memory per client</span>
        <span class="am-bench-kpi__value">8.8<small>KB</small></span>
        <span class="am-bench-kpi__sub">API Maker 3.2 · kernel 4.5 · Redis 1.1</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">New clients / second</span>
        <span class="am-bench-kpi__value">12,412</span>
        <span class="am-bench-kpi__sub">both tokens and a subscription · 19,917 without one</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--purple">
        <span class="am-bench-kpi__label">Notification delivered in</span>
        <span class="am-bench-kpi__value">1.01<small>ms</small></span>
        <span class="am-bench-kpi__sub">p50 at 1,000 a second · p99 1.72 ms</span>
    </div>
</div>

The run stopped adding clients at **2,022,026** : the memory of the server `api-1` was full. 2,116 MB of its 15,992 MB were still counted as available, and Linux had moved 1,317 MB to the swap since the clients began to connect, to make that room : 799 MB were left (the run stops when what is available, less what Linux moved to the swap since the clients began to connect, is under 5 % of the memory of the server).

<div class="am-diagram">
<svg viewBox="0 0 760 230" role="img" aria-label="The run of this server, second after second : the WebSocket clients connected, up to 2,022,026, and the memory the server used, up to 14,465 MB of 15,991 MB.">
<title>Clients connected and memory used during the run</title>
<path d="M52 200.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="203" text-anchor="end" class="am-d__x am-d__c--blue">0</text><text x="714" y="203" class="am-d__x am-d__c--green">0 MB</text><path d="M52 154.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="157" text-anchor="end" class="am-d__x am-d__c--blue">506k</text><text x="714" y="157" class="am-d__x am-d__c--green">3.9 GB</text><path d="M52 108.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="111" text-anchor="end" class="am-d__x am-d__c--blue">1.01M</text><text x="714" y="111" class="am-d__x am-d__c--green">7.8 GB</text><path d="M52 62.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="65" text-anchor="end" class="am-d__x am-d__c--blue">1.52M</text><text x="714" y="65" class="am-d__x am-d__c--green">11.7 GB</text><path d="M52 16.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="19" text-anchor="end" class="am-d__x am-d__c--blue">2.02M</text><text x="714" y="19" class="am-d__x am-d__c--green">15.6 GB</text>
<polyline points="52.0,190.4 54.0,190.8 56.0,191.0 58.1,191.0 60.1,190.8 62.1,190.6 64.1,190.7 66.2,190.7 68.2,190.7 70.2,190.7 72.2,190.7 74.3,190.7 76.3,190.7 78.3,190.7 80.3,190.3 82.4,189.8 84.4,189.3 86.4,188.9 88.4,188.5 90.5,188.4 92.5,188.3 94.5,188.3 96.5,188.3 98.6,188.3 100.6,188.3 102.6,188.3 104.6,188.4 106.7,188.5 108.7,188.5 110.7,188.5 112.7,188.5 114.8,188.5 116.8,188.6 118.8,188.6 120.8,188.7 122.9,188.7 124.9,189.5 126.9,189.5 128.9,189.4 131.0,189.4 133.0,189.4 135.0,189.3 137.0,189.2 139.1,189.2 141.1,189.2 143.1,189.3 145.1,189.3 147.2,189.3 149.2,189.3 151.2,189.3 153.2,189.2 155.3,189.2 157.3,180.9 159.3,180.3 161.3,180.5 163.4,181.1 165.4,181.0 167.4,180.7 169.4,180.3 171.5,180.0 173.5,179.9 175.5,179.9 177.5,179.9 179.6,179.8 181.6,179.7 183.6,179.6 185.6,179.5 187.7,179.5 189.7,179.5 191.7,179.5 193.7,179.4 195.8,179.2 197.8,179.1 199.8,179.1 201.8,179.1 203.9,179.0 205.9,179.0 207.9,179.5 209.9,179.2 212.0,180.1 214.0,180.1 216.0,180.1 218.0,180.0 220.0,180.0 222.1,180.0 224.1,179.9 226.1,179.9 228.1,179.9 230.2,179.8 232.2,179.8 234.2,179.8 236.2,179.8 238.3,179.7 240.3,179.7 242.3,179.7 244.3,179.6 246.4,179.7 248.4,179.6 250.4,179.6 252.4,179.6 254.5,179.6 256.5,179.6 258.5,179.6 260.5,179.6 262.6,179.6 264.6,179.6 266.6,179.7 268.6,179.7 270.7,179.8 272.7,179.8 274.7,179.8 276.7,179.8 278.8,179.8 280.8,179.8 282.8,179.8 284.8,179.8 286.9,179.8 288.9,179.9 290.9,179.8 292.9,179.8 295.0,179.8 297.0,179.8 299.0,179.8 301.0,179.8 303.1,179.8 305.1,179.8 307.1,179.8 309.1,179.8 311.2,179.8 313.2,179.8 315.2,179.7 317.2,179.8 319.3,179.8 321.3,179.8 323.3,179.8 325.3,179.8 327.4,179.8 329.4,177.7 331.4,172.9 333.4,172.8 335.5,172.8 337.5,172.8 339.5,172.8 341.5,168.4 343.6,165.2 345.6,165.1 347.6,165.2 349.6,165.1 351.7,165.1 353.7,164.6 355.7,164.3 357.7,163.8 359.8,163.8 361.8,163.7 363.8,163.7 365.8,162.9 367.9,163.0 369.9,162.5 371.9,162.4 373.9,162.4 376.0,163.1 378.0,163.3 380.0,163.4 382.0,163.5 384.0,163.5 386.1,163.5 388.1,163.5 390.1,163.5 392.1,160.0 394.2,155.3 396.2,150.5 398.2,149.1 400.2,149.0 402.3,149.0 404.3,149.0 406.3,146.0 408.3,140.8 410.4,135.7 412.4,133.3 414.4,133.2 416.4,133.1 418.5,133.1 420.5,131.5 422.5,126.6 424.5,121.5 426.6,117.6 428.6,117.6 430.6,117.5 432.6,117.5 434.7,116.9 436.7,111.9 438.7,106.2 440.7,101.6 442.8,101.5 444.8,101.4 446.8,101.4 448.8,101.6 450.9,96.6 452.9,91.9 454.9,87.2 456.9,86.1 459.0,86.1 461.0,86.1 463.0,85.9 465.0,82.6 467.1,77.0 469.1,71.6 471.1,69.2 473.1,69.3 475.2,69.7 477.2,69.6 479.2,67.0 481.2,61.9 483.3,57.6 485.3,54.7 487.3,54.4 489.3,54.3 491.4,54.2 493.4,52.7 495.4,48.1 497.4,43.2 499.5,40.0 501.5,40.1 503.5,40.0 505.5,39.9 507.6,39.6 509.6,39.0 511.6,41.9 513.6,39.7 515.7,42.0 517.7,41.8 519.7,41.7 521.7,41.7 523.8,42.5 525.8,42.3 527.8,42.4 529.8,42.3 531.9,42.9 533.9,42.6 535.9,42.7 537.9,42.7 540.0,42.8 542.0,42.7 544.0,42.9 546.0,42.9 548.0,42.8 550.1,42.8 552.1,42.7 554.1,43.0 556.1,42.9 558.2,42.7 560.2,42.7 562.2,42.5 564.2,42.4 566.3,42.4 568.3,42.3 570.3,42.3 572.3,42.1 574.4,42.1 576.4,42.2 578.4,42.0 580.4,42.1 582.5,41.9 584.5,41.9 586.5,41.9 588.5,41.8 590.6,41.7 592.6,41.8 594.6,41.8 596.6,41.8 598.7,41.8 600.7,41.6 602.7,40.3 604.7,58.2 606.8,58.4 608.8,66.8 610.8,66.9 612.8,67.3 614.9,65.6 616.9,55.2 618.9,57.6 620.9,67.5 623.0,72.6 627.0,139.8 633.1,186.7 635.1,174.6 637.1,159.0 639.2,157.0 641.2,141.2 643.2,123.1 645.2,107.1 647.3,98.9 649.3,97.3 651.3,88.4 653.3,75.1 655.4,68.7 657.4,69.1 659.4,69.0 661.4,70.1 663.5,71.7 665.5,63.1 667.5,58.1 669.5,57.4 671.6,57.6 673.6,57.6 675.6,58.6 677.6,59.0 679.7,59.3 681.7,59.5 683.7,59.7 685.7,59.6 687.8,59.7 689.8,59.9 691.8,60.2 693.8,60.2 695.9,60.2 697.9,60.2 699.9,38.7 704.0,33.6 706.0,100.0 708.0,110.2" class="am-d__wire am-d__wire--ok" stroke-width="1.6"/>
<polyline points="52.0,200.0 54.0,200.0 56.0,200.0 58.1,200.0 60.1,200.0 62.1,200.0 64.1,200.0 66.2,200.0 68.2,200.0 70.2,200.0 72.2,200.0 74.3,200.0 76.3,200.0 78.3,200.0 80.3,200.0 82.4,200.0 84.4,200.0 86.4,200.0 88.4,200.0 90.5,200.0 92.5,200.0 94.5,200.0 96.5,200.0 98.6,200.0 100.6,200.0 102.6,200.0 104.6,200.0 106.7,200.0 108.7,200.0 110.7,200.0 112.7,200.0 114.8,200.0 116.8,200.0 118.8,200.0 120.8,200.0 122.9,200.0 124.9,200.0 126.9,200.0 128.9,200.0 131.0,200.0 133.0,200.0 135.0,200.0 137.0,200.0 139.1,200.0 141.1,200.0 143.1,200.0 145.1,200.0 147.2,200.0 149.2,200.0 151.2,200.0 153.2,200.0 155.3,200.0 157.3,200.0 159.3,200.0 161.3,200.0 163.4,200.0 165.4,200.0 167.4,200.0 169.4,200.0 171.5,200.0 173.5,200.0 175.5,200.0 177.5,200.0 179.6,200.0 181.6,200.0 183.6,200.0 185.6,200.0 187.7,200.0 189.7,200.0 191.7,200.0 193.7,199.6 195.8,199.1 197.8,199.1 199.8,199.1 201.8,199.1 203.9,199.1 205.9,199.1 207.9,199.1 209.9,199.1 212.0,199.1 214.0,199.1 216.0,199.1 218.0,199.1 220.0,199.1 222.1,199.1 224.1,199.1 226.1,199.1 228.1,199.1 230.2,199.1 232.2,199.1 234.2,199.1 236.2,199.1 238.3,199.1 240.3,199.1 242.3,199.1 244.3,199.0 246.4,199.0 248.4,199.0 250.4,199.0 252.4,199.0 254.5,199.0 256.5,199.0 258.5,199.0 260.5,199.0 262.6,199.0 264.6,199.0 266.6,199.0 268.6,199.0 270.7,199.0 272.7,199.0 274.7,199.0 276.7,199.0 278.8,199.0 280.8,199.0 282.8,199.0 284.8,199.0 286.9,199.1 288.9,199.1 290.9,199.1 292.9,199.1 295.0,199.1 297.0,199.1 299.0,199.1 301.0,199.1 303.1,199.1 305.1,199.1 307.1,199.1 309.1,199.1 311.2,199.1 313.2,199.1 315.2,199.1 317.2,199.1 319.3,199.1 321.3,199.1 323.3,199.1 325.3,199.1 327.4,199.1 329.4,196.4 331.4,190.9 333.4,190.9 335.5,190.9 337.5,190.9 339.5,190.9 341.5,185.5 343.6,181.8 345.6,181.8 347.6,181.8 349.6,181.8 351.7,181.8 353.7,181.8 355.7,181.8 357.7,181.8 359.8,181.8 361.8,181.8 363.8,181.8 365.8,181.8 367.9,181.8 369.9,181.8 371.9,181.8 373.9,181.8 376.0,181.8 378.0,181.8 380.0,181.8 382.0,181.8 384.0,181.8 386.1,181.8 388.1,181.8 390.1,181.8 392.1,176.8 394.2,171.0 396.2,165.2 398.2,163.6 400.2,163.6 402.3,163.6 404.3,163.6 406.3,159.8 408.3,153.9 410.4,148.1 412.4,145.4 414.4,145.4 416.4,145.4 418.5,145.4 420.5,142.9 422.5,137.1 424.5,131.3 426.6,127.2 428.6,127.2 430.6,127.2 432.6,127.2 434.7,125.9 436.7,120.1 438.7,114.2 440.7,109.0 442.8,109.0 444.8,109.0 446.8,109.0 448.8,109.0 450.9,103.2 452.9,97.4 454.9,91.6 456.9,90.8 459.0,90.8 461.0,90.8 463.0,90.8 465.0,86.4 467.1,80.4 469.1,74.6 471.1,72.6 473.1,72.6 475.2,72.6 477.2,72.6 479.2,69.4 481.2,63.6 483.3,57.9 485.3,54.4 487.3,54.4 489.3,54.4 491.4,54.4 493.4,52.4 495.4,46.6 497.4,40.8 499.5,36.2 501.5,36.2 503.5,36.2 505.5,36.2 507.6,35.6 509.6,29.8 511.6,23.9 513.6,18.5 515.7,18.0 517.7,18.0 519.7,18.0 521.7,18.0 523.8,16.0 525.8,16.0 527.8,16.0 529.8,16.0 531.9,16.0 533.9,16.0 535.9,16.0 537.9,16.0 540.0,16.0 542.0,16.0 544.0,16.0 546.0,16.0 548.0,16.0 550.1,16.0 552.1,16.0 554.1,16.0 556.1,16.0 558.2,16.0 560.2,16.0 562.2,16.0 564.2,16.0 566.3,16.0 568.3,16.0 570.3,16.0 572.3,16.0 574.4,16.0 576.4,16.0 578.4,16.0 580.4,16.0 582.5,16.0 584.5,16.0 586.5,16.0 588.5,16.0 590.6,16.0 592.6,16.0 594.6,16.0 596.6,16.0 598.7,16.0 600.7,16.0 602.7,62.0 604.7,62.0 606.8,62.0 608.8,62.0 610.8,62.0 612.8,62.0 614.9,62.0 616.9,62.0 618.9,62.0 620.9,62.0 623.0,80.1 627.0,111.0 633.1,177.7 635.1,193.2 637.1,199.8 639.2,199.4 641.2,198.9 643.2,197.3 645.2,196.7 647.3,186.0 649.3,170.4 651.3,161.3 653.3,160.5 655.4,150.8 657.4,132.3 659.4,111.7 661.4,97.2 663.5,81.4 665.5,79.4 667.5,74.4 669.5,62.0 671.6,62.0 673.6,62.0 675.6,62.0 677.6,62.0 679.7,62.0 681.7,62.0 683.7,62.0 685.7,62.0 687.8,62.0 689.8,62.0 691.8,62.0 693.8,62.0 695.9,62.0 697.9,62.0 699.9,78.6 704.0,193.8 706.0,200.0 708.0,200.0" class="am-d__wire am-d__wire--req" stroke-width="1.8"/>
<text x="52.0" y="218" text-anchor="middle" class="am-d__x">0 min</text><text x="158.3" y="218" text-anchor="middle" class="am-d__x">7 min</text><text x="264.6" y="218" text-anchor="middle" class="am-d__x">14 min</text><text x="370.9" y="218" text-anchor="middle" class="am-d__x">21 min</text><text x="477.2" y="218" text-anchor="middle" class="am-d__x">28 min</text><text x="583.5" y="218" text-anchor="middle" class="am-d__x">35 min</text><text x="689.8" y="218" text-anchor="middle" class="am-d__x">42 min</text>
<text x="52" y="11" class="am-d__tag am-d__c--blue">clients connected</text>
<text x="708" y="11" text-anchor="end" class="am-d__tag am-d__c--green">memory used, of 15.6 GB</text>
</svg>
</div>

| Clients connected | API Maker, all servers | Linux kernel, all servers | API servers, used | Least available on a server | Redis (its data) | Data server, used | CPU busy |
|---|--:|--:|--:|--:|--:|--:|--:|
| No client (at rest) | 127 MB | 184 MB | 792 MB | 15,200 MB | 1 MB | 713 MB | 0.3 % |
| **10,000** clients | 166 MB | 328 MB | 1,816 MB | 14,176 MB | 12 MB | 704 MB | 1.8 % |
| **100,000** clients | 451 MB | 634 MB | 2,359 MB | 13,632 MB | 103 MB | 896 MB | 0.9 % |
| **200,000** clients | 764 MB | 1,080 MB | 3,029 MB | 12,963 MB | 204 MB | 1,009 MB | 1.9 % |
| **400,000** clients | 1,408 MB | 1,971 MB | 4,428 MB | 11,564 MB | 404 MB | 1,204 MB | 3.8 % |
| **600,000** clients | 2,062 MB | 2,856 MB | 5,810 MB | 10,182 MB | 625 MB | 1,448 MB | 5.7 % |
| **800,000** clients | 2,666 MB | 3,745 MB | 7,166 MB | 8,826 MB | 810 MB | 1,620 MB | 7.8 % |
| **1,000,000** clients | 3,344 MB | 4,634 MB | 8,561 MB | 7,431 MB | 995 MB | 1,812 MB | 9.8 % |
| **1,200,000** clients | 3,954 MB | 5,524 MB | 9,903 MB | 6,089 MB | 1,249 MB | 2,064 MB | 12.1 % |
| **1,400,000** clients | 4,562 MB | 6,412 MB | 11,349 MB | 4,643 MB | 1,430 MB | 2,265 MB | 14.5 % |
| **1,600,000** clients | 5,167 MB | 7,293 MB | 12,658 MB | 3,334 MB | 1,619 MB | 2,479 MB | 16.7 % |
| **1,800,000** clients | 5,713 MB | 8,136 MB | 13,907 MB | 2,085 MB | 1,800 MB | 2,649 MB | 19.5 % |
| **2,000,000** clients | 5,972 MB | 9,014 MB | 13,747 MB | 2,245 MB | 1,990 MB | 2,842 MB | 22.1 % |
| **2,022,026** clients | 5,890 MB | 9,112 MB | 13,687 MB | 2,305 MB | 2,010 MB | 2,874 MB | 21.7 % |

=== "New clients"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Clients / second</span>
            <span class="am-bench-kpi__value">12,412</span>
            <span class="am-bench-kpi__sub">745,486 clients in 60 s, 100 at a time</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Let in after, p50</span>
            <span class="am-bench-kpi__value">7.04<small>ms</small></span>
            <span class="am-bench-kpi__sub">connected 2.10 ms · TCP 0.24 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Let in after, p99</span>
            <span class="am-bench-kpi__value">10.4<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 21.3 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Refused or lost</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>7.0 vCPU</b> · Redis <b>0.5 vCPU</b> · whole server busy <b>91 %</b> · load generator busy <b>26 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · connect with both tokens and subscribe · 1 server</span></div>

    ```text
    $ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>" --register 'order-updates'
    Running 60s test @ ws://<server>:38246
    100 clients at a time : connect, CONNECTED, REGISTER, leave

    ┌─────────────┬─────────┬─────────┬──────────┬──────────┬─────────┬─────────┬──────────┐
    │ Stat        │ 2.5%    │ 50%     │ 97.5%    │ 99%      │ Avg     │ Stdev   │ Max      │
    ├─────────────┼─────────┼─────────┼──────────┼──────────┼─────────┼─────────┼──────────┤
    │ TCP connect │ 0.18 ms │ 0.24 ms │ 0.44 ms  │ 0.57 ms  │ 0.26 ms │ 0.15 ms │ 10.94 ms │
    ├─────────────┼─────────┼─────────┼──────────┼──────────┼─────────┼─────────┼──────────┤
    │ CONNECTED   │ 0.77 ms │ 2.1 ms  │ 3.98 ms  │ 4.43 ms  │ 2.17 ms │ 0.85 ms │ 12.06 ms │
    ├─────────────┼─────────┼─────────┼──────────┼──────────┼─────────┼─────────┼──────────┤
    │ REGISTER    │ 4.6 ms  │ 7.04 ms │ 9.69 ms  │ 10.42 ms │ 7.06 ms │ 1.29 ms │ 21.26 ms │
    ├─────────────┼─────────┼─────────┼──────────┼──────────┼─────────┼─────────┼──────────┤
    │ Left        │ 5.52 ms │ 7.93 ms │ 11.06 ms │ 11.87 ms │ 8.03 ms │ 1.4 ms  │ 23.38 ms │
    └─────────────┴─────────┴─────────┴──────────┴──────────┴─────────┴─────────┴──────────┘
    ┌─────────────┬────────┬────────┬────────┬────────┬──────────┬────────┬────────┐
    │ Stat        │ 1%     │ 2.5%   │ 50%    │ 97.5%  │ Avg      │ Stdev  │ Min    │
    ├─────────────┼────────┼────────┼────────┼────────┼──────────┼────────┼────────┤
    │ Clients/Sec │ 11,238 │ 11,547 │ 12,468 │ 12,797 │ 12,424.8 │ 301.49 │ 11,238 │
    └─────────────┴────────┴────────┴────────┴────────┴──────────┴────────┴────────┘

    Time from the start of the connection to each step. Clients counted once per second.
    # of samples: 60

    745k clients let in in 60.06s, 0 refused or lost
    ```

    </div>

=== "One person, 1,000 a second"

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
            <span class="am-bench-kpi__value">1.01<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 1.04 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">1.72<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 5.91 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.3 vCPU</b> · Redis <b>0.0 vCPU</b> · whole server busy <b>4 %</b> · load generator busy <b>3 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, 1,000 a second</span></div>

    ```text
    $ autocannon -c 10 -d 60 -R 1000 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    10 connections

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬──────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max  │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼──────┤
    │ Latency │ 0 ms │ 1 ms │ 1 ms  │ 1 ms │ 0.87 ms │ 0.41 ms │ 8 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴──────┘
    ┌───────────┬────────┬────────┬────────┬────────┬────────┬───────┬────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%    │ 97.5%  │ Avg    │ Stdev │ Min    │
    ├───────────┼────────┼────────┼────────┼────────┼────────┼───────┼────────┤
    │ Req/Sec   │ 999    │ 999    │ 1,000  │ 1,001  │ 1,000  │ 0.32  │ 999    │
    ├───────────┼────────┼────────┼────────┼────────┼────────┼───────┼────────┤
    │ Bytes/Sec │ 357 kB │ 357 kB │ 357 kB │ 357 kB │ 357 kB │ 81 B  │ 357 kB │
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
    │ 97.5       │ 1            │
    ├────────────┼──────────────┤
    │ 99         │ 1            │
    ├────────────┼──────────────┤
    │ 99.9       │ 4            │
    ├────────────┼──────────────┤
    │ 99.99      │ 7            │
    ├────────────┼──────────────┤
    │ 99.999     │ 8            │
    └────────────┴──────────────┘

    61k requests in 60.03s, 21.4 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    10,000 clients subscribed, 64.05s

    ┌──────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┐
    │ Stat     │ 2.5%    │ 50%     │ 97.5%   │ 99%     │ Avg     │ Stdev   │ Max     │
    ├──────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Delivery │ 0.84 ms │ 1.01 ms │ 1.45 ms │ 1.72 ms │ 1.04 ms │ 0.17 ms │ 5.91 ms │
    └──────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┘
    ┌───────────┬────┬──────┬───────┬───────┬───────┬────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%   │ 97.5% │ Avg   │ Stdev  │ Min │
    ├───────────┼────┼──────┼───────┼───────┼───────┼────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 1,000 │ 1,000 │ 951.8 │ 213.87 │ 0   │
    └───────────┴────┴──────┴───────┴───────┴───────┴────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    60k notifications received in 64.05s (60,010 of 60,000 expected), 10.7 MB read
    ```

    </div>

=== "One person, as many as the servers take"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second</span>
            <span class="am-bench-kpi__value">24,592</span>
            <span class="am-bench-kpi__sub">1,475,433 calls in 60 s, 100 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">24,305</span>
            <span class="am-bench-kpi__sub">1,475,533 received by 10,000 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">3.88<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 3.93 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">5.66<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 529 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>7.7 vCPU</b> · Redis <b>0.3 vCPU</b> · whole server busy <b>97 %</b> · load generator busy <b>28 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, as many as the server takes</span></div>

    ```text
    $ autocannon -c 100 -d 60 -w 10 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    100 connections
    10 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬────────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max    │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼────────┤
    │ Latency │ 2 ms │ 4 ms │ 5 ms  │ 5 ms │ 3.54 ms │ 0.81 ms │ 251 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴────────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Req/Sec   │ 22,895  │ 22,927  │ 24,831  │ 25,087  │ 24,591.47 │ 622.5  │ 22,887  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Bytes/Sec │ 8.17 MB │ 8.18 MB │ 8.86 MB │ 8.95 MB │ 8.78 MB   │ 222 kB │ 8.17 MB │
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
    │ 99.999     │ 28           │
    └────────────┴──────────────┘

    1476k requests in 60.01s, 527 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    10,000 clients subscribed, 63.71s

    ┌──────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬──────────┐
    │ Stat     │ 2.5%    │ 50%     │ 97.5%   │ 99%     │ Avg     │ Stdev   │ Max      │
    ├──────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼──────────┤
    │ Delivery │ 2.63 ms │ 3.88 ms │ 5.31 ms │ 5.66 ms │ 3.93 ms │ 2.62 ms │ 528.9 ms │
    └──────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴──────────┘
    ┌───────────┬────┬──────┬────────┬────────┬──────────┬─────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%    │ 97.5%  │ Avg      │ Stdev   │ Min │
    ├───────────┼────┼──────┼────────┼────────┼──────────┼─────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 24,801 │ 25,090 │ 23,602.0 │ 4602.67 │ 0   │
    └───────────┴────┴──────┴────────┴────────┴──────────┴─────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    1.48M notifications received in 63.71s (1,475,533 of 1,475,433 expected), 264.2 MB read
    ```

    </div>

=== "Broadcast, as many as the servers take"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second</span>
            <span class="am-bench-kpi__value">222</span>
            <span class="am-bench-kpi__sub">13,321 calls in 60 s, 10 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">217,711</span>
            <span class="am-bench-kpi__sub">13,330,000 received by 1,000 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">36.7<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 36.7 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">56.8<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 77.6 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>6.9 vCPU</b> · Redis <b>0.3 vCPU</b> · whole server busy <b>89 %</b> · load generator busy <b>32 %</b></p>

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
    │ Latency │ 30 ms │ 44 ms │ 59 ms │ 63 ms │ 44.45 ms │ 7.06 ms │ 77 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Req/Sec   │ 206     │ 208     │ 221     │ 234     │ 222.02  │ 9.42    │ 206     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Bytes/Sec │ 74.2 kB │ 74.9 kB │ 79.6 kB │ 84.3 kB │ 79.9 kB │ 3.39 kB │ 74.2 kB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 600

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 11           │
    ├────────────┼──────────────┤
    │ 0.01       │ 12           │
    ├────────────┼──────────────┤
    │ 0.1        │ 21           │
    ├────────────┼──────────────┤
    │ 1          │ 27           │
    ├────────────┼──────────────┤
    │ 2.5        │ 30           │
    ├────────────┼──────────────┤
    │ 10         │ 36           │
    ├────────────┼──────────────┤
    │ 25         │ 40           │
    ├────────────┼──────────────┤
    │ 50         │ 44           │
    ├────────────┼──────────────┤
    │ 75         │ 49           │
    ├────────────┼──────────────┤
    │ 90         │ 53           │
    ├────────────┼──────────────┤
    │ 97.5       │ 59           │
    ├────────────┼──────────────┤
    │ 99         │ 63           │
    ├────────────┼──────────────┤
    │ 99.9       │ 71           │
    ├────────────┼──────────────┤
    │ 99.99      │ 77           │
    ├────────────┼──────────────┤
    │ 99.999     │ 77           │
    └────────────┴──────────────┘

    13k requests in 60.02s, 4.8 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    1,000 clients subscribed, 64.23s

    ┌──────────┬──────────┬──────────┬──────────┬─────────┬──────────┬─────────┬──────────┐
    │ Stat     │ 2.5%     │ 50%      │ 97.5%    │ 99%     │ Avg      │ Stdev   │ Max      │
    ├──────────┼──────────┼──────────┼──────────┼─────────┼──────────┼─────────┼──────────┤
    │ Delivery │ 20.86 ms │ 36.67 ms │ 52.93 ms │ 56.8 ms │ 36.73 ms │ 7.88 ms │ 77.63 ms │
    └──────────┴──────────┴──────────┴──────────┴─────────┴──────────┴─────────┴──────────┘
    ┌───────────┬────┬──────┬─────────┬─────────┬───────────┬──────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%     │ 97.5%   │ Avg       │ Stdev    │ Min │
    ├───────────┼────┼──────┼─────────┼─────────┼───────────┼──────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 220,766 │ 241,756 │ 212,054.7 │ 45274.23 │ 0   │
    └───────────┴────┴──────┴─────────┴─────────┴───────────┴──────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    13.33M notifications received in 64.23s (13,330,000 of 13,321,000 expected), 2045.3 MB read
    ```

    </div>


**One server stops.** With 1,516,519 clients connected, API Maker was restarted on the only server : every client was closed with `1001`, waited one to five seconds, and came back to it.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--amber">
        <span class="am-bench-kpi__label">Clients dropped</span>
        <span class="am-bench-kpi__value">1,516,519</span>
        <span class="am-bench-kpi__sub">100 % of 1,516,519</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">All back after</span>
        <span class="am-bench-kpi__value">221.1<small>s</small></span>
        <span class="am-bench-kpi__sub">on the server, restarted</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">A client was away, p50</span>
        <span class="am-bench-kpi__value">111.3<small>s</small></span>
        <span class="am-bench-kpi__sub">its own wait of 1 to 5 s counted</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">A client was away, p99</span>
        <span class="am-bench-kpi__value">180.7<small>s</small></span>
        <span class="am-bench-kpi__sub">the longest : 189 s</span>
    </div>
</div>

They were then told again, each for itself, 1,000 notifications a second for 60 seconds : **all 60,000 arrived**, in 1.06 ms (p50) and 51.7 ms (p99). A client whose subscription had not come back with it would have been told nothing.

### 2 × 4 vCPU · 8 GB { #cluster-2x4 }

<div class="am-facts" markdown>

| | |
|---|---|
| API servers | 2 × Dedicated 8 GB (g6-dedicated-4) : 4 dedicated vCPUs and 8 GB each, $144 a month in all. API Maker and its two sandboxes on each, attached to the data server by the installer (`--secondary`) |
| Data server | Dedicated 8 GB (g6-dedicated-4) : AMD EPYC 7642 48-Core Processor, 4 dedicated vCPUs (KVM). MongoDB 8.0.10 and Redis 7.0.5 of API Maker, in Docker ; its own API Maker stopped |
| CPU | AMD EPYC 7642 48-Core Processor |
| System | Ubuntu 24.04.4 LTS, Linux 6.8.0-134, Docker 29.9.0 |
| API Maker | 4.0.0 : release build of api_maker_be_rust 423a34c with the new WebSocket core of 14 October 2026 (opt-level 3, fat LTO), installed by its installer (https://apimaker.dev/v4/install.sh), no reverse proxy |
| Network limits | as the installer sets them, on every API server : 2,032,896 connections tracked (`net.netfilter.nf_conntrack_max`), 16,384 waiting to be accepted, 2,032,896 open files. The memory of all its TCP connections together : raised by API Maker as the clients came, to 1.9 GB at the most (`net.ipv4.tcp_mem`, 25 % of the memory ; Linux gives 9 %) |
| Load generator | Dedicated 32 GB (g6-dedicated-16) : AMD EPYC 7642 48-Core Processor, 16 dedicated vCPUs. The clients go to the API servers in turn, as a load balancer hands them out ; autocannon calls every API server at the same time |
| Network | A VLAN of the same data centre, round trip 0.32 ms (ping) |
| Date | 14 October 2026, 03:20 to 04:00 UTC |

</div>

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients connected</span>
        <span class="am-bench-kpi__value">1,915,960</span>
        <span class="am-bench-kpi__sub">957,980 on each of 2 servers</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--amber">
        <span class="am-bench-kpi__label">Memory per client</span>
        <span class="am-bench-kpi__value">8.8<small>KB</small></span>
        <span class="am-bench-kpi__sub">API Maker 3.2 · kernel 4.5 · Redis 1.1</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">New clients / second</span>
        <span class="am-bench-kpi__value">12,696</span>
        <span class="am-bench-kpi__sub">both tokens and a subscription · 21,417 without one</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--purple">
        <span class="am-bench-kpi__label">Notification delivered in</span>
        <span class="am-bench-kpi__value">1.18<small>ms</small></span>
        <span class="am-bench-kpi__sub">p50 at 1,000 a second · p99 1.80 ms</span>
    </div>
</div>

The run stopped adding clients at **1,915,960** : the memory of the server `api-1` was full. 1,072 MB of its 7,941 MB were still counted as available, and Linux had moved 683 MB to the swap since the clients began to connect, to make that room : 389 MB were left (the run stops when what is available, less what Linux moved to the swap since the clients began to connect, is under 5 % of the memory of the server).

<div class="am-diagram">
<svg viewBox="0 0 760 230" role="img" aria-label="The run of this server, second after second : the WebSocket clients connected, up to 1,915,960, and the memory the server used, up to 13,978 MB of 15,882 MB.">
<title>Clients connected and memory used during the run</title>
<path d="M52 200.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="203" text-anchor="end" class="am-d__x am-d__c--blue">0</text><text x="714" y="203" class="am-d__x am-d__c--green">0 MB</text><path d="M52 154.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="157" text-anchor="end" class="am-d__x am-d__c--blue">479k</text><text x="714" y="157" class="am-d__x am-d__c--green">3.9 GB</text><path d="M52 108.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="111" text-anchor="end" class="am-d__x am-d__c--blue">958k</text><text x="714" y="111" class="am-d__x am-d__c--green">7.8 GB</text><path d="M52 62.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="65" text-anchor="end" class="am-d__x am-d__c--blue">1.44M</text><text x="714" y="65" class="am-d__x am-d__c--green">11.6 GB</text><path d="M52 16.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="19" text-anchor="end" class="am-d__x am-d__c--blue">1.92M</text><text x="714" y="19" class="am-d__x am-d__c--green">15.5 GB</text>
<polyline points="52.0,184.5 53.9,184.5 55.8,184.5 57.7,184.5 59.6,184.4 61.5,184.1 63.4,184.1 65.3,183.9 67.3,183.9 69.2,183.9 71.1,183.9 73.0,183.9 74.9,183.9 76.8,183.9 78.7,183.9 80.6,184.0 82.5,183.6 84.4,183.1 86.3,182.7 88.2,182.2 90.1,181.8 92.0,181.6 94.0,181.5 95.9,181.5 97.8,181.5 99.7,181.5 101.6,181.5 103.5,181.5 105.4,181.5 107.3,181.6 109.2,181.5 111.1,181.6 113.0,181.6 114.9,181.5 116.8,181.6 118.7,181.6 120.7,181.6 122.6,181.6 124.5,181.8 126.4,181.8 128.3,181.9 130.2,181.9 132.1,182.0 134.0,182.0 135.9,182.0 137.8,181.9 139.7,182.0 141.6,182.0 143.5,181.9 145.4,181.9 147.3,182.0 149.3,182.0 151.2,182.1 153.1,182.1 155.0,182.3 156.9,182.4 158.8,182.4 160.7,182.5 162.6,182.5 164.5,174.7 166.4,174.7 168.3,174.4 170.2,174.4 172.1,174.5 174.0,174.5 176.0,174.5 177.9,174.2 179.8,173.9 181.7,173.9 183.6,173.9 185.5,173.9 187.4,173.9 189.3,174.0 191.2,174.1 193.1,174.0 195.0,173.9 196.9,174.0 198.8,174.1 200.7,174.0 202.7,174.0 204.6,173.9 206.5,173.3 208.4,173.2 210.3,173.2 212.2,173.0 214.1,172.9 216.0,172.8 217.9,173.4 219.8,173.8 221.7,173.8 223.6,173.9 225.5,173.9 227.4,173.9 229.3,173.9 231.3,173.9 233.2,173.9 235.1,173.8 237.0,173.8 238.9,173.7 240.8,173.7 242.7,173.7 244.6,173.6 246.5,173.7 248.4,173.7 250.3,173.7 252.2,173.7 254.1,173.7 256.0,173.7 258.0,173.8 259.9,173.5 261.8,173.5 263.7,173.7 265.6,173.7 267.5,173.9 269.4,173.8 271.3,173.7 273.2,173.7 275.1,173.7 277.0,173.8 278.9,173.8 280.8,173.8 282.7,173.8 284.7,173.8 286.6,173.2 288.5,172.7 290.4,171.8 292.3,171.2 294.2,170.4 296.1,169.9 298.0,169.8 299.9,169.7 301.8,171.7 303.7,171.8 305.6,173.6 307.5,173.7 309.4,173.7 311.3,173.7 313.3,173.8 315.2,173.7 317.1,173.8 319.0,173.7 320.9,173.7 322.8,173.7 324.7,173.7 326.6,173.7 328.5,173.9 330.4,173.9 332.3,173.8 334.2,173.7 336.1,173.7 338.0,173.8 340.0,173.8 341.9,173.8 343.8,173.8 345.7,173.7 347.6,173.9 349.5,173.8 351.4,173.8 353.3,171.7 355.2,167.1 357.1,166.9 359.0,166.9 360.9,166.9 362.8,166.9 364.7,165.8 366.7,161.4 368.6,159.1 370.5,159.1 372.4,159.1 374.3,159.1 376.2,158.9 378.1,158.5 380.0,158.3 381.9,158.0 383.8,157.7 385.7,157.7 387.6,157.7 389.5,157.7 391.4,157.7 393.3,156.5 395.3,156.5 397.2,155.7 399.1,156.4 401.0,156.4 402.9,156.0 404.8,156.3 406.7,156.3 408.6,156.8 410.5,157.0 412.4,157.1 414.3,157.0 416.2,157.0 418.1,157.0 420.0,155.6 422.0,151.6 423.9,147.4 425.8,143.3 427.7,142.9 429.6,142.9 431.5,142.8 433.4,142.8 435.3,141.7 437.2,136.7 439.1,132.0 441.0,127.9 442.9,126.7 444.8,126.7 446.7,126.6 448.7,126.6 450.6,126.5 452.5,122.5 454.4,118.1 456.3,113.9 458.2,110.7 460.1,110.7 462.0,110.7 463.9,110.7 465.8,110.6 467.7,107.5 469.6,103.1 471.5,97.6 473.4,94.1 475.3,94.0 477.3,94.0 479.2,94.0 481.1,94.1 483.0,91.8 484.9,87.1 486.8,82.6 488.7,78.6 490.6,78.2 492.5,78.1 494.4,78.2 496.3,78.1 498.2,75.4 500.1,72.8 502.0,68.1 504.0,63.6 505.9,62.0 507.8,61.8 509.7,61.8 511.6,61.8 513.5,61.6 515.4,57.8 517.3,53.4 519.2,52.8 521.1,51.6 523.0,51.5 524.9,51.4 526.8,51.4 528.7,51.4 530.7,48.7 532.6,44.4 534.5,40.0 536.4,39.0 538.3,39.2 540.2,40.6 542.1,40.6 544.0,40.6 545.9,39.5 547.8,44.2 549.7,41.5 551.6,41.2 553.5,41.2 555.4,41.2 557.3,41.1 559.3,41.2 561.2,41.2 563.1,41.1 565.0,41.1 566.9,41.2 568.8,41.0 570.7,41.0 572.6,41.0 574.5,41.0 576.4,41.0 578.3,41.0 580.2,41.1 582.1,41.1 584.0,41.2 586.0,41.0 587.9,41.1 589.8,41.4 591.7,41.4 593.6,41.4 595.5,41.3 597.4,41.7 599.3,41.6 601.2,41.7 603.1,41.7 605.0,41.6 606.9,41.6 608.8,41.7 610.7,41.6 612.7,41.3 614.6,41.1 616.5,41.2 618.4,41.0 620.3,41.1 622.2,40.9 624.1,40.9 626.0,41.0 627.9,40.9 629.8,41.0 631.7,40.9 633.6,39.4 635.5,40.1 637.4,38.5 639.3,38.1 641.3,63.4 643.2,81.3 645.1,90.6 647.0,97.8 648.9,105.9 650.8,104.5 652.7,113.3 654.6,106.5 656.5,115.9 658.4,112.6 660.3,122.5 662.2,121.4 664.1,124.9 666.0,125.5 668.0,126.2 669.9,125.9 671.8,126.4 673.7,126.6 675.6,126.6 677.5,126.6 679.4,126.8 681.3,126.7 683.2,126.8 685.1,126.7 687.0,126.6 688.9,126.7 690.8,126.8 692.7,126.7 694.7,127.2 696.6,127.2 698.5,127.1 702.3,114.7 704.2,112.6 706.1,117.9 708.0,159.1" class="am-d__wire am-d__wire--ok" stroke-width="1.6"/>
<polyline points="52.0,200.0 53.9,200.0 55.8,200.0 57.7,200.0 59.6,200.0 61.5,200.0 63.4,200.0 65.3,200.0 67.3,200.0 69.2,200.0 71.1,200.0 73.0,200.0 74.9,200.0 76.8,200.0 78.7,200.0 80.6,200.0 82.5,200.0 84.4,200.0 86.3,200.0 88.2,200.0 90.1,200.0 92.0,200.0 94.0,200.0 95.9,200.0 97.8,200.0 99.7,200.0 101.6,200.0 103.5,200.0 105.4,200.0 107.3,200.0 109.2,200.0 111.1,200.0 113.0,200.0 114.9,200.0 116.8,200.0 118.7,200.0 120.7,200.0 122.6,200.0 124.5,200.0 126.4,200.0 128.3,200.0 130.2,200.0 132.1,200.0 134.0,200.0 135.9,200.0 137.8,200.0 139.7,200.0 141.6,200.0 143.5,200.0 145.4,200.0 147.3,200.0 149.3,200.0 151.2,200.0 153.1,200.0 155.0,200.0 156.9,200.0 158.8,200.0 160.7,200.0 162.6,200.0 164.5,200.0 166.4,200.0 168.3,200.0 170.2,200.0 172.1,200.0 174.0,200.0 176.0,200.0 177.9,200.0 179.8,200.0 181.7,200.0 183.6,200.0 185.5,200.0 187.4,200.0 189.3,200.0 191.2,200.0 193.1,200.0 195.0,200.0 196.9,200.0 198.8,200.0 200.7,200.0 202.7,200.0 204.6,200.0 206.5,199.0 208.4,199.0 210.3,199.0 212.2,199.0 214.1,199.0 216.0,199.0 217.9,199.0 219.8,199.0 221.7,199.0 223.6,199.0 225.5,199.0 227.4,199.0 229.3,199.0 231.3,199.0 233.2,199.0 235.1,199.0 237.0,199.0 238.9,199.0 240.8,199.0 242.7,199.0 244.6,199.0 246.5,199.0 248.4,199.0 250.3,199.0 252.2,199.0 254.1,199.0 256.0,199.0 258.0,199.0 259.9,198.9 261.8,198.9 263.7,198.9 265.6,198.9 267.5,198.9 269.4,198.9 271.3,198.9 273.2,198.9 275.1,198.9 277.0,198.9 278.9,198.9 280.8,198.9 282.7,198.9 284.7,198.9 286.6,198.9 288.5,198.9 290.4,198.9 292.3,198.9 294.2,198.9 296.1,198.9 298.0,198.9 299.9,198.9 301.8,198.9 303.7,198.9 305.6,198.9 307.5,199.0 309.4,199.0 311.3,199.0 313.3,199.0 315.2,199.0 317.1,199.0 319.0,199.0 320.9,199.0 322.8,199.0 324.7,199.0 326.6,199.0 328.5,199.0 330.4,199.0 332.3,199.0 334.2,199.0 336.1,199.0 338.0,199.0 340.0,199.0 341.9,199.0 343.8,199.0 345.7,199.0 347.6,199.0 349.5,199.0 351.4,199.0 353.3,196.3 355.2,190.9 357.1,190.4 359.0,190.4 360.9,190.4 362.8,190.4 364.7,189.2 366.7,183.9 368.6,180.8 370.5,180.8 372.4,180.8 374.3,180.8 376.2,180.8 378.1,180.8 380.0,180.8 381.9,180.8 383.8,180.8 385.7,180.8 387.6,180.8 389.5,180.8 391.4,180.8 393.3,180.8 395.3,180.8 397.2,180.8 399.1,180.8 401.0,180.8 402.9,180.8 404.8,180.8 406.7,180.8 408.6,180.8 410.5,180.8 412.4,180.8 414.3,180.8 416.2,180.8 418.1,180.8 420.0,178.5 422.0,173.2 423.9,167.8 425.8,162.4 427.7,161.6 429.6,161.6 431.5,161.6 433.4,161.6 435.3,160.5 437.2,155.1 439.1,150.0 441.0,144.4 442.9,142.4 444.8,142.4 446.7,142.4 448.7,142.4 450.6,142.4 452.5,137.4 454.4,132.0 456.3,126.6 458.2,123.2 460.1,123.2 462.0,123.2 463.9,123.2 465.8,123.2 467.7,119.4 469.6,114.0 471.5,108.7 473.4,104.0 475.3,104.0 477.3,104.0 479.2,104.0 481.1,104.0 483.0,101.6 484.9,96.3 486.8,90.9 488.7,85.5 490.6,84.8 492.5,84.8 494.4,84.8 496.3,84.8 498.2,83.7 500.1,78.3 502.0,72.9 504.0,67.5 505.9,65.6 507.8,65.6 509.7,65.6 511.6,65.6 513.5,65.6 515.4,60.5 517.3,55.1 519.2,49.7 521.1,46.3 523.0,46.3 524.9,46.3 526.8,46.3 528.7,46.3 530.7,42.6 532.6,37.2 534.5,31.8 536.4,27.1 538.3,27.1 540.2,27.1 542.1,27.1 544.0,27.1 545.9,24.8 547.8,19.4 549.7,16.0 551.6,16.0 553.5,16.0 555.4,16.0 557.3,16.0 559.3,16.0 561.2,16.0 563.1,16.0 565.0,16.0 566.9,16.0 568.8,16.0 570.7,16.0 572.6,16.0 574.5,16.0 576.4,16.0 578.3,16.0 580.2,16.0 582.1,16.0 584.0,16.0 586.0,16.0 587.9,16.0 589.8,16.0 591.7,16.0 593.6,16.0 595.5,16.0 597.4,16.0 599.3,16.0 601.2,16.0 603.1,16.0 605.0,16.0 606.9,16.0 608.8,16.0 610.7,16.0 612.7,16.0 614.6,16.0 616.5,16.0 618.4,16.0 620.3,16.0 622.2,16.0 624.1,16.0 626.0,16.0 627.9,16.0 629.8,16.0 631.7,16.0 633.6,16.4 635.5,49.6 637.4,113.6 639.3,126.4 641.3,126.4 643.2,126.4 645.1,126.4 647.0,126.4 648.9,126.4 650.8,126.4 652.7,134.3 654.6,152.9 656.5,162.2 658.4,161.8 660.3,161.4 662.2,154.6 664.1,148.0 666.0,137.1 668.0,126.4 669.9,126.4 671.8,126.4 673.7,126.4 675.6,126.4 677.5,126.4 679.4,126.4 681.3,126.4 683.2,126.4 685.1,126.4 687.0,126.4 688.9,126.4 690.8,126.4 692.7,126.4 694.7,126.4 696.6,126.4 698.5,126.4 702.3,194.2 704.2,200.0 706.1,200.0 708.0,200.0" class="am-d__wire am-d__wire--req" stroke-width="1.8"/>
<text x="52.0" y="218" text-anchor="middle" class="am-d__x">0 min</text><text x="166.4" y="218" text-anchor="middle" class="am-d__x">7 min</text><text x="280.8" y="218" text-anchor="middle" class="am-d__x">14 min</text><text x="395.3" y="218" text-anchor="middle" class="am-d__x">21 min</text><text x="509.7" y="218" text-anchor="middle" class="am-d__x">28 min</text><text x="624.1" y="218" text-anchor="middle" class="am-d__x">35 min</text>
<text x="52" y="11" class="am-d__tag am-d__c--blue">clients connected</text>
<text x="708" y="11" text-anchor="end" class="am-d__tag am-d__c--green">memory used, of 15.5 GB</text>
</svg>
</div>

| Clients connected | API Maker, all servers | Linux kernel, all servers | API servers, used | Least available on a server | Redis (its data) | Data server, used | CPU busy |
|---|--:|--:|--:|--:|--:|--:|--:|
| No client (at rest) | 225 MB | 338 MB | 1,341 MB | 7,262 MB | 2 MB | 703 MB | 0.3 % |
| **10,000** clients | 285 MB | 479 MB | 2,313 MB | 6,775 MB | 12 MB | 714 MB | 1.7 % |
| **100,000** clients | 564 MB | 789 MB | 2,860 MB | 6,495 MB | 103 MB | 913 MB | 1.0 % |
| **200,000** clients | 875 MB | 1,236 MB | 3,532 MB | 6,156 MB | 204 MB | 1,040 MB | 2.1 % |
| **400,000** clients | 1,529 MB | 2,131 MB | 4,936 MB | 5,452 MB | 404 MB | 1,217 MB | 3.7 % |
| **600,000** clients | 2,178 MB | 3,028 MB | 6,332 MB | 4,730 MB | 625 MB | 1,452 MB | 5.7 % |
| **800,000** clients | 2,787 MB | 3,921 MB | 7,709 MB | 4,026 MB | 810 MB | 1,637 MB | 7.6 % |
| **1,000,000** clients | 3,459 MB | 4,813 MB | 9,150 MB | 3,289 MB | 996 MB | 1,828 MB | 9.8 % |
| **1,200,000** clients | 4,065 MB | 5,696 MB | 10,517 MB | 2,585 MB | 1,249 MB | 2,093 MB | 12.1 % |
| **1,400,000** clients | 4,672 MB | 6,545 MB | 11,926 MB | 1,877 MB | 1,430 MB | 2,270 MB | 13.8 % |
| **1,600,000** clients | 5,271 MB | 7,398 MB | 12,820 MB | 1,518 MB | 1,619 MB | 2,475 MB | 16.3 % |
| **1,800,000** clients | 5,774 MB | 8,263 MB | 13,795 MB | 1,027 MB | 1,800 MB | 2,729 MB | 19.1 % |
| **1,915,960** clients | 5,569 MB | 8,758 MB | 13,708 MB | 1,051 MB | 1,910 MB | 2,781 MB | 20.1 % |

=== "New clients"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Clients / second</span>
            <span class="am-bench-kpi__value">12,696</span>
            <span class="am-bench-kpi__sub">762,499 clients in 60 s, 100 at a time</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Let in after, p50</span>
            <span class="am-bench-kpi__value">6.32<small>ms</small></span>
            <span class="am-bench-kpi__sub">connected 1.66 ms · TCP 0.24 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Let in after, p99</span>
            <span class="am-bench-kpi__value">14.0<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 45.5 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Refused or lost</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>7.3 vCPU</b> · Redis <b>0.8 vCPU</b> · whole server busy <b>94 %</b> · load generator busy <b>28 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · connect with both tokens and subscribe · 2 servers</span></div>

    ```text
    $ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>" --register 'order-updates'
    Running 60s test @ ws://<server>:38246 and 1 more
    100 clients at a time : connect, CONNECTED, REGISTER, leave

    ┌─────────────┬─────────┬─────────┬──────────┬──────────┬─────────┬─────────┬──────────┐
    │ Stat        │ 2.5%    │ 50%     │ 97.5%    │ 99%      │ Avg     │ Stdev   │ Max      │
    ├─────────────┼─────────┼─────────┼──────────┼──────────┼─────────┼─────────┼──────────┤
    │ TCP connect │ 0.18 ms │ 0.24 ms │ 0.44 ms  │ 0.53 ms  │ 0.26 ms │ 0.17 ms │ 10.98 ms │
    ├─────────────┼─────────┼─────────┼──────────┼──────────┼─────────┼─────────┼──────────┤
    │ CONNECTED   │ 0.64 ms │ 1.66 ms │ 4.39 ms  │ 4.95 ms  │ 1.95 ms │ 1.08 ms │ 19.33 ms │
    ├─────────────┼─────────┼─────────┼──────────┼──────────┼─────────┼─────────┼──────────┤
    │ REGISTER    │ 2.53 ms │ 6.32 ms │ 13.06 ms │ 13.98 ms │ 6.89 ms │ 3.44 ms │ 45.54 ms │
    ├─────────────┼─────────┼─────────┼──────────┼──────────┼─────────┼─────────┼──────────┤
    │ Left        │ 2.92 ms │ 7.32 ms │ 14.71 ms │ 15.74 ms │ 7.85 ms │ 3.93 ms │ 47.58 ms │
    └─────────────┴─────────┴─────────┴──────────┴──────────┴─────────┴─────────┴──────────┘
    ┌─────────────┬────────┬────────┬────────┬────────┬──────────┬────────┬────────┐
    │ Stat        │ 1%     │ 2.5%   │ 50%    │ 97.5%  │ Avg      │ Stdev  │ Min    │
    ├─────────────┼────────┼────────┼────────┼────────┼──────────┼────────┼────────┤
    │ Clients/Sec │ 11,195 │ 11,486 │ 12,765 │ 13,261 │ 12,708.3 │ 364.16 │ 11,195 │
    └─────────────┴────────┴────────┴────────┴────────┴──────────┴────────┴────────┘

    Time from the start of the connection to each step. Clients counted once per second.
    # of samples: 60

    762k clients let in in 60.06s, 0 refused or lost
    ```

    </div>

=== "One person, 1,000 a second"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second (paced)</span>
            <span class="am-bench-kpi__value">1,000</span>
            <span class="am-bench-kpi__sub">60,004 calls in 60 s, 10 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">984</span>
            <span class="am-bench-kpi__sub">60,014 received by 10,000 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">1.18<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 1.19 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">1.80<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 10.0 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.4 vCPU</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>5 %</b> · load generator busy <b>3 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, 1,000 a second · server 1 of 2</span></div>

    ```text
    $ autocannon -c 5 -d 60 -R 500 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    5 connections

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼───────┤
    │ Latency │ 0 ms │ 1 ms │ 1 ms  │ 2 ms │ 0.87 ms │ 0.47 ms │ 10 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴───────┘
    ┌───────────┬────────┬────────┬────────┬────────┬────────┬───────┬────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%    │ 97.5%  │ Avg    │ Stdev │ Min    │
    ├───────────┼────────┼────────┼────────┼────────┼────────┼───────┼────────┤
    │ Req/Sec   │ 499    │ 499    │ 500    │ 501    │ 500    │ 0.37  │ 499    │
    ├───────────┼────────┼────────┼────────┼────────┼────────┼───────┼────────┤
    │ Bytes/Sec │ 178 kB │ 178 kB │ 179 kB │ 179 kB │ 178 kB │ 140 B │ 178 kB │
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
    │ 97.5       │ 1            │
    ├────────────┼──────────────┤
    │ 99         │ 2            │
    ├────────────┼──────────────┤
    │ 99.9       │ 5            │
    ├────────────┼──────────────┤
    │ 99.99      │ 9            │
    ├────────────┼──────────────┤
    │ 99.999     │ 10           │
    └────────────┴──────────────┘

    31k requests in 60.01s, 10.7 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, 1,000 a second · server 2 of 2</span></div>

    ```text
    $ autocannon -c 5 -d 60 -R 500 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    5 connections

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬──────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max  │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼──────┤
    │ Latency │ 0 ms │ 1 ms │ 1 ms  │ 1 ms │ 0.96 ms │ 0.33 ms │ 9 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴──────┘
    ┌───────────┬────────┬────────┬────────┬────────┬────────┬───────┬────────┐
    │ Stat      │ 1%     │ 2.5%   │ 50%    │ 97.5%  │ Avg    │ Stdev │ Min    │
    ├───────────┼────────┼────────┼────────┼────────┼────────┼───────┼────────┤
    │ Req/Sec   │ 497    │ 499    │ 500    │ 502    │ 500.07 │ 0.63  │ 497    │
    ├───────────┼────────┼────────┼────────┼────────┼────────┼───────┼────────┤
    │ Bytes/Sec │ 178 kB │ 178 kB │ 179 kB │ 179 kB │ 179 kB │ 231 B │ 177 kB │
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
    │ 90         │ 1            │
    ├────────────┼──────────────┤
    │ 97.5       │ 1            │
    ├────────────┼──────────────┤
    │ 99         │ 1            │
    ├────────────┼──────────────┤
    │ 99.9       │ 4            │
    ├────────────┼──────────────┤
    │ 99.99      │ 9            │
    ├────────────┼──────────────┤
    │ 99.999     │ 9            │
    └────────────┴──────────────┘

    31k requests in 60.01s, 10.7 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    10,000 clients subscribed, 64.03s

    ┌──────────┬─────────┬─────────┬─────────┬────────┬─────────┬─────────┬──────────┐
    │ Stat     │ 2.5%    │ 50%     │ 97.5%   │ 99%    │ Avg     │ Stdev   │ Max      │
    ├──────────┼─────────┼─────────┼─────────┼────────┼─────────┼─────────┼──────────┤
    │ Delivery │ 0.83 ms │ 1.18 ms │ 1.63 ms │ 1.8 ms │ 1.19 ms │ 0.28 ms │ 10.04 ms │
    └──────────┴─────────┴─────────┴─────────┴────────┴─────────┴─────────┴──────────┘
    ┌───────────┬────┬──────┬───────┬───────┬───────┬────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%   │ 97.5% │ Avg   │ Stdev  │ Min │
    ├───────────┼────┼──────┼───────┼───────┼───────┼────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 1,000 │ 1,000 │ 951.8 │ 213.59 │ 0   │
    └───────────┴────┴──────┴───────┴───────┴───────┴────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    60k notifications received in 64.03s (60,014 of 60,004 expected), 10.7 MB read
    ```

    </div>

=== "One person, as many as the servers take"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second</span>
            <span class="am-bench-kpi__value">25,389</span>
            <span class="am-bench-kpi__sub">1,523,298 calls in 60 s, 100 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">24,977</span>
            <span class="am-bench-kpi__sub">1,523,398 received by 10,000 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">3.75<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 3.95 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">6.31<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 530 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>7.8 vCPU</b> · Redis <b>0.6 vCPU</b> · whole server busy <b>99 %</b> · load generator busy <b>46 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, as many as the server takes · server 1 of 2</span></div>

    ```text
    $ autocannon -c 50 -d 60 -w 10 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    50 connections
    10 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬────────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max    │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼────────┤
    │ Latency │ 2 ms │ 3 ms │ 5 ms  │ 5 ms │ 2.96 ms │ 1.47 ms │ 531 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴────────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬───────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg       │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Req/Sec   │ 10,431  │ 13,639  │ 14,215  │ 15,439  │ 14,278.94 │ 663.06 │ 10,426  │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼───────────┼────────┼─────────┤
    │ Bytes/Sec │ 3.72 MB │ 4.87 MB │ 5.07 MB │ 5.51 MB │ 5.1 MB    │ 237 kB │ 3.72 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴───────────┴────────┴─────────┘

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
    │ 1          │ 1            │
    ├────────────┼──────────────┤
    │ 2.5        │ 2            │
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
    │ 97.5       │ 5            │
    ├────────────┼──────────────┤
    │ 99         │ 5            │
    ├────────────┼──────────────┤
    │ 99.9       │ 9            │
    ├────────────┼──────────────┤
    │ 99.99      │ 16           │
    ├────────────┼──────────────┤
    │ 99.999     │ 209          │
    └────────────┴──────────────┘

    857k requests in 60.02s, 306 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, as many as the server takes · server 2 of 2</span></div>

    ```text
    $ autocannon -c 50 -d 60 -w 10 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    50 connections
    10 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬────────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max    │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼────────┤
    │ Latency │ 2 ms │ 4 ms │ 6 ms  │ 6 ms │ 3.96 ms │ 1.31 ms │ 525 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴────────┘
    ┌───────────┬─────────┬─────────┬─────────┬────────┬─────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%  │ Avg     │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼────────┼─────────┼────────┼─────────┤
    │ Req/Sec   │ 10,527  │ 10,559  │ 10,983  │ 11,759 │ 11,110  │ 330.41 │ 10,525  │
    ├───────────┼─────────┼─────────┼─────────┼────────┼─────────┼────────┼─────────┤
    │ Bytes/Sec │ 3.76 MB │ 3.77 MB │ 3.92 MB │ 4.2 MB │ 3.97 MB │ 118 kB │ 3.76 MB │
    └───────────┴─────────┴─────────┴─────────┴────────┴─────────┴────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 600

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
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
    │ 99         │ 6            │
    ├────────────┼──────────────┤
    │ 99.9       │ 7            │
    ├────────────┼──────────────┤
    │ 99.99      │ 20           │
    ├────────────┼──────────────┤
    │ 99.999     │ 55           │
    └────────────┴──────────────┘

    667k requests in 60.02s, 238 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    10,000 clients subscribed, 64.00s

    ┌──────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬───────────┐
    │ Stat     │ 2.5%    │ 50%     │ 97.5%   │ 99%     │ Avg     │ Stdev   │ Max       │
    ├──────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼───────────┤
    │ Delivery │ 2.12 ms │ 3.75 ms │ 5.85 ms │ 6.31 ms │ 3.95 ms │ 7.32 ms │ 529.92 ms │
    └──────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴───────────┘
    ┌───────────┬────┬──────┬────────┬────────┬──────────┬─────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%    │ 97.5%  │ Avg      │ Stdev   │ Min │
    ├───────────┼────┼──────┼────────┼────────┼──────────┼─────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 25,431 │ 26,179 │ 24,446.4 │ 4538.65 │ 0   │
    └───────────┴────┴──────┴────────┴────────┴──────────┴─────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    1.52M notifications received in 64.00s (1,523,398 of 1,523,298 expected), 272.8 MB read
    ```

    </div>

=== "Broadcast, as many as the servers take"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second</span>
            <span class="am-bench-kpi__value">255</span>
            <span class="am-bench-kpi__sub">15,275 calls in 60 s, 10 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">228,910</span>
            <span class="am-bench-kpi__sub">15,285,000 received by 1,000 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">39.3<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 1,295 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">6,701<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 6,902 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>7.2 vCPU</b> · Redis <b>0.6 vCPU</b> · whole server busy <b>91 %</b> · load generator busy <b>32 %</b></p>

    <p class="am-bench-rounds"><span class="am-pill am-pill--amber">Told for 66.8 s</span> The calls came faster than the server tells its clients : it went on telling them for <b>5.5 s</b> after the calls stopped, and API Maker held up to <b>594 MB</b> while they waited. Notifications per second counts the whole of that time ; the delivery times are the times of notifications which waited their turn.</p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A broadcast to 1,000 clients, as many as the server takes · server 1 of 2</span></div>

    ```text
    $ autocannon -c 5 -d 60 -w 5 -l -m POST -b '{"name":"announcements","eventData":{"t":<now>,"type":"announcement","text":"Hello from API Maker"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    5 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬────────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max    │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼────────┤
    │ Latency │ 21 ms │ 33 ms │ 48 ms │ 52 ms │ 33.22 ms │ 7.25 ms │ 103 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴────────┘
    ┌───────────┬─────────┬───────┬─────────┬─────────┬─────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%  │ 50%     │ 97.5%   │ Avg     │ Stdev   │ Min     │
    ├───────────┼─────────┼───────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Req/Sec   │ 137     │ 139   │ 146     │ 159     │ 147.87  │ 6.08    │ 137     │
    ├───────────┼─────────┼───────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Bytes/Sec │ 49.3 kB │ 50 kB │ 52.6 kB │ 57.2 kB │ 53.2 kB │ 2.19 kB │ 49.3 kB │
    └───────────┴─────────┴───────┴─────────┴─────────┴─────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 300

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 8            │
    ├────────────┼──────────────┤
    │ 0.01       │ 8            │
    ├────────────┼──────────────┤
    │ 0.1        │ 14           │
    ├────────────┼──────────────┤
    │ 1          │ 19           │
    ├────────────┼──────────────┤
    │ 2.5        │ 21           │
    ├────────────┼──────────────┤
    │ 10         │ 24           │
    ├────────────┼──────────────┤
    │ 25         │ 28           │
    ├────────────┼──────────────┤
    │ 50         │ 33           │
    ├────────────┼──────────────┤
    │ 75         │ 38           │
    ├────────────┼──────────────┤
    │ 90         │ 43           │
    ├────────────┼──────────────┤
    │ 97.5       │ 48           │
    ├────────────┼──────────────┤
    │ 99         │ 52           │
    ├────────────┼──────────────┤
    │ 99.9       │ 65           │
    ├────────────┼──────────────┤
    │ 99.99      │ 103          │
    ├────────────┼──────────────┤
    │ 99.999     │ 103          │
    └────────────┴──────────────┘

    9k requests in 60.01s, 3.19 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A broadcast to 1,000 clients, as many as the server takes · server 2 of 2</span></div>

    ```text
    $ autocannon -c 5 -d 60 -w 5 -l -m POST -b '{"name":"announcements","eventData":{"t":<now>,"type":"announcement","text":"Hello from API Maker"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    5 connections
    5 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬──────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev    │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼──────────┼───────┤
    │ Latency │ 28 ms │ 46 ms │ 69 ms │ 73 ms │ 46.24 ms │ 10.24 ms │ 98 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴──────────┴───────┘
    ┌───────────┬─────────┬───────┬─────────┬─────────┬─────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%  │ 50%     │ 97.5%   │ Avg     │ Stdev   │ Min     │
    ├───────────┼─────────┼───────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Req/Sec   │ 98      │ 100   │ 106     │ 115     │ 106.72  │ 4.2     │ 98      │
    ├───────────┼─────────┼───────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Bytes/Sec │ 35.3 kB │ 36 kB │ 38.2 kB │ 41.4 kB │ 38.4 kB │ 1.51 kB │ 35.3 kB │
    └───────────┴─────────┴───────┴─────────┴─────────┴─────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 300

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 19           │
    ├────────────┼──────────────┤
    │ 0.01       │ 19           │
    ├────────────┼──────────────┤
    │ 0.1        │ 20           │
    ├────────────┼──────────────┤
    │ 1          │ 25           │
    ├────────────┼──────────────┤
    │ 2.5        │ 28           │
    ├────────────┼──────────────┤
    │ 10         │ 34           │
    ├────────────┼──────────────┤
    │ 25         │ 39           │
    ├────────────┼──────────────┤
    │ 50         │ 46           │
    ├────────────┼──────────────┤
    │ 75         │ 53           │
    ├────────────┼──────────────┤
    │ 90         │ 60           │
    ├────────────┼──────────────┤
    │ 97.5       │ 69           │
    ├────────────┼──────────────┤
    │ 99         │ 73           │
    ├────────────┼──────────────┤
    │ 99.9       │ 84           │
    ├────────────┼──────────────┤
    │ 99.99      │ 98           │
    ├────────────┼──────────────┤
    │ 99.999     │ 98           │
    └────────────┴──────────────┘

    6k requests in 60.02s, 2.31 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    1,000 clients subscribed, 69.78s

    ┌──────────┬──────────┬─────────┬────────────┬────────────┬────────────┬────────────┬────────────┐
    │ Stat     │ 2.5%     │ 50%     │ 97.5%      │ 99%        │ Avg        │ Stdev      │ Max        │
    ├──────────┼──────────┼─────────┼────────────┼────────────┼────────────┼────────────┼────────────┤
    │ Delivery │ 14.95 ms │ 39.3 ms │ 6590.46 ms │ 6701.06 ms │ 1295.23 ms │ 2293.94 ms │ 6901.76 ms │
    └──────────┴──────────┴─────────┴────────────┴────────────┴────────────┴────────────┴────────────┘
    ┌───────────┬────┬──────┬─────────┬─────────┬───────────┬──────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%     │ 97.5%   │ Avg       │ Stdev    │ Min │
    ├───────────┼────┼──────┼─────────┼─────────┼───────────┼──────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 244,237 │ 256,512 │ 223,239.3 │ 62807.61 │ 0   │
    └───────────┴────┴──────┴─────────┴─────────┴───────────┴──────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 70

    15.29M notifications received in 69.78s (15,285,000 of 15,275,000 expected), 2345.2 MB read
    ```

    </div>


**One server stops.** Nobody runs a cluster full : the servers which are left need room for the clients of the one which stops. So the newest clients left first, down to **766,384** : what 1 of the 2 servers hold when each of them is 80 % full. API Maker was then stopped on one of the servers (`systemctl stop api_maker_be`) and stayed down : its clients were closed with `1001`, waited one to five seconds, and connected to the servers which were left.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--amber">
        <span class="am-bench-kpi__label">Clients dropped</span>
        <span class="am-bench-kpi__value">383,192</span>
        <span class="am-bench-kpi__sub">50 % of 766,384</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">All back after</span>
        <span class="am-bench-kpi__value">68.0<small>s</small></span>
        <span class="am-bench-kpi__sub">on the 1 server left</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">A client was away, p50</span>
        <span class="am-bench-kpi__value">36.4<small>s</small></span>
        <span class="am-bench-kpi__sub">its own wait of 1 to 5 s counted</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">A client was away, p99</span>
        <span class="am-bench-kpi__value">55.8<small>s</small></span>
        <span class="am-bench-kpi__sub">the longest : 57.9 s</span>
    </div>
</div>

They were then told again, each for itself, 1,000 notifications a second for 60 seconds : **all 60,002 arrived**, in 1.85 ms (p50) and 144 ms (p99). A client whose subscription had not come back with it would have been told nothing.

### 4 × 2 vCPU · 4 GB { #cluster-4x2 }

<div class="am-facts" markdown>

| | |
|---|---|
| API servers | 4 × Dedicated 4 GB (g6-dedicated-2) : 2 dedicated vCPUs and 4 GB each, $144 a month in all. API Maker and its two sandboxes on each, attached to the data server by the installer (`--secondary`) |
| Data server | Dedicated 8 GB (g6-dedicated-4) : AMD EPYC 7642 48-Core Processor, 4 dedicated vCPUs (KVM). MongoDB 8.0.10 and Redis 7.0.5 of API Maker, in Docker ; its own API Maker stopped |
| CPU | AMD EPYC 7642 48-Core Processor · AMD EPYC 7713 64-Core Processor |
| System | Ubuntu 24.04.4 LTS, Linux 6.8.0-134, Docker 29.9.0 |
| API Maker | 4.0.0 : release build of api_maker_be_rust 423a34c with the new WebSocket core of 14 October 2026 (opt-level 3, fat LTO), installed by its installer (https://apimaker.dev/v4/install.sh), no reverse proxy |
| Network limits | as the installer sets them, on every API server : 1,002,240 connections tracked (`net.netfilter.nf_conntrack_max`), 16,384 waiting to be accepted, 1,048,576 open files. The memory of all its TCP connections together : raised by API Maker as the clients came, to 979 MB at the most (`net.ipv4.tcp_mem`, 25 % of the memory ; Linux gives 9 %) |
| Load generator | Dedicated 32 GB (g6-dedicated-16) : AMD EPYC 7713 64-Core Processor, 16 dedicated vCPUs. The clients go to the API servers in turn, as a load balancer hands them out ; autocannon calls every API server at the same time |
| Network | A VLAN of the same data centre, round trip 0.51 ms (ping) |
| Date | 14 October 2026, 03:26 to 04:05 UTC |

</div>

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">Clients connected</span>
        <span class="am-bench-kpi__value">1,619,372</span>
        <span class="am-bench-kpi__sub">404,843 on each of 4 servers</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--amber">
        <span class="am-bench-kpi__label">Memory per client</span>
        <span class="am-bench-kpi__value">8.6<small>KB</small></span>
        <span class="am-bench-kpi__sub">API Maker 3.2 · kernel 4.4 · Redis 1.1</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">New clients / second</span>
        <span class="am-bench-kpi__value">10,297</span>
        <span class="am-bench-kpi__sub">both tokens and a subscription · 17,882 without one</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--purple">
        <span class="am-bench-kpi__label">Notification delivered in</span>
        <span class="am-bench-kpi__value">1.37<small>ms</small></span>
        <span class="am-bench-kpi__sub">p50 at 1,000 a second · p99 2.51 ms</span>
    </div>
</div>

The run stopped adding clients at **1,619,372** : the memory of the server `api-2` was full. 456 MB of its 3,916 MB were still counted as available, and Linux had moved 266 MB to the swap since the clients began to connect, to make that room : 190 MB were left (the run stops when what is available, less what Linux moved to the swap since the clients began to connect, is under 5 % of the memory of the server).

<div class="am-diagram">
<svg viewBox="0 0 760 230" role="img" aria-label="The run of this server, second after second : the WebSocket clients connected, up to 1,619,372, and the memory the server used, up to 13,792 MB of 15,660 MB.">
<title>Clients connected and memory used during the run</title>
<path d="M52 200.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="203" text-anchor="end" class="am-d__x am-d__c--blue">0</text><text x="714" y="203" class="am-d__x am-d__c--green">0 MB</text><path d="M52 154.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="157" text-anchor="end" class="am-d__x am-d__c--blue">405k</text><text x="714" y="157" class="am-d__x am-d__c--green">3.8 GB</text><path d="M52 108.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="111" text-anchor="end" class="am-d__x am-d__c--blue">810k</text><text x="714" y="111" class="am-d__x am-d__c--green">7.6 GB</text><path d="M52 62.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="65" text-anchor="end" class="am-d__x am-d__c--blue">1.21M</text><text x="714" y="65" class="am-d__x am-d__c--green">11.5 GB</text><path d="M52 16.0 H708" class="am-d__wire am-d__wire--faint" stroke-width="0.6"/><text x="46" y="19" text-anchor="end" class="am-d__x am-d__c--blue">1.62M</text><text x="714" y="19" class="am-d__x am-d__c--green">15.3 GB</text>
<polyline points="54.0,170.6 56.0,170.9 58.0,171.0 60.0,171.6 62.0,171.6 64.0,171.6 66.0,171.7 68.0,171.7 70.0,171.7 72.0,171.7 74.0,171.7 76.0,171.7 78.0,171.7 80.0,171.7 82.0,171.8 84.0,171.4 86.0,171.2 88.0,171.0 90.0,170.6 92.0,170.4 94.0,170.3 96.0,170.2 98.0,170.1 100.0,170.1 102.0,170.1 104.0,170.1 106.0,169.9 108.0,169.9 110.0,169.9 112.0,169.8 114.0,169.9 116.0,169.9 118.0,170.0 120.0,170.0 122.0,170.0 124.0,170.0 126.0,170.0 128.0,170.0 130.0,170.0 132.0,170.0 134.0,170.0 136.0,170.1 138.0,170.3 140.0,170.6 142.0,170.6 144.0,170.6 146.0,170.7 148.0,170.7 150.0,170.7 152.0,170.7 154.0,170.7 156.0,170.7 158.0,170.7 160.0,170.7 162.0,170.7 164.0,170.7 166.0,170.9 168.0,171.0 170.0,165.4 172.0,165.1 174.0,165.2 176.0,164.9 178.0,164.8 180.0,164.8 182.0,164.7 184.0,164.8 186.0,164.8 188.0,164.8 190.0,164.8 192.0,164.7 194.0,164.7 196.0,164.6 198.0,164.7 200.0,164.7 202.0,164.6 204.0,164.6 206.0,164.5 208.0,164.5 210.0,164.6 212.0,164.6 214.0,163.7 216.0,163.8 218.0,163.7 220.0,163.7 222.0,163.5 224.0,163.5 226.0,163.5 228.0,163.5 230.0,163.5 232.0,163.5 234.0,163.9 236.0,164.1 238.0,164.2 240.0,164.0 242.0,164.0 244.0,164.2 246.0,164.5 248.0,164.5 250.0,164.5 252.0,164.4 254.0,164.4 256.0,164.4 258.0,164.4 260.0,164.4 262.0,164.5 264.0,164.5 266.0,164.6 268.0,164.6 270.0,164.2 272.0,164.2 274.0,164.4 276.0,164.4 278.0,164.1 280.0,164.1 282.0,164.0 284.0,164.1 286.0,164.1 288.0,164.0 290.0,164.0 292.0,164.0 294.0,163.8 296.0,163.8 298.0,163.7 300.0,163.6 302.0,163.6 304.0,163.6 306.0,163.6 308.0,163.6 310.0,163.6 312.0,163.8 314.0,163.8 316.0,164.3 318.0,164.4 320.0,164.4 322.0,164.4 324.0,164.4 326.0,164.4 328.0,164.5 330.0,164.4 332.0,164.4 334.0,164.5 336.0,164.5 338.0,164.5 340.0,164.0 342.0,163.9 344.0,163.7 346.0,163.7 348.0,163.6 350.0,163.9 352.0,163.8 354.0,163.9 356.0,163.9 358.0,163.8 360.0,163.8 362.0,163.6 364.0,163.4 366.0,161.4 368.0,156.6 370.0,156.4 372.0,156.4 374.0,156.4 376.0,156.5 378.0,155.5 380.0,150.6 382.0,147.8 384.0,147.8 386.0,147.8 388.0,147.9 390.0,147.9 392.0,147.4 394.0,146.9 396.0,146.6 398.0,146.4 400.0,146.4 402.0,146.4 404.0,146.4 406.0,146.4 408.0,144.8 410.0,145.2 412.0,145.1 414.0,145.1 416.0,145.2 418.0,143.1 420.0,143.1 422.0,143.6 424.0,145.6 426.0,145.7 428.0,145.7 430.0,146.0 432.0,146.0 434.0,146.0 436.0,145.5 438.0,141.3 440.0,137.1 442.0,132.6 444.0,130.8 446.0,130.8 448.0,130.3 450.0,130.3 452.0,130.2 454.0,125.6 456.0,120.9 458.0,116.3 460.0,113.6 462.0,113.5 464.0,113.6 466.0,113.5 468.0,113.5 470.0,110.6 472.0,106.0 474.0,101.6 476.0,97.6 478.0,97.5 480.0,97.5 482.0,97.5 484.0,97.5 486.0,95.5 488.0,91.5 490.0,85.7 492.0,81.1 494.0,80.6 496.0,80.5 498.0,80.4 500.0,80.1 502.0,79.6 504.0,74.5 506.0,71.0 508.0,66.5 510.0,64.8 512.0,64.8 514.0,64.7 516.0,64.7 518.0,64.7 520.0,60.3 522.0,55.3 524.0,50.5 526.0,47.7 528.0,47.6 530.0,47.7 532.0,47.6 534.0,47.7 536.0,44.6 538.0,40.7 540.0,38.6 542.0,39.2 544.0,39.4 546.0,39.3 548.0,39.2 550.0,39.2 552.0,38.0 554.0,38.1 556.0,37.9 558.0,38.2 560.0,38.5 562.0,38.4 564.0,38.4 566.0,38.3 568.0,38.3 570.0,38.7 572.0,38.7 574.0,38.8 576.0,39.0 578.0,39.0 580.0,38.9 582.0,38.8 584.0,38.8 586.0,38.9 588.0,38.8 590.0,38.9 592.0,38.7 594.0,38.7 596.0,38.9 598.0,38.8 600.0,38.9 602.0,38.8 604.0,38.9 606.0,38.9 608.0,38.9 610.0,39.0 612.0,38.9 614.0,38.7 616.0,38.9 618.0,38.9 620.0,41.0 622.0,41.3 624.0,40.7 626.0,40.5 628.0,40.7 630.0,40.8 632.0,40.7 634.0,40.7 636.0,41.1 638.0,41.1 640.0,40.9 644.0,63.7 646.0,77.1 648.0,79.9 650.0,80.9 652.0,81.2 654.0,81.7 656.0,79.4 658.0,83.5 660.0,78.5 662.0,88.5 664.0,89.1 666.0,89.3 668.0,89.4 670.0,90.0 672.0,90.0 674.0,90.0 676.0,90.2 678.0,90.4 680.0,90.4 682.0,90.3 684.0,90.5 686.0,90.6 688.0,90.7 690.0,90.6 692.0,90.6 694.0,90.6 696.0,90.6 698.0,90.7 700.0,77.3 702.0,71.7 704.0,81.7 706.0,118.3 708.0,141.4" class="am-d__wire am-d__wire--ok" stroke-width="1.6"/>
<polyline points="54.0,200.0 56.0,200.0 58.0,200.0 60.0,200.0 62.0,200.0 64.0,200.0 66.0,200.0 68.0,200.0 70.0,200.0 72.0,200.0 74.0,200.0 76.0,200.0 78.0,200.0 80.0,200.0 82.0,200.0 84.0,200.0 86.0,200.0 88.0,200.0 90.0,200.0 92.0,200.0 94.0,200.0 96.0,200.0 98.0,200.0 100.0,200.0 102.0,200.0 104.0,200.0 106.0,200.0 108.0,200.0 110.0,200.0 112.0,200.0 114.0,200.0 116.0,200.0 118.0,200.0 120.0,200.0 122.0,200.0 124.0,200.0 126.0,200.0 128.0,200.0 130.0,200.0 132.0,200.0 134.0,200.0 136.0,200.0 138.0,200.0 140.0,200.0 142.0,200.0 144.0,200.0 146.0,200.0 148.0,200.0 150.0,200.0 152.0,200.0 154.0,200.0 156.0,200.0 158.0,200.0 160.0,200.0 162.0,200.0 164.0,200.0 166.0,200.0 168.0,200.0 170.0,200.0 172.0,200.0 174.0,200.0 176.0,200.0 178.0,200.0 180.0,200.0 182.0,200.0 184.0,200.0 186.0,200.0 188.0,200.0 190.0,200.0 192.0,200.0 194.0,200.0 196.0,200.0 198.0,200.0 200.0,200.0 202.0,200.0 204.0,200.0 206.0,200.0 208.0,200.0 210.0,200.0 212.0,200.0 214.0,198.9 216.0,198.9 218.0,198.9 220.0,198.9 222.0,198.9 224.0,198.9 226.0,198.9 228.0,198.9 230.0,198.9 232.0,198.9 234.0,198.9 236.0,198.9 238.0,198.9 240.0,198.9 242.0,198.9 244.0,198.9 246.0,198.9 248.0,198.9 250.0,198.9 252.0,198.9 254.0,198.9 256.0,198.9 258.0,198.9 260.0,198.9 262.0,198.9 264.0,198.9 266.0,198.9 268.0,198.9 270.0,198.8 272.0,198.8 274.0,198.8 276.0,198.8 278.0,198.8 280.0,198.8 282.0,198.8 284.0,198.8 286.0,198.8 288.0,198.8 290.0,198.8 292.0,198.8 294.0,198.8 296.0,198.8 298.0,198.8 300.0,198.8 302.0,198.8 304.0,198.8 306.0,198.8 308.0,198.8 310.0,198.8 312.0,198.8 314.0,198.8 316.0,198.8 318.0,198.9 320.0,198.9 322.0,198.9 324.0,198.9 326.0,198.9 328.0,198.9 330.0,198.9 332.0,198.9 334.0,198.9 336.0,198.9 338.0,198.9 340.0,198.9 342.0,198.9 344.0,198.9 346.0,198.9 348.0,198.9 350.0,198.9 352.0,198.9 354.0,198.9 356.0,198.9 358.0,198.9 360.0,198.9 362.0,198.9 364.0,198.9 366.0,195.7 368.0,189.3 370.0,188.6 372.0,188.6 374.0,188.6 376.0,188.6 378.0,187.6 380.0,181.3 382.0,177.3 384.0,177.3 386.0,177.3 388.0,177.3 390.0,177.3 392.0,177.3 394.0,177.3 396.0,177.3 398.0,177.3 400.0,177.3 402.0,177.3 404.0,177.3 406.0,177.3 408.0,177.3 410.0,177.3 412.0,177.3 414.0,177.3 416.0,177.3 418.0,177.3 420.0,177.3 422.0,177.3 424.0,177.3 426.0,177.3 428.0,177.3 430.0,177.3 432.0,177.3 434.0,177.3 436.0,176.4 438.0,170.0 440.0,163.7 442.0,157.3 444.0,154.6 446.0,154.6 448.0,154.6 450.0,154.6 452.0,154.6 454.0,148.7 456.0,142.4 458.0,136.0 460.0,131.8 462.0,131.8 464.0,131.8 466.0,131.8 468.0,131.8 470.0,127.7 472.0,121.3 474.0,114.9 476.0,109.1 478.0,109.1 480.0,109.1 482.0,109.1 484.0,109.1 486.0,106.4 488.0,100.0 490.0,93.7 492.0,87.4 494.0,86.4 496.0,86.4 498.0,86.4 500.0,86.4 502.0,85.3 504.0,79.0 506.0,72.6 508.0,66.2 510.0,63.7 512.0,63.7 514.0,63.7 516.0,63.7 518.0,63.7 520.0,57.8 522.0,51.5 524.0,45.1 526.0,40.9 528.0,40.9 530.0,40.9 532.0,40.9 534.0,40.9 536.0,36.8 538.0,30.5 540.0,24.1 542.0,18.2 544.0,18.2 546.0,18.2 548.0,18.2 550.0,18.2 552.0,16.0 554.0,16.0 556.0,16.0 558.0,16.0 560.0,16.0 562.0,16.0 564.0,16.0 566.0,16.0 568.0,16.0 570.0,16.0 572.0,16.0 574.0,16.0 576.0,16.0 578.0,16.0 580.0,16.0 582.0,16.0 584.0,16.0 586.0,16.0 588.0,16.0 590.0,16.0 592.0,16.0 594.0,16.0 596.0,16.0 598.0,16.0 600.0,16.0 602.0,16.0 604.0,16.0 606.0,16.0 608.0,16.0 610.0,16.0 612.0,16.0 614.0,16.0 616.0,16.0 618.0,16.0 620.0,16.0 622.0,16.0 624.0,16.0 626.0,16.0 628.0,16.0 630.0,16.0 632.0,16.0 634.0,16.0 636.0,16.0 638.0,16.0 640.0,16.0 644.0,89.6 646.0,89.6 648.0,89.6 650.0,89.6 652.0,89.6 654.0,89.6 656.0,89.6 658.0,100.5 660.0,114.1 662.0,107.5 664.0,96.1 666.0,90.1 668.0,89.6 670.0,89.6 672.0,89.6 674.0,89.6 676.0,89.6 678.0,89.6 680.0,89.6 682.0,89.6 684.0,89.6 686.0,89.6 688.0,89.6 690.0,89.6 692.0,89.6 694.0,89.6 696.0,89.6 698.0,89.6 700.0,96.9 702.0,164.5 704.0,200.0 706.0,200.0 708.0,200.0" class="am-d__wire am-d__wire--req" stroke-width="1.8"/>
<text x="52.0" y="218" text-anchor="middle" class="am-d__x">0 min</text><text x="154.9" y="218" text-anchor="middle" class="am-d__x">6 min</text><text x="257.7" y="218" text-anchor="middle" class="am-d__x">12 min</text><text x="360.6" y="218" text-anchor="middle" class="am-d__x">18 min</text><text x="463.4" y="218" text-anchor="middle" class="am-d__x">24 min</text><text x="566.3" y="218" text-anchor="middle" class="am-d__x">30 min</text><text x="669.1" y="218" text-anchor="middle" class="am-d__x">36 min</text>
<text x="52" y="11" class="am-d__tag am-d__c--blue">clients connected</text>
<text x="708" y="11" text-anchor="end" class="am-d__tag am-d__c--green">memory used, of 15.3 GB</text>
</svg>
</div>

| Clients connected | API Maker, all servers | Linux kernel, all servers | API servers, used | Least available on a server | Redis (its data) | Data server, used | CPU busy |
|---|--:|--:|--:|--:|--:|--:|--:|
| No client (at rest) | 417 MB | 630 MB | 2,478 MB | 3,288 MB | 2 MB | 721 MB | 0.7 % |
| **10,000** clients | 491 MB | 749 MB | 3,088 MB | 3,115 MB | 12 MB | 718 MB | 1.6 % |
| **100,000** clients | 790 MB | 1,079 MB | 3,710 MB | 2,954 MB | 103 MB | 906 MB | 1.2 % |
| **200,000** clients | 1,091 MB | 1,527 MB | 4,440 MB | 2,775 MB | 204 MB | 1,023 MB | 2.1 % |
| **400,000** clients | 1,734 MB | 2,421 MB | 5,911 MB | 2,392 MB | 404 MB | 1,204 MB | 4.4 % |
| **600,000** clients | 2,388 MB | 3,305 MB | 7,358 MB | 2,016 MB | 625 MB | 1,459 MB | 6.1 % |
| **800,000** clients | 2,995 MB | 4,155 MB | 8,723 MB | 1,665 MB | 810 MB | 1,628 MB | 7.8 % |
| **1,000,000** clients | 3,673 MB | 5,006 MB | 10,180 MB | 1,301 MB | 996 MB | 1,815 MB | 9.6 % |
| **1,200,000** clients | 4,280 MB | 5,864 MB | 11,512 MB | 941 MB | 1,249 MB | 2,077 MB | 11.8 % |
| **1,400,000** clients | 4,790 MB | 6,713 MB | 12,967 MB | 567 MB | 1,430 MB | 2,265 MB | 14.9 % |
| **1,600,000** clients | 5,079 MB | 7,560 MB | 13,681 MB | 455 MB | 1,619 MB | 2,450 MB | 16.3 % |
| **1,619,372** clients | 5,077 MB | 7,645 MB | 13,764 MB | 454 MB | 1,638 MB | 2,490 MB | 16.2 % |

=== "New clients"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Clients / second</span>
            <span class="am-bench-kpi__value">10,297</span>
            <span class="am-bench-kpi__sub">618,456 clients in 60 s, 100 at a time</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Let in after, p50</span>
            <span class="am-bench-kpi__value">3.91<small>ms</small></span>
            <span class="am-bench-kpi__sub">connected 1.12 ms · TCP 0.34 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Let in after, p99</span>
            <span class="am-bench-kpi__value">30.2<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 53.5 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Refused or lost</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">not connected, not subscribed, no answer</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>6.6 vCPU</b> · Redis <b>1.0 vCPU</b> · whole server busy <b>88 %</b> · load generator busy <b>29 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · connect with both tokens and subscribe · 4 servers</span></div>

    ```text
    $ am_ws_load churn -c 100 -d 60 "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>" --register 'order-updates'
    Running 60s test @ ws://<server>:38246 and 3 more
    100 clients at a time : connect, CONNECTED, REGISTER, leave

    ┌─────────────┬─────────┬─────────┬──────────┬──────────┬─────────┬─────────┬──────────┐
    │ Stat        │ 2.5%    │ 50%     │ 97.5%    │ 99%      │ Avg     │ Stdev   │ Max      │
    ├─────────────┼─────────┼─────────┼──────────┼──────────┼─────────┼─────────┼──────────┤
    │ TCP connect │ 0.22 ms │ 0.34 ms │ 0.65 ms  │ 0.88 ms  │ 0.38 ms │ 0.31 ms │ 20.11 ms │
    ├─────────────┼─────────┼─────────┼──────────┼──────────┼─────────┼─────────┼──────────┤
    │ CONNECTED   │ 0.75 ms │ 1.12 ms │ 7.89 ms  │ 8.79 ms  │ 2.22 ms │ 2.19 ms │ 30.96 ms │
    ├─────────────┼─────────┼─────────┼──────────┼──────────┼─────────┼─────────┼──────────┤
    │ REGISTER    │ 2.63 ms │ 3.91 ms │ 28.11 ms │ 30.19 ms │ 8.45 ms │ 8.48 ms │ 53.5 ms  │
    ├─────────────┼─────────┼─────────┼──────────┼──────────┼─────────┼─────────┼──────────┤
    │ Left        │ 3.04 ms │ 4.39 ms │ 31.98 ms │ 34.34 ms │ 9.68 ms │ 9.77 ms │ 55.1 ms  │
    └─────────────┴─────────┴─────────┴──────────┴──────────┴─────────┴─────────┴──────────┘
    ┌─────────────┬───────┬───────┬────────┬────────┬──────────┬────────┬───────┐
    │ Stat        │ 1%    │ 2.5%  │ 50%    │ 97.5%  │ Avg      │ Stdev  │ Min   │
    ├─────────────┼───────┼───────┼────────┼────────┼──────────┼────────┼───────┤
    │ Clients/Sec │ 9,718 │ 9,725 │ 10,283 │ 11,091 │ 10,307.6 │ 350.49 │ 9,718 │
    └─────────────┴───────┴───────┴────────┴────────┴──────────┴────────┴───────┘

    Time from the start of the connection to each step. Clients counted once per second.
    # of samples: 60

    618k clients let in in 60.06s, 0 refused or lost
    ```

    </div>

=== "One person, 1,000 a second"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second (paced)</span>
            <span class="am-bench-kpi__value">1,000</span>
            <span class="am-bench-kpi__sub">60,000 calls in 60 s, 8 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">983</span>
            <span class="am-bench-kpi__sub">60,003 received by 10,000 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">1.37<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 1.44 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">2.51<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 12.2 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>0.4 vCPU</b> · Redis <b>0.1 vCPU</b> · whole server busy <b>5 %</b> · load generator busy <b>4 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, 1,000 a second · server 1 of 4</span></div>

    ```text
    $ autocannon -c 2 -d 60 -R 250 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    2 connections

    ┌─────────┬──────┬──────┬───────┬──────┬──────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg  │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼──────┼─────────┼───────┤
    │ Latency │ 0 ms │ 1 ms │ 2 ms  │ 2 ms │ 1 ms │ 0.47 ms │ 12 ms │
    └─────────┴──────┴──────┴───────┴──────┴──────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬───────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼───────┼─────────┤
    │ Req/Sec   │ 250     │ 250     │ 250     │ 250     │ 250     │ 0     │ 250     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼───────┼─────────┤
    │ Bytes/Sec │ 89.3 kB │ 89.3 kB │ 89.3 kB │ 89.3 kB │ 89.2 kB │ 0 B   │ 89.3 kB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴───────┴─────────┘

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
    │ 90         │ 1            │
    ├────────────┼──────────────┤
    │ 97.5       │ 2            │
    ├────────────┼──────────────┤
    │ 99         │ 2            │
    ├────────────┼──────────────┤
    │ 99.9       │ 7            │
    ├────────────┼──────────────┤
    │ 99.99      │ 11           │
    ├────────────┼──────────────┤
    │ 99.999     │ 12           │
    └────────────┴──────────────┘

    15k requests in 60.03s, 5.36 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, 1,000 a second · server 2 of 4</span></div>

    ```text
    $ autocannon -c 2 -d 60 -R 250 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    2 connections

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼───────┤
    │ Latency │ 1 ms │ 1 ms │ 2 ms  │ 3 ms │ 1.34 ms │ 0.64 ms │ 12 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev  │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Req/Sec   │ 249     │ 250     │ 250     │ 250     │ 250     │ 0.19   │ 249     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
    │ Bytes/Sec │ 88.9 kB │ 89.3 kB │ 89.3 kB │ 89.3 kB │ 89.2 kB │ 70.1 B │ 88.9 kB │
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
    │ 25         │ 1            │
    ├────────────┼──────────────┤
    │ 50         │ 1            │
    ├────────────┼──────────────┤
    │ 75         │ 2            │
    ├────────────┼──────────────┤
    │ 90         │ 2            │
    ├────────────┼──────────────┤
    │ 97.5       │ 2            │
    ├────────────┼──────────────┤
    │ 99         │ 3            │
    ├────────────┼──────────────┤
    │ 99.9       │ 9            │
    ├────────────┼──────────────┤
    │ 99.99      │ 11           │
    ├────────────┼──────────────┤
    │ 99.999     │ 12           │
    └────────────┴──────────────┘

    15k requests in 60.03s, 5.36 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, 1,000 a second · server 3 of 4</span></div>

    ```text
    $ autocannon -c 2 -d 60 -R 250 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    2 connections

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬──────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max  │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼──────┤
    │ Latency │ 0 ms │ 1 ms │ 1 ms  │ 2 ms │ 0.99 ms │ 0.36 ms │ 8 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴──────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬───────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼───────┼─────────┤
    │ Req/Sec   │ 250     │ 250     │ 250     │ 250     │ 250     │ 0     │ 250     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼───────┼─────────┤
    │ Bytes/Sec │ 89.3 kB │ 89.3 kB │ 89.3 kB │ 89.3 kB │ 89.2 kB │ 0 B   │ 89.3 kB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴───────┴─────────┘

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
    │ 90         │ 1            │
    ├────────────┼──────────────┤
    │ 97.5       │ 1            │
    ├────────────┼──────────────┤
    │ 99         │ 2            │
    ├────────────┼──────────────┤
    │ 99.9       │ 5            │
    ├────────────┼──────────────┤
    │ 99.99      │ 8            │
    ├────────────┼──────────────┤
    │ 99.999     │ 8            │
    └────────────┴──────────────┘

    15k requests in 60.03s, 5.36 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, 1,000 a second · server 4 of 4</span></div>

    ```text
    $ autocannon -c 2 -d 60 -R 250 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    2 connections

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬──────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max  │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼──────┤
    │ Latency │ 0 ms │ 1 ms │ 1 ms  │ 2 ms │ 1.01 ms │ 0.33 ms │ 8 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴──────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬───────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼───────┼─────────┤
    │ Req/Sec   │ 250     │ 250     │ 250     │ 250     │ 250     │ 0     │ 250     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼───────┼─────────┤
    │ Bytes/Sec │ 89.3 kB │ 89.3 kB │ 89.3 kB │ 89.3 kB │ 89.2 kB │ 0 B   │ 89.3 kB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴───────┴─────────┘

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
    │ 90         │ 1            │
    ├────────────┼──────────────┤
    │ 97.5       │ 1            │
    ├────────────┼──────────────┤
    │ 99         │ 2            │
    ├────────────┼──────────────┤
    │ 99.9       │ 5            │
    ├────────────┼──────────────┤
    │ 99.99      │ 8            │
    ├────────────┼──────────────┤
    │ 99.999     │ 8            │
    └────────────┴──────────────┘

    15k requests in 60.03s, 5.36 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    10,000 clients subscribed, 64.06s

    ┌──────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬──────────┐
    │ Stat     │ 2.5%    │ 50%     │ 97.5%   │ 99%     │ Avg     │ Stdev   │ Max      │
    ├──────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼──────────┤
    │ Delivery │ 0.91 ms │ 1.37 ms │ 2.25 ms │ 2.51 ms │ 1.44 ms │ 0.42 ms │ 12.21 ms │
    └──────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴──────────┘
    ┌───────────┬────┬──────┬───────┬───────┬───────┬────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%   │ 97.5% │ Avg   │ Stdev  │ Min │
    ├───────────┼────┼──────┼───────┼───────┼───────┼────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 1,000 │ 1,000 │ 951.7 │ 214.37 │ 0   │
    └───────────┴────┴──────┴───────┴───────┴───────┴────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    60k notifications received in 64.06s (60,003 of 60,000 expected), 10.7 MB read
    ```

    </div>

=== "One person, as many as the servers take"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second</span>
            <span class="am-bench-kpi__value">25,997</span>
            <span class="am-bench-kpi__sub">1,559,712 calls in 60 s, 100 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">25,566</span>
            <span class="am-bench-kpi__sub">1,559,812 received by 10,000 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">3.70<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 3.77 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">6.54<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 26.1 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>7.8 vCPU</b> · Redis <b>0.9 vCPU</b> · whole server busy <b>99 %</b> · load generator busy <b>64 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, as many as the server takes · server 1 of 4</span></div>

    ```text
    $ autocannon -c 25 -d 60 -w 5 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    25 connections
    5 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼───────┤
    │ Latency │ 2 ms │ 3 ms │ 4 ms  │ 5 ms │ 3.17 ms │ 0.81 ms │ 21 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬────────┬─────────┬──────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%    │ 97.5%   │ Avg      │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼────────┼─────────┼──────────┼─────────┼─────────┤
    │ Req/Sec   │ 5,751   │ 6,175   │ 6,719  │ 7,035   │ 6,726.14 │ 213.6   │ 5,750   │
    ├───────────┼─────────┼─────────┼────────┼─────────┼──────────┼─────────┼─────────┤
    │ Bytes/Sec │ 2.05 MB │ 2.21 MB │ 2.4 MB │ 2.51 MB │ 2.4 MB   │ 76.2 kB │ 2.05 MB │
    └───────────┴─────────┴─────────┴────────┴─────────┴──────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 300

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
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
    │ 97.5       │ 4            │
    ├────────────┼──────────────┤
    │ 99         │ 5            │
    ├────────────┼──────────────┤
    │ 99.9       │ 9            │
    ├────────────┼──────────────┤
    │ 99.99      │ 14           │
    ├────────────┼──────────────┤
    │ 99.999     │ 18           │
    └────────────┴──────────────┘

    404k requests in 60.02s, 144 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, as many as the server takes · server 2 of 4</span></div>

    ```text
    $ autocannon -c 25 -d 60 -w 5 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    25 connections
    5 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼───────┤
    │ Latency │ 3 ms │ 5 ms │ 7 ms  │ 8 ms │ 4.64 ms │ 1.26 ms │ 27 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Req/Sec   │ 3,993   │ 4,407   │ 4,807   │ 5,259   │ 4,823.25 │ 228.72  │ 3,993   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Bytes/Sec │ 1.43 MB │ 1.57 MB │ 1.72 MB │ 1.88 MB │ 1.72 MB  │ 81.7 kB │ 1.43 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴─────────┴─────────┘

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
    │ 1          │ 2            │
    ├────────────┼──────────────┤
    │ 2.5        │ 3            │
    ├────────────┼──────────────┤
    │ 10         │ 3            │
    ├────────────┼──────────────┤
    │ 25         │ 4            │
    ├────────────┼──────────────┤
    │ 50         │ 5            │
    ├────────────┼──────────────┤
    │ 75         │ 5            │
    ├────────────┼──────────────┤
    │ 90         │ 6            │
    ├────────────┼──────────────┤
    │ 97.5       │ 7            │
    ├────────────┼──────────────┤
    │ 99         │ 8            │
    ├────────────┼──────────────┤
    │ 99.9       │ 14           │
    ├────────────┼──────────────┤
    │ 99.99      │ 21           │
    ├────────────┼──────────────┤
    │ 99.999     │ 26           │
    └────────────┴──────────────┘

    289k requests in 60.02s, 103 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, as many as the server takes · server 3 of 4</span></div>

    ```text
    $ autocannon -c 25 -d 60 -w 5 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    25 connections
    5 workers

    ┌─────────┬──────┬──────┬───────┬──────┬─────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg     │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼─────────┼─────────┼───────┤
    │ Latency │ 2 ms │ 3 ms │ 4 ms  │ 4 ms │ 2.91 ms │ 0.72 ms │ 22 ms │
    └─────────┴──────┴──────┴───────┴──────┴─────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬──────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Req/Sec   │ 6,267   │ 6,859   │ 7,231   │ 7,443   │ 7,218.94 │ 198.19  │ 6,265   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼──────────┼─────────┼─────────┤
    │ Bytes/Sec │ 2.24 MB │ 2.45 MB │ 2.58 MB │ 2.66 MB │ 2.58 MB  │ 70.7 kB │ 2.24 MB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴──────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 300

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
    │ 2.5        │ 2            │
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
    │ 99         │ 4            │
    ├────────────┼──────────────┤
    │ 99.9       │ 7            │
    ├────────────┼──────────────┤
    │ 99.99      │ 12           │
    ├────────────┼──────────────┤
    │ 99.999     │ 19           │
    └────────────┴──────────────┘

    433k requests in 60.02s, 155 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A notification for one person, as many as the server takes · server 4 of 4</span></div>

    ```text
    $ autocannon -c 25 -d 60 -w 5 -l -m POST -b '{"name":"order-updates","eventData":{"recipientId":"<id of a client>","t":<now>,"type":"order-updated","order_no":1001,"status":"SHIPPED"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    25 connections
    5 workers

    ┌─────────┬──────┬──────┬───────┬──────┬────────┬─────────┬───────┐
    │ Stat    │ 2.5% │ 50%  │ 97.5% │ 99%  │ Avg    │ Stdev   │ Max   │
    ├─────────┼──────┼──────┼───────┼──────┼────────┼─────────┼───────┤
    │ Latency │ 2 ms │ 3 ms │ 4 ms  │ 4 ms │ 2.9 ms │ 0.71 ms │ 27 ms │
    └─────────┴──────┴──────┴───────┴──────┴────────┴─────────┴───────┘
    ┌───────────┬────────┬─────────┬─────────┬─────────┬──────────┬─────────┬────────┐
    │ Stat      │ 1%     │ 2.5%    │ 50%     │ 97.5%   │ Avg      │ Stdev   │ Min    │
    ├───────────┼────────┼─────────┼─────────┼─────────┼──────────┼─────────┼────────┤
    │ Req/Sec   │ 6,451  │ 6,987   │ 7,247   │ 7,327   │ 7,228.94 │ 122.08  │ 6,449  │
    ├───────────┼────────┼─────────┼─────────┼─────────┼──────────┼─────────┼────────┤
    │ Bytes/Sec │ 2.3 MB │ 2.49 MB │ 2.59 MB │ 2.62 MB │ 2.58 MB  │ 43.5 kB │ 2.3 MB │
    └───────────┴────────┴─────────┴─────────┴─────────┴──────────┴─────────┴────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 300

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 1            │
    ├────────────┼──────────────┤
    │ 0.01       │ 1            │
    ├────────────┼──────────────┤
    │ 0.1        │ 1            │
    ├────────────┼──────────────┤
    │ 1          │ 2            │
    ├────────────┼──────────────┤
    │ 2.5        │ 2            │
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
    │ 99         │ 4            │
    ├────────────┼──────────────┤
    │ 99.9       │ 7            │
    ├────────────┼──────────────┤
    │ 99.99      │ 12           │
    ├────────────┼──────────────┤
    │ 99.999     │ 22           │
    └────────────┴──────────────┘

    434k requests in 60.02s, 155 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    10,000 clients subscribed, 64.01s

    ┌──────────┬─────────┬────────┬─────────┬─────────┬─────────┬─────────┬──────────┐
    │ Stat     │ 2.5%    │ 50%    │ 97.5%   │ 99%     │ Avg     │ Stdev   │ Max      │
    ├──────────┼─────────┼────────┼─────────┼─────────┼─────────┼─────────┼──────────┤
    │ Delivery │ 2.17 ms │ 3.7 ms │ 5.94 ms │ 6.54 ms │ 3.77 ms │ 0.99 ms │ 26.05 ms │
    └──────────┴─────────┴────────┴─────────┴─────────┴─────────┴─────────┴──────────┘
    ┌───────────┬────┬──────┬────────┬────────┬──────────┬─────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%    │ 97.5%  │ Avg      │ Stdev   │ Min │
    ├───────────┼────┼──────┼────────┼────────┼──────────┼─────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 25,989 │ 26,829 │ 25,009.0 │ 4691.65 │ 0   │
    └───────────┴────┴──────┴────────┴────────┴──────────┴─────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    1.56M notifications received in 64.01s (1,559,812 of 1,559,712 expected), 279.3 MB read
    ```

    </div>

=== "Broadcast, as many as the servers take"

    <div class="am-bench-kpis">
        <div class="am-bench-kpi am-bench-kpi--purple">
            <span class="am-bench-kpi__label">Calls / second</span>
            <span class="am-bench-kpi__value">276</span>
            <span class="am-bench-kpi__sub">16,562 calls in 60 s, 8 connections</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Notifications / second</span>
            <span class="am-bench-kpi__value">272,609</span>
            <span class="am-bench-kpi__sub">16,570,000 received by 1,000 clients</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p50</span>
            <span class="am-bench-kpi__value">25.6<small>ms</small></span>
            <span class="am-bench-kpi__sub">average 27.9 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--blue">
            <span class="am-bench-kpi__label">Delivery p99</span>
            <span class="am-bench-kpi__value">63.0<small>ms</small></span>
            <span class="am-bench-kpi__sub">max 113 ms</span>
        </div>
        <div class="am-bench-kpi am-bench-kpi--green">
            <span class="am-bench-kpi__label">Not delivered</span>
            <span class="am-bench-kpi__value">0</span>
            <span class="am-bench-kpi__sub">0 calls failed</span>
        </div>
    </div>

    <p class="am-bench-server"><span class="am-pill am-pill--blue">Server during this run</span> API Maker <b>7.8 vCPU</b> · Redis <b>0.8 vCPU</b> · whole server busy <b>98 %</b> · load generator busy <b>38 %</b></p>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A broadcast to 1,000 clients, as many as the server takes · server 1 of 4</span></div>

    ```text
    $ autocannon -c 2 -d 60 -w 2 -l -m POST -b '{"name":"announcements","eventData":{"t":<now>,"type":"announcement","text":"Hello from API Maker"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    2 connections
    2 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 17 ms │ 27 ms │ 40 ms │ 44 ms │ 27.21 ms │ 5.82 ms │ 54 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬───────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev   │ Min   │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼───────┤
    │ Req/Sec   │ 64      │ 65      │ 72      │ 80      │ 71.91   │ 4.11    │ 64    │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼───────┤
    │ Bytes/Sec │ 23.1 kB │ 23.4 kB │ 25.9 kB │ 28.8 kB │ 25.9 kB │ 1.48 kB │ 23 kB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴───────┘

    Req/Bytes counts sampled once per second.
    # of samples: 120

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 11           │
    ├────────────┼──────────────┤
    │ 0.01       │ 11           │
    ├────────────┼──────────────┤
    │ 0.1        │ 13           │
    ├────────────┼──────────────┤
    │ 1          │ 16           │
    ├────────────┼──────────────┤
    │ 2.5        │ 17           │
    ├────────────┼──────────────┤
    │ 10         │ 20           │
    ├────────────┼──────────────┤
    │ 25         │ 23           │
    ├────────────┼──────────────┤
    │ 50         │ 27           │
    ├────────────┼──────────────┤
    │ 75         │ 31           │
    ├────────────┼──────────────┤
    │ 90         │ 35           │
    ├────────────┼──────────────┤
    │ 97.5       │ 40           │
    ├────────────┼──────────────┤
    │ 99         │ 44           │
    ├────────────┼──────────────┤
    │ 99.9       │ 51           │
    ├────────────┼──────────────┤
    │ 99.99      │ 54           │
    ├────────────┼──────────────┤
    │ 99.999     │ 54           │
    └────────────┴──────────────┘

    4k requests in 60.02s, 1.55 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A broadcast to 1,000 clients, as many as the server takes · server 2 of 4</span></div>

    ```text
    $ autocannon -c 2 -d 60 -w 2 -l -m POST -b '{"name":"announcements","eventData":{"t":<now>,"type":"announcement","text":"Hello from API Maker"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    2 connections
    2 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬──────────┬────────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev    │ Max    │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼──────────┼────────┤
    │ Latency │ 26 ms │ 48 ms │ 82 ms │ 87 ms │ 49.24 ms │ 14.07 ms │ 105 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴──────────┴────────┘
    ┌───────────┬─────────┬─────────┬───────┬───────┬─────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%   │ 97.5% │ Avg     │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼───────┼───────┼─────────┼─────────┼─────────┤
    │ Req/Sec   │ 33      │ 34      │ 39    │ 50    │ 40.12   │ 3.91    │ 33      │
    ├───────────┼─────────┼─────────┼───────┼───────┼─────────┼─────────┼─────────┤
    │ Bytes/Sec │ 11.9 kB │ 12.2 kB │ 14 kB │ 18 kB │ 14.4 kB │ 1.41 kB │ 11.9 kB │
    └───────────┴─────────┴─────────┴───────┴───────┴─────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 120

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 17           │
    ├────────────┼──────────────┤
    │ 0.01       │ 17           │
    ├────────────┼──────────────┤
    │ 0.1        │ 18           │
    ├────────────┼──────────────┤
    │ 1          │ 22           │
    ├────────────┼──────────────┤
    │ 2.5        │ 26           │
    ├────────────┼──────────────┤
    │ 10         │ 32           │
    ├────────────┼──────────────┤
    │ 25         │ 39           │
    ├────────────┼──────────────┤
    │ 50         │ 48           │
    ├────────────┼──────────────┤
    │ 75         │ 58           │
    ├────────────┼──────────────┤
    │ 90         │ 68           │
    ├────────────┼──────────────┤
    │ 97.5       │ 82           │
    ├────────────┼──────────────┤
    │ 99         │ 87           │
    ├────────────┼──────────────┤
    │ 99.9       │ 103          │
    ├────────────┼──────────────┤
    │ 99.99      │ 105          │
    ├────────────┼──────────────┤
    │ 99.999     │ 105          │
    └────────────┴──────────────┘

    2k requests in 60.03s, 867 kB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A broadcast to 1,000 clients, as many as the server takes · server 3 of 4</span></div>

    ```text
    $ autocannon -c 2 -d 60 -w 2 -l -m POST -b '{"name":"announcements","eventData":{"t":<now>,"type":"announcement","text":"Hello from API Maker"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    2 connections
    2 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 16 ms │ 24 ms │ 36 ms │ 38 ms │ 24.39 ms │ 4.96 ms │ 50 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬───────┬─────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5% │ Avg     │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼───────┼─────────┼─────────┼─────────┤
    │ Req/Sec   │ 71      │ 73      │ 80      │ 86    │ 80.09   │ 3.42    │ 71      │
    ├───────────┼─────────┼─────────┼─────────┼───────┼─────────┼─────────┼─────────┤
    │ Bytes/Sec │ 25.6 kB │ 26.3 kB │ 28.8 kB │ 31 kB │ 28.8 kB │ 1.23 kB │ 25.6 kB │
    └───────────┴─────────┴─────────┴─────────┴───────┴─────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 120

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 10           │
    ├────────────┼──────────────┤
    │ 0.01       │ 10           │
    ├────────────┼──────────────┤
    │ 0.1        │ 12           │
    ├────────────┼──────────────┤
    │ 1          │ 15           │
    ├────────────┼──────────────┤
    │ 2.5        │ 16           │
    ├────────────┼──────────────┤
    │ 10         │ 18           │
    ├────────────┼──────────────┤
    │ 25         │ 21           │
    ├────────────┼──────────────┤
    │ 50         │ 24           │
    ├────────────┼──────────────┤
    │ 75         │ 27           │
    ├────────────┼──────────────┤
    │ 90         │ 31           │
    ├────────────┼──────────────┤
    │ 97.5       │ 36           │
    ├────────────┼──────────────┤
    │ 99         │ 38           │
    ├────────────┼──────────────┤
    │ 99.9       │ 46           │
    ├────────────┼──────────────┤
    │ 99.99      │ 50           │
    ├────────────┼──────────────┤
    │ 99.999     │ 50           │
    └────────────┴──────────────┘

    5k requests in 60.03s, 1.73 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>autocannon · A broadcast to 1,000 clients, as many as the server takes · server 4 of 4</span></div>

    ```text
    $ autocannon -c 2 -d 60 -w 2 -l -m POST -b '{"name":"announcements","eventData":{"t":<now>,"type":"announcement","text":"Hello from API Maker"}}' -H "x-am-authorization: <token>" -H "x-am-user-authorization: <token>" -H "content-type: application/json" "http://<server>:38246/api/system-api/bench/emit-event-ws"
    Running 60s test @ http://<server>:38246/api/system-api/bench/emit-event-ws
    2 connections
    2 workers

    ┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
    │ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
    ├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
    │ Latency │ 15 ms │ 23 ms │ 33 ms │ 36 ms │ 23.25 ms │ 4.55 ms │ 42 ms │
    └─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
    ┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┐
    │ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev   │ Min     │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Req/Sec   │ 77      │ 77      │ 84      │ 90      │ 83.94   │ 3.03    │ 77      │
    ├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
    │ Bytes/Sec │ 27.7 kB │ 27.7 kB │ 30.3 kB │ 32.4 kB │ 30.2 kB │ 1.09 kB │ 27.7 kB │
    └───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┘

    Req/Bytes counts sampled once per second.
    # of samples: 120

    ┌────────────┬──────────────┐
    │ Percentile │ Latency (ms) │
    ├────────────┼──────────────┤
    │ 0.001      │ 7            │
    ├────────────┼──────────────┤
    │ 0.01       │ 7            │
    ├────────────┼──────────────┤
    │ 0.1        │ 10           │
    ├────────────┼──────────────┤
    │ 1          │ 14           │
    ├────────────┼──────────────┤
    │ 2.5        │ 15           │
    ├────────────┼──────────────┤
    │ 10         │ 18           │
    ├────────────┼──────────────┤
    │ 25         │ 20           │
    ├────────────┼──────────────┤
    │ 50         │ 23           │
    ├────────────┼──────────────┤
    │ 75         │ 26           │
    ├────────────┼──────────────┤
    │ 90         │ 29           │
    ├────────────┼──────────────┤
    │ 97.5       │ 33           │
    ├────────────┼──────────────┤
    │ 99         │ 36           │
    ├────────────┼──────────────┤
    │ 99.9       │ 40           │
    ├────────────┼──────────────┤
    │ 99.99      │ 42           │
    ├────────────┼──────────────┤
    │ 99.999     │ 42           │
    └────────────┴──────────────┘

    5k requests in 60.03s, 1.81 MB read
    ```

    </div>

    <div class="am-term" markdown>
    <div class="am-term__bar"><i></i><i></i><i></i><span>am_ws_load · what the clients received</span></div>

    ```text
    $ am_ws_load listen "ws://<server>:38246/?x-am-authorization=<token>&x-am-user-authorization=<token>"
    1,000 clients subscribed, 63.78s

    ┌──────────┬──────────┬──────────┬──────────┬──────────┬──────────┬─────────┬───────────┐
    │ Stat     │ 2.5%     │ 50%      │ 97.5%    │ 99%      │ Avg      │ Stdev   │ Max       │
    ├──────────┼──────────┼──────────┼──────────┼──────────┼──────────┼─────────┼───────────┤
    │ Delivery │ 11.09 ms │ 25.63 ms │ 55.68 ms │ 63.01 ms │ 27.85 ms │ 11.6 ms │ 113.22 ms │
    └──────────┴──────────┴──────────┴──────────┴──────────┴──────────┴─────────┴───────────┘
    ┌───────────┬────┬──────┬─────────┬─────────┬───────────┬──────────┬─────┐
    │ Stat      │ 1% │ 2.5% │ 50%     │ 97.5%   │ Avg       │ Stdev    │ Min │
    ├───────────┼────┼──────┼─────────┼─────────┼───────────┼──────────┼─────┤
    │ Notif/Sec │ 0  │ 0    │ 275,810 │ 286,858 │ 265,211.0 │ 50767.04 │ 0   │
    └───────────┴────┴──────┴─────────┴─────────┴───────────┴──────────┴─────┘

    Delivery : from the moment the request is written to the moment the client reads the notification.
    # of samples: 64

    16.57M notifications received in 63.78s (16,570,000 of 16,562,000 expected), 2542.3 MB read
    ```

    </div>


**One server stops.** Nobody runs a cluster full : the servers which are left need room for the clients of the one which stops. So the newest clients left first, down to **971,623** : what 3 of the 4 servers hold when each of them is 80 % full. API Maker was then stopped on one of the servers (`systemctl stop api_maker_be`) and stayed down : its clients were closed with `1001`, waited one to five seconds, and connected to the servers which were left.

<div class="am-bench-kpis">
    <div class="am-bench-kpi am-bench-kpi--amber">
        <span class="am-bench-kpi__label">Clients dropped</span>
        <span class="am-bench-kpi__value">242,906</span>
        <span class="am-bench-kpi__sub">25 % of 971,623</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--green">
        <span class="am-bench-kpi__label">All back after</span>
        <span class="am-bench-kpi__value">38.0<small>s</small></span>
        <span class="am-bench-kpi__sub">on the 3 servers left</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">A client was away, p50</span>
        <span class="am-bench-kpi__value">14.5<small>s</small></span>
        <span class="am-bench-kpi__sub">its own wait of 1 to 5 s counted</span>
    </div>
    <div class="am-bench-kpi am-bench-kpi--blue">
        <span class="am-bench-kpi__label">A client was away, p99</span>
        <span class="am-bench-kpi__value">28.2<small>s</small></span>
        <span class="am-bench-kpi__sub">the longest : 31.0 s</span>
    </div>
</div>

They were then told again, each for itself, 1,000 notifications a second for 60 seconds : **all 60,000 arrived**, in 1.33 ms (p50) and 2.45 ms (p99). A client whose subscription had not come back with it would have been told nothing.

## Questions

### How do I scale API Maker WebSockets to N users ?

Add API Maker servers behind a load balancer. Each server holds the clients which reached it (8.5 to 8.8 KB of memory per client), and all of them share one Redis, which carries every notification to the server which holds the client. Count N × 8.5 to 8.8 KB of memory over the servers, and one spare server.

### Should I run one big server or several small ones ?

For the same price they hold about the same number of clients (2,022,026 on 1 × 8 vCPU · 16 GB, 1,915,960 on 2 × 4 vCPU · 8 GB, 1,619,372 on 4 × 2 vCPU · 4 GB) and let in about as many new clients a second. Several servers lose only their share of the clients when one stops (50 % on 2 × 4 vCPU · 8 GB, 25 % on 4 × 2 vCPU · 4 GB) and can be restarted one at a time ; one big server is less to run. Above a few hundred thousand users, several servers.

### Do WebSockets need sticky sessions ?

No. A WebSocket is one long connection : it stays on the server it reached. What is said to it can come from any server, through Redis.

### What limits the number of WebSocket connections ?

Memory : 8.5 to 8.8 KB per client, the kernel and Redis included. The installer sizes the other limits of a server from its memory, so that memory is what ends : the open files of the service and the table of the connections the firewall of Linux tracks, 256 for each MB (with 1,048,576 open files, a server of 16 GB would stop at about a million clients with half of its memory left). Behind a proxy : the ports it reaches one server from (about 64,000 per address) and its own memory for each connection.

### What happens to the clients when a server stops ?

API Maker closes them with the code 1001 (Server is going away). They connect again, to another server when there is one, and subscribe again. Measured on 4 × 2 vCPU · 4 GB : 242,906 clients were all back on the other servers after 38.0 s.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "How do I scale API Maker WebSockets to N users ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Add API Maker servers behind a load balancer. Each server holds the clients which reached it (8.5 to 8.8 KB of memory per client), and all of them share one Redis, which carries every notification to the server which holds the client. Count N × 8.5 to 8.8 KB of memory over the servers, and one spare server."
      }
    },
    {
      "@type": "Question",
      "name": "Should I run one big server or several small ones ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "For the same price they hold about the same number of clients (2,022,026 on 1 × 8 vCPU · 16 GB, 1,915,960 on 2 × 4 vCPU · 8 GB, 1,619,372 on 4 × 2 vCPU · 4 GB) and let in about as many new clients a second. Several servers lose only their share of the clients when one stops (50 % on 2 × 4 vCPU · 8 GB, 25 % on 4 × 2 vCPU · 4 GB) and can be restarted one at a time ; one big server is less to run. Above a few hundred thousand users, several servers."
      }
    },
    {
      "@type": "Question",
      "name": "Do WebSockets need sticky sessions ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "No. A WebSocket is one long connection : it stays on the server it reached. What is said to it can come from any server, through Redis."
      }
    },
    {
      "@type": "Question",
      "name": "What limits the number of WebSocket connections ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Memory : 8.5 to 8.8 KB per client, the kernel and Redis included. The installer sizes the other limits of a server from its memory, so that memory is what ends : the open files of the service and the table of the connections the firewall of Linux tracks, 256 for each MB (with 1,048,576 open files, a server of 16 GB would stop at about a million clients with half of its memory left). Behind a proxy : the ports it reaches one server from (about 64,000 per address) and its own memory for each connection."
      }
    },
    {
      "@type": "Question",
      "name": "What happens to the clients when a server stops ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "API Maker closes them with the code 1001 (Server is going away). They connect again, to another server when there is one, and subscribe again. Measured on 4 × 2 vCPU · 4 GB : 242,906 clients were all back on the other servers after 38.0 s."
      }
    }
  ]
}
</script>
