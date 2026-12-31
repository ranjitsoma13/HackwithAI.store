---
title: How does a MOSFET work?
slug: how-a-mosfet-works
topic: Semiconductors & chipmaking
level: Junior
description: How a MOSFET transistor works - source, drain, gate and channel, how gate voltage creates an inversion layer, NMOS vs PMOS, threshold voltage, CMOS logic (an inverter), leakage, why transistors shrank from planar to FinFET to gate-all-around, and why this matters for power.
answer: A MOSFET is a voltage-controlled switch. It has a source and a drain separated by a channel region, with a gate electrode on top insulated by a thin oxide. When the gate voltage passes a threshold, it pulls charge carriers to the surface and forms a conducting channel, letting current flow from source to drain; below the threshold the switch is off. Modern chips pair NMOS and PMOS transistors in CMOS circuits, so almost no current flows except while switching, which keeps power low.
field_note:
---

## The parts

```
        Gate (metal)
        ─────────────
        thin oxide
Source ███ channel ███ Drain
        silicon body
```

| Term | Meaning |
|---|---|
| Source / drain | Heavily doped regions where current enters and leaves |
| Gate | Electrode that controls the channel |
| Gate oxide / dielectric | Insulator; modern chips use high-k materials |
| Threshold voltage (Vt) | Gate voltage at which the channel forms |

## NMOS and PMOS

- **NMOS**: electrons carry current; turns on with a positive gate voltage.
- **PMOS**: holes carry current; turns on when the gate is pulled low.

## CMOS: an inverter

A PMOS connects the output to the supply and an NMOS connects it to ground, with both gates tied to the input. Input high: NMOS on, PMOS off, output low. Input low: the opposite. In either steady state one transistor is off, so only leakage current flows. Every logic gate in a CPU or GPU is built from combinations like this.

## Power

- **Dynamic power** ≈ capacitance x voltage² x frequency: lowering voltage helps the most.
- **Leakage**: current that flows even when "off"; grows as transistors shrink.

## Why the shape keeps changing

As gates shrank, the gate lost control of the channel and leakage rose. The industry moved from **planar** transistors to **FinFETs** (gate wraps three sides of a fin, ~22-3 nm) to **gate-all-around nanosheets** (gate surrounds the channel, 2 nm class) to keep control and reduce leakage.

## Common mistakes

- Thinking transistors are on/off only; they are analog devices used as switches.
- Ignoring leakage when estimating chip power at small nodes.

## Follow-up questions

- [What is doping (N-type and P-type)?](/interview/doping-n-type-p-type/)
- [Gate-all-around vs FinFET](/interview/gate-all-around-vs-finfet/)
- [What is a semiconductor?](/interview/what-is-a-semiconductor/)
