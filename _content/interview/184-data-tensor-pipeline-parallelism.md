---
title: What are data, tensor and pipeline parallelism?
slug: data-tensor-pipeline-parallelism
topic: AI & machine learning
level: Senior
description: Parallelism strategies for training large models explained - data parallelism with all-reduce, ZeRO and FSDP sharding, tensor parallelism inside layers, pipeline parallelism across layers with micro-batches and bubbles, sequence/context parallelism, expert parallelism, how they combine (3D/4D parallelism), and which interconnect each needs.
answer: Large models don't fit on one GPU and need too much compute for one GPU, so training splits the work. Data parallelism gives each GPU a full model copy and different data, then averages gradients with all-reduce; FSDP/ZeRO shard the model state to save memory. Tensor parallelism splits individual matrix multiplies across GPUs and needs very fast links, so it stays inside an NVLink domain. Pipeline parallelism puts different layers on different GPUs and streams micro-batches through them. Real training runs combine these, plus context and expert parallelism.
field_note:
---

## The strategies

| Strategy | What is split | Communication | Typical placement |
|---|---|---|---|
| Data parallel (DP) | Batch | All-reduce of gradients each step | Across nodes |
| FSDP / ZeRO | Weights, gradients, optimizer state sharded across DP ranks | All-gather + reduce-scatter | Across nodes |
| Tensor parallel (TP) | Each layer's matrices | All-reduce/all-gather inside every layer | Inside an NVLink domain |
| Pipeline parallel (PP) | Layers into stages | Point-to-point activations between stages | Across nodes |
| Context/sequence parallel (CP/SP) | Sequence length | Exchange K/V or activations | For long contexts |
| Expert parallel (EP) | MoE experts | All-to-all token routing | NVLink domain or fast network |

## Pipeline bubbles

With P stages, GPUs sit idle while the pipeline fills and drains. Splitting a batch into many micro-batches and using schedules such as 1F1B or interleaved stages shrinks this "bubble".

## Combining them

Example layout for a large dense model on thousands of GPUs: TP=8 within each server or NVLink group, PP=8 across nodes, CP for long sequences, and DP (with FSDP sharding) across the rest. Frameworks such as Megatron-Core, DeepSpeed, PyTorch FSDP/TorchTitan and JAX handle the plumbing.

## Choosing

- Model fits on one GPU: plain DP or FSDP.
- Layers too big or memory tight: add TP inside NVLink domains.
- Many layers and many nodes: add PP.
- Very long sequences: add CP.
- MoE: add EP.

## Common mistakes

- Running TP across slow network links.
- Ignoring pipeline bubbles and load imbalance between stages.

## Follow-up questions

- [What is all-reduce?](/interview/all-reduce-nccl/)
- [What is a mixture-of-experts model?](/interview/mixture-of-experts/)
- [What is an AI supercomputer?](/interview/ai-supercomputer/)
