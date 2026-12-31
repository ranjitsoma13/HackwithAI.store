---
title: What is CoWoS, and why is advanced packaging a bottleneck for AI chips?
slug: cowos-advanced-packaging
topic: Semiconductors & chipmaking
level: Senior
description: Advanced packaging explained - TSMC CoWoS-S, CoWoS-R and CoWoS-L, silicon interposers and bridges, how HBM stacks connect to GPUs, 3D stacking with SoIC and hybrid bonding, Intel EMIB and Foveros, panel-level packaging, and why packaging capacity limited AI GPU supply.
answer: Advanced packaging combines several dies - GPU logic and HBM memory stacks - in one package with thousands of very short, dense connections. TSMC's CoWoS (Chip-on-Wafer-on-Substrate) places the dies on a silicon interposer or bridges, which sits on an organic substrate. Every high-end AI GPU (H100, B200, MI300) uses it, because HBM needs thousands of wires to the GPU that a circuit board can't provide. CoWoS capacity grew quickly but was still a main limit on how many AI accelerators could be shipped.
field_note:
---

## How CoWoS is built

```
  [GPU die(s)]   [HBM] [HBM] [HBM] [HBM]      <- chips
  =============================================  <- interposer or bridges with fine wiring (micron-scale)
  ---------------------------------------------  <- organic package substrate
  o o o o o o o o o o o o o o o o o o o o o o o  <- solder balls to the board
```

## CoWoS variants

| Variant | Middle layer | Used for |
|---|---|---|
| **CoWoS-S** | One large silicon interposer | A100, H100, earlier AI chips |
| **CoWoS-R** | Organic redistribution layer | Lower cost, less dense |
| **CoWoS-L** | Organic interposer with small embedded silicon bridges (LSI) | Very large packages: Blackwell B200/GB200 and later |

A single silicon interposer is limited by lithography size (a few times the reticle). CoWoS-L uses local silicon bridges where dense wiring is needed, so packages can grow well beyond that.

## Why AI chips can't skip it

- HBM3E/HBM4 need 1,024-2,048 signal wires per stack, several stacks per GPU.
- Wires must be millimetres long to run at high speed with low energy.
- Two-die GPUs (Blackwell) need a multi-terabyte-per-second link between the dies.

## 3D packaging

| Technology | What it does |
|---|---|
| **TSMC SoIC** | Stacks dies directly with hybrid bonding (copper-to-copper, no bumps) |
| **Hybrid bonding** | Connections at under 10 µm pitch; used in AMD 3D V-Cache |
| **Intel Foveros** | 3D stacking of tiles (Core Ultra) |
| **Intel EMIB** | Small silicon bridges embedded in the substrate for 2.5D |

## Why it became a bottleneck

- Demand for AI GPUs grew far faster than packaging lines could be built.
- Each B200-class package is huge and uses a lot of interposer area per chip.
- Yield matters: one bad die or stack can scrap an expensive package, so all parts must be tested first.

TSMC expanded CoWoS capacity several times over, and outsourced assembly companies (ASE/SPIL, Amkor) added capacity. **Panel-level packaging** - using large rectangular panels instead of round wafers - is the next step for even bigger packages.

## Common mistakes

- Thinking chips are limited only by wafer supply. In 2023-2025 packaging and HBM were tighter limits.
- Confusing CoWoS (2.5D side-by-side) with SoIC (3D stacking).
- Forgetting heat and warpage, which grow with package size.

## Follow-up questions

- [What is HBM?](/interview/hbm4-memory/)
- [What is chiplet architecture?](/interview/chiplet-architecture/)
- [Why is TSMC so important?](/interview/tsmc-foundry/)
