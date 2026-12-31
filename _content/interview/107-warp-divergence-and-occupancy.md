---
title: What is warp divergence, and what is GPU occupancy?
slug: warp-divergence-and-occupancy
topic: GPUs & NVIDIA
level: Mid
description: Warp divergence and occupancy explained - how 32-thread warps execute in lockstep, what happens when threads take different branches, independent thread scheduling since Volta, what limits occupancy (registers, shared memory, block size), why high occupancy hides latency, and when it doesn't matter.
answer: NVIDIA GPUs run threads in groups of 32 called warps that share one instruction stream. If threads in a warp take different sides of a branch, the warp runs each path in turn with some threads masked off - that is warp divergence, and it wastes throughput. Occupancy is how many warps are resident on an SM compared with the maximum. More resident warps give the scheduler other work to run while some warps wait for memory, so occupancy helps hide latency, but it is limited by registers, shared memory and block size per SM.
field_note:
---

## Warp divergence

```c
if (threadIdx.x % 2 == 0)
    a();      // even lanes run, odd lanes idle
else
    b();      // odd lanes run, even lanes idle
```

Both paths execute one after the other, so this warp takes the time of `a()` plus `b()`. Divergence only happens **within** a warp; different warps taking different branches cost nothing extra.

Ways to reduce it:

- Branch on values that are uniform across a warp (for example `blockIdx` or `threadIdx.x / 32`).
- Replace short branches with arithmetic or predication (`x = cond ? p : q`).
- Sort or bin work so similar items land in the same warp.

Since Volta, **independent thread scheduling** gives each thread its own program counter, so divergent paths can interleave and threads can synchronise with each other safely. It does not remove the cost: the warp still issues one instruction stream at a time.

## Occupancy

`Occupancy = active warps per SM / maximum warps per SM` (the maximum is 64 warps, or 2,048 threads, on recent data center GPUs).

What limits it:

| Resource | Example limit |
|---|---|
| Registers | 64K per SM: a kernel using 128 registers per thread fits at most 512 threads |
| Shared memory | A block using 100 KB fits only twice in a 228 KB SM |
| Threads and blocks | Max threads per SM and max blocks per SM |

Tools: Nsight Compute shows achieved occupancy and which resource limits it; `cudaOccupancyMaxPotentialBlockSize` suggests a block size.

## Does high occupancy always help?

No. Occupancy hides latency through parallelism between warps. Kernels can also hide latency with parallelism **inside** a thread (several independent loads in flight, larger register tiles). Many of the fastest matrix-multiply kernels run at low occupancy on purpose, using lots of registers per thread.

## Common mistakes

- Assuming any `if` causes divergence; uniform branches are free.
- Chasing 100% occupancy at the cost of more memory traffic.
- Forgetting that `__syncthreads()` inside a divergent branch can deadlock.

## Follow-up questions

- [What is the GPU memory hierarchy?](/interview/gpu-memory-hierarchy/)
- [SIMD vs SIMT - what is the difference?](/interview/simd-vs-simt/)
- [What is CUDA, and how does its programming model work?](/interview/cuda-programming-model/)
