---
title: How do CXL memory latency, NUMA and memory tiering work?
slug: cxl-latency-numa-tiering
topic: Interconnects & networking
level: Senior
description: CXL memory performance explained - added latency compared with local DDR (roughly like a remote NUMA hop), bandwidth per x16 link, how Linux exposes CXL memory as a CPU-less NUMA node, interleaving, hot/cold page tiering (NUMA balancing, DAMON, TPP), and which workloads benefit.
answer: CXL-attached memory is slower than DDR wired directly to the CPU: a load typically takes on the order of 170-250 ns versus roughly 100 ns for local DDR, similar to or a bit worse than reaching another CPU socket's memory. Linux exposes it as a NUMA node with no CPUs. To use it well, systems either interleave pages across DDR and CXL to gain bandwidth, or tier memory - keeping hot pages in local DDR and moving cold pages to CXL - using kernel features such as NUMA balancing, DAMON-based policies or application hints.
field_note:
---

## Rough numbers

| Memory | Typical load latency | Notes |
|---|---|---|
| Local DDR5 | ~90-120 ns | Direct CPU memory channels |
| Remote socket DDR5 | ~150-200 ns | Over the inter-socket link |
| CXL Type 3 (direct attached) | ~170-250 ns | Adds controller and PCIe PHY delay |
| CXL through a switch | Higher | Each switch hop adds latency |

Bandwidth: a PCIe 5.0 x16 CXL link offers up to ~64 GB/s each way, comparable to one or two DDR5 channels.

## How Linux presents it

- A CPU-less NUMA node (`numactl -H` shows it with memory but no CPUs).
- Can be onlined as normal system RAM or used as a DAX device by applications.
- Memory tiers: the kernel ranks nodes as faster (DRAM) or slower (CXL).

## Strategies

| Strategy | How | Good for |
|---|---|---|
| Interleave | Spread pages across DDR and CXL (weighted interleave) | Bandwidth-bound workloads |
| Tiering | Hot pages in DDR, cold pages demoted to CXL, promoted when accessed | Large memory with skewed access (databases, caches, VMs) |
| Explicit placement | `numactl --membind`, `mbind()`, application allocators | Known data structures, e.g. KV caches |

Kernel features include NUMA balancing for promotion/demotion, DAMON for access monitoring, and weighted interleave policies.

## Who benefits

- In-memory databases and caches that need capacity more than latency.
- Virtualisation hosts packing more VMs per server.
- AI inference KV-cache offload and recommender embedding tables.

## Common mistakes

- Treating CXL memory as identical to DRAM and letting latency-sensitive hot data land there.
- Measuring only bandwidth or only latency; workloads differ.
- Ignoring that page migration costs CPU time.

## Follow-up questions

- [What are CXL Type 1, 2 and 3 devices?](/interview/cxl-device-types/)
- [Why do data centers use CXL memory?](/interview/cxl-memory-expansion/)
- [How does NUMA work on multi-chiplet CPUs?](/interview/numa-on-multi-chiplet-cpus/)
