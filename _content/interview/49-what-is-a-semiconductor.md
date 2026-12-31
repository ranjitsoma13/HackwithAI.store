---
title: What is a semiconductor, and how does a transistor become a chip?
slug: what-is-a-semiconductor
topic: Semiconductors & chipmaking
level: Junior
description: Semiconductors explained from first principles - silicon and doping, how a MOSFET transistor switches, CMOS logic, how chips are made on wafers (lithography, etching, deposition), the industry's business models (fabless, foundry, IDM) and why chips matter so much.
answer: A semiconductor is a material, usually silicon, whose conductivity can be controlled by adding impurities (doping) and by applying a voltage. A MOSFET transistor uses a gate voltage to switch current on or off between source and drain, and billions of these switches wired together in CMOS logic make a processor or memory chip. Chips are built layer by layer on silicon wafers using lithography, etching and deposition in fabs, mostly run by foundries like TSMC for fabless designers like NVIDIA, AMD and Apple.
field_note:
---

## From material to switch

- Pure silicon conducts poorly. Adding a few atoms of phosphorus gives spare electrons (**n-type**); boron leaves "holes" (**p-type**).
- A **MOSFET** has a source, a drain and a gate separated from the channel by a thin insulator. A voltage on the gate creates a conducting channel: the transistor is on.
- **CMOS** pairs n-type and p-type transistors so that one is always off, and current flows only while switching. That is why digital chips can hold billions of transistors without melting.

## Transistor shapes over time

| Era | Structure | Why it changed |
|---|---|---|
| Up to ~28 nm | Planar | Gate controls the channel from one side only |
| 22 nm to 3 nm | **FinFET** | Channel raised as a fin, gate on three sides, less leakage |
| 2 nm era | **Gate-all-around (GAA) nanosheets** | Gate wraps the channel completely; Intel calls it RibbonFET |
| Next | CFET (stacked n and p transistors) | Even higher density |

## How a chip is made

1. **Wafer**: a polished 300 mm disc of pure silicon.
2. **Lithography**: light (EUV at 13.5 nm for the finest layers) projects the pattern onto a light-sensitive resist.
3. **Etch and deposition**: remove or add material where the pattern says; implant dopants.
4. Repeat for **dozens of layers**, transistors first, then copper wiring (the metal stack).
5. **Test and dice**: probe each die, cut the wafer up.
6. **Packaging**: put the die in a package, or combine several dies with advanced packaging such as CoWoS.

A leading-edge chip takes around three months and over a thousand process steps.

## The industry

| Model | Does | Examples |
|---|---|---|
| **Fabless** | Designs chips, outsources making them | NVIDIA, AMD, Apple, Qualcomm, Broadcom |
| **Foundry** | Makes chips for others | TSMC, Samsung Foundry, GlobalFoundries, Intel Foundry |
| **IDM** | Designs and makes its own | Intel, Samsung, Texas Instruments, Micron |
| **Equipment** | Builds the tools | ASML, Applied Materials, Lam Research, Tokyo Electron, KLA |
| **EDA and IP** | Design software and building blocks | Synopsys, Cadence, Arm |

## Common mistakes

- Thinking "nm" node names are a real dimension. "3 nm" and "2 nm" are marketing labels; no feature is that size.
- Treating chip design and manufacturing as the same business.
- Forgetting packaging and memory: an AI GPU is limited as much by HBM and CoWoS supply as by its own die.

## Follow-up questions

- [What is TSMC's 2 nm process, and what is gate-all-around?](/interview/tsmc-2nm-process/)
- [How does EUV lithography work, and why does ASML matter?](/interview/euv-lithography-asml/)
- [What are chiplets?](/interview/chiplet-architecture/)
