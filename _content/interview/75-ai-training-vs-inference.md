---
title: What is the difference between AI training and AI inference?
slug: ai-training-vs-inference
topic: AI & machine learning
level: Junior
description: AI training vs inference explained - forward and backward passes, compute and memory needs of each, prefill vs decode in LLM inference, batching and the KV cache, why inference dominates long-term cost, hardware choices, and key metrics like tokens per second and time to first token.
answer: Training is how a model learns - it runs examples forward through the network, measures the error, and runs a backward pass to adjust billions of weights, repeated trillions of times across large GPU clusters. Inference is using the trained model to answer requests - only the forward pass, with fixed weights. Training is a huge one-off compute job; inference runs continuously for every user, so it usually dominates long-term cost and is optimised for latency, throughput and cost per token.
field_note:
---

## Side by side

| | Training | Inference |
|---|---|---|
| Passes | Forward + backward + weight update | Forward only |
| Memory per parameter | ~16+ bytes (weights, gradients, optimizer state) | 0.5-2 bytes (weights only, quantised) |
| Precision | BF16 / FP8 mixed precision | FP8, FP4, INT8 common |
| Scale | Thousands to 100,000+ GPUs in one job | From a phone NPU to large GPU clusters |
| Key metric | Time to train, cost, model quality | Latency, tokens per second, cost per token |
| When | Once per model version (plus fine-tunes) | Every user request, all the time |

## Inside LLM inference: prefill and decode

1. **Prefill**: the whole prompt is processed in parallel. Compute bound. Determines **time to first token (TTFT)**.
2. **Decode**: tokens are generated one at a time, each needing all weights read from memory. Memory-bandwidth bound. Determines **tokens per second** per user.

The **KV cache** stores attention keys and values for previous tokens so they aren't recomputed; it grows with context length and batch size and often fills GPU memory.

## How inference is made cheaper

- **Batching**: serve many users at once so each weight read does more work (continuous batching).
- **Quantisation**: FP8/FP4/INT4 weights cut memory and bandwidth.
- **Speculative decoding**: a small model drafts tokens, the big model verifies several at once.
- **Disaggregation**: run prefill and decode on different GPUs suited to each.
- **Distillation**: train a smaller model to imitate a larger one.

## Hardware

- **Training**: GPUs and TPUs with fast interconnects (NVLink, InfiniBand).
- **Inference**: GPUs, plus custom ASICs (Inferentia, MTIA), NPUs on devices, and inference-specific chips.

## Common mistakes

- Sizing inference hardware by training requirements, or the reverse.
- Measuring only throughput and ignoring time to first token.
- Forgetting that reasoning models and agents multiply tokens per request, raising inference demand.

## Follow-up questions

- [What is a large language model?](/interview/large-language-models/)
- [What are AI chips and accelerators?](/interview/ai-chips-accelerators/)
- [How do you choose a GPU for AI?](/interview/best-gpu-for-ai/)
