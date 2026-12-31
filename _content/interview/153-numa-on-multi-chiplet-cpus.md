---
title: How does NUMA work on multi-chiplet and multi-socket CPUs?
slug: numa-on-multi-chiplet-cpus
topic: Computer hardware
level: Senior
description: NUMA explained for modern CPUs - non-uniform memory access across sockets and chiplets, local vs remote memory latency, NPS (nodes per socket) and SNC (sub-NUMA clustering) BIOS modes, L3 cache domains on CCDs, Linux tools (numactl, lscpu, numastat), first-touch allocation, and tuning for databases, VMs and AI data loading.
answer: In a NUMA system, memory is attached to specific parts of the CPU, so access time depends on where the memory is relative to the core. In a dual-socket server, memory on the other socket is slower to reach. Inside one modern chiplet CPU, cores on one die are closer to some memory controllers than others, and each core chiplet has its own L3 cache. BIOS settings such as AMD NPS or Intel SNC expose these as multiple NUMA nodes so the OS can keep threads near their memory, which matters for latency-sensitive and memory-bound software.
field_note:
---

## Where non-uniformity comes from

| Level | Effect |
|---|---|
| Socket | Remote memory over the inter-socket link (Infinity Fabric, UPI) adds latency and has limited bandwidth |
| Chiplet / die region | Cores farther from a memory controller see slightly higher latency |
| L3 cache domain | Each AMD CCD has its own L3; threads sharing data across CCDs miss in their local L3 |
| CXL memory | Appears as a separate, slower node |

## BIOS modes

- **AMD EPYC NPS1/NPS2/NPS4**: present each socket as 1, 2 or 4 NUMA nodes.
- **Intel SNC2/SNC3/SNC4**: sub-NUMA clustering splits a socket into domains.
- **L3 as NUMA** options on some AMD platforms expose each CCD as a node.

More nodes give lower local latency if software is NUMA-aware; fewer nodes are simpler and interleave bandwidth.

## Linux tools

```bash
lscpu | grep -i numa          # nodes and CPUs
numactl -H                    # memory per node, distance table
numactl --cpunodebind=0 --membind=0 ./app
numastat -p <pid>             # where a process's memory lives
```

Linux allocates memory on the node where a page is first touched (first-touch). Automatic NUMA balancing migrates pages toward the threads that use them.

## Tuning tips

- Pin threads and their memory to the same node (databases, DPDK, latency-critical services).
- Size VMs to fit within one node.
- For GPU servers, run each GPU's data loader on CPU cores and memory attached to the same socket as that GPU's PCIe root.
- Initialise large arrays in parallel so pages land near the threads that use them.

## Common mistakes

- Allocating all memory from one thread at start-up, putting it on one node.
- Ignoring PCIe locality: a NIC on socket 0 serving threads on socket 1.

## Follow-up questions

- [How do CXL latency, NUMA and memory tiering work?](/interview/cxl-latency-numa-tiering/)
- [What is cache coherence?](/interview/cpu-cache-coherence/)
- [Workstation vs desktop CPU](/interview/workstation-vs-desktop-cpu/)
