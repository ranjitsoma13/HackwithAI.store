---
title: Single-mode vs multimode fiber - what is the difference?
slug: single-mode-vs-multimode-fiber
topic: Interconnects & networking
level: Junior
description: Single-mode vs multimode optical fiber explained - core sizes (9 µm vs 50 µm), wavelengths (1310/1550 nm vs 850 nm), reach, modal dispersion, OM3/OM4/OM5 and OS2 grades, transceiver types (SR, DR, FR, LR), connectors (LC, MPO), cost trade-offs, and which to use inside AI data centers.
answer: Single-mode fiber has a tiny core (about 9 micrometres) that carries light in essentially one path, so signals travel kilometres with little distortion; it uses 1310 or 1550 nm lasers. Multimode fiber has a wider core (50 micrometres) that carries many light paths, which spread out over distance (modal dispersion), limiting reach to roughly 50-100 metres at 400G speeds; it uses cheaper 850 nm VCSEL lasers. Data centers historically used multimode for short links, but large AI clusters increasingly use single-mode everywhere because it scales to higher speeds and longer runs.
field_note:
---

## Comparison

| | Single-mode (OS2) | Multimode (OM3/OM4/OM5) |
|---|---|---|
| Core | ~9 µm | 50 µm |
| Wavelength | 1310 / 1550 nm | 850 nm (OM5 also 850-950 nm SWDM) |
| Light source | Edge-emitting lasers / silicon photonics | VCSELs |
| Reach at 400G/800G | 500 m (DR) to 2 km (FR) to 10 km+ (LR) | ~50-100 m (SR) |
| Transceiver cost | Historically higher, falling | Lower |
| Cable cost | Lower | Higher |

## Transceiver names (Ethernet)

| Suffix | Meaning |
|---|---|
| SR | Short reach, multimode |
| DR | 500 m, single-mode, parallel fibers |
| FR | 2 km, single-mode, wavelength multiplexed |
| LR | 10 km, single-mode |

Example: 800G-DR8 uses 8 single-mode fiber pairs at 100G each.

## Connectors

- **LC duplex**: one transmit and one receive fiber.
- **MPO/MTP**: 8, 12, 16 or 24 fibers in one connector for parallel optics (SR8, DR8).
- Polarity and cleanliness matter: dirty connectors are a top cause of link errors.

## In AI data centers

Spine and leaf distances across large halls exceed multimode reach at 800G, and single-mode supports future 1.6T upgrades. Many new AI builds standardise on single-mode with DR/FR optics.

## Common mistakes

- Mixing fiber types or connector polarities in patch panels.
- Skipping fiber inspection and cleaning.

## Follow-up questions

- [What is an optical interconnect?](/interview/optical-interconnect/)
- [Active copper cables and DACs](/interview/active-copper-and-dac-cables/)
- [OSFP vs QSFP-DD](/interview/osfp-vs-qsfp-dd/)
