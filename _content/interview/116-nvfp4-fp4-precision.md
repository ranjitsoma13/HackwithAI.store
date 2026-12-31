---
title: What is FP4 (NVFP4), and how can AI run at 4-bit precision?
slug: nvfp4-fp4-precision
topic: GPUs & NVIDIA
level: Senior
description: FP4 and NVFP4 explained - the 4-bit E2M1 floating-point format, why it needs block scaling, MXFP4 (OCP microscaling) vs NVIDIA's NVFP4 with 16-element blocks and FP8 scales, how Blackwell Tensor Cores run it, accuracy trade-offs, and where FP4 is used for inference and training.
answer: FP4 is a 4-bit floating-point format with one sign bit, two exponent bits and one mantissa bit (E2M1), so it can represent only a handful of values. To make it usable, numbers are grouped into small blocks that share a scale factor. MXFP4, from the Open Compute Project, uses blocks of 32 values with a power-of-two scale; NVIDIA's NVFP4 uses blocks of 16 with a finer FP8 scale plus a per-tensor scale, which keeps accuracy closer to FP8. Blackwell Tensor Cores run FP4 natively at roughly twice FP8 throughput, cutting memory use and cost for inference.
field_note:
---

## Why fewer bits

- Half the memory of FP8 for weights, so larger models fit and fewer bytes are read per token.
- Tensor Core throughput roughly doubles each time precision halves.
- Lower energy per operation.

## The format

E2M1 can represent only these magnitudes: 0, 0.5, 1, 1.5, 2, 3, 4, 6. On its own that is far too coarse, so block scaling is essential.

| Format | Block size | Scale type | Notes |
|---|---|---|---|
| MXFP4 (OCP) | 32 elements | E8M0 (power of two) | Open standard, supported by several vendors |
| NVFP4 | 16 elements | FP8 E4M3 per block, plus FP32 per tensor | Finer scaling, better accuracy |

## Where it is used

- **Inference**: weights (and often activations) quantised to FP4 after training, with calibration. Many open models ship FP4 checkpoints.
- **Training**: research and production recipes now train in FP4 for most matrix multiplies, keeping sensitive parts (some layers, optimizer state, accumulations) in higher precision.

## Accuracy tricks

- Keep accumulation in FP32 inside Tensor Cores.
- Leave sensitive layers (embeddings, final layer, sometimes attention) in FP8 or BF16.
- Use calibration data or quantisation-aware training.
- Apply random rotations (Hadamard transforms) to spread outliers before quantising.

## Common mistakes

- Comparing FP4 FLOPS with FP8 or BF16 FLOPS as if they were the same work.
- Assuming FP4 is free accuracy-wise; always evaluate on your task.
- Confusing INT4 (integer, uniform steps) with FP4 (floating, non-uniform steps).

## Follow-up questions

- [What is quantization (INT8, FP8, FP4)?](/interview/quantization-int8-fp8-fp4/)
- [What is new in NVIDIA's Blackwell architecture?](/interview/nvidia-blackwell-architecture/)
- [What is the Transformer Engine and FP8?](/interview/transformer-engine-fp8/)
