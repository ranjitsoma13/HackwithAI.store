---
title: DAC vs ACC vs AEC vs AOC - which cable for short data center links?
slug: active-copper-and-dac-cables
topic: Interconnects & networking
level: Mid
description: Short-reach data center cables compared - passive direct attach copper (DAC), active copper cables (ACC) with linear redrivers, active electrical cables (AEC) with retimers, active optical cables (AOC), reach at 400G and 800G, power, cost, weight and airflow, and where AI racks use each.
answer: For links of a few metres, copper is cheapest and lowest power. A passive direct attach copper cable (DAC) has no electronics, but at 100G-200G per lane it reaches only a couple of metres. Active copper cables (ACC) add linear redrivers to boost the signal, and active electrical cables (AEC) add retimers that fully clean it up, extending copper to roughly 3-7 metres. Beyond that, active optical cables (AOC) or separate optical transceivers are needed. AI racks use copper heavily inside and between neighbouring racks to save power and cost.
field_note:
---

## Options

| Type | Electronics | Typical reach at 100G/lane | Power | Cost |
|---|---|---|---|---|
| DAC (passive) | None | ~2-3 m | ~0 W | Lowest |
| ACC (active copper) | Linear redriver | ~3-5 m | Low | Low |
| AEC (active electrical) | Retimer (DSP) | ~5-7 m | Moderate | Medium |
| AOC (active optical) | Optics built into cable | 30-100 m+ | Higher | Medium-high |
| Transceivers + fiber | Separate modules | Up to km | Highest | Highest (but flexible) |

At 200G per lane, all copper reaches shrink further.

## Trade-offs

- **Copper**: thick and heavy cables, harder bend radius and airflow management, but very reliable and cheap.
- **AEC**: thinner gauge possible, longer reach; adds latency and power from retimers.
- **Optics**: thin, light, long reach; more power and cost per link, more failure points.

## In AI systems

- NVL72 racks use thousands of copper links in the NVLink spine.
- Server-to-top-of-rack and adjacent-rack connections often use DAC or AEC.
- Leaf-to-spine across the hall uses optics.

## Choosing

1. Measure the real route length including slack.
2. Check the vendor's supported cable list for the switch and NIC.
3. Consider airflow and cable weight in dense racks.

## Common mistakes

- Ordering cables by straight-line distance and ending up too short.
- Using unsupported third-party cables that fail link training.

## Follow-up questions

- [Single-mode vs multimode fiber](/interview/single-mode-vs-multimode-fiber/)
- [What is an optical interconnect?](/interview/optical-interconnect/)
- [Retimer vs redriver](/interview/pcie-retimer-vs-redriver/)
