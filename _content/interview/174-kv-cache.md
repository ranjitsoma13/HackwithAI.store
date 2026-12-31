---
title: What is the KV cache in LLM inference?
slug: kv-cache
topic: AI & machine learning
level: Mid
description: The LLM KV cache explained - storing attention keys and values of previous tokens so each new token doesn't recompute them, prefill vs decode, how to calculate KV cache size, why it limits batch size and context length, PagedAttention, grouped-query and multi-head latent attention, KV quantisation, prefix caching and offloading.
answer: When a transformer generates text, each new token attends to every previous token's key and value vectors. Recomputing those for the whole sequence at every step would be wasteful, so inference engines store them in GPU memory: the KV cache. It makes each decoding step cheap in compute but expensive in memory, growing linearly with context length, number of layers and number of concurrent requests. For long contexts and many users, the KV cache can exceed the model weights in size, so managing it - paging, compressing, sharing and offloading - is central to fast, cheap LLM serving.
field_note:
---

## Prefill and decode

| Phase | What happens | Bottleneck |
|---|---|---|
| Prefill | Process the whole prompt in parallel, fill the KV cache | Compute |
| Decode | Generate one token at a time, read weights + whole KV cache each step | Memory bandwidth |

## Size

`KV per token = 2 x layers x kv_heads x head_dim x bytes`

Example (80 layers, 8 KV heads, 128 dim, FP16): ~320 KB per token. At 128K context that's ~40 GB for one request.

## Techniques

| Technique | Effect |
|---|---|
| Grouped-query attention (GQA) | Several query heads share one KV head: 4-8x smaller cache |
| Multi-head latent attention (MLA) | Stores a compressed latent instead of full K/V (DeepSeek models) |
| PagedAttention (vLLM) | Stores KV in fixed-size blocks like virtual memory pages: no fragmentation, easy sharing |
| KV quantisation | FP8 or 4-bit KV cache halves or quarters memory |
| Prefix caching | Reuse KV for shared prompt prefixes (system prompts, documents) |
| Offloading | Move inactive KV to CPU memory or SSD, bring it back when needed |
| Sliding window / sparse attention | Keep only recent or selected tokens for some layers |

## Why it matters for cost

More free memory for KV cache means larger batches, so more tokens per second per GPU and lower cost per token. GPUs with more HBM (H200, B300, MI355X) serve long contexts more efficiently.

## Common mistakes

- Sizing GPUs from model weights alone.
- Ignoring that long reasoning outputs grow the cache too, not just long prompts.

## Follow-up questions

- [How much GPU memory do you need to run an LLM?](/interview/gpu-vram-for-llms/)
- [What is FlashAttention?](/interview/flash-attention/)
- [How does LLM inference serving work (vLLM)?](/interview/llm-inference-serving-vllm/)
