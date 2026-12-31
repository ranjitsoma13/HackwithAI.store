---
title: DLSS vs FSR vs XeSS - how do the upscalers compare?
slug: dlss-vs-fsr-vs-xess
topic: GPUs & NVIDIA
level: Junior
description: NVIDIA DLSS vs AMD FSR vs Intel XeSS compared - AI-based vs hand-tuned upscaling, hardware requirements (Tensor Cores, AMD RDNA 4 for FSR 4, XMX or DP4a), image quality, frame generation support, game support, and how to choose quality modes.
answer: All three render a game at a lower resolution and upscale it with temporal data from previous frames, then optionally add generated frames. NVIDIA DLSS uses a neural network running on Tensor Cores and works only on RTX GPUs. AMD FSR 1-3 used hand-tuned algorithms that run on almost any GPU, while FSR 4 switched to machine learning and needs RDNA 4 Radeon cards. Intel XeSS uses a neural network that runs best on Intel Arc XMX units, with a slower fallback for other GPUs. DLSS generally leads on image quality and support, with FSR 4 closing the gap.
field_note:
---

## Comparison

| | DLSS 4 | FSR 3.x | FSR 4 | XeSS 2 |
|---|---|---|---|---|
| Method | Transformer-based AI model | Hand-tuned temporal upscaler | AI model | AI model |
| Hardware | NVIDIA RTX | Most GPUs | AMD RDNA 4 | Intel Arc (XMX); DP4a fallback elsewhere |
| Frame generation | Yes; multi-frame on RTX 50 | Yes | Yes | Yes |
| Latency tech | Reflex | Anti-Lag | Anti-Lag | XeLL |
| Open source | No | Yes | Partly | SDK available |

## Quality modes

| Mode | Typical render scale (per axis) |
|---|---|
| Quality | ~67% |
| Balanced | ~58% |
| Performance | 50% |
| Ultra Performance | ~33% |

At 4K, Performance mode renders at 1080p and upscales.

## Image quality differences

- AI upscalers reconstruct fine detail (wires, foliage, text) better and shimmer less.
- Hand-tuned upscalers can show more ghosting and fizzling on fine detail, especially in lower modes.
- Quality depends on each game's integration (motion vectors, masks for UI and particles).

## Choosing

- RTX owners: DLSS.
- RDNA 4 owners: FSR 4.
- Older AMD or other GPUs: FSR 3 or XeSS DP4a, compare in-game.
- Driver-level overrides can update older games to newer upscaler versions.

## Common mistakes

- Comparing FPS across upscalers at different internal resolutions.
- Assuming upscaling is free quality; very low input resolutions still lose detail.

## Follow-up questions

- [What is DLSS?](/interview/dlss/)
- [Does frame generation add input lag?](/interview/frame-generation-latency-reflex/)
- [How does ray tracing work?](/interview/ray-tracing/)
