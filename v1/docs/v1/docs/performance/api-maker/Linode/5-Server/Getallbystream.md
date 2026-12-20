---
title: Get All by Stream on 1 GB Linode
description: API Maker’s Get All by Stream on a 1 GB Linode—~34K requests in 60 seconds, ~79 MB data served.
keywords: get, all, stream, linode, benchmark, requests per second, autocannon, Linode, performance, API Maker
---

# Performance Test on API Maker


## [Plan: Linode 1 GB | Region: Mumbai, IN]

⭐ $5 Linode Ubuntu 22.04 LTS, 1GB RAM, 1vCPU, 1TB Bandwidth

- MongoDB 6, Redis are inside server installed using docker.
- Server Location: Mumbai
- Benchmark taken by server location: Mumbai
- Date: 17-Apr-2023

## API Maker Benchmarking of GetAll By stream API using $5 linode server
```

% autocannon -d 60 -p 15 "http://172.232.67.15/api/schema/admin/mongo/northwind/customers_benchmark/stream"
Running 60s test @ http://172.232.67.15/api/schema/admin/mongo/northwind/customers_benchmark/stream
10 connections with 15 pipelining factor

┌─────────┬────────┬────────┬────────┬────────┬───────────┬──────────┬────────┐
│ Stat    │ 2.5%   │ 50%    │ 97.5%  │ 99%    │ Avg       │ Stdev    │ Max    │
├─────────┼────────┼────────┼────────┼────────┼───────────┼──────────┼────────┤
│ Latency │ 244 ms │ 260 ms │ 376 ms │ 422 ms │ 264.23 ms │ 28.23 ms │ 459 ms │
└─────────┴────────┴────────┴────────┴────────┴───────────┴──────────┴────────┘
┌───────────┬─────────┬─────────┬─────────┬────────┬─────────┬─────────┬─────────┐
│ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%  │ Avg     │ Stdev   │ Min     │
├───────────┼─────────┼─────────┼─────────┼────────┼─────────┼─────────┼─────────┤
│ Req/Sec   │ 460     │ 480     │ 570     │ 601    │ 565.52  │ 28.48   │ 460     │
├───────────┼─────────┼─────────┼─────────┼────────┼─────────┼─────────┼─────────┤
│ Bytes/Sec │ 1.07 MB │ 1.12 MB │ 1.33 MB │ 1.4 MB │ 1.31 MB │ 66.2 kB │ 1.07 MB │
└───────────┴─────────┴─────────┴─────────┴────────┴─────────┴─────────┴─────────┘
```

Req/Bytes counts sampled once per second of samples: 60
## 34k requests in 60.04s, 78.9 MB read
