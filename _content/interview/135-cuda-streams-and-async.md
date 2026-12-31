---
title: What are CUDA streams, and how do you overlap copies with compute?
slug: cuda-streams-and-async
topic: GPUs & NVIDIA
level: Mid
description: CUDA streams and asynchronous execution explained - the default stream, creating streams, cudaMemcpyAsync with pinned memory, overlapping transfers and kernels with copy engines, events for timing and dependencies, CUDA graphs to cut launch overhead, and common synchronisation bugs.
answer: A CUDA stream is a queue of GPU work - kernel launches and memory copies - that runs in order. Work in different streams can run concurrently. By splitting data into chunks and issuing copy-in, kernel and copy-out for each chunk in different streams, the GPU's copy engines move one chunk while the SMs compute on another, hiding transfer time. This needs pinned (page-locked) host memory and the async APIs. Events mark points in a stream for timing and cross-stream dependencies, and CUDA graphs capture whole sequences to reduce CPU launch overhead.
field_note:
---

## Basic overlap pattern

```c
cudaStream_t s[2];
for (int i = 0; i < 2; i++) cudaStreamCreate(&s[i]);
// h_in, h_out allocated with cudaMallocHost (pinned)

for (int c = 0; c < nchunks; c++) {
    cudaStream_t st = s[c % 2];
    size_t off = c * chunk;
    cudaMemcpyAsync(d_in + off, h_in + off, chunk * sizeof(float),
                    cudaMemcpyHostToDevice, st);
    process<<<grid, block, 0, st>>>(d_in + off, d_out + off, chunk);
    cudaMemcpyAsync(h_out + off, d_out + off, chunk * sizeof(float),
                    cudaMemcpyDeviceToHost, st);
}
cudaDeviceSynchronize();
```

## Key rules

- **Pinned memory** is required for truly asynchronous copies; pageable memory forces a staging copy.
- **The legacy default stream** synchronises with other streams; use explicit streams or compile with per-thread default streams.
- GPUs have separate **copy engines** for host-to-device and device-to-host, so both directions can overlap with compute.

## Events

```c
cudaEvent_t start, stop;
cudaEventRecord(start, st);
kernel<<<g, b, 0, st>>>(...);
cudaEventRecord(stop, st);
cudaEventSynchronize(stop);
cudaEventElapsedTime(&ms, start, stop);
```

`cudaStreamWaitEvent` makes one stream wait for work in another without blocking the CPU.

## CUDA graphs

Launching many small kernels costs several microseconds of CPU time each. Capturing a sequence into a CUDA graph and replaying it cuts that overhead, which matters for LLM decoding where each step launches many small kernels.

## Common mistakes

- Using `cudaMemcpy` (synchronous) inside the loop, which serialises everything.
- Reading host results before synchronising the stream.
- Too many streams; two or three usually suffice to overlap.

## Follow-up questions

- [What is memory coalescing in CUDA?](/interview/cuda-memory-coalescing/)
- [What is CUDA?](/interview/cuda-programming-model/)
- [How does PCIe DMA work?](/interview/how-pcie-dma-works/)
