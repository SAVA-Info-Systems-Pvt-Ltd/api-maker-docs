---
title: Get All on 1 GB Linode
description: API Maker’s Get All on a 1 GB Linode—achieved ~13K requests in 60 seconds with ~5 MB data read.
keywords: get, all, linode, benchmark, requests per second, autocannon, Linode, performance, API Maker
---

# Performance Test on API Maker


## [Plan: Linode 1 GB | Region: Mumbai, IN]

⭐ $5 Linode Ubuntu 22.04 LTS, 1GB RAM, 1vCPU, 1TB Bandwidth

- MongoDB 6, Redis are inside server installed using docker.
- Server Location: Mumbai
- Benchmark taken by server location: Mumbai
- Date: 17-Apr-2023

## API Maker Benchmarking of GetAll API using $5 linode server
```

% autocannon -d 60 -p 15 "http://172.232.67.15/api/schema/admin/mongo/northwind/customers_benchmark"
Running 60s test @ http://172.232.67.15/api/schema/admin/mongo/northwind/customers_benchmark
10 connections with 15 pipelining factor

┌─────────┬────────┬────────┬────────┬────────┬───────────┬──────────┬────────┐
│ Stat    │ 2.5%   │ 50%    │ 97.5%  │ 99%    │ Avg       │ Stdev    │ Max    │
├─────────┼────────┼────────┼────────┼────────┼───────────┼──────────┼────────┤
│ Latency │ 176 ms │ 184 ms │ 243 ms │ 347 ms │ 189.39 ms │ 28.32 ms │ 600 ms │
└─────────┴────────┴────────┴────────┴────────┴───────────┴──────────┴────────┘
┌───────────┬────────┬─────────┬────────┬─────────┬─────────┬────────┬────────┐
│ Stat      │ 1%     │ 2.5%    │ 50%    │ 97.5%   │ Avg     │ Stdev  │ Min    │
├───────────┼────────┼─────────┼────────┼─────────┼─────────┼────────┼────────┤
│ Req/Sec   │ 439    │ 640     │ 809    │ 833     │ 788.89  │ 63     │ 439    │
├───────────┼────────┼─────────┼────────┼─────────┼─────────┼────────┼────────┤
│ Bytes/Sec │ 976 kB │ 1.42 MB │ 1.8 MB │ 1.85 MB │ 1.75 MB │ 140 kB │ 976 kB │
└───────────┴────────┴─────────┴────────┴─────────┴─────────┴────────┴────────┘
```
Req/Bytes counts sampled once per second of samples: 60
## 47k requests in 60.04s, 105 MB read
