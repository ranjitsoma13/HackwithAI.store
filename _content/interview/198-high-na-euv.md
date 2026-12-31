---
title: What is High-NA EUV, and why does it matter?
slug: high-na-euv
topic: Semiconductors & chipmaking
level: Senior
description: High-NA EUV lithography explained - raising numerical aperture from 0.33 to 0.55, finer resolution (about 8 nm vs 13 nm half-pitch), anamorphic optics and the half-size exposure field, stitching for large chips, ASML EXE:5000 and EXE:5200 tools, cost, Intel's early adoption, and when foundries will use it.
answer: High-NA EUV is ASML's next generation of extreme ultraviolet lithography. It increases the numerical aperture of the optics from 0.33 to 0.55, so the scanner can print features roughly 1.7 times finer - about 8 nm half-pitch versus 13 nm - in a single exposure instead of using several EUV exposures. To achieve this, the optics magnify differently in each direction (anamorphic), which halves the exposure field, so very large chips must be stitched from two fields. The tools cost several hundred million dollars each; Intel adopted them first for its 14A node, while TSMC is waiting until the economics work.
field_note:
---

## Low-NA vs High-NA

| | Low-NA EUV (NXE) | High-NA EUV (EXE) |
|---|---|---|
| Numerical aperture | 0.33 | 0.55 |
| Resolution (half-pitch) | ~13 nm | ~8 nm |
| Exposure field | 26 x 33 mm | 26 x 16.5 mm (half field) |
| Tool cost | ~€200 million class | ~€350-400 million class |
| Status | Volume production since 2019 | Early production tools (EXE:5000, EXE:5200) |

## Why higher NA

Resolution ≈ k1 x wavelength / NA. With the same 13.5 nm wavelength, a larger NA resolves smaller features, reducing the need for multi-patterning with low-NA EUV (fewer masks, fewer steps, fewer overlay errors).

## The half-field problem

The anamorphic optics (4x reduction in one direction, 8x in the other) keep mask sizes standard but halve the field. Chips larger than 26 x 16.5 mm need two exposures stitched together, a design and process challenge for big GPUs.

## Who uses it

- **Intel**: early adopter, planning High-NA for its 14A process.
- **TSMC**: has said A16 and its next nodes can be made without High-NA, evaluating it for later.
- **Samsung**, memory makers: evaluating for future nodes.

## Challenges

- Throughput and uptime of early tools.
- New photoresists and thinner resist films.
- Mask infrastructure and pellicles.
- Cost per wafer vs multi-patterning with existing EUV.

## Common mistakes

- Assuming every 2 nm-class process needs High-NA; current ones don't.
- Ignoring field size effects on large AI chips.

## Follow-up questions

- [How does EUV lithography work?](/interview/euv-lithography-asml/)
- [What is multi-patterning?](/interview/multi-patterning-duv/)
- [Intel 18A vs TSMC N2](/interview/intel-18a-vs-tsmc-n2/)
