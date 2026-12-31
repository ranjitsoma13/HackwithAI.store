---
title: How does EUV lithography work, and why is ASML the only supplier?
slug: euv-lithography-asml
topic: Semiconductors & chipmaking
level: Mid
description: EUV lithography explained - printing chip patterns with 13.5 nm light, how a tin-droplet plasma makes the light, mirror optics in a vacuum, resolution and numerical aperture, High-NA EUV, multi-patterning vs EUV, machine cost, and why ASML holds a monopoly.
answer: Lithography projects a chip's pattern onto a light-sensitive layer on the wafer, and the shorter the light's wavelength, the finer the features it can print. EUV (extreme ultraviolet) uses 13.5 nm light instead of the 193 nm of older deep-UV tools. The light is made by hitting tiny tin droplets with a powerful laser about 50,000 times per second, then reflected by ultra-precise mirrors in a vacuum. ASML in the Netherlands is the only company that makes EUV machines, after decades of development with partners like Zeiss and Trumpf.
field_note:
---

## Why wavelength matters

Resolution roughly follows: **smallest feature ≈ k₁ × λ / NA**, where λ is wavelength and NA the numerical aperture of the optics.

| Technology | Wavelength | NA | Single-exposure pitch (approx.) |
|---|---|---|---|
| DUV immersion (ArF) | 193 nm | 1.35 | ~80 nm, needs multi-patterning below |
| **EUV** | 13.5 nm | 0.33 | ~26-30 nm |
| **High-NA EUV** | 13.5 nm | 0.55 | ~16-20 nm |

Before EUV, fabs printed small features by exposing each layer two to four times (multi-patterning), which added steps, cost and defects.

## How an EUV machine works

1. **Light source**: a CO₂ laser hits falling tin droplets (first a pre-pulse to flatten each one, then the main pulse), creating a plasma that emits 13.5 nm light.
2. **Optics**: EUV is absorbed by air and glass, so everything is in a vacuum and uses **multilayer mirrors** polished to atomic smoothness.
3. **Reticle (mask)**: also reflective; the pattern is reflected rather than shone through.
4. **Wafer stage**: moves with nanometre precision while scanning.

Each machine is the size of a bus, needs several aircraft to ship, and costs around $200 million; High-NA tools cost more than $350 million.

## High-NA EUV

ASML's EXE series (0.55 NA) prints finer lines in one exposure. Intel was first to adopt it for future nodes; TSMC has been more cautious about cost. A trade-off: High-NA halves the maximum field size, which matters for very large dies.

## Why ASML has a monopoly

- Decades of R&D (EUV research started in the 1980s-90s), funded partly by Intel, TSMC and Samsung.
- A unique supply chain: Zeiss optics, Trumpf lasers, Cymer light sources.
- Export controls: EUV tools can't be sold to China, which shapes where leading-edge chips can be made.

## Common mistakes

- Thinking EUV prints 13.5 nm features. The wavelength is 13.5 nm; printed pitches are larger.
- Assuming every layer uses EUV. Only the finest layers do; DUV still prints most of the others.
- Overlooking resist and mask defects, which are big EUV challenges.

## Follow-up questions

- [What is a semiconductor, and how is a chip made?](/interview/what-is-a-semiconductor/)
- [3 nm vs 5 nm process nodes](/interview/process-nodes-3nm-5nm/)
- [TSMC's 2 nm process](/interview/tsmc-2nm-process/)
