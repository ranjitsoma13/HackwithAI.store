---
title: What are CXL Type 1, Type 2 and Type 3 devices?
slug: cxl-device-types
topic: Interconnects & networking
level: Mid
description: CXL device types explained - the three protocols (CXL.io, CXL.cache, CXL.mem), Type 1 accelerators with caches, Type 2 accelerators with their own memory, Type 3 memory expanders, which protocols each uses, real examples, and how CXL versions 1.1, 2.0, 3.x add switching, pooling and sharing.
answer: CXL runs three protocols over the PCIe physical layer. CXL.io is essentially PCIe for discovery and configuration; CXL.cache lets a device coherently cache host memory; CXL.mem lets the host access memory attached to the device with ordinary loads and stores. Device types are defined by which protocols they use. Type 1 devices (like smart NICs) use CXL.io and CXL.cache. Type 2 devices (accelerators with their own memory) use all three. Type 3 devices (memory expanders) use CXL.io and CXL.mem, and they are by far the most common CXL products today.
field_note:
---

## The protocols

| Protocol | Direction | Purpose |
|---|---|---|
| CXL.io | Both | PCIe-style enumeration, config space, DMA, interrupts |
| CXL.cache | Device → host memory | Device caches host memory coherently |
| CXL.mem | Host → device memory | Host reads and writes device-attached memory with load/store |

## Device types

| Type | Protocols | Example | Use |
|---|---|---|---|
| Type 1 | CXL.io + CXL.cache | Smart NICs, accelerators without local memory | Coherent access to host data structures |
| Type 2 | CXL.io + CXL.cache + CXL.mem | GPUs, FPGAs, AI accelerators with HBM/DDR | Shared, coherent memory between host and accelerator |
| Type 3 | CXL.io + CXL.mem | Memory expansion cards and E3.S modules | Add capacity and bandwidth to a server |

## How versions extend it

| Version | Adds |
|---|---|
| CXL 1.1 | Direct-attached devices, one host |
| CXL 2.0 | Switching, memory pooling across hosts, persistent memory, IDE security |
| CXL 3.x | PCIe 6.0 speeds, multi-level switching, fabrics, true memory sharing between hosts |
| CXL 4.0 | PCIe 7.0 speeds |

## In Linux

Type 3 memory typically appears as a CPU-less NUMA node. The kernel's CXL subsystem (`cxl` tools, regions, DAX) configures it, and tiering policies decide which pages live there.

## Common mistakes

- Thinking every CXL device does coherent caching; Type 3 memory expanders don't use CXL.cache.
- Assuming CXL is a separate cable or slot; it uses PCIe 5.0+ physical links and often PCIe slots.

## Follow-up questions

- [Why do data centers use CXL memory?](/interview/cxl-memory-expansion/)
- [How do CXL latency, NUMA and memory tiering work?](/interview/cxl-latency-numa-tiering/)
- [CXL vs PCIe](/interview/cxl-vs-pcie/)
