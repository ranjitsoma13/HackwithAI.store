---
title: What is the GPU memory hierarchy? Registers, shared memory, L1, L2 and HBM explained
slug: gpu-memory-hierarchy
topic: GPUs & NVIDIA
level: Mid
description: The GPU memory hierarchy explained - registers, shared memory and L1, L2 cache, HBM or GDDR global memory, constant and texture paths, typical sizes and bandwidths on modern NVIDIA GPUs, why most kernels are memory-bound, and how to use each level well.
answer: A GPU has several layers of memory that trade size for speed. Each thread has private registers (fastest). Threads in a block share a small, programmer-managed shared memory that sits with the L1 cache inside each SM. All SMs share a larger L2 cache. Behind that sits global memory - HBM on data center GPUs, GDDR on gaming cards - which holds tens to hundreds of gigabytes but is far slower per access. Fast kernels keep data in registers and shared memory and read global memory in large, contiguous chunks.
field_note:
---

## The levels

| Level | Scope | Typical size (recent data center GPU) | Notes |
|---|---|---|---|
| Registers | One thread | 64K 32-bit registers per SM (256 KB) | Fastest; too many per thread lowers occupancy |
| Shared memory / L1 | One thread block, inside one SM | ~228-256 KB per SM, split between shared and L1 | Programmer-managed scratchpad; ~cycles-level latency |
| L2 cache | Whole GPU | ~50 MB (H100) to over 100 MB on newer parts | Shared by all SMs; also absorbs atomics |
| Global memory (HBM) | Whole GPU, visible to host | 80-288 GB | Terabytes per second, but hundreds of cycles of latency |
| Host memory | CPU side | System RAM | Reached over PCIe or NVLink-C2C; much slower |

## Why it matters

Modern GPUs can do far more arithmetic per second than their memory can feed. An H100 has roughly 1,000 dense BF16 TFLOPS but about 3.35 TB/s of HBM bandwidth, so a kernel needs hundreds of operations per byte loaded to be compute-bound. Most kernels - element-wise ops, normalisation, attention without tiling, LLM decoding - are **memory-bound**.

## Using each level well

- **Registers**: keep loop variables and accumulators here. Watch for "spills" to local memory (which actually lives in global memory).
- **Shared memory**: load a tile of data once from global memory, then let all threads in the block reuse it (the basis of fast matrix multiply and FlashAttention). Avoid bank conflicts: 32 banks, so threads in a warp should hit different banks.
- **L2**: keep working sets that several blocks reuse small enough to stay resident; newer GPUs let you set persistence hints.
- **Global memory**: coalesce accesses - consecutive threads should read consecutive addresses so one warp's request becomes a few large transactions.

## Common mistakes

- Optimising arithmetic when the kernel is limited by memory bandwidth.
- Using shared memory without `__syncthreads()` between writing and reading a tile.
- Strided or random global memory access patterns that waste most of each transaction.

## Follow-up questions

- [How is an NVIDIA GPU organised?](/interview/nvidia-gpu-architecture/)
- [What is memory coalescing in CUDA?](/interview/cuda-memory-coalescing/)
- [What is warp divergence, and what is occupancy?](/interview/warp-divergence-and-occupancy/)
