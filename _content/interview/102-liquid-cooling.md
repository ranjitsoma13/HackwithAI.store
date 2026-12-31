---
title: Why do data centers need liquid cooling, and how does it work?
slug: liquid-cooling
topic: Emerging tech
level: Mid
description: Data center liquid cooling explained - why air cooling stops working above ~40-50 kW per rack, direct-to-chip cold plates, coolant distribution units (CDUs), rear-door heat exchangers, single-phase and two-phase immersion, warm-water cooling and heat reuse, efficiency gains, and the risks.
answer: Air can only carry so much heat. Once GPUs reach 700-1,400 W each and racks pass roughly 40-50 kW, fans and air conditioning can't remove the heat efficiently. Liquid carries thousands of times more heat per volume than air. The most common approach, direct-to-chip cooling, pumps coolant through cold plates mounted on GPUs and CPUs, then to a coolant distribution unit (CDU) that hands the heat to the facility water loop. Immersion cooling submerges entire servers in a non-conductive fluid.
field_note:
---

## Why air runs out

| Rack type | Typical power | Cooling |
|---|---|---|
| Enterprise servers | 5-15 kW | Air |
| Dense CPU or older GPU racks | 20-40 kW | Air with containment, rear-door heat exchangers |
| HGX B200 racks | 40-60 kW | Air possible but strained; liquid preferred |
| GB200 / GB300 NVL72 | ~120-140 kW | **Liquid required** |
| Next-generation racks | 200 kW+ | Liquid, higher flow rates |

## Types of liquid cooling

| Type | How it works | Notes |
|---|---|---|
| **Rear-door heat exchanger** | Water-cooled coil on the back of an air-cooled rack | Easy retrofit, limited capacity |
| **Direct-to-chip (single-phase)** | Cold plates on chips, water-glycol loop | Most common for AI; still needs some air for other parts |
| **Direct-to-chip (two-phase)** | Fluid boils on the cold plate, absorbing more heat | Higher capacity, more complex |
| **Single-phase immersion** | Servers submerged in dielectric oil | Removes nearly all heat; servicing is messier |
| **Two-phase immersion** | Fluid boils off components and condenses | Very efficient; fluid cost and environmental concerns |

## The loop

```
Chip -> cold plate -> rack manifold -> CDU (heat exchanger, pumps)
     -> facility water loop -> cooling towers / dry coolers / chillers
```

Coolant often enters at 30-45 °C ("warm water"), so dry coolers can reject heat without power-hungry chillers for much of the year, and waste heat can warm buildings.

## Benefits

- Supports far denser racks, so less floor space per GPU.
- Lower fan power; chips run cooler and can boost higher.
- Better facility efficiency (PUE) and possible heat reuse.

## Risks and challenges

- Leaks: quick-disconnect fittings, leak detection and drip trays are standard.
- Water quality, corrosion and filtration.
- Retrofitting old buildings: floor loading, piping, CDU space.
- Staff skills and new maintenance procedures.

## Common mistakes

- Thinking liquid cooling is optional for the newest rack-scale AI systems.
- Forgetting the remaining air-cooled parts (power supplies, NICs, drives) still need airflow.
- Planning chips and racks without the facility water capacity to match.

## Follow-up questions

- [What is inside an AI data center?](/interview/ai-data-center/)
- [What is a hyperscale data center?](/interview/hyperscale-data-center/)
- [B200 vs GB200](/interview/nvidia-b200-vs-gb200/)
