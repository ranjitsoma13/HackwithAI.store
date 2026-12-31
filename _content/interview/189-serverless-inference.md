---
title: What is serverless AI inference, and what are cold starts?
slug: serverless-inference
topic: AI & machine learning
level: Mid
description: Serverless inference explained - deploying models without managing servers, scaling to zero, per-request or per-second billing, cold starts from loading large model weights onto GPUs, techniques to reduce them (snapshotting, weight streaming, warm pools), autoscaling on concurrency, and when dedicated endpoints are better.
answer: Serverless inference lets you deploy a model and pay only while requests are processed. The platform starts GPU containers when traffic arrives, scales them up and down automatically, and can scale to zero when idle. The main drawback is the cold start: launching a container and loading gigabytes of model weights onto a GPU can take seconds to minutes. Platforms reduce this with cached images, fast weight loading, memory snapshots and warm pools. Serverless fits spiky or low traffic; steady high traffic is usually cheaper on dedicated endpoints.
field_note:
---

## How it works

```
request -> router -> warm replica? -> yes: run
                                  -> no:  start container -> load weights -> warm up -> run
```

## Cold start components

| Step | Time drivers |
|---|---|
| Schedule a GPU | Capacity availability |
| Pull container image | Image size (CUDA libraries are large) |
| Load weights | Model size, storage speed (10+ GB for many LLMs) |
| Initialise engine | CUDA context, compiling kernels, CUDA graphs, KV cache allocation |

## Reducing cold starts

- Keep a minimum number of warm replicas (costs money while idle).
- Smaller or quantized models load faster.
- Stream weights from fast local NVMe or memory caches; use safetensors for fast loading.
- Checkpoint/restore of process and GPU memory state.
- Pre-compile kernels and cache compilation results.

## Autoscaling signals

Scale on concurrent requests, queue length or tokens per second rather than CPU utilisation. LLM servers batch requests, so each replica handles many users at once.

## When to use which

| Traffic | Better choice |
|---|---|
| Spiky, unpredictable, low average | Serverless |
| Steady and high | Dedicated or reserved GPUs |
| Latency-critical with no tolerance for cold starts | Always-warm endpoints |
| Just need a popular model | Per-token API |

## Common mistakes

- Ignoring cold-start latency in user-facing apps.
- Scaling on GPU utilisation alone, which lags behind queue growth.

## Follow-up questions

- [How is GPU cloud capacity priced?](/interview/gpu-cloud-pricing-models/)
- [How does LLM inference serving work (vLLM)?](/interview/llm-inference-serving-vllm/)
- [What is MIG?](/interview/mig-multi-instance-gpu/)
