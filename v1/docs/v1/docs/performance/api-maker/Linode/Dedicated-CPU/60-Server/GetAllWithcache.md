---
title: Cached GetAll on 8 GB Linode
description: 8 GB Linode (Mumbai) benchmark:- Cached Get All served ~960K requests in 60s, with ~5 GB data handled. Unmatched speed and efficiency.
keywords: cached, getall, linode, benchmark, requests per second, autocannon, Linode, performance, API Maker
---

# Performance Test on API Maker


## [Plan: Linode 8 GB | Region: Mumbai, IN]

⭐ $90 Linode Ubuntu 22.04 LTS, 8GB RAM, 4CPU, 5TB Bandwidth

- MongoDB 6, Redis are inside server installed using docker.
- Server Location: Mumbai
- Benchmark taken by server location: Mumbai
- Date: 17-Apr-2023

## API Maker Benchmarking of GetAll with caching using $90 linode server
```

% autocannon -d 60 -p 15 "http://170.187.237.49/api/schema/admin/mongo/northwind/customers_benchmark"
Running 60s test @ http://170.187.237.49/api/schema/admin/mongo/northwind/customers_benchmark
10 connections with 15 pipelining factor

┌─────────┬───────┬───────┬───────┬───────┬──────────┬─────────┬────────┐
│ Stat    │ 2.5%  │ 50%   │ 97.5% │ 99%   │ Avg      │ Stdev   │ Max    │
├─────────┼───────┼───────┼───────┼───────┼──────────┼─────────┼────────┤
│ Latency │ 28 ms │ 39 ms │ 55 ms │ 59 ms │ 39.61 ms │ 7.05 ms │ 158 ms │
└─────────┴───────┴───────┴───────┴───────┴──────────┴─────────┴────────┘
┌───────────┬─────────┬─────────┬─────────┬─────────┬────────┬────────┬─────────┐
│ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg    │ Stdev  │ Min     │
├───────────┼─────────┼─────────┼─────────┼─────────┼────────┼────────┼─────────┤
│ Req/Sec   │ 3535    │ 3571    │ 3741    │ 3997    │ 3739.4 │ 94.23  │ 3535    │
├───────────┼─────────┼─────────┼─────────┼─────────┼────────┼────────┼─────────┤
│ Bytes/Sec │ 8.23 MB │ 8.31 MB │ 8.72 MB │ 9.31 MB │ 8.7 MB │ 219 kB │ 8.23 MB │
└───────────┴─────────┴─────────┴─────────┴─────────┴────────┴────────┴─────────┘
```
Req/Bytes counts sampled once per second of samples: 60
## 224k requests in 60.03s, 522 MB read
