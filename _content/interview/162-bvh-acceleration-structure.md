---
title: What is a BVH, and how do GPUs accelerate ray tracing?
slug: bvh-acceleration-structure
topic: GPUs & NVIDIA
level: Senior
description: Bounding volume hierarchies explained - why testing every ray against every triangle is too slow, building a tree of bounding boxes, ray traversal, bottom-level and top-level acceleration structures (BLAS/TLAS) in DXR and Vulkan, RT cores doing box and triangle intersection in hardware, rebuild vs refit for animation, and performance tips.
answer: A scene can have millions of triangles, and a frame needs millions of rays, so testing each ray against every triangle is impossible in real time. A bounding volume hierarchy (BVH) groups triangles into nested boxes: a ray that misses a box can skip everything inside it, so finding the closest hit takes roughly logarithmic rather than linear time. In DirectX Raytracing and Vulkan, each mesh gets a bottom-level structure (BLAS) and the scene's instances form a top-level structure (TLAS). NVIDIA RT cores and other vendors' ray accelerators traverse the BVH and test ray-box and ray-triangle intersections in hardware.
field_note:
---

## How traversal works

```
root box
 ├── box A (ray misses -> skip whole subtree)
 └── box B (ray hits)
      ├── box B1 -> triangles (test)
      └── box B2 -> triangles (test)
```

The traversal keeps the closest hit found so far and skips boxes farther away than that hit.

## Two levels

| Level | Contains | Updated when |
|---|---|---|
| BLAS (bottom-level) | Triangles of one mesh | Mesh geometry changes |
| TLAS (top-level) | Instances of BLASes with transforms | Objects move; rebuilt every frame (cheap) |

## Hardware support

- **NVIDIA RT cores** (since Turing): BVH traversal and ray-triangle tests; newer generations add features such as motion blur support, opacity micromaps and better handling of complex geometry.
- **AMD** ray accelerators in RDNA, enhanced in RDNA 4.
- **Intel Arc** ray tracing units.
Shaders still run for hits (shading, materials) and for custom intersection or any-hit logic.

## Building and updating

- **Build**: high-quality builds (SAH heuristics) are slower but trace faster; fast builds suit dynamic objects.
- **Refit**: update box bounds for deforming meshes without changing tree structure; quality degrades over time, so periodic rebuilds are needed.
- **Compaction** reduces BLAS memory after building.

## Performance tips

- Mark opaque geometry as opaque to skip any-hit shaders.
- Use instancing for repeated objects.
- Keep alpha-tested foliage under control; it forces shader calls during traversal.

## Common mistakes

- Rebuilding every BLAS every frame.
- Ignoring BVH memory, which can be hundreds of MB in large scenes.

## Follow-up questions

- [How does ray tracing work?](/interview/ray-tracing/)
- [Path tracing vs rasterization](/interview/path-tracing-vs-rasterization/)
- [How is an NVIDIA GPU organised?](/interview/nvidia-gpu-architecture/)
