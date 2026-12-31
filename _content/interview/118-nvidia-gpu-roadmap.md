---
title: What is NVIDIA's data center GPU roadmap? Hopper, Blackwell, Rubin and Feynman
slug: nvidia-gpu-roadmap
topic: GPUs & NVIDIA
level: Junior
description: NVIDIA's data center GPU roadmap explained - Hopper (H100, H200), Blackwell (B200, GB200), Blackwell Ultra (B300, GB300), Vera Rubin, Rubin Ultra and Feynman, the yearly cadence, what changes each generation (precision, memory, NVLink, rack scale), and how to read roadmap numbers.
answer: NVIDIA now releases a major data center GPU platform roughly every year, alternating new architectures with "Ultra" refreshes. Hopper (H100 in 2022, H200 in 2024) was followed by Blackwell (B200 and GB200 from late 2024), Blackwell Ultra (B300 and GB300 in 2025), and Vera Rubin, which pairs Rubin GPUs with HBM4 and the new Vera CPU (2026). Rubin Ultra and then Feynman are announced for the following years. Each step adds lower-precision formats, more and faster HBM, faster NVLink and larger rack-scale systems.
field_note:
---

## The roadmap at a glance

| Platform | GPU | Memory | Key change | Timing |
|---|---|---|---|---|
| Hopper | H100 | 80 GB HBM3 | Transformer Engine, FP8 | 2022 |
| Hopper refresh | H200 | 141 GB HBM3E | More and faster memory | 2024 |
| Blackwell | B200 / GB200 | 192 GB HBM3E | Two-die GPU, FP4, NVLink 5, NVL72 racks | Late 2024-2025 |
| Blackwell Ultra | B300 / GB300 | 288 GB HBM3E | More FP4 compute and memory | 2025 |
| Vera Rubin | Rubin / VR200 NVL | 288 GB HBM4 | HBM4, Vera CPU, NVLink 6 | 2026 |
| Rubin Ultra | Rubin Ultra | HBM4E | Larger rack-scale systems | Announced for 2027 |
| Feynman | Next architecture | Next-gen HBM | Announced for 2028 | Announced |

Dates and specifications for future products are NVIDIA's announced plans and can change.

## What changes each generation

- **Precision**: FP16 → FP8 (Hopper) → FP4 (Blackwell) with block scaling.
- **Memory**: capacity and bandwidth per GPU rise with each HBM generation.
- **Scale-up**: NVLink bandwidth doubles, and the NVLink domain grows from 8 GPUs per server to 72 GPUs per rack and beyond.
- **System**: NVIDIA sells increasingly complete racks (GPUs, CPUs, switches, cooling) rather than single cards.

## How to read roadmap numbers

- Check the precision (FP4 vs FP8), whether sparsity is included, and whether the number is per GPU, per superchip or per rack.
- Some products count each die as a "GPU" in rack names, so compare total silicon, not names.
- Real-world speedups depend on software and model; vendor claims use favourable workloads.

## Common mistakes

- Comparing FP4 sparse FLOPS of a new chip with FP8 dense FLOPS of an old one.
- Treating announced future specs as final.

## Follow-up questions

- [What is NVIDIA Vera Rubin?](/interview/nvidia-vera-rubin/)
- [What are the Grace and Vera CPUs for?](/interview/vera-cpu-and-grace/)
- [NVIDIA H100 vs H200](/interview/nvidia-h100-vs-h200/)
