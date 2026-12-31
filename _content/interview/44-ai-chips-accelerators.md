---
title: What are AI chips? GPU vs TPU vs NPU vs ASIC accelerators explained
slug: ai-chips-accelerators
topic: AI & machine learning
level: Junior
description: AI chips and AI accelerators explained - GPUs, Google TPUs, NPUs in phones and laptops, custom ASICs like AWS Trainium and Meta MTIA, FPGAs, what makes a chip good at AI (matrix units, memory bandwidth, low precision), and how to choose.
answer: An AI accelerator is a chip designed to run neural networks faster or more efficiently than a CPU. GPUs are the flexible general-purpose option and dominate training. TPUs and other ASICs, such as AWS Trainium or Meta MTIA, are custom chips built around large matrix units for a company's own workloads. NPUs are small, low-power accelerators inside phones and laptops for running models locally. All of them rely on the same ideas - dense matrix hardware, low-precision number formats and very high memory bandwidth.
field_note:
---

## The main families

| Type | Examples | Strengths | Trade-offs |
|---|---|---|---|
| **GPU** | NVIDIA H100/B200, AMD Instinct MI300/MI355 | Flexible, huge software ecosystem, great at training | Power hungry, expensive |
| **TPU** | Google TPU v5p, Trillium, Ironwood | Large systolic arrays, tightly linked pods | Mostly available through Google Cloud |
| **Custom ASIC** | AWS Trainium and Inferentia, Meta MTIA, Microsoft Maia | Tuned for one company's models; lower cost per token | Narrow; long design cycle |
| **NPU** | Apple Neural Engine, Qualcomm Hexagon, Intel and AMD laptop NPUs | Very low power on-device inference | Small models only |
| **FPGA** | AMD Versal, Intel Agilex | Reprogrammable, low latency | Harder to program; lower peak throughput |
| **Wafer-scale and dataflow** | Cerebras WSE, Groq LPU, SambaNova | Huge on-chip memory, very fast inference | Niche software and deployment |

## What makes a chip good at AI

1. **Matrix units**: Tensor Cores, systolic arrays or MAC arrays that do thousands of multiply-adds per clock.
2. **Low-precision formats**: FP16, BF16, FP8 and FP4 double throughput at each step down and halve memory traffic.
3. **Memory bandwidth and capacity**: large models are limited by how fast weights move. That is why AI chips use **HBM**.
4. **Scale-out interconnect**: training spans thousands of chips, so NVLink, TPU ICI or Ethernet/InfiniBand fabrics matter as much as the chip.
5. **Software**: compilers and libraries (CUDA, XLA, ROCm, Neuron SDK) decide how much of the peak you actually get.

## Training vs inference chips

- **Training** needs high-precision maths, huge memory and fast chip-to-chip links. GPUs and TPUs dominate.
- **Inference** cares about cost per token, latency and power. This is where custom ASICs and NPUs compete most.

## How to choose

- Research or a fast-changing model mix: GPUs.
- Very large fixed workloads at a hyperscaler: custom ASICs pay off.
- On-device features (transcription, image tools): NPUs.
- Ultra-low latency in a network or trading pipeline: FPGAs.

## Common mistakes

- Comparing chips by peak TOPS alone. Memory bandwidth and software maturity usually decide real performance.
- Mixing up NPUs and TPUs. An NPU is a small on-device block; a TPU is a data center chip.
- Ignoring the interconnect. A fast chip that can't talk to its neighbours is useless for big models.

## Follow-up questions

- [What is the difference between AI training and inference?](/interview/ai-training-vs-inference/)
- [What is HBM, and why do AI chips need HBM4?](/interview/hbm4-memory/)
- [ASIC vs FPGA vs GPU: when do you build a custom chip?](/interview/asic-vs-fpga-vs-gpu/)
