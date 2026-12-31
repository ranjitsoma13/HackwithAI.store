---
title: What is mixed-precision training?
slug: mixed-precision-training
topic: GPUs & NVIDIA
level: Mid
description: Mixed-precision training explained - running matrix multiplies in FP16, BF16 or FP8 while keeping master weights and accumulations in FP32, loss scaling for FP16, why BF16 became the default, FP8 with per-tensor or block scaling, PyTorch autocast, speed and memory gains, and stability pitfalls.
answer: Mixed-precision training does most of the heavy math - matrix multiplications and convolutions - in a low-precision format such as BF16, FP16 or FP8, which Tensor Cores run many times faster than FP32 and which halves or quarters memory traffic. Sensitive parts stay in higher precision: a master copy of the weights and optimizer state in FP32, accumulation inside Tensor Cores in FP32, and certain operations like softmax and normalisation. FP16 needs loss scaling to avoid gradients underflowing; BF16 has FP32's exponent range, so it usually doesn't, which is why it became the default for training large models.
field_note:
---

## Formats

| Format | Bits (sign/exp/mantissa) | Range | Notes |
|---|---|---|---|
| FP32 | 1/8/23 | Wide | Baseline |
| FP16 | 1/5/10 | Narrow (max ~65,504) | Needs loss scaling |
| BF16 | 1/8/7 | Same as FP32 | Less precision, no loss scaling usually |
| FP8 E4M3 / E5M2 | 1/4/3, 1/5/2 | Very narrow | Needs scaling per tensor or block |

## How it works

1. Keep FP32 master weights.
2. Cast weights and activations to BF16/FP16 for the forward and backward pass.
3. Tensor Cores multiply in low precision and accumulate in FP32.
4. Gradients update the FP32 master weights.

## In PyTorch

```python
scaler = torch.amp.GradScaler()           # needed for FP16, not BF16
for x, y in loader:
    with torch.autocast("cuda", dtype=torch.bfloat16):
        loss = model(x).loss
    loss.backward()
    optimizer.step(); optimizer.zero_grad()
```

## Benefits

- 2x or more throughput on Tensor Cores vs TF32/FP32.
- Lower memory for activations, so bigger batches or models.

## Pitfalls

- FP16 overflow/underflow without loss scaling: NaNs or zero gradients.
- Reductions (sums, norms) in low precision lose accuracy; frameworks keep them in FP32.
- FP8 needs good scaling recipes (Transformer Engine, block-scaled formats).

## Common mistakes

- Storing optimizer state in BF16 without understanding the accuracy impact.
- Comparing training speed between runs with different precisions without checking final accuracy.

## Follow-up questions

- [What is the Transformer Engine and FP8?](/interview/transformer-engine-fp8/)
- [What are Tensor Cores?](/interview/tensor-cores/)
- [What is FP4 (NVFP4)?](/interview/nvfp4-fp4-precision/)
