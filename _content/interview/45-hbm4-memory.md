---
title: What is HBM, and what changes with HBM3E and HBM4?
slug: hbm4-memory
topic: Semiconductors & chipmaking
level: Mid
description: High Bandwidth Memory explained - stacked DRAM with TSVs, the base die, why AI GPUs use HBM instead of GDDR, HBM3E vs HBM4 bandwidth and interface width, capacity per stack, packaging on an interposer, and the supply constraints.
answer: HBM stacks 8 to 16 DRAM dies on top of a base logic die, connects them with through-silicon vias, and places the stack next to the GPU on a silicon interposer. A very wide, short interface gives terabytes per second at lower power than GDDR. HBM3E runs a 1024-bit interface at about 9-10 Gb/s per pin for roughly 1.2 TB/s per stack. HBM4, standardised by JEDEC in April 2025, doubles the interface to 2048 bits for up to 2 TB/s per stack at the base speed, and lets the base die be built on a logic process.
field_note:
---

## How HBM is built

```
  [DRAM die 12] ...
  [DRAM die 2]
  [DRAM die 1]        <- connected vertically by TSVs (through-silicon vias)
  [Base / logic die]  <- interface, test, repair; in HBM4 can be made on a logic process
  ======= silicon interposer (e.g. TSMC CoWoS) =======
  [GPU die]  [HBM]  [HBM]  [HBM] ...
```

The stack sits millimetres from the GPU, so thousands of wires can run between them. That is impossible with memory chips soldered on a circuit board.

## Why AI chips use HBM, not GDDR

| | GDDR7 (gaming GPUs) | HBM3E / HBM4 (AI GPUs) |
|---|---|---|
| Interface per device | 32 bits | 1024 / 2048 bits |
| Speed per pin | ~28-32 Gb/s | ~8-10 Gb/s |
| Bandwidth per device | ~128 GB/s per chip | ~1.2 TB/s / 2+ TB/s per stack |
| Energy per bit | Higher | Lower |
| Capacity per device | 2-3 GB | 24-36 GB (HBM3E), up to 64 GB (HBM4) |
| Cost and packaging | Cheap, standard PCB | Expensive, needs an interposer |

Running a large language model means streaming every weight from memory for each token. Bandwidth is the bottleneck, so HBM wins despite its cost.

## HBM3E vs HBM4

| | HBM3E | HBM4 |
|---|---|---|
| Interface width | 1024 bits | 2048 bits |
| Channels | 16 (32 pseudo-channels) | 32 (64 pseudo-channels) |
| Bandwidth per stack | ~1.2 TB/s | ~2 TB/s at 8 Gb/s; more at vendor speeds of 10+ Gb/s |
| Stack height | Up to 12-high | Up to 16-high |
| Base die | DRAM process | Can be built on a logic process, even customised |
| Used in | H200, B200, B300, AMD MI325X/MI355X | NVIDIA Rubin, AMD MI400 generation |

Example: an NVIDIA B200 uses 8 HBM3E stacks for 192 GB and 8 TB/s; Rubin moves to 8 HBM4 stacks for 288 GB.

## Supply and cost

- Only three suppliers make HBM: **SK hynix, Samsung and Micron**.
- HBM uses about three times the wafer area per bit of normal DRAM, and stacks must pass test before packaging, so it is expensive and often sold out.
- Packaging capacity (CoWoS) has been a bottleneck for AI GPU supply as much as the memory itself.

## Common mistakes

- Confusing HBM bandwidth per stack with total GPU bandwidth. Multiply by the number of stacks.
- Thinking HBM is faster per pin than GDDR. It is slower per pin; it wins by being far wider.
- Forgetting heat: stacked dies trap heat, which limits clocks and stack height.

## Follow-up questions

- [What is CoWoS and why is advanced packaging a bottleneck?](/interview/cowos-advanced-packaging/)
- [What are AI chips and why do they need so much bandwidth?](/interview/ai-chips-accelerators/)
- [What is new in the Vera Rubin platform?](/interview/nvidia-vera-rubin/)
