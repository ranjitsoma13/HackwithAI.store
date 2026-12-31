---
title: When does a CPU beat a GPU?
slug: when-cpu-beats-gpu
topic: GPUs & NVIDIA
level: Mid
description: When a CPU is the better choice than a GPU - small or latency-sensitive workloads, branchy and serial code, irregular memory access, data transfer overhead, large-memory jobs, and orchestration work - with examples from databases, compilers, small-model inference and data preprocessing.
answer: A GPU wins when there is a large amount of uniform, parallel work and the data already lives on the GPU. A CPU wins when the work is small, serial, full of unpredictable branches or pointer chasing, needs a quick answer for a single request, or when copying data to the GPU would cost more than the computation saves. CPUs also have much more memory capacity per socket and run the operating system, I/O and orchestration that keep the GPUs busy.
field_note:
---

## Where CPUs win

| Situation | Why the CPU wins |
|---|---|
| Small problems | Kernel launch and PCIe copy overheads (microseconds) dominate |
| Serial or dependent steps | One fast core with high clock, branch prediction and out-of-order execution beats thousands of slow threads |
| Branchy code | Divergence wastes GPU lanes; CPUs predict branches well |
| Pointer chasing, graph traversal, hash tables with random access | Deep caches and low-latency memory; GPU memory favours streaming |
| Huge memory footprint | A server CPU can address terabytes of DDR5; a GPU has tens to hundreds of GB |
| Single-request latency | No batching needed; responds immediately |
| System work | File I/O, networking, compilation, databases, schedulers |

## The transfer test

Before offloading, compare compute time saved with data movement cost. PCIe 5.0 x16 moves about 64 GB/s each way. If a CPU processes a 1 GB array in 20 ms, copying it to a GPU and back already takes ~30 ms, so the GPU only helps if the data stays there for more work.

## Examples

- **AI inference of small models** (embeddings, classic ML, small LLMs with low traffic) often runs fine on CPUs with AVX-512, AMX or Arm SVE.
- **Data preprocessing**: parsing, tokenisation and augmentation pipelines often run on CPUs to keep GPUs fed.
- **Databases**: most OLTP queries are latency-bound and branchy; GPU databases help mainly for large scans and joins.

## Common mistakes

- Comparing peak FLOPS instead of measuring end-to-end time including transfers.
- Assuming "AI means GPU" for every workload size.
- Forgetting that a starved GPU (slow CPU-side data pipeline) is wasted money.

## Follow-up questions

- [SIMD vs SIMT](/interview/simd-vs-simt/)
- [What is a GPU, and how is it different from a CPU?](/interview/gpu-vs-cpu/)
- [How does a CPU work?](/interview/how-a-cpu-works/)
