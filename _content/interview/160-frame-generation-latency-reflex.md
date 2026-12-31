---
title: Does frame generation add input lag? DLSS Frame Generation and Reflex explained
slug: frame-generation-latency-reflex
topic: GPUs & NVIDIA
level: Mid
description: Frame generation and latency explained - how DLSS Frame Generation and Multi Frame Generation insert AI-generated frames between rendered ones, why that raises displayed FPS but not responsiveness, the extra latency from holding a frame, NVIDIA Reflex and Reflex 2 frame warp, and when frame generation is a good idea.
answer: Frame generation renders a frame, holds it briefly, and uses AI to create one or more extra frames between it and the previous frame. The screen shows a much higher frame rate, but the game still samples your input only on rendered frames, and holding a frame to interpolate adds some latency. NVIDIA pairs frame generation with Reflex, which removes the render queue between CPU and GPU to cut latency, so total lag is often similar to playing without frame generation. It feels best when the base frame rate is already reasonable (around 60 FPS or more).
field_note:
---

## How it works

```
rendered frame N-1 ... rendered frame N
             generated frame(s) in between (optical flow + AI model)
```

- **DLSS 3 Frame Generation**: one generated frame per rendered frame.
- **DLSS 4 Multi Frame Generation** (RTX 50): up to three generated frames per rendered frame.
- Uses motion vectors from the game plus optical flow to predict pixel movement.

## Why FPS goes up but responsiveness doesn't

Input is processed only when the game renders a real frame. If the base rate is 40 FPS, the game responds at 40 FPS timing even if the display shows 160 FPS. Interpolation also needs the next real frame before showing the in-between frames, adding delay.

## Reflex

- **Reflex** synchronises CPU and GPU so frames don't wait in a queue, cutting system latency.
- **Reflex 2 Frame Warp** updates the latest frame using the newest mouse input just before display.
- Frame generation automatically enables Reflex in supported games.

## When to use it

| Base FPS | Recommendation |
|---|---|
| 60+ | Good: smoother motion, small latency cost |
| 30-50 | Usable for single-player games; noticeable lag and artifacts |
| Under 30 | Poor: high latency and more visible artifacts |
| Competitive shooters | Often better off, prioritising raw FPS and lowest latency |

## Artifacts

Fast motion, UI elements and disoccluded areas can show ghosting or smearing in generated frames.

## Common mistakes

- Comparing frame-generated FPS with native FPS as equal performance.
- Turning it on at very low base frame rates.

## Follow-up questions

- [What is DLSS?](/interview/dlss/)
- [DLSS vs FSR vs XeSS](/interview/dlss-vs-fsr-vs-xess/)
- [GeForce RTX 5090 vs RTX 5080](/interview/nvidia-rtx-5090-vs-5080/)
