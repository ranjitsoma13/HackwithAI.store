---
title: 3nm vs 5nm - what does a process node actually change?
slug: process-nodes-3nm-5nm
topic: Semiconductors & chipmaking
level: Mid
description: Process nodes explained - what 5nm, 3nm and 2nm mean, why node names stopped matching physical sizes, density, power and performance gains per node, transistor scaling vs SRAM and wire limits, cost per wafer and per transistor, and how to compare TSMC, Samsung and Intel nodes.
answer: A process node is a generation of manufacturing technology. Moving from 5 nm to 3 nm to 2 nm packs more transistors into the same area and lets them switch faster or with less power - typically 10-15% more speed or 25-35% less power, plus 1.1-1.7x density, per full step. The names are marketing labels; no feature on a "3 nm" chip measures 3 nm. Gains are shrinking and wafers cost more each generation, so only chips that benefit most use the newest node.
field_note:
---

## What changes from node to node

| Metric | Typical gain per full node (recent generations) |
|---|---|
| Logic density | 1.1x to 1.7x |
| Speed at same power | +10% to +18% |
| Power at same speed | -25% to -35% |
| SRAM density | Small, sometimes almost none |
| Wafer cost | Rises significantly each generation |

## TSMC's recent nodes

| Node | Transistor | Volume production | Notable users |
|---|---|---|---|
| N5 / N4 | FinFET | 2020 / 2022 | Apple A14-A16, NVIDIA H100 (4N), AMD Zen 4 |
| N3 (N3B, N3E, N3P) | FinFET | 2022-2024 | Apple A17/M3 and later, many 2024-25 chips |
| N2 | GAA nanosheet | Late 2025 | Phones and server chips from 2026 |
| A16 | GAA + backside power | 2026-27 | High-performance computing and AI |

## Why the names stopped matching reality

Up to the 1990s, the node name matched the transistor gate length. As shrinking slowed, companies kept naming each generation as if scaling continued. A "3 nm" process has gate pitches around 45-50 nm and metal pitches over 20 nm. Intel renamed its nodes (Intel 7, Intel 4, Intel 3, 20A, 18A) to line up with competitors' naming.

## The limits

- **SRAM barely shrinks** at 3 nm and below, so big caches eat area; AMD puts cache on separate stacked dies (3D V-Cache).
- **Wires**: resistance of tiny copper lines limits speed; backside power delivery is one answer.
- **Cost**: a leading-edge wafer can cost several times more than a 7 nm wafer, so cost per transistor isn't falling much anymore.

## How designers respond

- **Chiplets**: only the compute dies use the newest node; I/O and cache use older, cheaper nodes.
- **Specialisation**: accelerators get more from architecture than from the node.
- **Advanced packaging** to combine dies.

## Common mistakes

- Comparing node names across companies (Samsung 3 nm vs TSMC N3 vs Intel 3) as if equal.
- Expecting the old doubling every two years; gains are smaller now.
- Assuming every chip benefits from the newest node; analog and I/O often don't.

## Follow-up questions

- [What is TSMC's 2 nm process?](/interview/tsmc-2nm-process/)
- [What is chiplet architecture?](/interview/chiplet-architecture/)
- [How does EUV lithography work?](/interview/euv-lithography-asml/)
