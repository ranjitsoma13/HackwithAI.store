---
title: What is the TOP500 list, and how does HPL measure supercomputers?
slug: top500-and-hpl
topic: Emerging tech
level: Junior
description: The TOP500 supercomputer ranking explained - the High-Performance Linpack (HPL) benchmark solving dense linear systems in FP64, Rmax vs Rpeak, exaflop systems (Frontier, Aurora, El Capitan), HPCG and HPL-MxP benchmarks, the Green500 energy-efficiency list, and why AI "exaflops" in lower precision are not comparable.
answer: The TOP500 ranks the world's fastest supercomputers twice a year using the High-Performance Linpack (HPL) benchmark, which solves a huge dense system of linear equations in 64-bit floating point. The measured speed is Rmax; the theoretical maximum from hardware specs is Rpeak. Systems above one exaflop (10^18 FP64 operations per second), such as El Capitan, Frontier and Aurora, top recent lists. Companion lists include the Green500 for performance per watt, HPCG for memory-bound workloads, and HPL-MxP for mixed precision. AI marketing "exaflops" usually count FP8 or FP4 operations, so they aren't comparable with HPL numbers.
field_note:
---

## HPL basics

- Solves `Ax = b` for a large dense matrix using LU factorisation.
- Mostly FP64 matrix multiplication: stresses compute and, at scale, the network.
- Results: Rmax (achieved), Rpeak (theoretical), efficiency = Rmax / Rpeak.

## Related lists and benchmarks

| Benchmark | Measures |
|---|---|
| HPL (TOP500) | Dense FP64 compute |
| Green500 | HPL GFLOPS per watt |
| HPCG | Sparse, memory-bandwidth-bound performance; much lower % of peak |
| HPL-MxP | Mixed precision (low-precision factorisation + refinement) |
| Graph500 | Graph traversal |
| MLPerf | AI training and inference |

## Exascale systems (examples)

| System | Site | Notes |
|---|---|---|
| El Capitan | LLNL, USA | AMD MI300A APUs |
| Frontier | ORNL, USA | First official exascale (2022), AMD CPUs + GPUs |
| Aurora | Argonne, USA | Intel CPUs + GPUs |
| JUPITER | Jülich, Germany | Europe's first exascale-class system, NVIDIA Grace Hopper |

## Why AI exaflops differ

An AI rack quoted at "1 exaflop" usually means FP4 or FP8 with sparsity. FP64 throughput of the same hardware can be 50-100x lower or more. HPL measures FP64 at full system scale.

## Limitations

- HPL is easier than many real applications (high compute intensity).
- Many large commercial and AI systems never submit results, so the list isn't a complete census.

## Common mistakes

- Comparing FP8 AI numbers with FP64 TOP500 results.
- Treating TOP500 rank as a measure of performance on every workload.

## Follow-up questions

- [What is high-performance computing?](/interview/high-performance-computing/)
- [What is MPI?](/interview/mpi-message-passing/)
- [TOPS vs TFLOPS](/interview/tops-vs-tflops/)
