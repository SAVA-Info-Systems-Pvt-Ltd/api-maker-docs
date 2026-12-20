---
title: GetById with Caching (8 GB Linode)
description: Cached GetById on 8 GB Linode — ~442K requests in 60 s, ~286 MB read. Fast and efficient data retrieval.
keywords: getbyid, with, caching, linode, benchmark, requests per second, autocannon, Linode, performance, API Maker
---

# Performance Test on API Maker


## [Plan: Linode 8 GB | Region: Mumbai, IN]

⭐ $48 Linode Ubuntu 22.04 LTS, 8GB RAM, 4vCPU, 5TB Bandwidth

- MongoDB 6, Redis are inside server installed using docker.
- Server Location: Mumbai
- Benchmark taken by server location: Mumbai
- Date: 17-Apr-2023


## API Maker Benchmarking of Get By ID With Caching using $48 linode server
```

% autocannon -d 60 -p 15 "http://172.232.67.15/api/schema/admin/mongo/northwind/customers_benchmark/get-by-id/60ae24c8c37cd955cc144162"
Running 60s test @ http://172.232.67.15/api/schema/admin/mongo/northwind/customers_benchmark/get-by-id/60ae24c8c37cd955cc144162
10 connections with 15 pipelining factor

┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬────────┐
│ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max    │
├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼────────┤
│ Latency │ 18 ms │ 30 ms │ 46 ms │ 50 ms │ 30.16 ms │ 7.08 ms │ 170 ms │
└─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴────────┘
┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬────────┬─────────┐
│ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev  │ Min     │
├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
│ Req/Sec   │ 4403    │ 4583    │ 4903    │ 5163    │ 4892.2  │ 160.67 │ 4403    │
├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
│ Bytes/Sec │ 2.85 MB │ 2.97 MB │ 3.18 MB │ 3.35 MB │ 3.17 MB │ 104 kB │ 2.85 MB │
└───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴────────┴─────────┘
```
Req/Bytes counts sampled once per second of samples: 60
## 294k requests in 60.03s, 190 MB read
