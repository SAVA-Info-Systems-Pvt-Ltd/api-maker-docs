---
title: Cached GetAll on 32 GB Linode
description: Cached GetAll on 32 GB Linode — 389K requests in 60 s, 904 MB data served. Lightning-fast API performance.
keywords: cached, getall, linode, benchmark, requests per second, autocannon, Linode, performance, API Maker
---

# Performance Test on API Maker


## [Plan: Linode 32 GB | Region: Mumbai, IN]

⭐ $192 Linode Ubuntu 22.04 LTS, 32GB RAM, 8vCPU, 16TB Bandwidth

- MongoDB 6, Redis are inside server installed using docker.
- Server Location: Mumbai
- Benchmark taken by server location: Mumbai
- Date: 17-Apr-2023


## API Maker Benchmarking of GetAll With caching API with 10 records using $192 linode server
```

% autocannon -d 60 -p 30 "http://170.187.250.147/api/schema/admin/mongo/northwind/customers_benchmark"
Running 60s test @ http://170.187.250.147/api/schema/admin/mongo/northwind/customers_benchmark
10 connections with 30 pipelining factor


┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬───────┐
│ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max   │
├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼───────┤
│ Latency │ 37 ms │ 46 ms │ 56 ms │ 59 ms │ 45.84 ms │ 5.05 ms │ 82 ms │
└─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴───────┘
┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬────────┬─────────┐
│ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev  │ Min     │
├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
│ Req/Sec   │ 5859    │ 5939    │ 6467    │ 7031    │ 6475.34 │ 300.84 │ 5858    │
├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
│ Bytes/Sec │ 13.6 MB │ 13.8 MB │ 15.1 MB │ 16.4 MB │ 15.1 MB │ 700 kB │ 13.6 MB │
└───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴────────┴─────────┘

```
Req/Bytes counts sampled once per second of samples: 60
## 389k requests in 60.05s, 904 MB read
