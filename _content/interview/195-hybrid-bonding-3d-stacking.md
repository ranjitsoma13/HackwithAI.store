---
title: What is hybrid bonding, and how does 3D chip stacking work?
slug: hybrid-bonding-3d-stacking
topic: Semiconductors & chipmaking
level: Senior
description: Hybrid bonding and 3D stacking explained - bonding dies or wafers face to face with direct copper-to-copper connections and oxide bonding, pitch below 10 µm vs micro-bumps, wafer-to-wafer vs die-to-wafer, TSMC SoIC, Intel Foveros Direct, AMD 3D V-Cache, image sensors, HBM, and challenges with cleanliness, alignment and heat.
answer: Hybrid bonding joins two chips face to face without solder bumps. The surfaces are polished extremely flat so that oxide bonds to oxide and copper pads bond directly to copper pads when heated. Connections can be spaced a few micrometres apart instead of tens of micrometres for micro-bumps, giving far more connections, higher bandwidth and lower energy per bit between stacked dies. It's already used in camera image sensors, AMD's 3D V-Cache (TSMC SoIC) and is coming to HBM and logic-on-logic stacking.
field_note:
---

## Bumps vs hybrid bonding

| | Micro-bumps | Hybrid bonding |
|---|---|---|
| Connection | Solder bump between pads | Direct Cu-Cu plus oxide-oxide bond |
| Pitch | ~25-50 µm | ~1-10 µm |
| Connections per mm² | Hundreds to ~1,000 | Tens of thousands to over a million |
| Energy per bit | Low | Lower |
| Stack height | Thicker (bumps + underfill) | Thinner |

## Two flows

| Flow | How | Pros / cons |
|---|---|---|
| Wafer-to-wafer (W2W) | Bond entire wafers, then dice | High throughput and alignment; can't select known good dies, dies must be same size |
| Die-to-wafer (D2W) | Place tested dies onto a wafer | Uses known good dies, mixed sizes; slower, harder cleanliness |

## Where it is used

- **Image sensors**: pixel wafer bonded to logic wafer (W2W) for years.
- **AMD 3D V-Cache**: SRAM die bonded to CPU chiplet with TSMC SoIC.
- **3D NAND**: some designs bond the memory array wafer to a CMOS logic wafer.
- **HBM**: hybrid bonding planned for taller stacks beyond 16-high.
- **Logic on logic**: Intel Foveros Direct, TSMC SoIC for future CPUs and accelerators.

## Challenges

- Particles: one speck prevents bonding over a large area; requires extreme cleanliness.
- Surface flatness and copper recess control (CMP).
- Alignment accuracy at sub-micron levels.
- Heat removal through stacked dies.
- Testing before bonding.

## Common mistakes

- Confusing hybrid bonding with TSVs; TSVs pass through a die, hybrid bonds join die faces (often used together).
- Assuming 3D stacking always helps; thermal limits can cap performance.

## Follow-up questions

- [What is AMD 3D V-Cache?](/interview/amd-3d-vcache/)
- [How are HBM stacks built?](/interview/through-silicon-vias-and-hbm-stacking/)
- [What is UCIe?](/interview/ucie-chiplet-interconnect/)
