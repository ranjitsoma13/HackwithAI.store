---
title: What is the Grace Blackwell superchip, and what does NVLink-C2C do?
slug: grace-blackwell-superchip-nvlink-c2c
topic: GPUs & NVIDIA
level: Mid
description: The GB200 Grace Blackwell superchip explained - one Grace CPU and two Blackwell GPUs on a board, NVLink-C2C coherent chip-to-chip links at 900 GB/s, shared address space and unified memory between LPDDR5X and HBM, how it differs from an x86 HGX server, and where the extra CPU memory helps.
answer: A GB200 superchip is a module with one NVIDIA Grace CPU and two Blackwell GPUs. The CPU and GPUs are joined by NVLink-C2C, a cache-coherent chip-to-chip link with 900 GB/s of bandwidth - roughly seven times PCIe 5.0 x16. Because the link is coherent, the CPU's LPDDR5X memory and the GPUs' HBM form one address space: GPUs can read and write CPU memory directly, and software can use unified memory without explicit copies. Two GB200s make a compute tray, and 36 of them build an NVL72 rack.
field_note:
---

## What is on the board

| Part | Detail |
|---|---|
| CPU | 1 Grace (72 Arm Neoverse V2 cores) with up to ~480 GB LPDDR5X |
| GPUs | 2 Blackwell B200-class GPUs with HBM3E each |
| CPU-GPU link | NVLink-C2C, 900 GB/s, coherent |
| GPU-GPU links | NVLink 5 to the rack's NVLink Switch (1.8 TB/s per GPU) |

## NVLink-C2C vs PCIe

| | PCIe 5.0 x16 | NVLink-C2C |
|---|---|---|
| Bandwidth | ~64 GB/s each way | 900 GB/s total |
| Coherence | No (DMA, explicit copies) | Yes, hardware cache coherence |
| Address space | Separate host and device memory | Shared |

## Where the extra CPU memory helps

- Offloading KV cache for long-context inference.
- Storing optimizer states or embeddings that don't fit in HBM.
- Large graphs and recommender tables.
- Data preparation close to the GPUs.

## Versus an x86 HGX server

An HGX B200 server has eight B200 GPUs connected by NVLink, but they reach x86 CPUs over PCIe. GB200 gives tighter CPU-GPU coupling and larger NVLink domains (72 GPUs) at the cost of Arm instead of x86 and a rack-scale, liquid-cooled design.

## Common mistakes

- Thinking GPU access to CPU memory is as fast as HBM; it is much faster than PCIe but far below HBM bandwidth.
- Counting a GB200 as one GPU.

## Follow-up questions

- [Why does NVIDIA make CPUs?](/interview/vera-cpu-and-grace/)
- [NVIDIA B200 vs GB200](/interview/nvidia-b200-vs-gb200/)
- [What is Blackwell Ultra (B300)?](/interview/b300-blackwell-ultra/)
