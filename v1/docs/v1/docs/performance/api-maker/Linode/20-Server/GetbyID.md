---
title: GetById on 4 GB Linode
description: API Maker’s GetById on 4 GB Linode (2 vCPU) — ~94K requests in 60 s, ~51 MB read. Real-world performance metrics.
keywords: getbyid, linode, benchmark, requests per second, autocannon, Linode, performance, API Maker
---

# Performance Test on API Maker


## [Plan: Linode 4 GB | Region: Mumbai, IN]

⭐ $24 Linode Ubuntu 22.04 LTS, 4GB RAM, 2vCPU, 4TB Bandwidth

- MongoDB 6, Redis are inside server installed using docker.
- Server Location: Mumbai
- Benchmark taken by server location: Mumbai
- Date: 17-Apr-2023

## API Maker Benchmarking of Get By ID using $24 linode server
```

% autocannon -d 60 -p 15 "http://172.232.67.15/api/schema/admin/mongo/northwind/customers_benchmark/get-by-id/60ae24c8c37cd955cc144162"
Running 60s test @ http://172.232.67.15/api/schema/admin/mongo/northwind/customers_benchmark/get-by-id/60ae24c8c37cd955cc144162
10 connections with 15 pipelining factor

┌─────────┬───────┬───────┬────────┬────────┬──────────┬──────────┬────────┐
│ Stat    │ 2.5%  │ 50%   │ 97.5%  │ 99%    │ Avg      │ Stdev    │ Max    │
├─────────┼───────┼───────┼────────┼────────┼──────────┼──────────┼────────┤
│ Latency │ 70 ms │ 93 ms │ 129 ms │ 139 ms │ 95.14 ms │ 17.08 ms │ 266 ms │
└─────────┴───────┴───────┴────────┴────────┴──────────┴──────────┴────────┘
┌───────────┬────────┬────────┬────────┬────────┬─────────┬─────────┬────────┐
│ Stat      │ 1%     │ 2.5%   │ 50%    │ 97.5%  │ Avg     │ Stdev   │ Min    │
├───────────┼────────┼────────┼────────┼────────┼─────────┼─────────┼────────┤
│ Req/Sec   │ 1402   │ 1413   │ 1580   │ 1667   │ 1567.49 │ 66.98   │ 1402   │
├───────────┼────────┼────────┼────────┼────────┼─────────┼─────────┼────────┤
│ Bytes/Sec │ 761 kB │ 767 kB │ 858 kB │ 905 kB │ 851 kB  │ 36.4 kB │ 761 kB │
└───────────┴────────┴────────┴────────┴────────┴─────────┴─────────┴────────┘
```
Req/Bytes counts sampled once per second of samples: 60
## 94k requests in 60.04s, 51.1 MB read
