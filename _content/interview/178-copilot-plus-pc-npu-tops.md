---
title: What is a Copilot+ PC, and what does the 40 TOPS NPU requirement mean?
slug: copilot-plus-pc-npu-tops
topic: AI & machine learning
level: Junior
description: Copilot+ PCs explained - Microsoft's AI PC category requiring an NPU with 40+ TOPS, 16 GB RAM and 256 GB storage, which chips qualify (Snapdragon X, AMD Ryzen AI 300, Intel Core Ultra 200V and newer), what runs on the NPU (Windows Studio Effects, Recall, live captions, local models), and how much it matters in practice.
answer: Copilot+ PC is Microsoft's label for Windows laptops that can run AI features locally. The main requirement is a neural processing unit (NPU) capable of at least 40 trillion operations per second (TOPS), plus at least 16 GB of RAM and 256 GB of storage. Qualifying chips include Qualcomm Snapdragon X, AMD Ryzen AI 300-series and newer, and Intel Core Ultra 200V (Lunar Lake) and newer. The NPU runs features like Windows Studio Effects, live captions with translation, image tools and small local models at low power, leaving the CPU and GPU free and saving battery.
field_note:
---

## Requirements

| Item | Minimum |
|---|---|
| NPU | 40+ TOPS (INT8) |
| Memory | 16 GB |
| Storage | 256 GB SSD |

## Qualifying chip families (examples)

| Vendor | Chips | NPU class |
|---|---|---|
| Qualcomm | Snapdragon X Elite / Plus and newer | ~45 TOPS |
| AMD | Ryzen AI 300 series and newer | ~50 TOPS |
| Intel | Core Ultra 200V (Lunar Lake), Core Ultra Series 3 (Panther Lake) | ~48-50 TOPS |

## What runs on the NPU

- Background blur, eye contact and framing in video calls (Studio Effects).
- Live captions with translation.
- Image generation and editing features in Windows apps.
- Recall (screenshot history search) and on-device search.
- Developer models via Windows ML, ONNX Runtime and vendor SDKs.

## Does it matter?

- **Battery life**: the main win; NPUs run continuous AI tasks at a few watts.
- **Performance**: for larger local LLMs, the GPU (or memory bandwidth) often matters more than NPU TOPS.
- **Software**: still maturing; many AI apps use the GPU or cloud instead.

## Common mistakes

- Comparing NPU TOPS with GPU TFLOPS as if they measure the same thing.
- Buying for NPU TOPS when your workload actually needs GPU power or more RAM.

## Follow-up questions

- [What is an NPU?](/interview/npu-neural-processing-unit/)
- [TOPS vs TFLOPS](/interview/tops-vs-tflops/)
- [What is edge AI?](/interview/edge-ai/)
