---
title: What is NVIDIA's Transformer Engine, and how does FP8 training work?
slug: transformer-engine-fp8
topic: GPUs & NVIDIA
level: Senior
description: NVIDIA Transformer Engine explained - FP8 formats E4M3 and E5M2, per-tensor scaling with delayed scaling from amax history, which layers run in FP8, the Transformer Engine library for PyTorch and JAX, Blackwell's block-scaled MXFP8 and NVFP4, speed and memory gains, and accuracy pitfalls.
answer: The Transformer Engine is a combination of Hopper (and later) Tensor Core support for FP8 and a software library that manages FP8 safely. FP8 has very little range, so each tensor is multiplied by a scale factor chosen from recent maximum absolute values (amax history) before being cast to FP8, and divided back afterwards. Forward activations and weights typically use E4M3 (more precision) and gradients E5M2 (more range). Matrix multiplies run in FP8 with FP32 accumulation, while sensitive operations stay in BF16 or FP32. Blackwell moves to finer block-level scaling (MXFP8, NVFP4).
field_note:
---

## FP8 formats

| Format | Exponent / mantissa | Max value | Typical use |
|---|---|---|---|
| E4M3 | 4 / 3 | 448 | Weights, activations (forward) |
| E5M2 | 5 / 2 | 57,344 | Gradients (backward) |

## Scaling

- **Per-tensor delayed scaling** (Hopper era): keep a history of each tensor's absolute maximum over recent steps and pick a scale so values fill the FP8 range without overflow.
- **Block scaling** (Blackwell, MXFP8): small blocks (32 values) share a scale, handling outliers much better and simplifying recipes.

## What runs in FP8

- Linear layers (QKV projections, attention output, MLP) - most of the compute.
- Often kept higher precision: embeddings, final output layer, softmax, layer norm, optimizer state and master weights.

## Using the library

```python
import transformer_engine.pytorch as te
from transformer_engine.common.recipe import DelayedScaling

layer = te.Linear(4096, 4096)
with te.fp8_autocast(enabled=True, fp8_recipe=DelayedScaling()):
    y = layer(x)
```

Frameworks such as Megatron-Core and NeMo integrate it.

## Gains

- Up to ~2x Tensor Core throughput vs BF16 on Hopper.
- Less memory traffic for activations.
- End-to-end training speedups are smaller than 2x because not everything runs in FP8.

## Pitfalls

- Loss spikes or divergence with poor scaling or outlier-heavy layers.
- Mismatched recipes between training and evaluation.

## Common mistakes

- Expecting the full 2x end-to-end.
- Turning FP8 on for every layer without checking loss curves.

## Follow-up questions

- [What is mixed-precision training?](/interview/mixed-precision-training/)
- [What is FP4 (NVFP4)?](/interview/nvfp4-fp4-precision/)
- [NVIDIA H100 vs H200](/interview/nvidia-h100-vs-h200/)
