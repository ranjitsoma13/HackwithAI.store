---
title: What is in-memory computing (compute-in-memory)?
slug: in-memory-computing
topic: Emerging tech
level: Senior
description: Compute-in-memory explained - the memory wall and energy cost of moving data, analog matrix-vector multiplication in memory arrays using Ohm's and Kirchhoff's laws, SRAM, flash, ReRAM and PCM based designs, digital compute-in-memory, near-memory processing (HBM-PIM), accuracy and ADC overheads, and products in edge AI.
answer: In conventional chips, moving data between memory and processors costs far more energy than the arithmetic itself - the "memory wall." Compute-in-memory performs operations inside the memory array. In analog designs, neural network weights are stored as conductances in a crossbar of memory cells; applying input voltages to the rows makes currents add up on each column (Ohm's and Kirchhoff's laws), computing a whole matrix-vector multiply in one step. Digital variants add simple logic inside SRAM arrays, and near-memory processing puts compute next to DRAM banks. Accuracy, ADC cost and manufacturing variation are the main challenges.
field_note:
---

## Why it helps

Reading a value from DRAM can cost hundreds of times more energy than a multiply-add on-chip. AI inference reads every weight for every token or image, so avoiding data movement saves energy.

## Approaches

| Approach | How | Notes |
|---|---|---|
| Analog crossbar (ReRAM, PCM, flash) | Weights as conductances; currents sum on bit lines | Very efficient; limited precision, drift |
| Analog SRAM | Charge or current sharing in SRAM cells | Uses standard CMOS |
| Digital in-SRAM | Bit-serial logic in or beside SRAM arrays | Exact results, easier to build |
| Near-memory / PIM | Compute units next to DRAM banks (e.g. Samsung HBM-PIM, UPMEM) | Speeds memory-bound kernels |

## The analog multiply

```
inputs as voltages on rows -> each cell passes current = V x G -> column current = sum(V_i x G_i)
```

One read of the array gives N dot products at once.

## Challenges

- **Precision**: device variation, noise and drift limit effective bits (often 4-8).
- **ADCs**: converting many column currents to digital consumes much of the energy and area.
- **Endurance and programming**: emerging memories wear out with writes; training on-chip is hard.
- **Mapping**: large models must be split across many arrays and still move activations.

## Where it is used

Low-power edge inference chips (keyword spotting, vision), research accelerators, and near-memory products for databases and analytics.

## Common mistakes

- Comparing array-level efficiency without counting ADCs and data movement between arrays.
- Assuming analog accuracy is sufficient for training.

## Follow-up questions

- [What is neuromorphic computing?](/interview/neuromorphic-computing/)
- [What are spiking neural networks?](/interview/spiking-neural-networks/)
- [What is HBM?](/interview/hbm4-memory/)
