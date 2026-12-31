---
title: What is a GPU, and how is it different from a CPU?
slug: gpu-vs-cpu
topic: GPUs & NVIDIA
level: Junior
description: GPU vs CPU explained - latency-optimised cores vs throughput-optimised cores, caches vs massive threading, why GPUs dominate graphics and AI, where CPUs still win, and how they work together over PCIe or NVLink.
answer: A CPU has a few powerful cores built for low latency - big caches, branch prediction and out-of-order execution make one thread run as fast as possible. A GPU has thousands of simple cores built for throughput - it runs tens of thousands of threads at once and hides memory latency by switching between them. GPUs win on data-parallel work like graphics and neural networks; CPUs win on branchy, serial code and run the operating system.
field_note:
---

## Side by side

| | CPU | GPU |
|---|---|---|
| Cores | 4 to 192 complex cores | Thousands of simple lanes in ~100+ SMs |
| Goal | Finish one task fast (latency) | Finish many tasks per second (throughput) |
| Chip area spent on | Caches, branch predictors, out-of-order logic | Arithmetic units and register files |
| Hides memory latency with | Large caches, prefetching | Switching between thousands of threads |
| Memory | DDR5, ~50 to 600 GB/s | GDDR7 or HBM, ~1 to 8+ TB/s |
| Best at | OS, databases, branchy logic, control | Graphics, matrix maths, AI, simulation |

## Why GPUs dominate AI

Training and running a neural network is mostly **matrix multiplication** - the same multiply-add on huge arrays. That is exactly the data-parallel work GPUs are built for, and **Tensor Cores** accelerate it further by doing whole small matrix multiplies per instruction. Add HBM bandwidth and a mature software stack (CUDA, cuDNN, PyTorch), and GPUs became the default AI hardware.

## Where CPUs still win

- Code with lots of branches and little parallelism.
- Tasks where latency of a single request matters more than throughput.
- Running the operating system, drivers and orchestration.
- Workloads that don't fit the GPU's memory or would spend more time copying data than computing.

## How they work together

The CPU (host) prepares data, launches GPU kernels and handles I/O. The GPU (device) does the heavy compute. They talk over **PCIe**, or on NVIDIA Grace-based systems over **NVLink-C2C**, which is several times faster and lets both share memory coherently.

## Integrated vs discrete

- **Integrated GPU**: on the same chip as the CPU, shares system RAM. Low power; fine for display and light compute.
- **Discrete GPU**: separate card or module with its own fast memory. Needed for gaming and AI work.
- **APUs and SoCs** (Apple M-series, AMD MI300A, NVIDIA Grace Hopper) blur the line with unified memory.

## Common mistakes

- Saying a GPU is simply "faster". It is faster only for parallel work.
- Forgetting data transfer. A tiny task can be slower on the GPU once the PCIe copy is counted.
- Comparing core counts between CPUs and GPUs; a GPU "core" is closer to one SIMD lane.

## Follow-up questions

- [How is an NVIDIA GPU organised internally?](/interview/nvidia-gpu-architecture/)
- [What is the difference between AI chips: GPU, TPU, NPU and ASIC?](/interview/ai-chips-accelerators/)
- [What does the CUDA programming model look like?](/interview/cuda-programming-model/)
