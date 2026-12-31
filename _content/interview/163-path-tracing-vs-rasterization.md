---
title: Path tracing vs rasterization - what is the difference?
slug: path-tracing-vs-rasterization
topic: GPUs & NVIDIA
level: Mid
description: Path tracing vs rasterization explained - projecting triangles to pixels vs simulating light paths, how games fake lighting with rasterization tricks, hybrid ray tracing, full path tracing in games (Cyberpunk 2077 Overdrive, Alan Wake 2), denoisers and ray reconstruction, costs, and why upscaling makes path tracing playable.
answer: Rasterization projects each triangle onto the screen and colours the pixels it covers; lighting, shadows and reflections are approximated with tricks such as shadow maps and screen-space reflections. Path tracing instead follows rays of light as they bounce around the scene, naturally producing correct shadows, reflections, indirect lighting and soft lighting from area lights. Path tracing is far more expensive and noisy, so games use few rays per pixel plus AI denoising and upscaling. Most games today are hybrids: rasterize the scene and ray trace selected effects.
field_note:
---

## Comparison

| | Rasterization | Ray tracing (hybrid) | Path tracing |
|---|---|---|---|
| Core idea | Triangles → pixels | Raster + rays for some effects | Simulate many light bounces per pixel |
| Lighting | Approximated (shadow maps, SSAO, probes) | Accurate for chosen effects | Physically based, unified |
| Cost | Low | Medium-high | Very high |
| Noise | None | Some | Heavy without denoising |
| Used in | Most games | Many modern games | A few showcase modes, film, offline renderers |

## How path tracing works

1. Shoot a ray from the camera through each pixel.
2. At the hit point, sample a direction based on the material and shoot a new ray.
3. Repeat for several bounces, adding light found along the path.
4. Average many paths per pixel; with few samples, the image is noisy.

## Making it real time

- **Low sample counts** (one or two paths per pixel).
- **Denoisers** and **ray reconstruction** (DLSS Ray Reconstruction uses a neural network to denoise and upscale together).
- **Upscaling and frame generation** to render fewer pixels.
- **ReSTIR**-style resampling to reuse light samples across pixels and frames.

## Where each fits

- Rasterization: competitive games, mobile, VR where frame rate matters most.
- Path tracing: high-end PC modes, film and product rendering, where realism matters most.

## Common mistakes

- Thinking "RTX on" always means full path tracing; most games ray trace only some effects.
- Judging path tracing performance without upscaling enabled.

## Follow-up questions

- [How does ray tracing work?](/interview/ray-tracing/)
- [What is a BVH?](/interview/bvh-acceleration-structure/)
- [What is DLSS?](/interview/dlss/)
