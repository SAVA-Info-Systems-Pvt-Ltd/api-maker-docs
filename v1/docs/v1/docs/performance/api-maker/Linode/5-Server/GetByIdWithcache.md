---
title: GetById with Caching on 1 GB Linode
description: GetById with caching on 1 GB Linode—~90K requests in 60 s, 58.1 MB read, supercharging read speed and efficiency.
keywords: getbyid, with, caching, linode, benchmark, requests per second, autocannon, Linode, performance, API Maker
---

# Performance Test on API Maker


## [Plan: Linode 1 GB | Region: Mumbai, IN]

⭐ $5 Linode Ubuntu 22.04 LTS, 1GB RAM, 1vCPU, 1TB Bandwidth

- MongoDB 6, Redis are inside server installed using docker.
- Server Location: Mumbai
- Benchmark taken by server location: Mumbai
- Date: 17-Apr-2023


## API Maker Benchmarking of Get by ID with caching API using $5 linode server
```

% autocannon -d 60 -p 15 "http://172.232.67.15/api/schema/admin/mongo/northwind/customers_benchmark/get-by-id/60ae24c8c37cd955cc144162"
Running 60s test @ http://172.232.67.15/api/schema/admin/mongo/northwind/customers_benchmark/get-by-id/60ae24c8c37cd955cc144162
10 connections with 15 pipelining factor

┌─────────┬───────┬───────┬────────┬────────┬──────────┬─────────┬────────┐
│ Stat    │ 2.5%  │ 50%   │ 97.5%  │ 99%    │ Avg      │ Stdev   │ Max    │
├─────────┼───────┼───────┼────────┼────────┼──────────┼─────────┼────────┤
│ Latency │ 91 ms │ 99 ms │ 110 ms │ 115 ms │ 99.83 ms │ 8.76 ms │ 285 ms │
└─────────┴───────┴───────┴────────┴────────┴──────────┴─────────┴────────┘
┌───────────┬────────┬────────┬────────┬─────────┬─────────┬─────────┬────────┐
│ Stat      │ 1%     │ 2.5%   │ 50%    │ 97.5%   │ Avg     │ Stdev   │ Min    │
├───────────┼────────┼────────┼────────┼─────────┼─────────┼─────────┼────────┤
│ Req/Sec   │ 1203   │ 1371   │ 1499   │ 1582    │ 1494.14 │ 57.72   │ 1203   │
├───────────┼────────┼────────┼────────┼─────────┼─────────┼─────────┼────────┤
│ Bytes/Sec │ 780 kB │ 889 kB │ 972 kB │ 1.03 MB │ 968 kB  │ 37.4 kB │ 780 kB │
└───────────┴────────┴────────┴────────┴─────────┴─────────┴─────────┴────────┘
```

Req/Bytes counts sampled once per second of samples: 60
## 90k requests in 60.03s, 58.1 MB read
