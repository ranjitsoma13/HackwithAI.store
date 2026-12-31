---
title: What is memory coalescing in CUDA?
slug: cuda-memory-coalescing
topic: GPUs & NVIDIA
level: Mid
description: CUDA memory coalescing explained - how a warp's 32 loads combine into 32-byte sectors and 128-byte transactions, coalesced vs strided vs random access, structure-of-arrays vs array-of-structures, alignment, using shared memory to transpose, vectorised loads, and measuring efficiency in Nsight Compute.
answer: When the 32 threads of a warp load from global memory, the GPU combines their requests into as few memory transactions as possible. If consecutive threads read consecutive, aligned addresses, the warp's 32 four-byte loads become one 128-byte request (four 32-byte sectors): that is coalesced access, and it uses all the bytes fetched. If threads read with a large stride or randomly, each may need its own sector, wasting most of the bandwidth. Laying data out as structure-of-arrays and having thread i touch element i is the usual fix.
field_note:
---

## Good vs bad patterns

```c
// Coalesced: thread i reads element i
float v = x[blockIdx.x * blockDim.x + threadIdx.x];

// Strided: thread i reads element i*32 -> each thread hits a different sector
float v = x[(blockIdx.x * blockDim.x + threadIdx.x) * 32];
```

| Pattern | Sectors per warp (4-byte loads) | Efficiency |
|---|---|---|
| Consecutive, aligned | 4 | 100% |
| Consecutive, misaligned | 5 | ~80% |
| Stride 2 | 8 | 50% |
| Stride 32 or random | Up to 32 | ~12.5% |

## Array of structures vs structure of arrays

```c
struct P { float x, y, z, w; };
P pts[N];          // AoS: reading only .x strides by 16 bytes

struct Ps { float x[N], y[N], z[N], w[N]; };   // SoA: .x reads are contiguous
```

SoA layouts coalesce naturally when each thread processes one element.

## Fixes for awkward patterns

- **Transpose through shared memory**: load a tile with coalesced reads, then read it from shared memory in the needed order (pad to avoid bank conflicts).
- **Vectorised loads**: `float4` loads fetch 16 bytes per thread, reducing instruction count.
- **Reorder work** so neighbouring threads handle neighbouring data.
- **Read-only cache** (`__ldg`, `const __restrict__`) for scattered reads that are reused.

## Measuring

Nsight Compute reports "sectors per request" and global load efficiency. Ideal for 4-byte loads is 4 sectors per request.

## Common mistakes

- Indexing with `threadIdx.x` as the slow dimension of a 2D array.
- Assuming the L2 cache hides bad patterns; it helps reuse but not wasted bandwidth.

## Follow-up questions

- [What is the GPU memory hierarchy?](/interview/gpu-memory-hierarchy/)
- [What are CUDA streams?](/interview/cuda-streams-and-async/)
- [What is CUDA?](/interview/cuda-programming-model/)
