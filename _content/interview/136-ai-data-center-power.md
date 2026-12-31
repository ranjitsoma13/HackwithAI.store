---
title: How much power does an AI data center use, and where does it come from?
slug: ai-data-center-power
topic: AI & machine learning
level: Mid
description: AI data center power explained - watts per GPU and kilowatts per rack, megawatts to gigawatts per campus, the power chain (grid, substation, transformers, UPS, PDUs, busway, 800 V DC), on-site generation and power purchase deals, grid interconnection delays, load swings from training jobs, and efficiency metrics.
answer: A single AI accelerator now draws roughly 700-1,400 W, a GB200 or GB300 NVL72 rack around 120-140 kW, and large AI campuses are being planned at hundreds of megawatts to multiple gigawatts - comparable to a city. Power comes from the grid through substations, transformers, uninterruptible power supplies and distribution to the racks; many new sites add on-site generation or direct contracts with power plants because grid connections can take years. Training jobs also swing power sharply as thousands of GPUs start and stop together, which grids and facilities must absorb.
field_note:
---

## Scale

| Level | Typical power |
|---|---|
| One H100 / B200 / B300 GPU | ~700 W / ~1,000 W / ~1,100-1,400 W |
| 8-GPU HGX server | ~10-15 kW |
| GB200/GB300 NVL72 rack | ~120-140 kW |
| 100,000-GPU cluster (with cooling and networking) | Roughly 150 MW+ |
| Frontier AI campus plans | 1 GW and more |

## The power chain

```
Grid (high voltage) -> substation -> medium-voltage switchgear
  -> transformers -> UPS (batteries) -> PDUs / busway -> rack power shelves -> GPUs
Backup: diesel or gas generators
```

New designs move toward higher-voltage DC distribution (for example NVIDIA's 800 V DC proposals) to cut copper and conversion losses as racks approach hundreds of kilowatts.

## Where the power comes from

- **Grid** connections, often the biggest delay (years for large loads).
- **Power purchase agreements** with wind, solar, nuclear or gas plants.
- **On-site generation**: gas turbines, fuel cells, and planned small modular reactors.
- **Batteries** for backup and to smooth load swings.

## Load swings

Synchronous training steps make thousands of GPUs ramp together; checkpoints or failures can drop power suddenly. Operators smooth this with software (power capping, staggered work) and energy storage.

## Efficiency

- **PUE** around 1.1-1.3 in modern facilities.
- Liquid cooling reduces fan and chiller power.
- Useful work per watt matters more: utilisation and software efficiency.

## Common mistakes

- Planning GPUs before securing power; power is now the main constraint on AI build-out.
- Ignoring cooling and networking power in cluster estimates.

## Follow-up questions

- [What is inside an AI data center?](/interview/ai-data-center/)
- [What is PUE?](/interview/pue-data-center-efficiency/)
- [Why do data centers need liquid cooling?](/interview/liquid-cooling/)
