---
title: What is all-reduce, and how does NCCL make it fast?
slug: all-reduce-nccl
topic: AI & machine learning
level: Senior
description: All-reduce and collective communication explained - summing gradients across GPUs so all get the result, ring and tree algorithms, bandwidth cost (2(N-1)/N of the data), reduce-scatter and all-gather, all-to-all for MoE, NCCL and RCCL libraries, in-network reduction (NVLink SHARP, InfiniBand SHARP), overlap with compute, and debugging slow collectives.
answer: All-reduce takes a value from every GPU - typically gradients - combines them (usually by summing), and gives every GPU the result. It is the core communication step of data-parallel training. The ring algorithm splits data into chunks and passes them around a ring of GPUs, so each GPU sends and receives about twice the data size regardless of how many GPUs there are, using all links in parallel. NVIDIA's NCCL library picks ring, tree or other algorithms based on topology, uses NVLink and RDMA networking directly, and can offload reductions into NVLink and InfiniBand switches (SHARP).
field_note:
---

## Collectives

| Operation | Result |
|---|---|
| All-reduce | Everyone gets the sum of everyone's data |
| Reduce-scatter | Everyone gets the sum of one shard |
| All-gather | Everyone gets all shards concatenated |
| Broadcast | One GPU's data copied to all |
| All-to-all | Each GPU sends a different chunk to every other GPU (MoE) |

All-reduce = reduce-scatter + all-gather.

## Ring all-reduce

- N GPUs in a ring, data split into N chunks.
- Reduce-scatter: N-1 steps, each GPU sends one chunk to the next and adds what it receives.
- All-gather: N-1 more steps to circulate the reduced chunks.
- Each GPU sends `2 x (N-1)/N x data size`: almost constant as N grows, so bandwidth-efficient; latency grows with N, so trees or hierarchical schemes help at large scale.

## NCCL

- Detects topology (NVLink, PCIe, NICs, NUMA) and builds rings/trees.
- Uses GPUDirect RDMA so NICs read GPU memory directly.
- Runs as GPU kernels, overlapping with computation on separate streams.
- AMD's equivalent is RCCL.

## In-network reduction

NVLink SHARP (in NVLink Switches) and InfiniBand SHARP perform the summation inside switches, cutting the data each GPU must send and lowering latency.

## Performance tips

- Overlap gradient all-reduce with backward computation (bucketing in PyTorch DDP).
- Use hierarchical collectives: NVLink within a node, network between nodes.
- Debug with `NCCL_DEBUG=INFO` and nccl-tests to find slow links.

## Common mistakes

- Blaming the model when one bad cable or NIC slows every collective.
- Using tiny buckets, which makes collectives latency-bound.

## Follow-up questions

- [Data, tensor and pipeline parallelism](/interview/data-tensor-pipeline-parallelism/)
- [How are AI cluster networks laid out?](/interview/ai-cluster-network-topology/)
- [What is RDMA and RoCE?](/interview/rdma-and-roce/)
