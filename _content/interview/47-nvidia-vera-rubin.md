---
title: What is NVIDIA Vera Rubin, and how does it differ from Blackwell?
slug: nvidia-vera-rubin
topic: GPUs & NVIDIA
level: Senior
description: NVIDIA Vera Rubin explained - the Rubin GPU with 288 GB of HBM4, the Vera Arm CPU, NVLink 6, the Vera Rubin NVL72 rack, Rubin CPX for long-context inference, Rubin Ultra, and what the jump from Blackwell means for AI data centers.
answer: Vera Rubin is NVIDIA's AI platform after Blackwell, in production in 2026. It pairs the Rubin GPU - two compute dies with 288 GB of HBM4 and about 50 petaflops of FP4 inference - with the Vera CPU, NVIDIA's own Arm design. NVLink 6 doubles per-GPU bandwidth to about 3.6 TB/s, and the Vera Rubin NVL72 rack joins 72 GPUs and 36 CPUs. The main changes from Blackwell are HBM4 memory bandwidth, faster NVLink and much higher low-precision throughput.
field_note:
---

*Numbers are NVIDIA's published and pre-launch figures as of late 2026. Some, especially memory bandwidth, were revised between announcement and shipping.*

## The pieces

| Component | What it is |
|---|---|
| **Rubin GPU** | Two reticle-sized compute dies, 288 GB of HBM4 (8 stacks), ~50 PF FP4 inference |
| **Vera CPU** | NVIDIA-designed Arm CPU with 88 custom cores (176 threads), linked to the GPUs by NVLink-C2C |
| **NVLink 6** | ~3.6 TB/s per GPU, twice Blackwell's NVLink 5 |
| **Vera Rubin NVL72** | 72 Rubin GPUs + 36 Vera CPUs in one rack, ~260 TB/s NVLink domain, ~20 TB of HBM4 |
| **Rubin CPX** | A separate GPU with GDDR7, aimed at the compute-heavy "prefill" phase of very long-context inference |

Naming note: NVIDIA first called the rack "NVL144", counting each GPU die separately, then went back to counting packages, so the same rack is now called NVL72.

## Blackwell vs Rubin

| | Blackwell (B200 / B300) | Rubin |
|---|---|---|
| Memory | 192 / 288 GB HBM3E | 288 GB HBM4 |
| Memory bandwidth per GPU | ~8 TB/s | ~19-22 TB/s (figures varied by source and revision) |
| FP4 inference | ~10-15 PF | ~50 PF |
| NVLink per GPU | 1.8 TB/s (Gen 5) | 3.6 TB/s (Gen 6) |
| CPU partner | Grace (Arm Neoverse V2) | Vera (custom Arm) |
| Process | TSMC 4NP | TSMC 3 nm class |

## Why it matters

- **Memory bandwidth** is the main limit on generating tokens from large models. HBM4's wider interface is the biggest single upgrade.
- **Reasoning models and agents** generate many more tokens per answer, so throughput per watt and per dollar matters more than ever.
- **Disaggregated inference**: splitting prefill (compute-bound, served by Rubin CPX) from decode (memory-bound, served by Rubin) uses each chip where it is strongest.

## The roadmap after it

NVIDIA has described **Rubin Ultra** (2027, larger racks, HBM4E) and then the **Feynman** generation. The yearly cadence means data centers plan power, cooling and networking several generations ahead.

## Common mistakes

- Quoting pre-launch numbers as final. Check the shipping specification.
- Comparing NVL144 and NVL72 as different sizes. They count the same rack differently.
- Ignoring power: rack power keeps climbing, which drives liquid cooling and new data center designs.

## Follow-up questions

- [What changed in the Blackwell architecture?](/interview/nvidia-blackwell-architecture/)
- [What is HBM4 and why does it matter?](/interview/hbm4-memory/)
- [What is inside an AI data center?](/interview/ai-data-center/)
