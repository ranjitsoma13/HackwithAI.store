---
title: What is high performance computing (HPC)?
slug: high-performance-computing
topic: Emerging tech
level: Mid
description: High performance computing explained - clusters of compute nodes working on one problem, MPI and parallel programming, FP64 and the TOP500 list, exascale systems (Frontier, Aurora, El Capitan, JUPITER), GPU acceleration, schedulers like Slurm, parallel file systems, and how HPC and AI converge.
answer: High performance computing combines many powerful computers - often thousands of nodes with CPUs and GPUs - into a cluster that works on one large problem in parallel. It powers weather and climate models, physics and chemistry simulation, engineering design, genomics and now AI. Programs split the work across nodes and communicate over fast networks using MPI. Systems are ranked by double-precision performance on the TOP500 list, where the leading exascale machines exceed a quintillion (10^18) FP64 operations per second.
field_note:
---

## The parts of an HPC cluster

| Part | Typical choice |
|---|---|
| Compute nodes | Server CPUs plus GPUs (most top systems get most of their FLOPS from GPUs) |
| Interconnect | HPE Slingshot, InfiniBand |
| Storage | Parallel file systems (Lustre, IBM Storage Scale/GPFS), burst buffers |
| Scheduler | Slurm, PBS; users submit batch jobs |
| Software | MPI, OpenMP, CUDA/HIP, scientific libraries |

## How work is parallelised

- **Domain decomposition**: split a simulation grid into pieces, one per process; exchange boundary data each step.
- **MPI** (Message Passing Interface): processes send and receive messages and run collective operations (all-reduce, broadcast).
- **OpenMP** or GPU kernels handle parallelism inside each node.
- **Strong scaling** (same problem, more nodes) vs **weak scaling** (bigger problem with more nodes).

## Exascale systems

| System | Site | Notes |
|---|---|---|
| El Capitan | Lawrence Livermore (USA) | AMD MI300A APUs |
| Frontier | Oak Ridge (USA) | First official exascale system (2022), AMD |
| Aurora | Argonne (USA) | Intel GPUs and CPUs |
| JUPITER | Jülich (Germany) | Europe's first exascale system, NVIDIA Grace Hopper |

## HPC vs AI clusters

| | Traditional HPC | AI training |
|---|---|---|
| Precision | FP64 | BF16, FP8, FP4 |
| Communication | Neighbour exchanges + collectives | Heavy collectives (all-reduce, all-to-all) |
| Owners | Labs, universities, industry R&D | AI labs, cloud providers |

They are converging: AI models now speed up simulations (surrogate models, AI weather forecasting), and HPC centres run large AI training jobs.

## Common mistakes

- Comparing FP64 HPC FLOPS with FP8 AI FLOPS.
- Expecting linear speedup; communication and serial parts limit scaling (Amdahl's law).
- Ignoring I/O; checkpointing and reading datasets can dominate runtime.

## Follow-up questions

- [What is an AI supercomputer?](/interview/ai-supercomputer/)
- [What is GPU computing?](/interview/gpu-computing/)
- [InfiniBand vs Ethernet](/interview/infiniband-vs-ethernet/)
