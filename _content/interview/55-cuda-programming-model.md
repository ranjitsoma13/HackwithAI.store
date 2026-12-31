---
title: What is CUDA, and how does its programming model work?
slug: cuda-programming-model
topic: GPUs & NVIDIA
level: Mid
description: CUDA explained - kernels, threads, blocks and grids, warps, the memory model (global, shared, registers), host-device transfers, streams, a vector-add example, why CUDA is NVIDIA's moat, and alternatives such as ROCm, SYCL and Triton.
answer: CUDA is NVIDIA's platform for running general-purpose code on its GPUs. You write a kernel - a function that runs once per thread - and launch it over a grid of thread blocks. Threads in a block run on one SM and can cooperate through fast shared memory; the hardware executes them in warps of 32. The CPU allocates GPU memory, copies data, launches kernels and synchronises. Around this sits a huge library ecosystem (cuBLAS, cuDNN, NCCL, TensorRT) that most AI frameworks build on.
field_note:
---

## The thread hierarchy

```
Grid   (whole kernel launch)
 └─ Block  (up to 1024 threads, runs on one SM, shares __shared__ memory)
     └─ Warp  (32 threads executing together)
         └─ Thread (own registers, own index)
```

## A complete example

```cuda
__global__ void vadd(const float *a, const float *b, float *c, int n)
{
    int i = blockIdx.x * blockDim.x + threadIdx.x;   // global thread index
    if (i < n)
        c[i] = a[i] + b[i];
}

int main()
{
    int n = 1 << 24;
    size_t bytes = n * sizeof(float);
    float *a, *b, *c;
    cudaMallocManaged(&a, bytes);                     // unified memory: CPU and GPU can access it
    cudaMallocManaged(&b, bytes);
    cudaMallocManaged(&c, bytes);
    for (int i = 0; i < n; i++) { a[i] = 1.0f; b[i] = 2.0f; }

    int threads = 256;
    int blocks = (n + threads - 1) / threads;
    vadd<<<blocks, threads>>>(a, b, c, n);            // launch is asynchronous
    cudaDeviceSynchronize();                          // wait for it

    cudaFree(a); cudaFree(b); cudaFree(c);
}
```

## Memory spaces

| Space | Scope | Speed |
|---|---|---|
| Registers | Thread | Fastest |
| Shared memory (`__shared__`) | Block | On-chip, ~100x faster than global |
| Global memory (HBM/GDDR) | All threads + host | High bandwidth, high latency |
| Constant / texture | All threads, read-only | Cached |
| Host memory | CPU | Over PCIe or NVLink-C2C; slow |

Performance tips interviewers like: **coalesce** global memory accesses (neighbouring threads read neighbouring addresses), tile data into shared memory, avoid warp divergence, and overlap copies with compute using **streams**.

## Why CUDA matters commercially

CUDA launched in 2007. Nearly every AI framework, research codebase and library is tuned for it first, and developers know it. That ecosystem, more than raw hardware, keeps NVIDIA dominant.

## Alternatives

| | From | Note |
|---|---|---|
| ROCm / HIP | AMD | CUDA-like API; HIP code can often be converted from CUDA |
| SYCL / oneAPI | Khronos / Intel | Standard C++ for many vendors |
| Triton | OpenAI, now widely used | Python-like language that compiles to fast GPU kernels |
| Vulkan / Metal compute | Khronos / Apple | Graphics-API compute shaders |

## Common mistakes

- Forgetting that kernel launches are asynchronous, then timing them without synchronising.
- Using fewer threads than the GPU can keep busy (low occupancy).
- Copying data back and forth to the CPU between every kernel.

## Follow-up questions

- [How is an NVIDIA GPU organised (SMs, warps, Tensor Cores)?](/interview/nvidia-gpu-architecture/)
- [What are Tensor Cores?](/interview/tensor-cores/)
- [What is GPU computing used for beyond graphics?](/interview/gpu-computing/)
