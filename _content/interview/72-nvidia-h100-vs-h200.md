---
title: NVIDIA H100 vs H200 - what changed?
slug: nvidia-h100-vs-h200
topic: GPUs & NVIDIA
level: Mid
description: NVIDIA H100 vs H200 compared - same Hopper GPU and compute, but 141 GB of HBM3E at 4.8 TB/s instead of 80 GB of HBM3 at 3.35 TB/s, why that speeds up LLM inference, SXM vs PCIe/NVL versions, power, and how both compare with Blackwell B200.
answer: The H200 uses the same Hopper GPU as the H100 with the same Tensor Core compute, but upgrades memory from 80 GB of HBM3 at 3.35 TB/s to 141 GB of HBM3E at 4.8 TB/s. Because large language model inference is mostly limited by memory capacity and bandwidth, the H200 serves bigger models on fewer GPUs and generates tokens noticeably faster, while drop-in compatible with H100 HGX systems. Both are now succeeded by Blackwell (B200, B300).
field_note:
---

## Spec comparison (SXM versions)

| | H100 SXM | H200 SXM | B200 (for context) |
|---|---|---|---|
| Architecture | Hopper | Hopper | Blackwell |
| Memory | 80 GB HBM3 | **141 GB HBM3E** | 192 GB HBM3E |
| Memory bandwidth | 3.35 TB/s | **4.8 TB/s** | 8 TB/s |
| FP8 Tensor (dense) | ~2 PFLOPS | ~2 PFLOPS (same) | ~4.5 PFLOPS |
| Lowest precision | FP8 | FP8 | FP4 |
| NVLink | 900 GB/s | 900 GB/s | 1.8 TB/s |
| Max power | 700 W | 700 W | ~1,000 W |

## Why memory alone makes a big difference

- **Capacity**: a 70B model at FP8 (~70 GB) barely fits on one H100 with no room for the KV cache; on an H200 it fits comfortably with long contexts and bigger batches.
- **Bandwidth**: generating each token reads all the weights, so 43% more bandwidth means roughly that much more tokens per second for memory-bound serving.
- **Fewer GPUs per model** means less inter-GPU communication and lower cost per token.

## Versions

| Version | Form | Notes |
|---|---|---|
| H100 SXM | HGX board, 8 GPUs with NVSwitch | The main training workhorse of 2023-24 |
| H100 PCIe | Add-in card | Lower power (350 W), slower HBM2e |
| H100 NVL | PCIe pair with NVLink bridge | 94 GB per GPU |
| H200 SXM | HGX board | Same board design as H100 HGX |
| H200 NVL | PCIe card | For air-cooled enterprise servers |

## Where they sit now

Hopper remains widely deployed and available in the cloud, often at falling prices. For new large deployments, Blackwell offers more memory, FP4 and NVLink 5; Hopper is still a strong choice for FP8 training and inference where its price per hour is attractive.

## Common mistakes

- Expecting H200 to train faster at the same batch size; compute is identical, so gains come only where memory was the limit.
- Comparing H100 PCIe numbers with H200 SXM numbers.
- Forgetting software: FP8 needs Transformer Engine support in your framework to pay off.

## Follow-up questions

- [B200 vs GB200: what is the difference?](/interview/nvidia-b200-vs-gb200/)
- [How do you choose the best GPU for AI?](/interview/best-gpu-for-ai/)
- [What is HBM, and what changes with HBM4?](/interview/hbm4-memory/)
