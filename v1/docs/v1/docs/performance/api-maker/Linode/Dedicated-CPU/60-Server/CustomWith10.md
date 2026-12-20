---
title: Custom API on 8 GB Linode
description: 8 GB Linode benchmark:- API Maker’s custom API handled 36K requests in 60s, transferring ~13.3 MB. Real-world throughput insights.
keywords: custom, api, linode, benchmark, requests per second, autocannon, Linode, performance, API Maker
---

# Performance Test on API Maker


## [Plan: Linode 8 GB | Region: Mumbai, IN]

⭐ $90 Linode Ubuntu 22.04 LTS, 8GB RAM, 4CPU, 5TB Bandwidth

- MongoDB 6, Redis are inside server installed using docker.
- Server Location: Mumbai
- Benchmark taken by server location: Mumbai
- Date: 17-Apr-2023

⭐Custom API

- Type: TCP
- Return data: {"hello": "world"}

## API Maker Benchmarking of Custom API with 10 records using $90 linode server
```

% autocannon -d 60 -p 15 "http://170.187.237.49/api/custom-api/admin/hello-world"
Running 60s test @ http://170.187.237.49/api/custom-api/admin/hello-world
10 connections with 15 pipelining factor

┌─────────┬───────┬────────┬────────┬────────┬───────────┬──────────┬─────────┐
│ Stat    │ 2.5%  │ 50%    │ 97.5%  │ 99%    │ Avg       │ Stdev    │ Max     │
├─────────┼───────┼────────┼────────┼────────┼───────────┼──────────┼─────────┤
│ Latency │ 90 ms │ 234 ms │ 516 ms │ 567 ms │ 249.27 ms │ 113.8 ms │ 1125 ms │
└─────────┴───────┴────────┴────────┴────────┴───────────┴──────────┴─────────┘
┌───────────┬────────┬────────┬────────┬────────┬────────┬─────────┬────────┐
│ Stat      │ 1%     │ 2.5%   │ 50%    │ 97.5%  │ Avg    │ Stdev   │ Min    │
├───────────┼────────┼────────┼────────┼────────┼────────┼─────────┼────────┤
│ Req/Sec   │ 516    │ 557    │ 598    │ 642    │ 598.92 │ 22.01   │ 516    │
├───────────┼────────┼────────┼────────┼────────┼────────┼─────────┼────────┤
│ Bytes/Sec │ 191 kB │ 207 kB │ 222 kB │ 238 kB │ 222 kB │ 8.16 kB │ 191 kB │
└───────────┴────────┴────────┴────────┴────────┴────────┴─────────┴────────┘
```
Req/Bytes counts sampled once per second of samples: 60
## 36k requests in 60.04s, 13.3 MB read
