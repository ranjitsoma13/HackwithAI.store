---
title: What is model quantization? INT8, FP8, INT4 and FP4 explained
slug: quantization-int8-fp8-fp4
topic: AI & machine learning
level: Mid
description: Model quantization explained - storing weights and activations in fewer bits, integer vs floating-point formats, scales and zero points, per-tensor vs per-channel vs block scaling, post-training quantization (GPTQ, AWQ) vs quantization-aware training, weight-only vs weight-and-activation, KV cache quantization, GGUF, and accuracy trade-offs.
answer: Quantization stores model numbers with fewer bits - for example 8 or 4 bits instead of 16 - to shrink memory, speed up inference and reduce cost. Each group of values gets a scale factor that maps the small integer or floating-point codes back to real values. Weight-only quantization (like 4-bit GPTQ or AWQ) mainly saves memory and bandwidth; quantizing activations too (FP8, INT8, FP4) also lets hardware run faster low-precision math. Done carefully, 8-bit is nearly lossless and 4-bit loses little for many models, but results should always be checked on real tasks.
field_note:
---

## Formats

| Format | Bits | Typical use |
|---|---|---|
| BF16/FP16 | 16 | Baseline |
| INT8 | 8 | Weights and activations, CPUs and GPUs |
| FP8 (E4M3) | 8 | Hopper+ inference and training |
| INT4 | 4 | Weight-only LLM quantization |
| FP4 (NVFP4, MXFP4) | 4 | Blackwell inference, block-scaled |

## How scaling works

`real ≈ scale x (code - zero_point)`

- **Per-tensor**: one scale for the whole tensor (simple, sensitive to outliers).
- **Per-channel**: one scale per output channel.
- **Per-block / group**: one scale per 16-128 values (standard for 4-bit).

## Methods

| Method | Idea |
|---|---|
| Round-to-nearest | Simplest; fine at 8-bit |
| GPTQ | Uses second-order information to compensate rounding errors layer by layer |
| AWQ | Protects the most important weights based on activation magnitudes |
| SmoothQuant | Moves activation outliers into weights so both quantize well |
| QAT | Simulates quantization during training for best accuracy |

## Weight-only vs full quantization

- **Weight-only (W4A16)**: weights 4-bit, math in 16-bit; great for memory-bound decoding.
- **W8A8 / FP8 / FP4**: both quantized; uses faster Tensor Core modes, helps compute-bound prefill too.

## Other targets

- **KV cache** in FP8/INT4 for longer contexts.
- **GGUF** files (llama.cpp) package quantized models for CPUs, Macs and consumer GPUs.

## Common mistakes

- Judging quality on perplexity only; test real tasks (code, math, long context).
- Quantizing outlier-heavy layers naively.

## Follow-up questions

- [What is FP4 (NVFP4)?](/interview/nvfp4-fp4-precision/)
- [What is the KV cache?](/interview/kv-cache/)
- [How do pruning and distillation compress models?](/interview/model-compression-pruning-distillation/)
