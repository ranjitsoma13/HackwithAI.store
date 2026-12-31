---
title: What is Apple silicon's unified memory, and why is it good for local AI?
slug: apple-silicon-unified-memory
topic: Computer hardware
level: Mid
description: Apple silicon unified memory explained - CPU, GPU and Neural Engine sharing one pool of LPDDR memory in the same package, no copies between CPU and GPU memory, bandwidth by chip tier, why large unified memory lets Macs run big LLMs locally, and the trade-offs vs discrete GPUs.
answer: Apple's M-series chips put the CPU, GPU and Neural Engine on one SoC with LPDDR memory in the same package, and all of them share a single memory pool. There is no separate video memory, so data doesn't need to be copied between CPU and GPU, and the GPU can use most of the system's memory. A Mac with 128 GB or more of unified memory can load language models that wouldn't fit in a 24-32 GB gaming GPU, though its memory bandwidth and compute are lower than a high-end discrete GPU, so tokens per second are usually lower.
field_note:
---

## How it differs from a PC

| | Typical PC with discrete GPU | Apple silicon |
|---|---|---|
| Memory pools | System DDR5 + separate GDDR on the GPU | One LPDDR pool |
| CPU-GPU data | Copied over PCIe | Shared, no copy |
| GPU memory size | 8-32 GB on consumer cards | Up to the full system memory (minus OS) |
| Upgradeable | Usually | No (in package) |

## Bandwidth tiers (approximate)

Base M-series chips have roughly 100-150 GB/s, Pro chips around 200-300 GB/s, Max chips around 400-550 GB/s, and Ultra chips around 800 GB/s or more. For comparison, an RTX 5090 has about 1.8 TB/s.

## Why it suits local LLMs

- LLM token generation is memory-bandwidth bound and needs the whole model in memory.
- A 70B-parameter model in 4-bit needs ~40 GB; a Mac with 64-128 GB of unified memory can hold it, while a single consumer GPU can't.
- Frameworks such as MLX and llama.cpp (Metal) target Apple GPUs.

## Trade-offs

- Lower compute and bandwidth than top discrete GPUs: slower prompt processing and generation for models that fit on both.
- No CUDA: some research code needs porting.
- Memory is fixed at purchase.

## Common mistakes

- Assuming unified memory means unlimited GPU memory; macOS reserves a portion and limits GPU allocation by default.
- Comparing only capacity and ignoring bandwidth when estimating tokens per second.

## Follow-up questions

- [How much GPU memory do you need to run an LLM?](/interview/gpu-vram-for-llms/)
- [LPDDR5X vs DDR5](/interview/lpddr5x-vs-ddr5/)
- [ARM vs x86](/interview/arm-vs-x86/)
