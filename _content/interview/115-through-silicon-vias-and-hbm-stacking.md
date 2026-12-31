---
title: How are HBM stacks built? Through-silicon vias and die stacking explained
slug: through-silicon-vias-and-hbm-stacking
topic: Semiconductors & chipmaking
level: Senior
description: How HBM is manufactured - thinning DRAM wafers, through-silicon vias (TSVs), micro-bumps and thermo-compression bonding vs mass reflow molded underfill (MR-MUF), hybrid bonding for taller stacks, the base logic die, yield challenges, heat, and the JEDEC height limit.
answer: An HBM stack is made by thinning DRAM dies to a few tens of micrometres, drilling thousands of vertical copper connections through each die (through-silicon vias, or TSVs), and bonding the dies on top of each other and onto a base logic die. Dies are joined with micro-bumps using thermo-compression bonding with non-conductive film or mass reflow with molded underfill; hybrid bonding, which joins copper pads directly with no bumps, is coming for taller 16-high-plus stacks. The whole stack must fit a JEDEC height limit, stay cool, and work only if every die and connection is good.
field_note:
---

## The process

1. **Fabricate DRAM wafers** with TSV structures etched and filled with copper.
2. **Thin the wafers** to tens of micrometres so the stack stays within the height limit (around 720-775 µm for recent generations).
3. **Test** each die (known good die) before stacking.
4. **Stack and bond** dies on the base die.
5. **Fill gaps** with underfill or molding compound for strength and heat transfer.
6. **Test the stack**, then ship it to the packaging house (for example TSMC CoWoS) to be placed next to the GPU on an interposer.

## Bonding methods

| Method | Used by (broadly) | Notes |
|---|---|---|
| TC-NCF (thermo-compression with non-conductive film) | Samsung, Micron | Each layer bonded with heat and pressure |
| MR-MUF (mass reflow molded underfill) | SK hynix | All layers reflowed together, then molded; good heat dissipation |
| Hybrid bonding | Next generations | Direct copper-to-copper, no bumps; thinner, denser, better thermals |

## Why it is hard

- **Yield multiplies**: a 12-high stack fails if any of 12 dies or thousands of TSVs fails.
- **Warpage**: thin dies bend under heat.
- **Heat**: inner dies are far from the heat sink; DRAM retention worsens when hot.
- **Capacity of advanced packaging lines** limits how many stacks can be made.

## The base die

The bottom die handles the interface to the GPU, test and repair logic. For HBM4 it can be built on a logic process at a foundry (for example TSMC), and customers can request custom logic in it.

## Common mistakes

- Thinking HBM is one big chip; it is many dies plus a logic die.
- Ignoring stacking yield when comparing HBM supply between vendors.

## Follow-up questions

- [HBM vs GDDR7](/interview/hbm-vs-gddr7/)
- [What is hybrid bonding and 3D stacking?](/interview/hybrid-bonding-3d-stacking/)
- [What is CoWoS?](/interview/cowos-advanced-packaging/)
