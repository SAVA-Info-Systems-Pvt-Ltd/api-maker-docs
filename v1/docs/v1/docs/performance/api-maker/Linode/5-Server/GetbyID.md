---
title: GetById on 1 GB Linode
description: 1 GB Linode benchmark:- API Maker’s GetById achieved ~51K requests in 60 s, reading 27.5 MB of data.
keywords: getbyid, linode, benchmark, requests per second, autocannon, Linode, performance, API Maker
---

# Performance Test on API Maker


## [Plan: Linode 1 GB | Region: Mumbai, IN]

⭐ $5 Linode Ubuntu 22.04 LTS, 1GB RAM, 1vCPU, 1TB Bandwidth

- MongoDB 6, Redis are inside server installed using docker.
- Server Location: Mumbai
- Benchmark taken by server location: Mumbai
- Date: 17-Apr-2023


## API Maker Benchmarking of Get By ID API using $5 linode server
```

% autocannon -d 60 -p 15 "http://172.232.67.15/api/schema/admin/mongo/northwind/customers_benchmark/get-by-id/60ae24c8c37cd955cc144162"
Running 60s test @ http://172.232.67.15/api/schema/admin/mongo/northwind/customers_benchmark/get-by-id/60ae24c8c37cd955cc144162
10 connections with 15 pipelining factor

┌─────────┬────────┬────────┬────────┬────────┬───────────┬──────────┬────────┐
│ Stat    │ 2.5%   │ 50%    │ 97.5%  │ 99%    │ Avg       │ Stdev    │ Max    │
├─────────┼────────┼────────┼────────┼────────┼───────────┼──────────┼────────┤
│ Latency │ 162 ms │ 174 ms │ 202 ms │ 312 ms │ 176.89 ms │ 19.41 ms │ 384 ms │
└─────────┴────────┴────────┴────────┴────────┴───────────┴──────────┴────────┘
┌───────────┬────────┬────────┬────────┬────────┬────────┬─────────┬────────┐
│ Stat      │ 1%     │ 2.5%   │ 50%    │ 97.5%  │ Avg    │ Stdev   │ Min    │
├───────────┼────────┼────────┼────────┼────────┼────────┼─────────┼────────┤
│ Req/Sec   │ 650    │ 695    │ 853    │ 900    │ 844.52 │ 47.34   │ 650    │
├───────────┼────────┼────────┼────────┼────────┼────────┼─────────┼────────┤
│ Bytes/Sec │ 353 kB │ 378 kB │ 463 kB │ 489 kB │ 459 kB │ 25.7 kB │ 353 kB │
└───────────┴────────┴────────┴────────┴────────┴────────┴─────────┴────────┘
```

Req/Bytes counts sampled once per second of samples: 60
## 51k requests in 60.04s, 27.5 MB read
