---
title: Get All by Stream on 8 GB Linode
description: 8 GB Linode (Mumbai) benchmark:- Streamed ~94K requests in 60 s, reading ~210 MB—high-efficiency streaming with API Maker.
keywords: get, all, stream, linode, benchmark, requests per second, autocannon, Linode, performance, API Maker
---

# Performance Test on API Maker


## [Plan: Linode 8 GB | Region: Mumbai, IN]

⭐ $90 Linode Ubuntu 22.04 LTS, 8GB RAM, 4CPU, 5TB Bandwidth

- MongoDB 6, Redis are inside server installed using docker.
- Server Location: Mumbai
- Benchmark taken by server location: Mumbai
- Date: 17-Apr-2023

## API Maker Benchmarking of GetAll By stream using $90 linode server
```

% autocannon -d 60 -p 15 "http://170.187.237.49/api/schema/admin/mongo/northwind/customers_benchmark/stream"
Running 60s test @ http://170.187.237.49/api/schema/admin/mongo/northwind/customers_benchmark/stream
10 connections with 15 pipelining factor

┌─────────┬───────┬───────┬────────┬────────┬─────────┬──────────┬────────┐
│ Stat    │ 2.5%  │ 50%   │ 97.5%  │ 99%    │ Avg     │ Stdev    │ Max    │
├─────────┼───────┼───────┼────────┼────────┼─────────┼──────────┼────────┤
│ Latency │ 69 ms │ 97 ms │ 136 ms │ 153 ms │ 97.9 ms │ 18.75 ms │ 308 ms │
└─────────┴───────┴───────┴────────┴────────┴─────────┴──────────┴────────┘
┌───────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┬─────────┐
│ Stat      │ 1%      │ 2.5%    │ 50%     │ 97.5%   │ Avg     │ Stdev   │ Min     │
├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
│ Req/Sec   │ 1427    │ 1442    │ 1528    │ 1605    │ 1523.47 │ 41.29   │ 1427    │
├───────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┼─────────┤
│ Bytes/Sec │ 3.32 MB │ 3.35 MB │ 3.55 MB │ 3.73 MB │ 3.54 MB │ 95.7 kB │ 3.32 MB │
└───────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┴─────────┘
```
Req/Bytes counts sampled once per second of samples: 60
## 92k requests in 60.04s, 212 MB read
