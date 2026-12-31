---
title: Why do data centers use CXL memory? Expansion, pooling and tiering explained
slug: cxl-memory-expansion
topic: Interconnects & networking
level: Senior
description: Compute Express Link (CXL) technology in the data center - the stranded memory problem, CXL Type 3 memory expanders, pooling and sharing with CXL switches, latency compared with local DRAM, Linux memory tiering, and where CXL 3.x is heading.
answer: CXL lets a server add memory over PCIe-style slots and cables, so capacity and bandwidth are no longer limited by the number of DIMM slots per CPU. CXL Type 3 memory expanders show up to the OS as a CPU-less NUMA node with roughly the latency of a remote socket. CXL 2.0 switches allow pooling - assigning memory from a shared box to different hosts - and CXL 3.x adds true sharing and fabrics. Operating systems treat CXL memory as a slower tier and move cold pages to it.
field_note:
---

## The problem it solves

- CPU core counts grew faster than memory channels, so **bandwidth and capacity per core fell**.
- Servers are sized for peak memory, so on average a large share of DRAM sits unused: **stranded memory**.
- DRAM is often the most expensive part of a server.

CXL attacks all three: add memory without more channels, share it between hosts, and reuse cheaper or older DIMMs behind a CXL controller.

## How it shows up to software

```bash
numactl -H
# node 0: CPUs 0-63, 512 GB    (local DDR5)
# node 2: no CPUs,   256 GB    (CXL memory expander)
cat /sys/bus/cxl/devices/*/size
```

A **Type 3 device** (memory expander) is a CPU-less NUMA node. Applications can use it directly with `numactl`, or the kernel can place pages there automatically.

## Latency and bandwidth

| Memory | Typical load latency |
|---|---|
| Local DDR5 | ~80-110 ns |
| Other socket's DDR5 | ~130-180 ns |
| Direct-attached CXL memory | ~170-250 ns |
| Through a CXL switch | Higher again |

A CXL x16 link at PCIe 5.0 speeds gives about 64 GB/s per direction, roughly one or two extra DDR5 channels.

## Expansion, pooling, sharing

| Mode | CXL version | What it means |
|---|---|---|
| **Expansion** | 1.1 | Memory card attached to one host |
| **Pooling** | 2.0 | A memory box behind a switch; each region is assigned to one host at a time, and can be reassigned |
| **Sharing** | 3.x | The same memory region accessed by several hosts, with coherence |
| **Fabrics** | 3.x | Multi-level switching and many more devices |

## Memory tiering in Linux

- Hot pages stay in local DRAM; cold pages are **demoted** to CXL memory and **promoted** back if they become hot.
- Recent kernels support this automatically (NUMA balancing with tiering, memory tier sysfs interfaces).
- Hypervisors can back VM memory partly with CXL to fit more VMs per server.

## Common mistakes

- Treating CXL memory as just as fast as local DRAM. Latency-sensitive data must stay local.
- Confusing pooling with sharing. Pooling assigns memory to one host at a time.
- Ignoring failure domains: a pooled memory box is a shared point of failure.

## Follow-up questions

- [How does CXL extend PCIe (CXL.io, .cache, .mem)?](/interview/cxl-vs-pcie/)
- [DDR5 vs DDR4: what changed?](/interview/ddr5-vs-ddr4/)
- [PCIe 6.0 vs PCIe 5.0](/interview/pcie-6-vs-pcie-5/)
