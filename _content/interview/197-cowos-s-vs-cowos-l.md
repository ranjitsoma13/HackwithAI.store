---
title: CoWoS-S vs CoWoS-L vs CoWoS-R - what is the difference?
slug: cowos-s-vs-cowos-l
topic: Semiconductors & chipmaking
level: Senior
description: TSMC CoWoS variants compared - CoWoS-S with a full silicon interposer, CoWoS-R with an organic redistribution-layer interposer, CoWoS-L with an organic interposer plus local silicon interconnect bridges, interposer sizes in reticle multiples, which AI chips use each, capacity expansion, and roadmap to larger packages and SoW.
answer: CoWoS (chip on wafer on substrate) is TSMC's family of 2.5D packages for AI chips. CoWoS-S uses a single silicon interposer under the logic dies and HBM, offering the finest wiring but limited size. CoWoS-R replaces silicon with an organic redistribution-layer interposer for lower cost and flexibility, with coarser wiring. CoWoS-L uses an organic interposer with embedded local silicon bridges where dies connect, combining large package size with fine-pitch links; it's used for NVIDIA Blackwell and is the main path to even larger AI packages.
field_note:
---

## Comparison

| | CoWoS-S | CoWoS-R | CoWoS-L |
|---|---|---|---|
| Interposer | Silicon (with TSVs) | Organic RDL | Organic RDL + local silicon interconnect (LSI) bridges |
| Wiring density | Highest everywhere | Lower | High at bridges |
| Max size (approx.) | ~3x reticle | Large | Larger (3.5x+ reticle, growing) |
| Cost | High | Lower | High, but scales better in size |
| Examples | NVIDIA A100/H100/H200, AMD MI300 | Networking, some HPC | NVIDIA Blackwell (B200/B300), future AI parts |

## Why CoWoS-L for Blackwell

- Two reticle-sized GPU dies plus eight HBM stacks need a very large package.
- A full silicon interposer that big is costly and yields poorly.
- Bridges provide the dense die-to-die and die-to-HBM links only where needed; the 10 TB/s NV-HBI link runs over them.

## Capacity

CoWoS capacity has been a key bottleneck for AI accelerators since 2023. TSMC has expanded it rapidly year after year and outsourced some steps to OSAT partners.

## Roadmap

- Larger CoWoS-L interposers (several reticles) for more HBM stacks and dies.
- SoW (system on wafer) for wafer-scale integration.
- Integration with co-packaged optics (COUPE).

## Common mistakes

- Thinking CoWoS refers to a single technology.
- Overlooking that HBM availability and CoWoS capacity must both scale for AI chip supply.

## Follow-up questions

- [What is CoWoS?](/interview/cowos-advanced-packaging/)
- [Silicon interposer vs bridge (EMIB)](/interview/interposer-vs-bridge-emib/)
- [Why is the Blackwell B200 made of two dies?](/interview/blackwell-dual-die-design/)
