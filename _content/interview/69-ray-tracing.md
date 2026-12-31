---
title: How does ray tracing work in games and GPUs?
slug: ray-tracing
topic: GPUs & NVIDIA
level: Junior
description: Ray tracing explained - rasterization vs ray tracing, rays, bounces and BVH acceleration structures, what RT cores accelerate, hybrid rendering vs full path tracing, denoising, performance cost, and why AI upscaling made real-time ray tracing practical.
answer: Rasterization projects triangles onto the screen and fakes lighting with tricks. Ray tracing simulates light by casting rays from the camera into the scene, finding which surface each ray hits, then casting more rays toward lights and reflections to work out shadows, reflections and global illumination. GPUs speed this up with a bounding volume hierarchy (BVH) and dedicated RT cores that test rays against boxes and triangles. Real-time games trace only a few rays per pixel and rely on AI denoising and upscaling to clean up the image.
field_note:
---

## Rasterization vs ray tracing

| | Rasterization | Ray tracing |
|---|---|---|
| Approach | Draw each triangle onto pixels | Follow rays of light through the scene |
| Shadows, reflections | Approximated (shadow maps, screen-space reflections) | Physically based |
| Cost | Cheap, mature hardware | Expensive; needs acceleration |
| Used | Every game | Added on top (hybrid) or for everything (path tracing) |

## How a ray is traced

1. Shoot a **primary ray** from the camera through a pixel.
2. Find the nearest surface it hits.
3. From there, shoot **secondary rays**: toward lights (shadows), in the mirror direction (reflections), or randomly (diffuse bounce lighting).
4. Combine the results to get the pixel's colour.

**Path tracing** follows many random bounces per pixel to capture all light transport; film renderers do this with thousands of samples per pixel.

## Making it fast: BVH and RT cores

- Testing each ray against millions of triangles would be hopeless. A **BVH** (bounding volume hierarchy) groups triangles into nested boxes, so a ray skips whole branches it doesn't touch.
- **RT cores** (NVIDIA), Ray Accelerators (AMD) and Intel's RTU hardware run box and triangle intersection tests in fixed-function logic, while shader cores handle materials.

## Why games are only now using it widely

Games can afford roughly 1-2 rays per pixel per frame, which gives a noisy image. Two things fix that:

- **Denoisers** (including AI-based ones like DLSS Ray Reconstruction) reconstruct clean lighting from few samples.
- **Upscaling and frame generation** recover the frame rate lost to ray tracing.

## Common mistakes

- Thinking ray tracing replaces rasterization in current games; most use a hybrid.
- Comparing "RT on" benchmarks without noting whether upscaling was enabled.
- Assuming RT cores do all the work; shading the hit points is often the bigger cost.

## Follow-up questions

- [What is DLSS?](/interview/dlss/)
- [How is an NVIDIA GPU organised?](/interview/nvidia-gpu-architecture/)
- [What is a digital twin? (another big user of real-time rendering)](/interview/digital-twin/)
