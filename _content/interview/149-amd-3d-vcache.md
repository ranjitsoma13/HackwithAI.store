---
title: What is AMD 3D V-Cache, and why does it help games?
slug: amd-3d-vcache
topic: Computer hardware
level: Mid
description: AMD 3D V-Cache explained - stacking an extra SRAM cache die on the CPU chiplet with hybrid bonding, how it triples L3 cache per CCD, why games and some simulations benefit, the X3D product line, thermal and clock trade-offs (and the second-generation layout under the cores), and EPYC versions for technical computing.
answer: 3D V-Cache is extra L3 cache that AMD stacks vertically on its CPU chiplets using TSMC's hybrid bonding (SoIC). It adds 64 MB of SRAM to a core chiplet, taking its L3 from 32 MB to 96 MB. Games and other workloads with large, frequently reused working sets hit main memory far less often, so they run noticeably faster even at slightly lower clocks. AMD sells these chips as "X3D" Ryzen parts and as EPYC "X" versions for technical computing. Since the Ryzen 9000X3D generation, the cache die sits under the cores, improving cooling and clocks.
field_note:
---

## How it works

- A separate SRAM die is bonded to the CPU chiplet (CCD) with direct copper-to-copper hybrid bonds, giving very high bandwidth and low latency.
- To the cores it looks like one larger L3 cache.
- First generation (Ryzen 5000X3D and 7000X3D): cache die stacked **on top** of the CCD, so the cores were further from the heat spreader and clocks/voltages were limited.
- Second generation (Ryzen 9000X3D): cache die placed **underneath** the CCD, so cores touch the heat spreader directly, allowing higher clocks and overclocking.

## Why games benefit

Games repeatedly access large amounts of scattered data (world state, AI, physics) that don't fit in 32 MB. Each L3 miss costs ~70-100 ns to reach DRAM. Tripling L3 cuts those misses, raising frame rates and especially minimum frame rates.

## Who benefits

| Workload | Benefit |
|---|---|
| Many games | Large |
| CFD, EDA, some simulations | Large (EPYC X versions) |
| Compression, compiling | Mixed |
| Rendering, video encoding | Small |

## Trade-offs

- Higher cost.
- On dual-CCD models, sometimes only one CCD has extra cache, so the OS must schedule games onto it.

## Common mistakes

- Expecting X3D to speed up every workload.
- Comparing only clock speed; cache size can matter more.

## Follow-up questions

- [What is hybrid bonding and 3D stacking?](/interview/hybrid-bonding-3d-stacking/)
- [Intel Core Ultra vs AMD Ryzen](/interview/intel-core-ultra-vs-amd-ryzen/)
- [What is chiplet architecture?](/interview/chiplet-architecture/)
