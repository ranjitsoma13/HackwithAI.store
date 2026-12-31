---
title: How is an NVIDIA GPU organised? SMs, CUDA cores, Tensor Cores and memory explained
slug: nvidia-gpu-architecture
topic: GPUs & NVIDIA
level: Junior
description: NVIDIA GPU architecture explained - streaming multiprocessors, CUDA cores, Tensor Cores, RT cores, warps and SIMT, the memory hierarchy from registers to HBM, and how the architecture generations (Ampere, Hopper, Blackwell, Rubin) fit together.
answer: An NVIDIA GPU is an array of Streaming Multiprocessors (SMs). Each SM holds CUDA cores for general arithmetic, Tensor Cores for matrix maths, a large register file, shared memory and schedulers that run threads in groups of 32 called warps. The SMs share an L2 cache and a very wide memory interface - GDDR on gaming cards, HBM on data center parts. Performance comes from keeping tens of thousands of threads in flight so memory latency is hidden.
field_note:
---

## The building blocks

| Block | What it does |
|---|---|
| **GPC** (Graphics Processing Cluster) | Group of SMs with shared front-end hardware |
| **SM** (Streaming Multiprocessor) | The basic compute unit; a big GPU has around 100 to 190 of them |
| **CUDA core** | Executes one FP32 or INT32 operation per clock for one thread |
| **Tensor Core** | Does a small matrix multiply-accumulate per instruction; where AI performance comes from |
| **RT core** | Ray-triangle and bounding-box intersection tests for ray tracing (gaming and pro cards) |
| **L2 cache** | Shared by all SMs; tens of MB on recent chips |
| **Memory controllers** | GDDR6/GDDR7 on GeForce, HBM on data center GPUs |

## How threads run: SIMT and warps

- You launch a **kernel** with thousands or millions of threads, grouped into **blocks**.
- Each block runs on one SM. The SM splits it into **warps of 32 threads** that execute the same instruction together (Single Instruction, Multiple Threads).
- If threads in a warp take different branches, the paths run one after the other (**warp divergence**).
- An SM keeps many warps resident and switches between them every clock. While one warp waits for memory, another computes. That is how GPUs hide latency instead of using big caches like a CPU.

## Memory hierarchy (fastest to slowest)

1. **Registers**: private per thread; the largest on-chip storage.
2. **Shared memory / L1**: per SM, programmer-managed, shared by a block.
3. **L2 cache**: shared by the whole GPU.
4. **Device memory** (HBM or GDDR): terabytes per second, but hundreds of cycles away.
5. **Host memory** over PCIe or NVLink-C2C: far slower; avoid in the hot loop.

## Architecture generations

| Architecture | Main products | Notable addition |
|---|---|---|
| Ampere (2020) | A100, RTX 30 | TF32, sparsity |
| Hopper (2022) | H100, H200 | Transformer Engine, FP8 |
| Ada Lovelace (2022) | RTX 40 | DLSS 3 frame generation |
| Blackwell (2024-25) | B200, GB200, RTX 50 | Two-die GPU, FP4, NVLink 5 |
| Rubin (2026) | Vera Rubin NVL72 | HBM4, NVLink 6 |

## Common mistakes

- Comparing CUDA core counts across generations. Clocks, Tensor Core throughput and memory bandwidth matter more.
- Thinking more threads is always better. Register use per thread limits how many warps fit on an SM (occupancy).
- Ignoring memory bandwidth. Most AI inference is limited by how fast weights stream from HBM, not by arithmetic.

## Follow-up questions

- [How does the CUDA programming model map onto this hardware?](/interview/cuda-programming-model/)
- [What is new in the Blackwell architecture?](/interview/nvidia-blackwell-architecture/)
- [What is the difference between a GPU and a CPU?](/interview/gpu-vs-cpu/)
