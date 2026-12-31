---
title: What is GPU computing (GPGPU), and what is it used for?
slug: gpu-computing
topic: GPUs & NVIDIA
level: Junior
description: GPU computing explained - using graphics processors for general-purpose parallel work, which problems fit (data parallel, high arithmetic intensity), uses in AI, scientific simulation, finance, video and data analytics, programming options, and the limits of offloading to a GPU.
answer: GPU computing means running general-purpose, non-graphics code on a GPU to exploit its thousands of parallel cores and very high memory bandwidth. It works best for data-parallel problems where the same operation runs on large arrays - neural networks, physics and weather simulation, molecular dynamics, financial risk models, video processing and database analytics. It is programmed with CUDA, ROCm/HIP, SYCL or OpenCL, or more often through libraries and frameworks like PyTorch and RAPIDS.
field_note:
---

## What makes a problem GPU friendly

| Good fit | Poor fit |
|---|---|
| Same operation on millions of elements | Lots of branching that differs per element |
| High arithmetic intensity (many operations per byte loaded) | Tiny tasks dominated by transfer time |
| Large batches | Strictly sequential algorithms |
| Regular memory access | Pointer chasing, random small reads |

**Amdahl's law** applies: if 20% of a program stays serial on the CPU, the whole thing can never be more than 5x faster, however fast the GPU is.

## Where it is used

- **AI and machine learning**: training and inference, the biggest market by far.
- **Scientific computing**: climate, fluid dynamics, molecular dynamics, genomics. Most top supercomputers get nearly all their FLOPS from GPUs.
- **Finance**: Monte Carlo risk and options pricing.
- **Media**: video encoding (NVENC), image processing, rendering.
- **Data analytics**: GPU-accelerated SQL and dataframes (RAPIDS cuDF, Spark acceleration).
- **Engineering**: CAE simulation, EDA, ray-traced design visualisation.

## How people program GPUs

1. **Use a library or framework** (PyTorch, JAX, cuBLAS, cuFFT, RAPIDS). Most work stops here.
2. **Compiler directives** (OpenACC, OpenMP offload) to move loops to the GPU.
3. **Write kernels** in CUDA, HIP, SYCL or Triton for the last bit of performance.

## Limits to keep in mind

- Data must move to GPU memory; PCIe can be the bottleneck.
- GPU memory capacity is smaller than system RAM.
- Double precision (FP64) is fast only on data center GPUs; gaming cards are much slower at it.

## Common mistakes

- Porting the whole program instead of profiling and moving the hot loops.
- Moving data back to the CPU between steps.
- Benchmarking on a gaming GPU and expecting the same FP64 results on another.

## Follow-up questions

- [How does the CUDA programming model work?](/interview/cuda-programming-model/)
- [What is high performance computing?](/interview/high-performance-computing/)
- [What is the difference between a GPU and a CPU?](/interview/gpu-vs-cpu/)
