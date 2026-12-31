---
title: What is Blackwell Ultra (B300 and GB300)?
slug: b300-blackwell-ultra
topic: GPUs & NVIDIA
level: Mid
description: NVIDIA Blackwell Ultra explained - B300 and GB300 NVL72, 288 GB of 12-high HBM3E at about 8 TB/s, about 1.5x the dense FP4 compute of B200, faster attention (softmax) units, reduced FP64, ConnectX-8 800G networking, higher power, and why it targets reasoning-model inference.
answer: Blackwell Ultra is the 2025 refresh of NVIDIA's Blackwell GPUs. The B300 raises HBM3E capacity to 288 GB using 12-high stacks (versus 192 GB on B200) at about 8 TB/s, increases dense FP4 compute by roughly 1.5x, and doubles the throughput of the special-function units used for attention's softmax. It trims FP64 to spend silicon on AI. GB300 NVL72 racks pair 72 B300 GPUs with 36 Grace CPUs and ConnectX-8 SuperNICs at 800 Gb/s per GPU. NVIDIA positions it for reasoning models that generate many tokens and need large KV caches.
field_note:
---

## B200 vs B300

| | B200 | B300 (Blackwell Ultra) |
|---|---|---|
| HBM3E | 192 GB (8-high) | 288 GB (12-high) |
| Bandwidth | ~8 TB/s | ~8 TB/s |
| Dense FP4 | ~10 PFLOPS | ~15 PFLOPS |
| Attention softmax | Baseline | ~2x special-function throughput |
| FP64 | Higher | Significantly reduced |
| NIC (in NVL72) | ConnectX-7 400G | ConnectX-8 800G |
| Power | ~1,000-1,200 W | ~1,100-1,400 W |

Figures are NVIDIA's published numbers and vary by system configuration.

## Why these changes

- **Reasoning models** generate long chains of thought: more tokens per request means bigger KV caches and more decoding steps; extra memory and faster attention help directly.
- **FP4 inference** is becoming standard, so more FP4 compute pays off.
- **FP64** matters for HPC but not for AI, so it was cut to save area and power.

## Systems

- **GB300 NVL72**: liquid-cooled rack, 72 GPUs in one NVLink domain.
- **HGX B300**: eight-GPU servers for x86 hosts.
- Rack power rises; facilities need more cooling and power per rack than GB200.

## Common mistakes

- Expecting big FP64 HPC gains; Blackwell Ultra goes the other way.
- Comparing sparse vs dense FP4 numbers across generations.

## Follow-up questions

- [What is the Grace Blackwell superchip?](/interview/grace-blackwell-superchip-nvlink-c2c/)
- [What is the KV cache?](/interview/kv-cache/)
- [NVIDIA's GPU roadmap](/interview/nvidia-gpu-roadmap/)
