---
title: How do you choose the best GPU for AI computing?
slug: best-gpu-for-ai
topic: GPUs & NVIDIA
level: Mid
description: Choosing a GPU for AI - why memory capacity and bandwidth matter most, sizing VRAM for LLM inference and fine-tuning, consumer RTX vs workstation vs data center GPUs (H100, H200, B200, MI300X), multi-GPU and NVLink, renting cloud GPUs vs buying, and quick sizing formulas.
answer: For AI work, start with memory, not compute. A model's weights must fit in GPU memory - roughly 2 bytes per parameter at FP16, 1 at FP8 and 0.5 at 4-bit - plus room for the KV cache and activations. Bandwidth then decides how fast tokens are generated. For local inference and small fine-tunes, a 24-32 GB consumer card (RTX 4090, 5090) works well. Workstation cards (RTX PRO 6000, 96 GB) handle bigger models. Serious training and large-scale serving use data center GPUs (H100, H200, B200, AMD MI300X/MI355X) with HBM and NVLink.
field_note:
---

## Step 1: size the memory

| Precision | Bytes per parameter | 8B model | 70B model |
|---|---|---|---|
| FP16 / BF16 | 2 | 16 GB | 140 GB |
| FP8 / INT8 | 1 | 8 GB | 70 GB |
| 4-bit | ~0.5 | ~5 GB | ~40 GB |

Add **20-50% headroom** for the KV cache (grows with context length and batch size) and runtime overhead.

**Training** needs far more: weights, gradients and optimizer states come to about 16 bytes per parameter with Adam in mixed precision, before activations. Full fine-tuning of a 7B model needs over 100 GB; **LoRA/QLoRA** fine-tuning can fit on one 24-48 GB card.

## Step 2: bandwidth and compute

- **Inference (token generation)** is usually memory-bandwidth bound: tokens per second ≈ bandwidth / bytes of weights read per token.
- **Training and prompt processing** are compute bound: Tensor Core throughput at BF16/FP8 matters.

## The tiers

| Tier | Examples | Memory | Good for |
|---|---|---|---|
| Consumer | RTX 4090, RTX 5090 | 24 / 32 GB GDDR | Local LLMs up to ~30B (quantised), image models, LoRA |
| Workstation | RTX PRO 6000 Blackwell | 96 GB GDDR7 | 70B quantised, larger fine-tunes, ECC |
| Data center | H100 / H200 | 80 / 141 GB HBM | Training, high-throughput serving |
| Data center | B200 / B300, MI300X / MI355X | 192-288 GB HBM | Largest models, FP4/FP8 serving |

## Step 3: one GPU or many

- Models bigger than one GPU's memory are split with tensor or pipeline parallelism.
- Without NVLink, multi-GPU communication goes over PCIe and scaling is weaker.
- Software support: NVIDIA's CUDA stack is the default; AMD's ROCm has improved and is used at large scale, but check your framework and libraries.

## Buy or rent

- **Rent** cloud GPUs for bursts, experiments, and anything needing H100s or better.
- **Buy** when the GPU will be busy most of the time, or for data privacy and local development.

## Common mistakes

- Choosing by TFLOPS and running out of memory.
- Forgetting the KV cache at long context lengths.
- Expecting gaming-card FP64 or ECC for scientific work.

## Follow-up questions

- [H100 vs H200: what changed?](/interview/nvidia-h100-vs-h200/)
- [What is the difference between AI training and inference?](/interview/ai-training-vs-inference/)
- [What is HBM?](/interview/hbm4-memory/)
