---
title: Gate-all-around vs FinFET - what is the difference?
slug: gate-all-around-vs-finfet
topic: Semiconductors & chipmaking
level: Mid
description: Gate-all-around (GAA) nanosheet transistors vs FinFETs compared - how gate control evolved from planar to fin to nanosheet, why GAA cuts leakage and allows variable sheet widths, who uses it (TSMC N2, Samsung SF3/SF2, Intel 18A RibbonFET), manufacturing challenges, and what comes next (forksheet, CFET).
answer: A FinFET stands the channel up as a thin vertical fin and wraps the gate around three sides. A gate-all-around transistor turns the channel into a stack of thin horizontal nanosheets and surrounds each one completely with the gate. Wrapping all four sides gives better control of the channel, so the transistor leaks less when off and can run at lower voltage. Designers can also pick wider or narrower sheets per transistor. TSMC N2, Samsung's 3 nm and 2 nm, and Intel 18A (RibbonFET) all use GAA.
field_note:
---

## How gate control evolved

| Transistor | Gate covers | Era |
|---|---|---|
| Planar | Top of the channel | Until ~28/20 nm |
| FinFET | Three sides of a fin | Intel 22 nm (2011) to TSMC 3 nm |
| GAA nanosheet | All around stacked sheets | Samsung 3 nm (2022), TSMC N2 and Intel 18A (2025) |
| Forksheet / CFET | Sheets separated by a wall / NMOS stacked on PMOS | Research and future nodes |

## Why GAA helps

- **Electrostatic control**: better turn-off, lower leakage, steeper switching.
- **Width flexibility**: FinFET drive strength comes in whole fins (1, 2, 3...); nanosheet width can vary, so designers tune power vs performance per cell.
- **Lower operating voltage** at the same speed, which cuts dynamic power.

## Manufacturing challenges

- Grow alternating silicon and silicon-germanium layers, then selectively etch away the SiGe to release the sheets.
- Deposit gate dielectric and metal in the tiny gaps between sheets.
- New sources of variation and defects; early yields take time to mature.

## Who uses it

| Company | Name | First node |
|---|---|---|
| Samsung | MBCFET | SF3 (3 nm) |
| TSMC | Nanosheet | N2 |
| Intel | RibbonFET | 18A (with PowerVia backside power) |

## Common mistakes

- Thinking GAA is only about density; the main gain is control and power.
- Assuming all "2 nm" processes are equal; densities and performance differ between foundries.

## Follow-up questions

- [What is TSMC's 2 nm process?](/interview/tsmc-2nm-process/)
- [What is backside power delivery?](/interview/backside-power-delivery/)
- [Intel 18A vs TSMC N2](/interview/intel-18a-vs-tsmc-n2/)
