---
title: What is TinyML? Running AI on microcontrollers
slug: tinyml-microcontrollers
topic: AI & machine learning
level: Mid
description: TinyML explained - machine learning on microcontrollers with kilobytes of RAM and milliwatts of power, typical tasks (keyword spotting, anomaly detection, gesture and vision), INT8 models, tools (LiteRT for Microcontrollers, Edge Impulse, CMSIS-NN, vendor tools), MCU NPUs like Arm Ethos-U, and design constraints for embedded engineers.
answer: TinyML means running machine learning models on microcontrollers - chips with tens to hundreds of kilobytes of RAM, a few megabytes of flash and milliwatt power budgets. Models are small (often under a few hundred kilobytes), quantized to 8-bit integers, and handle tasks like wake-word detection, vibration anomaly detection, gesture recognition and simple vision. Frameworks such as LiteRT for Microcontrollers (formerly TensorFlow Lite Micro) and tools like Edge Impulse, plus optimised kernels (CMSIS-NN) and small NPUs such as Arm Ethos-U, make it practical on battery-powered devices.
field_note:
---

## Constraints

| Resource | Typical MCU |
|---|---|
| RAM | 64 KB - 1 MB |
| Flash | 256 KB - 4 MB |
| Clock | 50-500 MHz |
| Power | Microwatts asleep, milliwatts active |
| OS | Bare metal or RTOS; no dynamic memory in many designs |

## Typical tasks

- Keyword spotting ("hey device") on audio.
- Predictive maintenance: vibration or current anomaly detection on motors.
- Gesture and activity recognition from IMUs.
- Person detection on low-resolution images.

## Workflow

1. Collect sensor data on the real device.
2. Extract features (e.g. MFCC spectrograms for audio) or use raw signals.
3. Train a small model (tiny CNN, depthwise convolutions, small dense nets).
4. Quantize to INT8 with calibration data.
5. Convert to a C array and run with an interpreter or compiled kernels.
6. Measure RAM peak (tensor arena), latency and energy per inference on hardware.

## Hardware acceleration

- **CMSIS-NN**: optimised kernels for Cortex-M using DSP/SIMD instructions; Helium (M-profile vector extension) on Cortex-M55/M85.
- **NPUs**: Arm Ethos-U55/U65/U85 and vendor accelerators in newer MCUs give large speedups per watt.

## Embedded-specific concerns

- Static memory planning; avoid heap fragmentation.
- Real-time deadlines: run inference in a low-priority task and keep interrupts responsive.
- Updating models over the air with signed firmware.

## Common mistakes

- Training on clean lab data that doesn't match real sensor noise.
- Measuring only inference time and forgetting feature extraction cost.

## Follow-up questions

- [What is edge AI?](/interview/edge-ai/)
- [How do you shrink AI models?](/interview/model-compression-pruning-distillation/)
- [What is an NPU?](/interview/npu-neural-processing-unit/)
