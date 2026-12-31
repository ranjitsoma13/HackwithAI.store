---
title: HBM vs GDDR7 - which memory should a GPU use?
slug: hbm-vs-gddr7
topic: Semiconductors & chipmaking
level: Mid
description: HBM vs GDDR7 compared - interface width, per-pin speed, bandwidth per device and per GPU, capacity, power per bit, packaging (interposer vs PCB), cost and supply, and why AI data center GPUs use HBM while gaming GPUs and some inference cards use GDDR7.
answer: HBM stacks DRAM dies vertically and connects them to the GPU through a very wide interface (1024 bits for HBM3E, 2048 for HBM4) on a silicon interposer, giving the highest bandwidth and capacity per GPU at low energy per bit, but at high cost and with limited supply. GDDR7 uses separate 32-bit chips soldered around the GPU on an ordinary circuit board, running each pin much faster with PAM3 signalling. It is far cheaper and easier to build, so gaming GPUs and some cost-focused inference cards use GDDR7, while the largest AI training and inference GPUs use HBM.
field_note:
---

## Comparison

| | GDDR7 | HBM3E | HBM4 |
|---|---|---|---|
| Interface per device | 32 bits | 1024 bits | 2048 bits |
| Per-pin speed | ~28-32+ Gb/s (PAM3) | ~8-10 Gb/s | ~8 Gb/s and up |
| Bandwidth per device | ~128 GB/s per chip | ~1.2 TB/s per stack | ~2 TB/s+ per stack |
| Typical GPU total | ~1.8 TB/s (RTX 5090, 512-bit bus) | ~8 TB/s (B200/B300 class) | ~20 TB/s class (Rubin) |
| Capacity per GPU | 16-32 GB typical gaming; more on pro cards | 141-288 GB | 288 GB and up |
| Packaging | Standard PCB | Silicon interposer (CoWoS etc.) | Interposer; base die can be logic process |
| Cost | Lower | Much higher | Highest |

## Why AI training uses HBM

- LLM inference and training are memory-bandwidth and capacity bound.
- HBM's short, wide connection uses less energy per bit than driving fast signals across a board.
- Multiple stacks fit right next to the GPU die.

## Why gaming uses GDDR7

- Games need a few terabytes per second at most and 16-32 GB of memory.
- No interposer means cheaper packaging and simpler manufacturing.
- HBM supply is reserved for high-margin AI parts.

## Inference middle ground

Some inference-focused accelerators use GDDR7 or LPDDR (such as NVIDIA's Rubin CPX for long-context prefill with GDDR7) because prefill is compute-heavy and cost per token matters more than peak bandwidth.

## Common mistakes

- Comparing per-pin speed instead of total bandwidth; HBM is slower per pin but far wider.
- Forgetting that HBM capacity limits model size per GPU.
- Assuming HBM is just faster DRAM; packaging is the hard part.

## Follow-up questions

- [What is HBM, and what changes with HBM3E and HBM4?](/interview/hbm4-memory/)
- [What is GDDR7?](/interview/gddr7-memory/)
- [How are HBM stacks built with through-silicon vias?](/interview/through-silicon-vias-and-hbm-stacking/)
