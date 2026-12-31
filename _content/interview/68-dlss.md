---
title: What is DLSS, and how does AI upscaling and frame generation work?
slug: dlss
topic: GPUs & NVIDIA
level: Junior
description: NVIDIA DLSS explained - AI super resolution, frame generation and multi frame generation, ray reconstruction, the move from CNN to transformer models in DLSS 4, latency and Reflex, how it compares with AMD FSR and Intel XeSS, and when to turn it on.
answer: DLSS (Deep Learning Super Sampling) uses a neural network running on Tensor Cores to make games look sharper and run faster. Super Resolution renders at a lower resolution and reconstructs a high-resolution image using motion vectors and previous frames. Frame Generation creates extra frames between rendered ones (one in DLSS 3, up to three in DLSS 4 on RTX 50 cards). Ray Reconstruction replaces hand-tuned denoisers for ray-traced lighting. NVIDIA Reflex is used alongside to reduce input latency.
field_note:
---

## The parts of DLSS

| Feature | What it does | GPUs |
|---|---|---|
| **Super Resolution** | Renders at e.g. 1080p, outputs 4K using AI reconstruction | All RTX |
| **DLAA** | Same model at native resolution, for better anti-aliasing | All RTX |
| **Ray Reconstruction** | AI denoiser for ray-traced effects | All RTX |
| **Frame Generation** | One generated frame per rendered frame | RTX 40 and 50 |
| **Multi Frame Generation** | Up to three generated frames per rendered frame | RTX 50 |

## How Super Resolution works

1. The game renders at a lower resolution with a tiny camera jitter each frame.
2. It supplies **motion vectors** and depth.
3. The network combines the current low-res frame with previous high-res output to rebuild detail, a learned form of temporal anti-aliasing.

DLSS 4 switched from convolutional networks to a **transformer model**, which handles fine detail, motion and ghosting better.

## How Frame Generation works

The GPU uses optical flow and game motion vectors to synthesise new frames between two rendered ones. Frame rate shown on screen goes up a lot, but **input latency follows the rendered frame rate**, not the displayed one. Reflex reduces the queue to keep latency reasonable.

## When to use it

- **Super Resolution "Quality" mode**: almost always a good trade at 1440p and 4K.
- **Frame Generation**: best when the base frame rate is already about 60 fps; at 30 fps it feels laggy even if it looks smooth.
- Competitive shooters: prefer native or upscaling without frame generation.

## Competitors

| | Vendor | Hardware needs |
|---|---|---|
| DLSS | NVIDIA | RTX Tensor Cores |
| FSR 4 | AMD | Uses AI on RDNA 4; older FSR versions run on any GPU |
| XeSS | Intel | XMX units on Intel Arc, fallback path elsewhere |

## Common mistakes

- Reading frame-generation fps as if it were rendered fps.
- Turning on frame generation at a low base frame rate.
- Thinking DLSS only makes the image worse; at Quality settings it often beats native TAA.

## Follow-up questions

- [How does ray tracing work?](/interview/ray-tracing/)
- [What are Tensor Cores?](/interview/tensor-cores/)
- [RTX 5090 vs RTX 5080](/interview/nvidia-rtx-5090-vs-5080/)
