---
title: How does CXL extend PCIe?
slug: cxl-vs-pcie
topic: PCIe & DMA
level: Senior
description: Compute Express Link explained for PCIe engineers - CXL.io, CXL.cache and CXL.mem, device types 1, 2 and 3, how CXL runs on the PCIe PHY, memory expansion as a NUMA node, and pooling and switching in CXL 2.0 and 3.x.
answer: CXL runs on the PCIe physical layer (Gen5 for CXL 1.1/2.0, Gen6 for CXL 3.x) and negotiates itself during link training. It adds two protocols on top of PCIe-style CXL.io - CXL.cache, which lets a device coherently cache host memory, and CXL.mem, which lets the host load and store device memory as ordinary memory. That gives coherent accelerators and memory expanders that plain PCIe DMA can't provide.
field_note:
---

## Why PCIe alone isn't enough

PCIe DMA is **not coherent from the device's side**. A device can read and write host memory, but it can't cache it safely, and the CPU can't treat device memory as normal cacheable RAM. Sharing data needs copies, flushes and doorbells. CXL fixes both directions.

## Three protocols

| Protocol | Purpose | Based on |
|---|---|---|
| **CXL.io** | Discovery, config, BARs, interrupts, DMA | PCIe transaction layer, basically unchanged |
| **CXL.cache** | Device caches host memory coherently | New, low-latency |
| **CXL.mem** | Host accesses device-attached memory with loads/stores | New, low-latency |

CXL.io is always present. That's why a CXL device shows up in `lspci` and is enumerated like a PCIe device.

## Device types

| Type | Protocols | Example |
|---|---|---|
| **Type 1** | io + cache | SmartNIC or accelerator without its own memory |
| **Type 2** | io + cache + mem | GPU/accelerator with local memory, shared coherently |
| **Type 3** | io + mem | **Memory expander**: DRAM on a card or E3.S module |

Type 3 is what is shipping in volume: more memory capacity and bandwidth per socket.

## How it sits on PCIe

- Uses the PCIe PHY and connector. During link training, **Flex Bus** negotiation (alternate protocol fields in modified TS1/TS2) decides PCIe or CXL mode.
- CXL 1.1/2.0 run at 32 GT/s using 68-byte flits; CXL 3.x uses 64 GT/s and the PCIe 6.0 256-byte flit.
- CXL.cache and CXL.mem travel in their own flit slots, so they aren't stuck behind bulk CXL.io traffic.

## Memory expansion in Linux

- Firmware or the kernel programs **HDM decoders** to map the device memory into the host physical address space.
- The memory appears as a **CPU-less NUMA node**. Its latency is roughly like a cross-socket access, higher than local DRAM.
- Tools: `cxl list`, `daxctl` (from the ndctl project) to online it as system RAM or keep it as a DAX device.
- Tiering (`numactl`, kernel memory tiering / page demotion) puts hot pages in local DRAM and cold pages on CXL.

## CXL 2.0 and 3.x

- **2.0:** single-level **switching**, **memory pooling** (a pool split between hosts), persistent memory, IDE link encryption.
- **3.x:** multi-level switching, **fabrics**, memory **sharing** between hosts with hardware coherency, and 64 GT/s.

## Common mistakes

- Calling CXL a replacement for PCIe. It is built on PCIe and falls back to PCIe.
- Treating CXL memory like local DRAM. It is slower, and placement matters.
- Thinking CXL.cache lets the host cache device memory. That's CXL.mem; CXL.cache is the device caching **host** memory.

## Follow-up questions

- [What are the three layers of the PCIe stack?](/interview/pcie-protocol-layers/)
- [How does the LTSSM negotiate speed and protocol?](/interview/pcie-ltssm/)
- [dma_map_single vs dma_alloc_coherent](/interview/dma-map-single-vs-dma-alloc-coherent/)
