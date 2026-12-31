---
title: Why does NVIDIA make CPUs? Grace and Vera explained
slug: vera-cpu-and-grace
topic: GPUs & NVIDIA
level: Mid
description: NVIDIA's Arm CPUs explained - Grace (72 Neoverse V2 cores, LPDDR5X) and Vera (88 custom Arm cores), NVLink-C2C coherent links to the GPU, what the CPU does in an AI system (orchestration, data loading, memory extension), superchips like GH200 and GB200, and comparisons with x86 hosts.
answer: In an AI server the CPU runs the operating system, feeds data to the GPUs, launches work and handles networking and storage. NVIDIA builds its own Arm-based CPUs - Grace, and its successor Vera - so it can connect them to its GPUs over NVLink-C2C, a coherent chip-to-chip link much faster than PCIe. That lets the GPU read the CPU's large LPDDR5X memory almost like its own, and lets NVIDIA tune power and design whole superchips (Grace Hopper, Grace Blackwell, Vera Rubin) and racks around them.
field_note:
---

## Grace and Vera

| | Grace | Vera |
|---|---|---|
| Cores | 72 Arm Neoverse V2 | 88 custom NVIDIA Arm cores (176 threads) |
| Memory | LPDDR5X, up to ~480 GB per CPU | LPDDR5X, larger capacity |
| CPU-GPU link | NVLink-C2C, 900 GB/s | NVLink-C2C, 1.8 TB/s |
| Paired with | Hopper (GH200), Blackwell (GB200, GB300) | Rubin (Vera Rubin NVL systems) |

## What the CPU does in an AI node

- Runs Linux, drivers, the container runtime and the training or inference framework.
- Prepares and loads data, tokenises text, decodes images.
- Launches GPU kernels and manages communication.
- Offers extra memory: GPUs can spill KV cache, optimizer state or embeddings into CPU memory over NVLink-C2C.

## Why NVLink-C2C matters

PCIe 5.0 x16 gives about 64 GB/s each way. NVLink-C2C on Grace gives 900 GB/s total and is cache-coherent, so CPU and GPU share one address space and can access each other's memory without explicit copies.

## Versus x86 hosts

Many systems still use x86 CPUs (Intel Xeon, AMD EPYC) with NVIDIA GPUs over PCIe, for example HGX B200 servers. Grace-based systems trade x86 software compatibility for higher CPU-GPU bandwidth and power efficiency. Most AI software runs fine on Arm Linux today.

## Common mistakes

- Thinking the CPU doesn't matter in a GPU server; a slow host can starve GPUs.
- Assuming GB200 is just a GPU; it is a board with one Grace CPU and two Blackwell GPUs.

## Follow-up questions

- [What is the Grace Blackwell superchip and NVLink-C2C?](/interview/grace-blackwell-superchip-nvlink-c2c/)
- [NVIDIA's GPU roadmap](/interview/nvidia-gpu-roadmap/)
- [ARM vs x86](/interview/arm-vs-x86/)
