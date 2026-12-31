---
title: What is edge AI, and when should AI run on the device instead of the cloud?
slug: edge-ai
topic: AI & machine learning
level: Junior
description: Edge AI explained - running AI models on devices like phones, cameras, cars, robots and factory gateways, benefits (latency, privacy, bandwidth, offline use), hardware (NPUs, Jetson, microcontrollers), model compression with quantisation and pruning, and hybrid edge-cloud designs.
answer: Edge AI means running machine learning models on or near the device that produces the data - a phone, camera, car, robot or industrial gateway - instead of sending everything to a cloud data center. It cuts latency, keeps data private, saves network bandwidth and works offline. The trade-off is limited power, memory and compute, so edge models are smaller and heavily optimised, using quantisation, pruning and dedicated NPUs or embedded GPUs.
field_note:
---

## Why run AI at the edge

| Benefit | Example |
|---|---|
| **Low latency** | A car's emergency braking can't wait for a cloud round trip |
| **Privacy** | Face unlock and health data stay on the phone |
| **Bandwidth** | A factory with 500 cameras sends alerts, not raw video |
| **Offline / reliability** | Drones, ships, remote sites |
| **Cost** | No per-request cloud inference fees |

## Edge hardware tiers

| Tier | Examples | Power | Runs |
|---|---|---|---|
| Microcontrollers (TinyML) | Arm Cortex-M with Ethos-U, ESP32 | Milliwatts | Keyword spotting, anomaly detection |
| Phone and PC SoCs | Apple Neural Engine, Qualcomm Hexagon, laptop NPUs | 1-15 W | Vision, speech, small LLMs |
| Embedded AI modules | NVIDIA Jetson Orin / Thor, Hailo, Qualcomm robotics chips | 10-130 W | Robotics, multi-camera vision, cars |
| Edge servers | Small GPU servers in stores, cell towers, factories | Hundreds of W | Many streams, larger models |

## Making models fit

- **Quantisation**: FP32 → INT8 or INT4; 4-8x smaller and faster, with small accuracy loss.
- **Pruning** and **distillation**: remove weights, or train a small model to copy a large one.
- **Efficient architectures**: MobileNet-style networks, small language models (1-4B parameters).
- **Compilers and runtimes**: TensorRT, TFLite / LiteRT, ONNX Runtime, OpenVINO, Core ML.

## Hybrid edge + cloud

Common pattern: the device handles fast, private, frequent tasks, and sends hard or rare cases to the cloud. Models are trained in the cloud and pushed to devices; fleets report back data to improve the next version (with privacy controls).

## Challenges

- Updating and monitoring models across thousands of devices.
- Thermal and battery limits on sustained AI workloads.
- Security: models and data on devices can be extracted or tampered with.

## Common mistakes

- Shipping a cloud model unchanged and finding it too slow or too power-hungry.
- Ignoring the data pipeline from devices back to training.
- Confusing edge AI with edge computing in general; edge AI is one workload that runs there.

## Follow-up questions

- [What is an NPU?](/interview/npu-neural-processing-unit/)
- [What is edge computing?](/interview/edge-computing/)
- [What are robotics and autonomous systems built from?](/interview/robotics-autonomous-systems/)
