---
title: GetById on 32GB Linode
description: API Maker GetById on 32GB Linode — ~296K requests in 60s, 160MB read. High-performance data retrieval.
keywords: getbyid, 32gb, linode, benchmark, requests per second, autocannon, Linode, performance, API Maker
---

# Performance Test on API Maker


## [Plan: Linode 32 GB | Region: Mumbai, IN]

⭐ $192 Linode Ubuntu 22.04 LTS, 32GB RAM, 8vCPU, 16TB Bandwidth

- MongoDB 6, Redis are inside server installed using docker.
- Server Location: Mumbai
- Benchmark taken by server location: Mumbai
- Date: 17-Apr-2023


## API Maker Benchmarking of Get By ID API with 10 records using $1,152 linode server
```

% autocannon -d 60 -p 15 "http://170.187.250.147/api/schema/admin/mongo/northwind/customers_benchmark/get-by-id/60ae24c8c37cd955cc144162"
Running 60s test @ http://170.187.250.147/api/schema/admin/mongo/northwind/customers_benchmark/get-by-id/60ae24c8c37cd955cc144162
10 connections with 15 pipelining factor

┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬────────┐
│ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max    │
├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼────────┤
│ Latency │ 22 ms │ 29 ms │ 41 ms │ 47 ms │ 29.95 ms │ 5.01 ms │ 109 ms │
└─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴────────┘
┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┐
│ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev   │ Min     │
├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
│ Req/Sec   │ 4579    │ 4591    │ 4907    │ 5259    │ 4925.27 │ 169.27  │ 4578    │
├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
│ Bytes/Sec │ 2.49 MB │ 2.49 MB │ 2.67 MB │ 2.86 MB │ 2.67 MB │ 91.9 kB │ 2.49 MB │
└───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┘

```
Req/Bytes counts sampled once per second of samples: 60
## 296k requests in 60.03s, 160 MB read
