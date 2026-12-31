---
title: How much GPU memory do you need to run an LLM?
slug: gpu-vram-for-llms
topic: GPUs & NVIDIA
level: Junior
description: How to estimate GPU memory for LLMs - bytes per parameter at FP16, FP8 and 4-bit, KV cache size from layers, heads, context length and batch, activation and framework overhead, worked examples for 8B, 70B and 405B models, and options when a model doesn't fit (quantisation, multiple GPUs, offloading).
answer: A quick estimate is parameters times bytes per parameter, plus room for the KV cache and overhead. At 16-bit precision each parameter needs 2 bytes, so an 8B model needs about 16 GB just for weights, a 70B model about 140 GB. At 8-bit it's 1 byte per parameter, and at 4-bit about 0.5 bytes. On top of that, the KV cache grows with context length and the number of simultaneous requests, and can rival the weights in size for long contexts. Add 10-20% for activations and framework overhead.
field_note:
---

## Weights

| Model size | FP16/BF16 (2 B) | FP8/INT8 (1 B) | 4-bit (~0.5 B) |
|---|---|---|---|
| 8B | ~16 GB | ~8 GB | ~4-5 GB |
| 32B | ~64 GB | ~32 GB | ~18 GB |
| 70B | ~140 GB | ~70 GB | ~38-40 GB |
| 405B | ~810 GB | ~405 GB | ~220 GB |

## KV cache

`KV bytes per token = 2 (K and V) x layers x kv_heads x head_dim x bytes per value`

Example: a 70B-class model with 80 layers, 8 KV heads (grouped-query attention), head dimension 128, FP16:
2 x 80 x 8 x 128 x 2 bytes ≈ 327 KB per token. A 32K-token context is ~10.7 GB per request; 8 concurrent requests ≈ 86 GB.

## Worked examples

- **8B at 4-bit, short chats**: ~6-8 GB total → fits a 12-16 GB consumer GPU.
- **70B at 4-bit, single user, 8K context**: ~40 GB weights + ~3 GB KV + overhead → two 24 GB GPUs, one 48 GB card, or a Mac with 64 GB+.
- **70B at FP8 serving many users**: 70 GB weights + large KV cache → an H200 (141 GB) or several GPUs.

## When it doesn't fit

- Quantise (FP8, 4-bit) and quantise the KV cache.
- Split across GPUs (tensor or pipeline parallelism).
- Offload layers or KV cache to CPU memory (much slower).
- Use a smaller or mixture-of-experts model (all experts must still be in memory, though only some run per token).

## Common mistakes

- Forgetting the KV cache when planning long-context or multi-user serving.
- Assuming MoE models need memory only for active parameters.

## Follow-up questions

- [What is the KV cache?](/interview/kv-cache/)
- [What is quantization?](/interview/quantization-int8-fp8-fp4/)
- [Consumer vs data center GPUs](/interview/consumer-vs-datacenter-gpu/)
