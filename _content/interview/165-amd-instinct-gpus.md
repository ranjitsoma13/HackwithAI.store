---
title: What are AMD Instinct GPUs, and how do they compare with NVIDIA?
slug: amd-instinct-gpus
topic: GPUs & NVIDIA
level: Mid
description: AMD Instinct accelerators explained - MI300X, MI325X, MI350 series and the announced MI400 with the Helios rack, CDNA architecture, chiplet design with stacked compute dies, large HBM capacity, ROCm software, Infinity Fabric scale-up, where they win (memory-heavy inference) and where NVIDIA still leads.
answer: AMD Instinct is AMD's data center GPU line for AI and HPC. The MI300X (2023) combined chiplet compute dies stacked on I/O dies with 192 GB of HBM3, more memory than NVIDIA's H100, which made it attractive for large-model inference. The MI325X raised memory to 256 GB, the MI350 series (2025, CDNA 4) added FP4/FP6 and 288 GB of HBM3E, and the MI400 series with HBM4 and AMD's Helios rack-scale system is announced for 2026. AMD's main challenge is software: ROCm has improved quickly, but NVIDIA's CUDA ecosystem and rack-scale NVLink systems remain ahead.
field_note:
---

## The line-up

| Model | Year | Memory | Bandwidth | Notes |
|---|---|---|---|---|
| MI300X | 2023 | 192 GB HBM3 | ~5.3 TB/s | CDNA 3, 8 compute dies on 4 I/O dies |
| MI300A | 2023 | 128 GB HBM3 | ~5.3 TB/s | APU: CPU and GPU dies together; powers El Capitan |
| MI325X | 2024 | 256 GB HBM3E | ~6 TB/s | Memory upgrade |
| MI350X / MI355X | 2025 | 288 GB HBM3E | ~8 TB/s | CDNA 4, FP4/FP6 support |
| MI400 series | Announced for 2026 | HBM4 (larger) | Much higher | With the Helios rack |

## Design

- **Chiplets**: compute dies (XCDs) stacked on I/O dies with Infinity Cache, connected by Infinity Fabric.
- **Scale-up**: eight GPUs per server over Infinity Fabric links; rack-scale designs and UALink planned for larger domains.
- **Scale-out**: standard Ethernet or InfiniBand NICs, with AMD Pensando NICs in its own designs.

## Strengths

- Large HBM capacity per GPU: fewer GPUs needed to hold big models and KV caches.
- Competitive price/performance for inference.
- Strong FP64 for HPC (MI300A in El Capitan, MI250X in Frontier).

## Challenges

- Software maturity: some kernels, libraries and tools arrive later than on CUDA.
- Smaller scale-up domain than NVIDIA's NVL72 in current generations.
- Fewer engineers with ROCm experience.

## Who uses them

Major clouds and AI labs run Instinct GPUs for inference and some training, often for specific models after joint optimisation work.

## Common mistakes

- Comparing only peak FLOPS; software efficiency decides real performance.
- Assuming CUDA code runs unchanged; it needs HIP porting or framework support.

## Follow-up questions

- [CUDA vs ROCm vs OpenCL](/interview/opencl-vs-cuda-vs-rocm/)
- [What is chiplet architecture?](/interview/chiplet-architecture/)
- [How do you choose the best GPU for AI?](/interview/best-gpu-for-ai/)
