---
title: What is immersion cooling?
slug: immersion-cooling
topic: Emerging tech
level: Mid
description: Immersion cooling explained - submerging servers in dielectric fluid, single-phase immersion with circulating oil-like coolants vs two-phase immersion with boiling fluids, heat densities, tank design, hardware compatibility and warranties, fluid costs and environmental concerns (PFAS), maintenance, and comparison with direct-to-chip cooling.
answer: Immersion cooling submerges entire servers in a tank of electrically non-conductive (dielectric) fluid that absorbs heat from every component. In single-phase immersion, the fluid stays liquid and is pumped through a heat exchanger. In two-phase immersion, the fluid boils on hot chips, the vapour condenses on coils above, and drips back - very efficient but relying on specialised fluids, some of which face environmental restrictions. Immersion removes nearly all heat without fans, but it requires tank-based layouts, compatible hardware and changes to maintenance, so most AI deployments have chosen direct-to-chip cooling instead.
field_note:
---

## Types

| | Single-phase immersion | Two-phase immersion |
|---|---|---|
| Fluid | Hydrocarbon or synthetic oils, stays liquid | Engineered fluids with low boiling points |
| Heat removal | Pumped through heat exchanger | Boiling and condensation |
| Efficiency | High | Very high at hot spots |
| Concerns | Fluid weight, viscosity | Fluid cost, vapour loss, PFAS regulation |

## Benefits

- Removes heat from all components, not only CPUs/GPUs.
- No server fans: quieter, lower power.
- Very high density per tank; works in harsh environments with dust or humidity.
- Hardware protected from dust and oxidation.

## Drawbacks

- Servicing means lifting hardware out of fluid; slower and messier.
- Hardware must be compatible (materials, labels, cables); warranties need vendor support.
- Floor loading from heavy tanks.
- Fluid cost and lifecycle; some two-phase fluids being phased out due to PFAS concerns.
- Optical transceivers and connectors may need special designs.

## Immersion vs direct-to-chip

| | Direct-to-chip | Immersion |
|---|---|---|
| Fits standard racks | Yes | No (tanks) |
| Heat captured by liquid | ~70-90% | ~100% |
| Vendor support for AI racks | Mainstream | Niche |
| Serviceability | Familiar | Different procedures |

## Where it's used

Crypto mining, some HPC and edge deployments, and pilots for AI clusters.

## Common mistakes

- Assuming any server can be dunked without changes.
- Ignoring fluid environmental and regulatory issues.

## Follow-up questions

- [Direct-to-chip cooling and CDUs](/interview/direct-to-chip-cooling-cdu/)
- [What is liquid cooling?](/interview/liquid-cooling/)
- [How much power does an AI data center need?](/interview/ai-data-center-power/)
