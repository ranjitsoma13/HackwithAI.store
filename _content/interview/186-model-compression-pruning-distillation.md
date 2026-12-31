---
title: How do you shrink AI models? Pruning, distillation and quantization explained
slug: model-compression-pruning-distillation
topic: AI & machine learning
level: Mid
description: Model compression explained - quantization, unstructured and structured pruning, knowledge distillation from a teacher to a smaller student, low-rank factorisation, efficient architectures, how to combine them for edge and data center deployment, and how to measure the accuracy trade-off.
answer: Model compression makes a trained model smaller and faster while keeping most of its accuracy. Quantization stores numbers with fewer bits. Pruning removes weights, neurons, attention heads or whole layers that contribute little. Knowledge distillation trains a smaller "student" model to imitate a larger "teacher's" outputs, transferring much of its ability. These are often combined - for example distil to a smaller architecture, prune, then quantize to 8 or 4 bits - to fit models onto phones, microcontrollers or cheaper GPUs.
field_note:
---

## Techniques

| Technique | What it does | Typical gain |
|---|---|---|
| Quantization | 16-bit → 8/4-bit weights and activations | 2-4x smaller, faster on supporting hardware |
| Unstructured pruning | Zero individual weights | Smaller only with sparse storage; speed needs special hardware |
| Structured pruning | Remove channels, heads, layers | Real speedups on any hardware |
| 2:4 sparsity | Hardware-friendly pattern | Up to 2x on sparse Tensor Cores |
| Distillation | Student learns from teacher outputs | Much smaller model with most of the quality |
| Low-rank factorisation | Replace a big matrix with two thin ones | Fewer parameters and FLOPs |

## Distillation in practice

- Train the student on the teacher's output probabilities ("soft labels") rather than only hard labels; they carry more information.
- For LLMs, generate large synthetic datasets with the teacher, or match logits directly.
- Many small open models are distilled from larger ones.

## A typical edge pipeline

1. Choose an efficient architecture for the target (e.g. MobileNet-style for vision, small transformer for text).
2. Distil from a large model.
3. Prune structurally and fine-tune.
4. Quantize to INT8 with calibration data (or QAT).
5. Compile for the target (TensorRT, TFLite/LiteRT, ONNX Runtime, vendor NPU SDK).

## Measuring trade-offs

Evaluate accuracy on the real task, plus latency, memory and energy on the actual device - not just parameter count.

## Common mistakes

- Expecting unstructured sparsity to speed up inference on hardware that ignores zeros.
- Compressing aggressively without a held-out evaluation set.

## Follow-up questions

- [What is quantization?](/interview/quantization-int8-fp8-fp4/)
- [What is TinyML?](/interview/tinyml-microcontrollers/)
- [What is edge AI?](/interview/edge-ai/)
