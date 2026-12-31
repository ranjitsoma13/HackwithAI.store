---
title: How does a CPU work? Cores, pipelines, caches and clock speed explained
slug: how-a-cpu-works
topic: Computer hardware
level: Junior
description: How a CPU works - fetch, decode, execute, pipelining, out-of-order and superscalar execution, branch prediction, the cache hierarchy, cores and threads (SMT), clock speed vs IPC, and how modern hybrid CPUs mix performance and efficiency cores.
answer: A CPU repeatedly fetches an instruction, decodes it and executes it. Modern cores overlap many instructions in a pipeline, issue several per clock (superscalar), run them out of order when their inputs are ready, and guess branches ahead of time. Caches (L1, L2, L3) keep frequently used data close because DRAM is about a hundred times slower than a core. Performance is roughly instructions per clock (IPC) times clock speed times the number of cores your software can use.
field_note:
---

## The basic cycle

1. **Fetch** the next instruction from memory (via the instruction cache).
2. **Decode** it into internal micro-operations.
3. **Execute** in an arithmetic unit, load/store unit or branch unit.
4. **Write back** the result to a register or memory.

## How modern cores go fast

| Technique | What it does |
|---|---|
| **Pipelining** | Different stages of different instructions overlap, like an assembly line |
| **Superscalar** | Several instructions issued per clock (6-10 wide on recent cores) |
| **Out-of-order execution** | Runs instructions as soon as their inputs are ready, then retires them in order |
| **Branch prediction** | Guesses which way an `if` goes so the pipeline doesn't stall; a mispredict costs ~15-20 cycles |
| **SIMD** | One instruction processes many values (AVX-512, AVX10, Arm SVE/NEON) |
| **Prefetching** | Fetches data into cache before it is asked for |

## The memory hierarchy

| Level | Typical size | Latency |
|---|---|---|
| Registers | ~hundreds | 0 cycles |
| L1 cache | 32-64 KB per core | ~4-5 cycles |
| L2 cache | 1-3 MB per core | ~12-16 cycles |
| L3 cache | 16-128+ MB shared | ~40-60 cycles |
| DRAM | GBs to TBs | ~80-100 ns (~300+ cycles) |

Most performance tuning comes down to keeping the data you need in cache.

## Cores, threads and hybrid designs

- **Cores** are independent processors on one chip.
- **SMT / Hyper-Threading** lets one core run two threads, filling idle execution slots; it gives maybe 15-30% extra throughput, not double.
- **Hybrid CPUs** mix big performance cores (P-cores) with small efficiency cores (E-cores), as in Intel Core Ultra, Apple M-series and most phone chips. The OS scheduler puts each thread on the right type.

## Clock speed vs IPC

A 5 GHz CPU isn't automatically faster than a 4 GHz one. A newer core doing 20% more work per clock (IPC) at a lower frequency can win, and use less power. Compare benchmarks for your workload, not GHz.

## Common mistakes

- Counting threads as cores.
- Ignoring memory: a cache-unfriendly program on a fast CPU can be slower than a well-written one on a slow CPU.
- Comparing clock speeds across different architectures.

## Follow-up questions

- [ARM vs x86: what is the real difference?](/interview/arm-vs-x86/)
- [Intel Core Ultra vs AMD Ryzen](/interview/intel-core-ultra-vs-amd-ryzen/)
- [What is the difference between a GPU and a CPU?](/interview/gpu-vs-cpu/)
