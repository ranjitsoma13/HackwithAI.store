---
title: What is MPI, and how do HPC programs communicate?
slug: mpi-message-passing
topic: Emerging tech
level: Mid
description: MPI (Message Passing Interface) explained - distributed-memory parallel programming with ranks, point-to-point send/receive, collective operations (broadcast, reduce, all-reduce), communicators, blocking vs non-blocking calls, implementations (Open MPI, MPICH, vendor MPIs), hybrid MPI+OpenMP and GPU-aware MPI, and how it relates to NCCL.
answer: MPI is the standard way to write programs that run across many computers in a supercomputer. Each process (a rank) has its own memory, and processes cooperate by explicitly sending messages: point-to-point sends and receives, or collective operations such as broadcast, reduce and all-reduce. The same program runs on every rank, using its rank number to decide which part of the problem to handle. Implementations such as Open MPI and MPICH run over InfiniBand, Ethernet and other high-speed networks, and GPU-aware MPI can send data straight from GPU memory.
field_note:
---

## Basic example

```c
#include <mpi.h>
int main(int argc, char **argv) {
    MPI_Init(&argc, &argv);
    int rank, size;
    MPI_Comm_rank(MPI_COMM_WORLD, &rank);
    MPI_Comm_size(MPI_COMM_WORLD, &size);
    double local = compute_part(rank, size), total;
    MPI_Allreduce(&local, &total, 1, MPI_DOUBLE, MPI_SUM, MPI_COMM_WORLD);
    MPI_Finalize();
}
```

```bash
mpirun -np 128 ./simulation
```

## Key concepts

| Concept | Meaning |
|---|---|
| Rank | Process ID within a communicator |
| Communicator | Group of processes that can communicate (MPI_COMM_WORLD, sub-groups) |
| Point-to-point | MPI_Send / MPI_Recv, non-blocking MPI_Isend / MPI_Irecv |
| Collectives | Bcast, Reduce, Allreduce, Allgather, Alltoall, Barrier |
| One-sided | MPI_Put / MPI_Get on remote memory windows |

## Performance patterns

- Overlap communication and computation with non-blocking calls.
- Domain decomposition with halo exchanges for simulations.
- Hybrid MPI + OpenMP: one rank per socket or GPU, threads within.
- GPU-aware MPI passes device pointers directly (uses GPUDirect RDMA).

## MPI vs NCCL

| | MPI | NCCL |
|---|---|---|
| Scope | General purpose, CPU and GPU | GPU collectives for deep learning |
| Features | Full messaging API, I/O, one-sided | Collectives and point-to-point, optimised for NVLink |
| Typical use | Scientific HPC | AI training |

AI frameworks often use MPI or similar launchers to start processes, then NCCL for the heavy GPU communication.

## Common mistakes

- Deadlocks from mismatched blocking sends and receives.
- Too many small messages instead of batching.

## Follow-up questions

- [What is high-performance computing?](/interview/high-performance-computing/)
- [What is all-reduce?](/interview/all-reduce-nccl/)
- [TOP500 and HPL](/interview/top500-and-hpl/)
