---
title: TOPS vs TFLOPS - how do you compare AI chip performance numbers?
slug: tops-vs-tflops
topic: AI & machine learning
level: Junior
description: TOPS vs TFLOPS explained - trillions of integer vs floating-point operations per second, why one multiply-accumulate counts as two operations, how precision (FP64 to FP4, INT8) and sparsity change the numbers, peak vs sustained performance, and how to compare NPUs, GPUs and accelerators fairly.
answer: TFLOPS means trillions of floating-point operations per second; TOPS means trillions of operations per second, usually integer operations such as INT8. Both are peak numbers: the most the hardware could do if every unit were busy every cycle. They depend heavily on precision - halving the bits often doubles the number - and on whether "sparsity" is included, which doubles it again. To compare chips, match the precision, dense vs sparse, and remember that real AI performance is often limited by memory bandwidth and software, not peak operations.
field_note:
---

## How the numbers are calculated

`peak ops/s = number of MAC units x 2 (multiply + add) x clock frequency`

A chip with 16,384 INT8 MAC units at 1.5 GHz: 16,384 x 2 x 1.5 x 10^9 ≈ 49 TOPS.

## Precision changes everything

| Precision | Typical use | Relative throughput (same hardware) |
|---|---|---|
| FP64 | Scientific HPC | Lowest |
| FP32 / TF32 | General compute, older training | Low |
| BF16 / FP16 | Training, inference | 1x (baseline for AI) |
| FP8 / INT8 | Inference, newer training | ~2x |
| FP4 / INT4 | Inference | ~4x |

## Watch for

- **Sparsity**: "with sparsity" numbers assume 2:4 pruned models; divide by two for dense.
- **Which units**: NPU TOPS vs whole-SoC "platform TOPS" (CPU + GPU + NPU added together).
- **Sustained vs peak**: thermal and power limits reduce clocks under long loads.
- **Utilisation**: LLM decoding may use under 10-30% of peak because it waits on memory.

## Better comparisons

- Benchmarks on your model: tokens per second, latency, images per second (MLPerf results help).
- Memory bandwidth and capacity.
- Performance per watt and per dollar.

## Common mistakes

- Comparing an NPU's INT8 TOPS with a GPU's FP16 TFLOPS.
- Comparing sparse FP4 on one chip with dense FP8 on another.

## Follow-up questions

- [What is a Copilot+ PC?](/interview/copilot-plus-pc-npu-tops/)
- [What is 2:4 structured sparsity?](/interview/sparsity-2-4-structured/)
- [What are AI chips and accelerators?](/interview/ai-chips-accelerators/)
