---
title: What is FlashAttention, and why is it faster?
slug: flash-attention
topic: AI & machine learning
level: Senior
description: FlashAttention explained - why standard attention is memory-bound because it writes the full N x N score matrix to HBM, tiling queries, keys and values into on-chip SRAM, the online softmax trick, recomputation in the backward pass, exact results with lower memory, FlashAttention-2 and -3 improvements, and impact on long context.
answer: Standard attention computes an N x N matrix of scores between all tokens, writes it to GPU memory, applies softmax, reads it back and multiplies by the values. For long sequences, moving that huge matrix through HBM dominates run time and memory. FlashAttention computes exactly the same result but processes queries, keys and values in tiles that fit in on-chip shared memory, using an "online softmax" that updates running maximums and sums as each tile arrives. The full score matrix is never stored, so memory use grows linearly instead of quadratically and attention runs several times faster.
field_note:
---

## Standard attention

```
S = Q K^T          (N x N, written to HBM)
P = softmax(S)     (read and write N x N)
O = P V            (read N x N)
```

Compute is O(N² d), but HBM traffic of the N x N matrices is the real bottleneck.

## FlashAttention's idea

1. Split Q into blocks and K, V into blocks sized to fit SRAM.
2. For each Q block, loop over K/V blocks: compute partial scores, update a running row maximum and sum (online softmax), and accumulate the output.
3. Write only the final output (N x d) to HBM.
4. In the backward pass, recompute scores from Q, K, V instead of storing them: extra FLOPs, far less memory traffic.

## Results

- Exact attention (not an approximation).
- Memory O(N) instead of O(N²) for the scores.
- Large speedups for training and prefill, enabling long contexts.

## Versions

| Version | Improvement |
|---|---|
| FlashAttention | Tiling + online softmax + recomputation |
| FlashAttention-2 | Better work partitioning and parallelism across sequence length |
| FlashAttention-3 | Hopper features: asynchronous TMA copies, warp specialisation, FP8 |

Similar kernels exist in cuDNN, PyTorch's `scaled_dot_product_attention`, and decoding-focused variants (FlashDecoding, FlashInfer).

## Common mistakes

- Thinking FlashAttention changes the model's maths; it changes the kernel, not the output.
- Expecting large speedups for very short sequences, where attention is a small share of time.

## Follow-up questions

- [What is the transformer architecture?](/interview/transformer-architecture/)
- [What is the GPU memory hierarchy?](/interview/gpu-memory-hierarchy/)
- [What is the KV cache?](/interview/kv-cache/)
