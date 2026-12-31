---
title: What is TSMC's 2 nm (N2) process, and what does gate-all-around change?
slug: tsmc-2nm-process
topic: Semiconductors & chipmaking
level: Mid
description: TSMC 2nm explained - N2's move from FinFET to gate-all-around nanosheet transistors, performance, power and density gains over N3E, N2P and A16 with backside power delivery, the competition (Intel 18A, Samsung SF2), and what node names really mean.
answer: N2 is TSMC's first process using gate-all-around (GAA) nanosheet transistors instead of FinFETs, and it entered volume production in late 2025. Compared with N3E, TSMC quotes roughly 10-15% more speed at the same power or 25-30% less power at the same speed, with about 15% higher density. N2P follows in the second half of 2026, and A16 adds backside power delivery (Super Power Rail). The "2 nm" name is a generation label, not a physical size.
field_note:
---

## Why gate-all-around

In a FinFET the gate wraps three sides of a vertical fin. As transistors shrink, the fourth side leaks current. In a **GAA nanosheet** transistor, the channel is a stack of thin horizontal sheets and the gate surrounds each one completely.

Benefits:

- **Better control** of the channel, so less leakage and lower operating voltage.
- **Adjustable sheet width**: designers can trade drive strength for area per cell, something fins (whole numbers only) couldn't do.

## The TSMC roadmap

| Node | Transistor | Notable feature | Volume production |
|---|---|---|---|
| N3E / N3P | FinFET | Last FinFET generation | 2023-2024 |
| **N2** | GAA nanosheet | First GAA node at TSMC | Q4 2025 |
| N2P | GAA nanosheet | Higher performance version | H2 2026 |
| **A16** | GAA nanosheet | **Backside power delivery** (Super Power Rail) | H2 2026 |

**Backside power** moves the power wires under the transistors instead of mixing them with signal wires on top. That frees routing space and cuts voltage drop, which helps high-power AI and server chips most.

## Competition

| Company | Node | GAA name | Backside power |
|---|---|---|---|
| TSMC | N2, A16 | Nanosheet | A16 |
| Intel | 18A (first products: Core Ultra Series 3, early 2026) | RibbonFET | PowerVia, on 18A |
| Samsung | SF3, SF2 | MBCFET (GAA since 3 nm) | Planned |

## Who uses N2

Smartphone SoCs and high-end server CPUs and AI chips are first in line; Apple, AMD and other large customers have announced N2 products. A leading-edge wafer costs several times more than one on a mature node, so only high-volume or high-margin chips justify it.

## What node names mean

"2 nm" doesn't measure any feature. It marks a generation that improves density, speed and power over the last one. Compare nodes by **published density, speed and power numbers**, not by the label: Intel 18A and TSMC N2 are both "2 nm class".

## Common mistakes

- Reading "2 nm" as a gate length or wire pitch.
- Expecting double the speed. Each node now brings 10-15% speed or 25-30% power improvements.
- Forgetting that SRAM barely shrinks on new nodes, which pushes designs towards chiplets with cache on older, cheaper dies.

## Follow-up questions

- [What is a semiconductor, and how is a chip made?](/interview/what-is-a-semiconductor/)
- [How does EUV lithography work?](/interview/euv-lithography-asml/)
- [3 nm vs 5 nm: what do process nodes actually change?](/interview/process-nodes-3nm-5nm/)
