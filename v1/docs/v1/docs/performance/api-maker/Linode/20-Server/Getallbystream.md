---
title: Get All by Stream on 4 GB Linode
description: Performance test on 4 GB Linode:- ~1,112 req/sec, 67K total in 60 s, 155 MB read. Shows API Maker’s real-time streaming efficiency.
keywords: get, all, stream, linode, benchmark, requests per second, autocannon, Linode, performance, API Maker
---

# Performance Test on API Maker


## [Plan: Linode 4 GB | Region: Mumbai, IN]

⭐ $24 Linode Ubuntu 22.04 LTS, 4GB RAM, 2vCPU, 4TB Bandwidth

- MongoDB 6, Redis are inside server installed using docker.
- Server Location: Mumbai
- Benchmark taken by server location: Mumbai
- Date: 17-Apr-2023

## API Maker Benchmarking of GetAll By stream using $24 linode server
```

% autocannon -d 60 -p 15 "http://172.232.67.15/api/schema/admin/mongo/northwind/customers_benchmark/stream"
Running 60s test @ http://172.232.67.15/api/schema/admin/mongo/northwind/customers_benchmark/stream
10 connections with 15 pipelining factor

┌─────────┬───────┬────────┬────────┬────────┬───────────┬──────────┬────────┐
│ Stat    │ 2.5%  │ 50%    │ 97.5%  │ 99%    │ Avg       │ Stdev    │ Max    │
├─────────┼───────┼────────┼────────┼────────┼───────────┼──────────┼────────┤
│ Latency │ 91 ms │ 132 ms │ 194 ms │ 212 ms │ 134.27 ms │ 27.49 ms │ 295 ms │
└─────────┴───────┴────────┴────────┴────────┴───────────┴──────────┴────────┘
┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┐
│ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev   │ Min     │
├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
│ Req/Sec   │ 977     │ 1010    │ 1115    │ 1179    │ 1111.92 │ 40.12   │ 977     │
├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
│ Bytes/Sec │ 2.27 MB │ 2.35 MB │ 2.59 MB │ 2.74 MB │ 2.58 MB │ 93.1 kB │ 2.27 MB │
└───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┘
```
Req/Bytes counts sampled once per second of samples: 60
## 67k requests in 60.04s, 155 MB read
