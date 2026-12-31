---
title: What is 2:4 structured sparsity on GPUs?
slug: sparsity-2-4-structured
topic: GPUs & NVIDIA
level: Senior
description: 2:4 structured sparsity explained - keeping 2 non-zero values in every group of 4 weights, how sparse Tensor Cores skip zeros for up to 2x throughput, compressed storage with metadata, pruning and fine-tuning to recover accuracy, why marketing "sparse FLOPS" are double dense numbers, and when sparsity actually helps.
answer: Since the A100, NVIDIA Tensor Cores support 2:4 structured sparsity: in every group of four consecutive weights, at most two are non-zero. The hardware stores only the two non-zero values plus small index metadata and skips the zeros, doubling peak matrix-multiply throughput and halving weight memory. To use it, a trained model is pruned to the 2:4 pattern and usually fine-tuned to recover accuracy. Spec sheets often quote "with sparsity" FLOPS that are twice the dense number, but real workloads see that gain only if the model is actually pruned this way.
field_note:
---

## The pattern

```
dense weights:  [0.7, 0.1, -0.4, 0.05 | 0.2, -0.9, 0.0, 0.3]
2:4 pruned:     [0.7,  0 , -0.4,  0   |  0 , -0.9,  0 , 0.3]
stored:         values [0.7, -0.4, -0.9, 0.3] + 2-bit indices per value
```

## Why structured, not random

Random (unstructured) sparsity is hard for hardware to exploit efficiently because zeros land unpredictably. A fixed 2-of-4 pattern lets the Tensor Core route the right activation values to the multipliers with simple multiplexers.

## Using it

1. Train a dense model.
2. Prune: in each group of four, keep the two largest-magnitude weights (or use smarter criteria).
3. Fine-tune with the mask fixed to recover accuracy.
4. Deploy with libraries that support sparse Tensor Cores (cuSPARSELt, TensorRT).

## When it helps

- Large matrix multiplies where Tensor Core throughput is the bottleneck (prefill, training-like workloads).
- Less helpful when the workload is memory-bandwidth bound, though halved weight size still reduces traffic.

## Reading spec sheets

"FP4 X PFLOPS (sparse)" usually means the dense figure is half that. Always compare dense with dense.

## Common mistakes

- Expecting a 2x speed-up on an unpruned model.
- Assuming pruning has no accuracy cost; it depends on the model and fine-tuning.

## Follow-up questions

- [What are Tensor Cores?](/interview/tensor-cores/)
- [How do pruning and distillation compress models?](/interview/model-compression-pruning-distillation/)
- [What is quantization?](/interview/quantization-int8-fp8-fp4/)
