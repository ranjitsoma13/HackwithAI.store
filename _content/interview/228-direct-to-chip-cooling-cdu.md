---
title: How does direct-to-chip liquid cooling work? Cold plates and CDUs explained
slug: direct-to-chip-cooling-cdu
topic: Emerging tech
level: Mid
description: Direct-to-chip liquid cooling explained - cold plates on GPUs and CPUs, secondary coolant loops, coolant distribution units (CDUs) with heat exchangers and pumps, facility water loops, in-row vs in-rack CDUs, single-phase vs two-phase cooling, supply temperatures, leak detection and quick disconnects, and why AI racks above ~40 kW need it.
answer: Direct-to-chip cooling puts metal cold plates directly on hot components like GPUs and CPUs, with liquid flowing through them to carry heat away. Liquid absorbs heat far better than air, so racks drawing 100 kW or more can be cooled. The server loop connects through manifolds to a coolant distribution unit (CDU), which pumps the coolant, controls its temperature and pressure, and passes the heat through a heat exchanger to the building's facility water loop, which goes to cooling towers or dry coolers. Remaining components may still be air-cooled.
field_note:
---

## The loops

```
GPU cold plate -> rack manifold -> CDU (pump + heat exchanger) -> facility water -> dry cooler / tower
          (technology cooling system, TCS)          (facility water system, FWS)
```

## CDU roles

- Pumps coolant through the server loop at controlled flow and pressure.
- Isolates the clean server coolant (often treated water or propylene glycol mix) from facility water.
- Controls supply temperature to stay above dew point.
- Filters particles and monitors leaks, flow and quality.

## CDU types

| Type | Placement | Notes |
|---|---|---|
| In-rack | Inside the rack | Per-rack capacity, uses rack space |
| In-row | Beside racks | Serves several racks, larger capacity |
| Liquid-to-air | Rejects heat to room air | For sites without facility water; limited capacity |

## Single-phase vs two-phase

| | Single-phase | Two-phase |
|---|---|---|
| Coolant | Water-glycol stays liquid | Dielectric fluid boils in the cold plate |
| Heat transfer | Very good | Higher at hot spots |
| Maturity | Widely deployed | Emerging |

## Practical concerns

- Warm-water cooling (supply 30-45°C) enables free cooling and heat reuse.
- Drip-free quick disconnects for serviceability.
- Leak detection and automatic shut-off.
- Water quality and corrosion control.
- Redundant pumps and CDUs.

## Common mistakes

- Planning only the server side and forgetting facility water capacity.
- Ignoring the air-cooled share of remaining heat (memory, power supplies, NICs).

## Follow-up questions

- [What is liquid cooling?](/interview/liquid-cooling/)
- [What is immersion cooling?](/interview/immersion-cooling/)
- [What is PUE?](/interview/pue-data-center-efficiency/)
