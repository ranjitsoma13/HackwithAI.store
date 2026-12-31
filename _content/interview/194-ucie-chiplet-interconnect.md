---
title: What is UCIe, the chiplet interconnect standard?
slug: ucie-chiplet-interconnect
topic: Semiconductors & chipmaking
level: Senior
description: UCIe (Universal Chiplet Interconnect Express) explained - an open die-to-die interface standard, standard vs advanced packaging variants, bump pitch, data rates and bandwidth density, protocol layers (PCIe, CXL, streaming), latency and energy per bit, UCIe 2.0 and 3D, and the goal of mixing chiplets from different vendors.
answer: UCIe is an open standard for connecting chiplets inside one package, created in 2022 by companies including Intel, AMD, Arm, TSMC, Samsung, Qualcomm and Google. It defines the physical die-to-die interface, a link layer and how to carry protocols such as PCIe, CXL or a raw streaming mode. There are variants for standard organic packages and for advanced packages with silicon bridges or interposers, which offer much higher bandwidth density. The long-term goal is a chiplet marketplace where dies from different vendors and processes can be combined like parts on a board.
field_note:
---

## Layers

| Layer | Role |
|---|---|
| Physical (PHY) | Electrical signalling across micro-bumps, lane groups ("modules"), clocking, sideband |
| Die-to-die adapter | Link state, CRC/retry, parameter negotiation |
| Protocol | PCIe, CXL, or streaming for custom protocols |

## Package variants

| | Standard package | Advanced package |
|---|---|---|
| Substrate | Organic | Silicon bridge (EMIB), interposer (CoWoS), etc. |
| Bump pitch | ~100-130 µm | ~25-55 µm |
| Lanes per module | 16 | 64 |
| Reach | Up to ~25 mm | ~2 mm |
| Bandwidth density | Lower | Much higher (Tb/s per mm of die edge) |
| Data rates | Up to 32 GT/s and higher in newer versions | Same range |

## Why a standard

- Chiplets today mostly come from one company (AMD, Intel, NVIDIA use proprietary links).
- A standard lets designers reuse IP, mix process nodes, and eventually buy chiplets (I/O, memory, accelerators) from others.
- Energy per bit is far below off-package SerDes (well under 1 pJ/bit for advanced packages).

## Versions

- **1.0/1.1**: base spec, automotive enhancements.
- **2.0**: manageability, test and debug, and 3D (hybrid-bonded) stacking support.
- Later revisions raise data rates.

## Challenges

- Testing chiplets from different vendors (known good die).
- Thermal and mechanical co-design across vendors.
- Business models for multi-vendor packages.

## Common mistakes

- Thinking UCIe replaces PCIe; it often carries PCIe or CXL inside the package.
- Assuming multi-vendor chiplet products are common already; they are early.

## Follow-up questions

- [What is chiplet architecture?](/interview/chiplet-architecture/)
- [What is hybrid bonding?](/interview/hybrid-bonding-3d-stacking/)
- [Silicon interposer vs bridge (EMIB)](/interview/interposer-vs-bridge-emib/)
