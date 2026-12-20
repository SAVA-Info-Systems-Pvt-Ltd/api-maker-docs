---
title: GetAll By Stream on 4GB Linode
description: Streamed 67K requests in 60s on 4GB Linode (Mumbai) with API Maker—155MB read. Efficient data handling at scale.
keywords: getall, stream, 4gb, linode, benchmark, requests per second, autocannon, Linode, performance, API Maker
---

# Performance Test on API Maker


## [Plan: Linode 4 GB | Region: Mumbai, IN]

⭐ $45 Linode Ubuntu 22.04 LTS, 4GB RAM, 2CPU, 4TB Bandwidth

- MongoDB 6, Redis are inside server installed using docker.
- Server Location: Mumbai
- Benchmark taken by server location: Mumbai
- Date: 17-Apr-2023

## API Maker Benchmarking of GetAll By stream using $45 linode server
```

% autocannon -d 60 -p 15 "http://170.187.237.49/api/schema/admin/mongo/northwind/customers_benchmark/stream"
Running 60s test @ http://170.187.237.49/api/schema/admin/mongo/northwind/customers_benchmark/stream
10 connections with 15 pipelining factor

┌─────────┬────────┬────────┬────────┬────────┬───────────┬──────────┬────────┐
│ Stat    │ 2.5%   │ 50%    │ 97.5%  │ 99%    │ Avg       │ Stdev    │ Max    │
├─────────┼────────┼────────┼────────┼────────┼───────────┼──────────┼────────┤
│ Latency │ 166 ms │ 204 ms │ 271 ms │ 379 ms │ 209.89 ms │ 35.14 ms │ 623 ms │
└─────────┴────────┴────────┴────────┴────────┴───────────┴──────────┴────────┘
┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬────────┬─────────┐
│ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev  │ Min     │
├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
│ Req/Sec   │ 490     │ 598     │ 726     │ 758     │ 711.9   │ 44.64  │ 490     │
├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼────────┼─────────┤
│ Bytes/Sec │ 1.14 MB │ 1.39 MB │ 1.69 MB │ 1.76 MB │ 1.65 MB │ 104 kB │ 1.14 MB │
└───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴────────┴─────────┘
```
Req/Bytes counts sampled once per second of samples: 60
## 43k requests in 60.03s, 99.3 MB read
