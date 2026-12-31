---
title: Silicon interposer vs bridge (EMIB) - how are chiplets connected in a package?
slug: interposer-vs-bridge-emib
topic: Semiconductors & chipmaking
level: Senior
description: 2.5D packaging options compared - full silicon interposers (TSMC CoWoS-S), organic interposers with local silicon bridges (CoWoS-L), Intel EMIB embedded bridges, fan-out (InFO), glass substrates, interposer size limits beyond the reticle, cost, signal density and which AI chips use which approach.
answer: To place a GPU next to HBM stacks with thousands of fine wires between them, the package needs very dense wiring. A silicon interposer is a large piece of silicon with wiring under all the chips (TSMC CoWoS-S), giving excellent density but limited size and high cost. A bridge approach puts small silicon pieces only where chips meet, embedded in an organic substrate (Intel EMIB) or an organic interposer (TSMC CoWoS-L), which allows much larger packages more cheaply. Blackwell uses CoWoS-L; earlier GPUs like H100 used CoWoS-S.
field_note:
---

## Options

| Approach | Structure | Strengths | Limits |
|---|---|---|---|
| Silicon interposer (CoWoS-S) | Full silicon layer under all dies, with TSVs | Densest wiring everywhere | Size limited (stitching beyond the reticle is costly); expensive |
| CoWoS-L | Organic interposer + local silicon interconnect (LSI) bridges | Very large packages, dense where needed | Complex assembly |
| Intel EMIB | Small silicon bridges embedded in the package substrate | No large interposer; scalable, cheaper | Bridges only between adjacent dies |
| Fan-out (InFO, etc.) | Redistribution layers in mold compound | Thin, low cost (mobile) | Lower density than silicon |
| Glass substrates | Glass core instead of organic | Flatter, finer features, larger sizes | In development |

## Why package size matters

AI accelerators keep adding compute dies and HBM stacks. An interposer several times the reticle size is needed for eight or more HBM stacks plus two large dies; bridges make that feasible.

## Who uses what (examples)

- NVIDIA H100/H200: CoWoS-S.
- NVIDIA Blackwell: CoWoS-L.
- Intel Ponte Vecchio, Xeon chiplet designs: EMIB (plus Foveros 3D stacking).
- AMD MI300: CoWoS-S with 3D-stacked dies.

## Signal and power considerations

- Dense, short wires give high bandwidth at low energy per bit.
- Power delivery through interposers (TSVs) and warpage of large packages are major engineering challenges.

## Common mistakes

- Treating all 2.5D packaging as the same.
- Ignoring packaging capacity as a supply constraint.

## Follow-up questions

- [CoWoS-S vs CoWoS-L](/interview/cowos-s-vs-cowos-l/)
- [What is CoWoS?](/interview/cowos-advanced-packaging/)
- [What is UCIe?](/interview/ucie-chiplet-interconnect/)
