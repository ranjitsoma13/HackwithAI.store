---
title: How does LLM inference serving work? vLLM, batching and PagedAttention
slug: llm-inference-serving-vllm
topic: Emerging tech
level: Senior
description: LLM serving explained - prefill vs decode phases, why decoding is memory-bandwidth bound, continuous batching, PagedAttention KV cache management in vLLM, prefix caching, speculative decoding, tensor parallel serving, disaggregated prefill and decode, key metrics (time to first token, inter-token latency, throughput), and engines such as vLLM, SGLang, TensorRT-LLM and NVIDIA Dynamo.
answer: Serving a large language model has two phases. Prefill processes the whole prompt at once and is compute-heavy; decode generates one token at a time per request and is limited by memory bandwidth, since every step reads the weights and KV cache. Inference engines like vLLM keep GPUs busy with continuous batching, adding and removing requests from the running batch at every step. vLLM's PagedAttention stores the KV cache in fixed-size blocks like virtual memory pages, avoiding fragmentation so many more requests fit in GPU memory. Prefix caching, speculative decoding, quantization and splitting prefill and decode across GPUs further improve cost and latency.
field_note:
---

## Phases

| Phase | Work | Bottleneck | Metric |
|---|---|---|---|
| Prefill | All prompt tokens in parallel | Compute | Time to first token (TTFT) |
| Decode | One token per step per request | Memory bandwidth | Inter-token latency (ITL), tokens/s |

## Key techniques

| Technique | What it does |
|---|---|
| Continuous (in-flight) batching | New requests join and finished ones leave each step |
| PagedAttention | KV cache in blocks with a block table; near-zero waste, sharing between sequences |
| Prefix caching | Reuse KV cache for shared system prompts or documents |
| Chunked prefill | Split long prompts so decode steps aren't stalled |
| Speculative decoding | Small draft model or extra heads propose tokens; big model verifies several at once |
| Quantization | FP8/INT4 weights and KV cache to fit more and read less |
| Tensor/expert parallelism | Split large models across GPUs |
| Disaggregated serving | Separate prefill and decode GPU pools; transfer KV cache between them |

## Engines

vLLM, SGLang, TensorRT-LLM, Hugging Face TGI, llama.cpp (local), with orchestration layers such as NVIDIA Dynamo and llm-d for multi-node serving.

```bash
vllm serve meta-llama/Llama-3.1-8B-Instruct --max-model-len 16384
```

## Capacity planning

- Memory = weights + KV cache (grows with context length x concurrent users) + activations.
- Throughput rises with batch size until KV cache memory or latency targets limit it.
- Measure TTFT and ITL at percentiles (p50, p99) under realistic traffic.

## Common mistakes

- Benchmarking with a single request, which hides batching gains.
- Setting max context much larger than needed, wasting KV cache capacity.

## Follow-up questions

- [What is the KV cache?](/interview/kv-cache/)
- [How much VRAM does an LLM need?](/interview/gpu-vram-for-llms/)
- [What is serverless inference?](/interview/serverless-inference/)
