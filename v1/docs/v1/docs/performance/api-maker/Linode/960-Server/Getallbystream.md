---
title: GetAll by Stream on 32 GB Linode
description: Stream large datasets with API Maker on 32 GB Linode — 228K requests in 60s, serving 528 MB. High-throughput efficiency.
keywords: getall, stream, linode, benchmark, requests per second, autocannon, Linode, performance, API Maker
---

# Performance Test on API Maker


## [Plan: Linode 32 GB | Region: Mumbai, IN]

⭐ $192 Linode Ubuntu 22.04 LTS, 32GB RAM, 8vCPU, 16TB Bandwidth

- MongoDB 6, Redis are inside server installed using docker.
- Server Location: Mumbai
- Benchmark taken by server location: Mumbai
- Date: 17-Apr-2023


## API Maker Benchmarking of GetAll By stream API with 10 records using $192 linode server
```

% autocannon -d 60 -p 15 "http://170.187.250.147/api/schema/admin/mongo/northwind/customers_benchmark/stream"
Running 60s test @ http://170.187.250.147/api/schema/admin/mongo/northwind/customers_benchmark/stream
10 connections with 15 pipelining factor


┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬────────┐
│ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max    │
├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼────────┤
│ Latency │ 30 ms │ 38 ms │ 52 ms │ 58 ms │ 39.04 ms │ 6.14 ms │ 136 ms │
└─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴────────┘
┌───────────┬────────┬─────────┬─────────┬─────────┬─────────┬────────┬─────────┐
│ Stat      │ 1%     │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev  │ Min     │
├───────────┼────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
│ Req/Sec   │ 3617   │ 3625    │ 3785    │ 4071    │ 3793.39 │ 107.68 │ 3617    │
├───────────┼────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
│ Bytes/Sec │ 8.4 MB │ 8.41 MB │ 8.78 MB │ 9.45 MB │ 8.8 MB  │ 250 kB │ 8.39 MB │
└───────────┴────────┴─────────┴─────────┴─────────┴─────────┴────────┴─────────┘

```
Req/Bytes counts sampled once per second of samples: 60
## 228k requests in 60.03s, 528 MB read
