---
title: What is backside power delivery (PowerVia, Super Power Rail)?
slug: backside-power-delivery
topic: Semiconductors & chipmaking
level: Senior
description: Backside power delivery explained - moving power wires to the back of the wafer, why front-side power competes with signal routing and causes IR drop, Intel PowerVia on 18A, TSMC A16 Super Power Rail, Samsung SF2Z, wafer thinning and bonding steps, benefits and challenges.
answer: Traditionally, a chip's power and signal wires share the metal layers on top of the transistors, so thick power lines take routing space and power must travel down through many layers, losing voltage on the way. Backside power delivery puts the power network on the back of the wafer instead. After the front side is built, the wafer is bonded to a carrier, thinned from behind, and power wiring is built there, connecting directly to the transistors. That frees front-side space for signals and cuts voltage drop. Intel 18A (PowerVia) ships it first; TSMC's A16 and Samsung's SF2Z follow.
field_note:
---

## The problem with front-side power

- Power and ground wires take a large share of the lower metal layers.
- Current passes through a dozen-plus layers of vias and thin wires, causing **IR drop** (voltage loss) and hotspots.
- Signal routing gets congested, limiting how densely cells can be packed.

## How backside power works

1. Build transistors and front-side signal wiring as usual.
2. Bond the wafer face-down to a carrier wafer.
3. Thin the original wafer from the back until the transistor layer is nearly exposed.
4. Build power wiring on the back, connecting to transistors (through nano-TSVs or directly to the source/drain contacts).
5. Add bumps for the package on the backside.

## Implementations

| Company | Name | Approach | Node |
|---|---|---|---|
| Intel | PowerVia | Nano-TSVs from backside to transistors | 18A |
| TSMC | Super Power Rail | Direct backside contact to source/drain | A16 (H2 2026) |
| Samsung | BSPDN | Backside power network | SF2Z |

## Benefits

- Lower IR drop, more stable voltage, so higher frequency or lower voltage.
- Better cell utilisation and density.
- Shorter, cleaner signal routing.

## Challenges

- Wafer bonding and thinning add cost and steps.
- Heat: the transistor layer is now sandwiched, changing how heat escapes.
- Debugging: probing transistors from the back is harder.
- Alignment of backside features to front-side transistors.

## Common mistakes

- Confusing backside power with 3D stacking; it is a single die with wiring on both sides.
- Assuming it only helps density; IR drop and performance gains matter most for high-power chips.

## Follow-up questions

- [Gate-all-around vs FinFET](/interview/gate-all-around-vs-finfet/)
- [Intel 18A vs TSMC N2](/interview/intel-18a-vs-tsmc-n2/)
- [What is TSMC's 2 nm process?](/interview/tsmc-2nm-process/)
