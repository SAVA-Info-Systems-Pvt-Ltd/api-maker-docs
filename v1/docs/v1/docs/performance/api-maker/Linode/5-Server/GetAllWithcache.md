---
title: Cached GetAll on 1 GB Linode
description: GetAll with caching on 1 GB Linode—~94K requests in 60s, ~218 MB data read.
keywords: cached, getall, linode, benchmark, requests per second, autocannon, Linode, performance, API Maker
---

# Performance Test on API Maker


## [Plan: Linode 1 GB | Region: Mumbai, IN]

⭐ $5 Linode Ubuntu 22.04 LTS, 1GB RAM, 1vCPU, 1TB Bandwidth

- MongoDB 6, Redis are inside server installed using docker.
- Server Location: Mumbai
- Benchmark taken by server location: Mumbai
- Date: 17-Apr-2023

## API Maker Benchmarking of Get all with caching API using $5 linode server
```

% autocannon -d 60 -p 15 "http://172.232.67.15/api/schema/admin/mongo/northwind/customers_benchmark"
Running 60s test @ http://172.232.67.15/api/schema/admin/mongo/northwind/customers_benchmark
10 connections with 15 pipelining factor

┌─────────┬───────┬───────┬────────┬────────┬──────────┬─────────┬────────┐
│ Stat    │ 2.5%  │ 50%   │ 97.5%  │ 99%    │ Avg      │ Stdev   │ Max    │
├─────────┼───────┼───────┼────────┼────────┼──────────┼─────────┼────────┤
│ Latency │ 89 ms │ 95 ms │ 106 ms │ 109 ms │ 95.39 ms │ 7.83 ms │ 261 ms │
└─────────┴───────┴───────┴────────┴────────┴──────────┴─────────┴────────┘
┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬────────┬─────────┐
│ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev  │ Min     │
├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
│ Req/Sec   │ 1305    │ 1479    │ 1573    │ 1617    │ 1563.4  │ 48.47  │ 1305    │
├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
│ Bytes/Sec │ 3.04 MB │ 3.44 MB │ 3.66 MB │ 3.77 MB │ 3.64 MB │ 113 kB │ 3.04 MB │
└───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴────────┴─────────┘
```

Req/Bytes counts sampled once per second of samples: 60
## 94k requests in 60.04s, 218 MB read
