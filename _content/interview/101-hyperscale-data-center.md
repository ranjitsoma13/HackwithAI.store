---
title: What is a hyperscale data center?
slug: hyperscale-data-center
topic: Emerging tech
level: Mid
description: Hyperscale data centers explained - what makes a facility hyperscale, the companies that run them, standardised custom hardware, software-defined operations, power usage effectiveness (PUE), campus sizes from 100 MW to gigawatts, how AI is changing their design, and hyperscale vs colocation vs enterprise.
answer: A hyperscale data center is a very large facility, usually 100 MW or more on a campus with hundreds of thousands of servers, run by a company like AWS, Microsoft, Google, Meta or Oracle. Hyperscalers design their own standardised servers, networks and often chips, and run everything through automation so a small team can manage enormous fleets. They are far more energy-efficient than typical enterprise data centers. AI is now reshaping them toward much higher rack power, liquid cooling and gigawatt-scale campuses.
field_note:
---

## Hyperscale vs other data centers

| | Enterprise | Colocation | **Hyperscale** |
|---|---|---|---|
| Owner | One company for its own IT | Provider renting space to many tenants | Cloud or internet giant |
| Size | 1-10 MW | 5-50 MW | 100 MW to multi-GW campuses |
| Hardware | Bought from vendors | Tenants' own | Custom, standardised designs |
| Operations | Manual-heavy | Varies | Highly automated |
| PUE (typical) | ~1.5-1.8 | ~1.4-1.6 | ~1.1-1.2 |

## What makes them efficient

- **Custom hardware**: servers stripped of anything unneeded; designs shared through the Open Compute Project.
- **Scale purchasing**: power, servers and networking bought in huge volumes.
- **Automation**: software deploys, monitors, repairs and retires servers; failures are expected and handled by redundancy in software.
- **Efficient cooling**: hot aisle containment, free-air or evaporative cooling, and now liquid cooling.

**PUE (Power Usage Effectiveness)** = total facility power / IT equipment power. 1.0 would mean all power goes to computing; hyperscalers reach around 1.1.

## How AI is changing them

- Rack power rising from ~10 kW to 100+ kW for GPU racks.
- Liquid cooling loops built into new halls.
- Campus sizes jumping to gigawatts, often sited by power availability, with on-site generation or direct deals with power plants.
- Networks redesigned for east-west GPU traffic with 800G and optical fabrics.

## Challenges

- Grid capacity and permitting can take years.
- Water use for cooling in dry regions.
- Community concerns about land, noise and energy prices.
- Supply chain for transformers, switchgear and GPUs.

## Common mistakes

- Using "hyperscale" for any big data center; it refers to the operator model and scale.
- Assuming PUE captures all efficiency; it ignores how well the IT equipment itself is used.
- Forgetting that much hyperscale capacity is now built for AI rather than general cloud.

## Follow-up questions

- [What is inside an AI data center?](/interview/ai-data-center/)
- [Why do data centers need liquid cooling?](/interview/liquid-cooling/)
- [What is AI cloud computing?](/interview/ai-cloud-computing/)
