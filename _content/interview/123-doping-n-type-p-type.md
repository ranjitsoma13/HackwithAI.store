---
title: What is doping? N-type and P-type semiconductors explained
slug: doping-n-type-p-type
topic: Semiconductors & chipmaking
level: Junior
description: Semiconductor doping explained - adding tiny amounts of impurities to silicon, N-type (phosphorus, arsenic: extra electrons) vs P-type (boron: holes), the PN junction and diode behaviour, how doping is done in fabs (ion implantation, annealing), and how it builds transistors.
answer: Pure silicon conducts poorly. Doping adds a tiny, controlled amount of another element to change that. Adding atoms with one more outer electron than silicon, such as phosphorus or arsenic, gives free electrons: N-type silicon. Adding atoms with one fewer, such as boron, leaves "holes" that act like positive charges: P-type silicon. Where N-type meets P-type you get a PN junction, which lets current flow one way - a diode - and combinations of doped regions form transistors.
field_note:
---

## N-type vs P-type

| | N-type | P-type |
|---|---|---|
| Dopant | Phosphorus, arsenic (group 15) | Boron (group 13) |
| Majority carriers | Electrons | Holes |
| Used for | NMOS source/drain, PMOS wells | PMOS source/drain, NMOS wells |

Doping levels are tiny: often one dopant atom per million or more silicon atoms, yet conductivity changes by many orders of magnitude.

## The PN junction

At the boundary, electrons and holes recombine, leaving a **depletion region** with no free carriers and a built-in electric field.

- **Forward bias** (P side positive): the barrier shrinks, current flows.
- **Reverse bias**: the barrier grows, almost no current.

That one-way behaviour makes diodes, solar cells, LEDs, and the junctions inside transistors.

## How fabs dope silicon

1. **Ion implantation**: accelerate dopant ions and fire them into the wafer through a mask. Energy controls depth; dose controls concentration.
2. **Annealing**: heat the wafer (often for milliseconds with lasers or flash lamps) to repair damage and activate dopants.
3. **In-situ doping**: add dopants while growing epitaxial layers, used for modern source/drain regions.

## In a transistor

An NMOS transistor has N-type source and drain in a P-type region. The gate voltage inverts the P-type surface into an N-type channel connecting them.

## Common mistakes

- Thinking holes are particles; they are missing electrons that behave like positive carriers.
- Assuming more doping is always better; it reduces carrier mobility and raises leakage.

## Follow-up questions

- [How does a MOSFET work?](/interview/how-a-mosfet-works/)
- [What is a semiconductor?](/interview/what-is-a-semiconductor/)
- [Gate-all-around vs FinFET](/interview/gate-all-around-vs-finfet/)
