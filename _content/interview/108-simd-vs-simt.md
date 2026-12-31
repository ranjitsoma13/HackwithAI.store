---
title: SIMD vs SIMT - what is the difference?
slug: simd-vs-simt
topic: GPUs & NVIDIA
level: Mid
description: SIMD vs SIMT explained - CPU vector instructions (SSE, AVX-512, Arm NEON and SVE) vs the GPU single-instruction multiple-threads model, how each handles branches and memory, what the programmer writes, and why GPUs chose SIMT.
answer: Both apply one instruction to many data elements at once. SIMD (single instruction, multiple data) is how CPUs do it: one thread issues explicit vector instructions such as AVX-512 that operate on a fixed-width register of, say, 16 floats. SIMT (single instruction, multiple threads) is the GPU model: the programmer writes scalar code for one thread, and the hardware groups 32 threads into a warp that executes in lockstep. SIMT handles branches and scattered memory access automatically, at the cost of divergence when threads disagree.
field_note:
---

## Side by side

| | SIMD (CPU) | SIMT (GPU) |
|---|---|---|
| Programmer writes | Vector code or intrinsics (or relies on auto-vectorisation) | Scalar code for one thread |
| Width | Fixed by the ISA: 128-bit NEON, 256-bit AVX2, 512-bit AVX-512, scalable SVE | Warp of 32 threads (wavefront of 32 or 64 on AMD) |
| Branches | Programmer uses masks or blends | Hardware masks inactive threads automatically |
| Memory access | Contiguous loads easiest; gathers are slower | Each thread computes its own address; hardware coalesces |
| Latency hiding | Out-of-order execution, caches | Thousands of threads switched in by the scheduler |

## Example: adding two arrays

CPU with AVX (one thread, 8 floats per instruction):

```c
for (int i = 0; i < n; i += 8) {
    __m256 a = _mm256_loadu_ps(&x[i]);
    __m256 b = _mm256_loadu_ps(&y[i]);
    _mm256_storeu_ps(&z[i], _mm256_add_ps(a, b));
}
```

GPU with CUDA (one element per thread):

```c
__global__ void add(const float *x, const float *y, float *z, int n) {
    int i = blockIdx.x * blockDim.x + threadIdx.x;
    if (i < n) z[i] = x[i] + y[i];
}
```

## Why GPUs chose SIMT

It is easier to program (write one thread, launch millions), it scales across GPU generations without recompiling for a new width, and it lets each thread follow its own control flow when needed. Underneath, a warp is still executed by SIMD-style hardware lanes.

## Common mistakes

- Saying GPUs have no SIMD; SIMT is a programming model on top of wide SIMD execution units.
- Assuming CPU SIMD is irrelevant for AI; inference libraries on CPUs rely heavily on AVX-512, AMX and Arm SVE.
- Ignoring divergence on GPUs or masking cost on CPUs.

## Follow-up questions

- [What is warp divergence, and what is occupancy?](/interview/warp-divergence-and-occupancy/)
- [When does a CPU beat a GPU?](/interview/when-cpu-beats-gpu/)
- [What is a GPU, and how is it different from a CPU?](/interview/gpu-vs-cpu/)
