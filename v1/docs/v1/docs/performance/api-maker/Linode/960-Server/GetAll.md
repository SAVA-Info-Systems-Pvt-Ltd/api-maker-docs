---
title: GetAll on 32 GB Linode
description: Linode (32 GB RAM, 8 vCPU) GetAll test handled ~272K requests in 60 s, reading ~604 MB—showcasing API Maker’s extreme high throughput.
keywords: getall, linode, benchmark, requests per second, autocannon, Linode, performance, API Maker
---

# Performance Test on API Maker


## [Plan: Linode 32 GB | Region: Mumbai, IN]

⭐ $192 Linode Ubuntu 22.04 LTS, 32GB RAM, 8vCPU, 16TB Bandwidth

- MongoDB 6, Redis are inside server installed using docker.
- Server Location: Mumbai
- Benchmark taken by server location: Mumbai
- Date: 17-Apr-2023


## API Maker Benchmarking of GetAll API using $192 linode server
```

% autocannon -d 60 -p 15 "http://170.187.250.147/api/schema/admin/mongo/northwind/customers_benchmark"
Running 60s test @ http://170.187.250.147/api/schema/admin/mongo/northwind/customers_benchmark
10 connections with 15 pipelining factor

┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬────────┐
│ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max    │
├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼────────┤
│ Latency │ 24 ms │ 32 ms │ 45 ms │ 51 ms │ 32.61 ms │ 5.64 ms │ 177 ms │
└─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴────────┘
┌───────────┬────────┬─────────┬─────────┬─────────┬─────────┬────────┬─────────┐
│ Stat      │ 1%     │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev  │ Min     │
├───────────┼────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
│ Req/Sec   │ 3911   │ 4009    │ 4559    │ 4839    │ 4529.87 │ 189.14 │ 3911    │
├───────────┼────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
│ Bytes/Sec │ 8.7 MB │ 8.91 MB │ 10.1 MB │ 10.8 MB │ 10.1 MB │ 420 kB │ 8.69 MB │
└───────────┴────────┴─────────┴─────────┴─────────┴─────────┴────────┴─────────┘


```
Req/Bytes counts sampled once per second of samples: 60
## 272k requests in 60.04s, 604 MB read
