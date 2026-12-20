---
title: API Maker Cached GetAll
description: Optimize your API performance with cached GetAll endpoints on Linode Dedicated-CPU.
keywords: api, maker, cached, getall, benchmark, requests per second, autocannon, Linode, performance, API Maker
---

# Performance Test on API Maker


## [Plan: Linode 4 GB | Region: Mumbai, IN]

⭐ $45 Linode Ubuntu 22.04 LTS, 4GB RAM, 2CPU, 4TB Bandwidth

- MongoDB 6, Redis are inside server installed using docker.
- Server Location: Mumbai
- Benchmark taken by server location: Mumbai
- Date: 17-Apr-2023

## API Maker Benchmarking of GetAll with caching using $45 linode server
```

% autocannon -d 60 -p 15 "http://170.187.237.49/api/schema/admin/mongo/northwind/customers_benchmark"
Running 60s test @ http://170.187.237.49/api/schema/admin/mongo/northwind/customers_benchmark
10 connections with 15 pipelining factor

┌─────────┬───────┬───────┬────────┬────────┬──────────┬──────────┬────────┐
│ Stat    │ 2.5%  │ 50%   │ 97.5%  │ 99%    │ Avg      │ Stdev    │ Max    │
├─────────┼───────┼───────┼────────┼────────┼──────────┼──────────┼────────┤
│ Latency │ 43 ms │ 70 ms │ 107 ms │ 113 ms │ 71.59 ms │ 17.23 ms │ 158 ms │
└─────────┴───────┴───────┴────────┴────────┴──────────┴──────────┴────────┘
┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬────────┬─────────┐
│ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev  │ Min     │
├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
│ Req/Sec   │ 1850    │ 1904    │ 2113    │ 2173    │ 2079.79 │ 83.8   │ 1850    │
├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
│ Bytes/Sec │ 4.31 MB │ 4.44 MB │ 4.92 MB │ 5.06 MB │ 4.84 MB │ 195 kB │ 4.31 MB │
└───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴────────┴─────────┘
```
Req/Bytes counts sampled once per second of samples: 60
## 125k requests in 60.03s, 290 MB read
