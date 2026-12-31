---
title: What is chiplet architecture, and why is the industry moving to it?
slug: chiplet-architecture
topic: Semiconductors & chipmaking
level: Mid
description: Chiplet architecture explained - splitting a large chip into smaller dies, yield and cost benefits, mixing process nodes, die-to-die interconnects (UCIe, Infinity Fabric, NV-HBI), 2.5D and 3D packaging, examples from AMD, Intel, NVIDIA and Apple, and the trade-offs in latency and power.
answer: A chiplet design builds one processor from several smaller dies placed together in one package, instead of one large monolithic die. Smaller dies have far better manufacturing yield, each part can use the most cost-effective process node, and the same chiplets can be mixed into many products. The cost is extra power and latency for die-to-die communication, plus more complex packaging. AMD's Ryzen and EPYC, Intel's Core Ultra tiles, NVIDIA's two-die Blackwell and AMD's Instinct MI300 are major examples.
field_note:
---

## Why not one big die

- **Yield**: defects land randomly on a wafer. The bigger the die, the more likely it contains one. Splitting a big die into four small ones can raise good-chip yield dramatically.
- **Reticle limit**: lithography can't print a die larger than about 830 mm². Blackwell and MI300 exceed that by combining dies.
- **Mixed nodes**: logic gains from 3 nm; analog, I/O and SRAM barely shrink, so they stay on cheaper nodes.
- **Reuse**: one CPU chiplet design scales from an 8-core desktop chip to a 192-core server chip.

## Examples

| Product | Chiplets |
|---|---|
| AMD Ryzen / EPYC | CPU core dies (CCDs) + one I/O die on an older node |
| AMD Ryzen X3D | Extra L3 cache die stacked on top of the CCD (3D) |
| AMD Instinct MI300X/MI300A | GPU and CPU dies stacked on I/O dies, plus HBM |
| Intel Core Ultra | Compute, graphics, SoC and I/O tiles with Foveros 3D packaging |
| NVIDIA B200 | Two GPU dies joined by a 10 TB/s link, plus 8 HBM stacks |
| Apple M-series Ultra | Two Max dies joined with UltraFusion |

## Die-to-die interconnects

| Interconnect | Owner |
|---|---|
| **UCIe** (Universal Chiplet Interconnect Express) | Open industry standard |
| Infinity Fabric | AMD |
| NV-HBI | NVIDIA |
| EMIB / Foveros links | Intel |
| BoW, AIB | Other open specs |

The goal is to make crossing between dies nearly as cheap as on-die wires: very short reach, many parallel wires, well under a picojoule per bit.

## Packaging

- **2.5D**: dies side by side on a silicon interposer or bridge (TSMC CoWoS, Intel EMIB).
- **3D**: dies stacked directly (TSMC SoIC, Intel Foveros, AMD 3D V-Cache, hybrid bonding).

## Trade-offs

- Extra latency and energy for die-to-die traffic (for example cross-CCD latency on Ryzen).
- Packaging cost and capacity, and testing each die before assembly ("known good die").
- Thermal challenges when stacking.

## Common mistakes

- Assuming chiplets are always cheaper; packaging can eat the savings for small chips.
- Ignoring cross-chiplet latency in performance-sensitive software.
- Confusing chiplets with multi-chip boards; chiplets sit in one package with dense links.

## Follow-up questions

- [What is CoWoS and advanced packaging?](/interview/cowos-advanced-packaging/)
- [3 nm vs 5 nm: what does a node change?](/interview/process-nodes-3nm-5nm/)
- [What is new in Blackwell?](/interview/nvidia-blackwell-architecture/)
