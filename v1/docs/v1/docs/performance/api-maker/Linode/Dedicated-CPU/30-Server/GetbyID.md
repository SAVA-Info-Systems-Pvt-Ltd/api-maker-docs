---
title: GetById on 4GB Linode
description: API Maker's GetById on 4GB Linode (2vCPU) — ~66K requests in 60s, 35.8MB read. Efficient data retrieval at scale.
keywords: getbyid, 4gb, linode, benchmark, requests per second, autocannon, Linode, performance, API Maker
---

# Performance Test on API Maker


## [Plan: Linode 4 GB | Region: Mumbai, IN]

⭐ $45 Linode Ubuntu 22.04 LTS, 4GB RAM, 2CPU, 4TB Bandwidth

- MongoDB 6, Redis are inside server installed using docker.
- Server Location: Mumbai
- Benchmark taken by server location: Mumbai
- Date: 17-Apr-2023

## API Maker Benchmarking of Get By ID using $45 linode server
```

% autocannon -d 60 -p 15 "http://170.187.237.49/api/schema/admin/mongo/northwind/customers_benchmark/get-by-id/60ae24c8c37cd955cc144162"
Running 60s test @ http://170.187.237.49/api/schema/admin/mongo/northwind/customers_benchmark/get-by-id/60ae24c8c37cd955cc144162
10 connections with 15 pipelining factor

┌─────────┬────────┬────────┬────────┬────────┬───────────┬──────────┬────────┐
│ Stat    │ 2.5%   │ 50%    │ 97.5%  │ 99%    │ Avg       │ Stdev    │ Max    │
├─────────┼────────┼────────┼────────┼────────┼───────────┼──────────┼────────┤
│ Latency │ 112 ms │ 131 ms │ 195 ms │ 243 ms │ 135.96 ms │ 24.44 ms │ 396 ms │
└─────────┴────────┴────────┴────────┴────────┴───────────┴──────────┴────────┘
┌───────────┬────────┬────────┬────────┬────────┬─────────┬─────────┬────────┐
│ Stat      │ 1%     │ 2.5%   │ 50%    │ 97.5%  │ Avg     │ Stdev   │ Min    │
├───────────┼────────┼────────┼────────┼────────┼─────────┼─────────┼────────┤
│ Req/Sec   │ 741    │ 904    │ 1135   │ 1181   │ 1098.24 │ 88.03   │ 741    │
├───────────┼────────┼────────┼────────┼────────┼─────────┼─────────┼────────┤
│ Bytes/Sec │ 402 kB │ 491 kB │ 616 kB │ 642 kB │ 596 kB  │ 47.8 kB │ 402 kB │
└───────────┴────────┴────────┴────────┴────────┴─────────┴─────────┴────────┘
```
Req/Bytes counts sampled once per second of samples: 60
## 66k requests in 60.03s, 35.8 MB read
