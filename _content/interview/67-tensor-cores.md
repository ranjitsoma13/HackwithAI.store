---
title: What are Tensor Cores, and why do they matter for AI?
slug: tensor-cores
topic: GPUs & NVIDIA
level: Mid
description: NVIDIA Tensor Cores explained - matrix multiply-accumulate hardware, supported precisions from FP64 to FP4, mixed precision and the Transformer Engine, structured sparsity, how CUDA libraries use them, and how they compare with CUDA cores and TPU systolic arrays.
answer: Tensor Cores are units inside each NVIDIA SM that perform a small matrix multiply-accumulate (D = A x B + C) in a single operation, instead of one multiply-add per thread like a CUDA core. That makes them roughly an order of magnitude faster for the matrix maths at the heart of neural networks. Each generation adds lower-precision formats - FP16, BF16, TF32, FP8 and now FP4 - which double throughput at each step. Libraries like cuBLAS, cuDNN and PyTorch use them automatically.
field_note:
---

## What they compute

```
D (16x8) = A (16x16) x B (16x8) + C (16x8)    (example tile shape)
```

A warp of threads cooperatively loads matrix tiles into registers and issues a matrix instruction. The Tensor Core does the whole tile at once, accumulating in higher precision (often FP32) to keep accuracy.

## Precision by generation

| Generation | Architecture | New formats |
|---|---|---|
| 1st | Volta (V100) | FP16 |
| 2nd | Turing (RTX 20) | INT8, INT4 |
| 3rd | Ampere (A100, RTX 30) | TF32, BF16, FP64, 2:4 sparsity |
| 4th | Hopper (H100), Ada (RTX 40) | FP8, Transformer Engine |
| 5th | Blackwell (B200, RTX 50) | FP4, FP6, micro-scaling (NVFP4) |

## Why lower precision works

- Neural networks tolerate noise; weights and activations rarely need 32-bit precision.
- Halving the bits doubles the operations per clock **and** halves memory traffic.
- **Transformer Engine** and micro-scaling formats keep a scale factor per block of values, so FP8 or FP4 can cover the needed range with little accuracy loss.

## Structured sparsity

With **2:4 sparsity**, two out of every four weights are zero in a fixed pattern. Tensor Cores skip them, doubling throughput for pruned models. Peak "sparse" numbers on spec sheets assume this.

## Tensor Cores vs CUDA cores vs systolic arrays

| | CUDA core | Tensor Core | TPU systolic array |
|---|---|---|---|
| Work per instruction | One multiply-add per thread | A matrix tile | Streams a whole large matrix through a grid |
| Flexibility | Any code | Matrix ops | Matrix ops |
| Where | Every NVIDIA GPU | NVIDIA since Volta | Google TPUs |

## Common mistakes

- Comparing sparse peak TFLOPS with dense numbers from another chip.
- Assuming all code benefits. Only matrix-heavy work (and convolutions) uses Tensor Cores.
- Using FP32 everywhere in training and wondering why the GPU is slow; mixed precision (BF16/FP8) is standard.

## Follow-up questions

- [How is an NVIDIA GPU organised?](/interview/nvidia-gpu-architecture/)
- [What is the transformer architecture?](/interview/transformer-architecture/)
- [How does the CUDA programming model work?](/interview/cuda-programming-model/)
