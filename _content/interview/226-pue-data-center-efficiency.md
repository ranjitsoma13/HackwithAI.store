---
title: What is PUE, and how is data center efficiency measured?
slug: pue-data-center-efficiency
topic: Emerging tech
level: Junior
description: Power usage effectiveness explained - PUE as total facility power divided by IT power, typical values (1.1 for hyperscale, 1.5+ for older sites), what drives overhead (cooling, power conversion, lighting), measuring it correctly, related metrics (WUE, CUE, ERE), why liquid cooling improves PUE, and the limits of PUE as a metric.
answer: Power usage effectiveness (PUE) is a data center's total facility energy divided by the energy used by IT equipment. A PUE of 1.0 would mean every watt goes to servers, storage and networking; real facilities lose extra energy to cooling, power conversion and lighting. Large modern hyperscale sites report PUE around 1.1, while older enterprise data centers are often 1.5 or higher. PUE is useful for tracking facility overhead, but it says nothing about how efficiently the IT equipment itself does useful work, and it can be gamed by measurement choices.
field_note:
---

## Formula

`PUE = total facility energy / IT equipment energy`

Example: 12 MW facility, 10 MW IT → PUE 1.2 (2 MW overhead).

## Where overhead goes

| Component | Share of overhead |
|---|---|
| Cooling (chillers, CRAHs, pumps, fans) | Largest |
| Power conversion (UPS, transformers, distribution losses) | Significant |
| Lighting, security, offices | Small |

## Typical values

| Facility | PUE |
|---|---|
| Best hyperscale | ~1.06-1.15 |
| Modern colocation | ~1.2-1.4 |
| Older enterprise | 1.5-2.0+ |

## Improving PUE

- Free cooling with outside air or water where the climate allows.
- Hot/cold aisle containment.
- Higher supply air and water temperatures.
- Direct-to-chip liquid cooling, which removes heat more efficiently than air.
- High-efficiency UPS modes and higher distribution voltages.

## Related metrics

| Metric | Measures |
|---|---|
| WUE | Litres of water per kWh of IT energy |
| CUE | Carbon emissions per kWh of IT energy |
| ERE | Accounts for reused heat |

## Limits of PUE

- Moving fans from facility to inside servers lowers PUE without saving energy (server fans count as IT load).
- Doesn't measure useful work per watt (e.g. tokens or FLOPs per joule).
- Annual average vs peak values differ; comparisons need the same methodology.

## Common mistakes

- Comparing PUE across climates and measurement methods.
- Optimising PUE while increasing water use.

## Follow-up questions

- [How much power does an AI data center need?](/interview/ai-data-center-power/)
- [Direct-to-chip cooling and CDUs](/interview/direct-to-chip-cooling-cdu/)
- [What is liquid cooling?](/interview/liquid-cooling/)
