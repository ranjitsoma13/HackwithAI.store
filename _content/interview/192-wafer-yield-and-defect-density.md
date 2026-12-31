---
title: What are wafer yield and defect density, and why do big chips cost so much?
slug: wafer-yield-and-defect-density
topic: Semiconductors & chipmaking
level: Mid
description: Semiconductor yield explained - dies per wafer, defect density (D0), the Poisson and Murphy yield models, why yield falls quickly as die area grows, binning and redundancy, cost per good die, how chiplets improve yield, and what "yield" claims in the news mean.
answer: A wafer holds many copies of a chip (dies), and random defects kill some of them. Yield is the fraction of dies that work. With a defect density D0 (defects per cm²), a simple model gives yield ≈ e^(-area x D0), so yield falls exponentially as die area grows: doubling a die's area squares the yield fraction. That's why huge chips are expensive - fewer fit on a wafer and more of them fail - and why designers use redundancy, binning (selling partly defective chips as lower models) and chiplets.
field_note:
---

## Dies per wafer

A 300 mm wafer has ~70,700 mm² of area. Edge losses and scribe lines mean usable dies are fewer than area / die size. Roughly: a 100 mm² die gives ~600+ candidates; an 800 mm² die gives ~60-70.

## Yield models

| Model | Formula | Notes |
|---|---|---|
| Poisson | Y = e^(-A x D0) | Simple, pessimistic for large dies |
| Murphy / negative binomial | Accounts for defect clustering | More realistic |

## Example (Poisson, D0 = 0.1 /cm²)

| Die area | Yield | Good dies per wafer (approx.) |
|---|---|---|
| 1 cm² (100 mm²) | ~90% | ~540 |
| 4 cm² (400 mm²) | ~67% | ~95 |
| 8 cm² (800 mm²) | ~45% | ~30 |

Cost per good die = wafer cost / good dies, so the 800 mm² chip costs far more than 8x the 100 mm² chip.

## How the industry copes

- **Redundancy**: spare SRAM rows, spare cores or SMs disabled after test (GPUs ship with some SMs off).
- **Binning**: sort dies by working units and speed into different products.
- **Chiplets**: several small dies yield better than one big one.
- **Process maturity**: D0 falls over the first year or two of a node's production.

## Reading news about yields

"70% yield" means little without die size and which defects count. Early yields on a new node are often quoted for small test chips or SRAM arrays.

## Common mistakes

- Assuming yield scales linearly with area.
- Ignoring parametric yield (dies that work but miss speed or power targets).

## Follow-up questions

- [What is chiplet architecture?](/interview/chiplet-architecture/)
- [Why is the Blackwell B200 made of two dies?](/interview/blackwell-dual-die-design/)
- [3nm vs 5nm](/interview/process-nodes-3nm-5nm/)
