---
title: What is an NPU (neural processing unit), and why do new laptops and phones have one?
slug: npu-neural-processing-unit
topic: AI & machine learning
level: Junior
description: NPUs explained - dedicated low-power AI accelerators in phones and AI PCs, TOPS ratings and what they mean, NPU vs GPU vs CPU for local AI, examples (Apple Neural Engine, Qualcomm Hexagon, Intel and AMD XDNA NPUs), the Copilot+ 40 TOPS bar, and software support.
answer: An NPU is a small accelerator built into a system-on-chip to run neural networks at very low power. It uses arrays of multiply-accumulate units working on low-precision numbers (INT8, INT4, FP16), so tasks like background blur, live captions, photo processing and small on-device language models run without draining the battery or keeping the GPU busy. NPU performance is quoted in TOPS (trillions of operations per second); Microsoft's Copilot+ PC label requires at least 40.
field_note:
---

## CPU vs GPU vs NPU for AI on a device

| | CPU | Integrated GPU | NPU |
|---|---|---|---|
| Flexibility | Highest | High | Limited to supported model ops |
| AI throughput | Low | Medium to high | Medium |
| Power efficiency for AI | Poor | OK | **Best** |
| Good for | Small or unusual models | Bursty, heavy AI (image generation) | Always-on, sustained AI features |

## Examples

| Device | NPU | Typical rating |
|---|---|---|
| iPhone, Mac (Apple silicon) | Neural Engine | ~35-38 TOPS on recent chips |
| Snapdragon X laptops, Android phones | Qualcomm Hexagon | ~45 TOPS (Snapdragon X Elite) |
| Intel Core Ultra | Intel NPU | ~48 TOPS (Lunar Lake), more on Panther Lake |
| AMD Ryzen AI | XDNA 2 | ~50 TOPS and up |
| Google Pixel | TPU in the Tensor chip | - |

## What TOPS means, and doesn't

- TOPS counts INT8 (sometimes INT4) multiply-adds per second at peak.
- It ignores memory bandwidth, supported operators and software quality, so a "50 TOPS" NPU can be slower than a "40 TOPS" one on a real model.
- Vendors sometimes add CPU + GPU + NPU together into a "platform TOPS" figure.

## What runs on NPUs today

- Video calls: background blur, eye contact, noise suppression.
- Live captions and translation, transcription.
- Photo and video enhancement.
- Small on-device LLMs and assistants (a few billion parameters, quantised).
- Recall-style search over screen content, smart selection tools.

## Software

Apps reach the NPU through frameworks such as Core ML (Apple), Windows ML / ONNX Runtime with DirectML, Qualcomm AI Engine, Intel OpenVINO and AMD Ryzen AI software. Developer support is still uneven, which is the main limit on NPU usefulness.

## Common mistakes

- Comparing TOPS across vendors as if they were the same benchmark.
- Assuming every AI app uses the NPU; many still run on the GPU or CPU.
- Confusing NPUs with data center accelerators like TPUs or GPUs.

## Follow-up questions

- [What are AI chips: GPU, TPU, NPU, ASIC?](/interview/ai-chips-accelerators/)
- [What is edge AI?](/interview/edge-ai/)
- [Intel Core Ultra vs AMD Ryzen](/interview/intel-core-ultra-vs-amd-ryzen/)
