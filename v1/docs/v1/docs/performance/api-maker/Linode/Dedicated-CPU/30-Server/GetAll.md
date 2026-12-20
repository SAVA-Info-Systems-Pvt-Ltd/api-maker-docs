---
title: GetAll on 4GB Linode
description: API Maker’s GetAll on 4GB Linode — ~88K requests in 60s, ~195MB read. Efficient data retrieval at scale.
keywords: getall, 4gb, linode, benchmark, requests per second, autocannon, Linode, performance, API Maker
---

# Performance Test on API Maker


## [Plan: Linode 4 GB | Region: Mumbai, IN]

⭐ $45 Linode Ubuntu 22.04 LTS, 4GB RAM, 2CPU, 4TB Bandwidth

- MongoDB 6, Redis are inside server installed using docker.
- Server Location: Mumbai
- Benchmark taken by server location: Mumbai
- Date: 17-Apr-2023

## API Maker Benchmarking of GetAll API using $45 linode server
```

% autocannon -d 60 -p 15 "http://170.187.237.49/api/schema/admin/mongo/northwind/customers_benchmark"
Running 60s test @ http://170.187.237.49/api/schema/admin/mongo/northwind/customers_benchmark
10 connections with 15 pipelining factor

┌─────────┬────────┬────────┬────────┬────────┬───────────┬──────────┬────────┐
│ Stat    │ 2.5%   │ 50%    │ 97.5%  │ 99%    │ Avg       │ Stdev    │ Max    │
├─────────┼────────┼────────┼────────┼────────┼───────────┼──────────┼────────┤
│ Latency │ 103 ms │ 152 ms │ 203 ms │ 211 ms │ 150.71 ms │ 34.67 ms │ 546 ms │
└─────────┴────────┴────────┴────────┴────────┴───────────┴──────────┴────────┘
┌───────────┬─────────┬──────┬────────┬─────────┬────────┬─────────┬─────────┐
│ Stat      │ 1%      │ 2.5% │ 50%    │ 97.5%   │ Avg    │ Stdev   │ Min     │
├───────────┼─────────┼──────┼────────┼─────────┼────────┼─────────┼─────────┤
│ Req/Sec   │ 887     │ 900  │ 989    │ 1041    │ 990.84 │ 38.03   │ 887     │
├───────────┼─────────┼──────┼────────┼─────────┼────────┼─────────┼─────────┤
│ Bytes/Sec │ 1.97 MB │ 2 MB │ 2.2 MB │ 2.31 MB │ 2.2 MB │ 84.5 kB │ 1.97 MB │
└───────────┴─────────┴──────┴────────┴─────────┴────────┴─────────┴─────────┘
```
Req/Bytes counts sampled once per second of samples: 60
## 60k requests in 60.04s, 132 MB read
