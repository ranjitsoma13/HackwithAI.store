---
title: What is inside an AI data center, and how is it different from a normal one?
slug: ai-data-center
topic: AI & machine learning
level: Mid
description: AI data centers explained - GPU racks at 100+ kW, liquid cooling, scale-up NVLink domains and scale-out InfiniBand or Ethernet fabrics, storage for training data and checkpoints, power supply in hundreds of megawatts, and why sites are planned around electricity.
answer: An AI data center is built around dense GPU or accelerator racks that each draw 100 kW or more, compared with 5-15 kW for a typical enterprise rack. That forces direct-to-chip liquid cooling, much heavier power distribution, and campuses measured in hundreds of megawatts to gigawatts. Inside, GPUs are joined by a fast scale-up link (NVLink) within a rack and a lossless high-bandwidth network (InfiniBand or AI-tuned Ethernet) between racks, with fast storage for training data and checkpoints.
field_note:
---

## The building blocks

| Layer | Traditional data center | AI data center |
|---|---|---|
| Rack power | 5-15 kW | 50-130 kW today, heading past 200 kW |
| Cooling | Air (CRAC units, hot/cold aisles) | Direct-to-chip liquid, sometimes immersion |
| Compute | CPU servers | GPU/accelerator systems (8-GPU HGX, NVL72 racks) |
| Network per server | 25-100 Gb/s | 400-800 Gb/s per GPU, plus NVLink inside the rack |
| Traffic pattern | North-south (users to servers) | East-west (GPU to GPU), very bursty |
| Site size | 10-50 MW | 100 MW to multiple GW |

## The network: three fabrics

1. **Scale-up**: NVLink/NVSwitch joins 8 to 72 GPUs into one memory domain.
2. **Scale-out (back-end)**: every GPU gets its own 400G or 800G NIC into a non-blocking InfiniBand or RoCE Ethernet fabric (rail-optimised, fat-tree topologies) for collective operations like all-reduce.
3. **Front-end**: ordinary Ethernet for storage, users and management.

A single slow link or congestion hotspot stalls a whole training job, so these fabrics use congestion control, adaptive routing and in-network reduction.

## Power and cooling

- GPUs at 1,000-1,400 W each and NVL72 racks at ~120 kW can't be air cooled; cold plates on the chips carry heat to a coolant distribution unit (CDU).
- Power arrives at high voltage, with large battery and generator backup. Training jobs cause sudden power swings that utilities and the site have to absorb.
- Electricity availability now decides where AI data centers are built, sometimes next to power plants.

## Storage

- Parallel file systems or fast object storage feed training data at hundreds of GB/s.
- **Checkpoints** - saving the full model state every so often - must be written quickly so a failure loses little work.

## Training cluster vs inference cluster

| | Training | Inference |
|---|---|---|
| Size | One job across thousands to 100,000+ GPUs | Many smaller replicas |
| Network | Back-end fabric is critical | Less demanding; latency to users matters |
| Utilisation | Near 100% for weeks | Follows user demand |
| Location | Wherever power is cheap | Closer to users |

## Common mistakes

- Thinking AI data centers are just more servers. Power density changes the building itself.
- Ignoring the network. A large share of the cost and many of the failures are in the fabric.
- Forgetting reliability: with tens of thousands of GPUs, something fails every few hours, so jobs must checkpoint and restart automatically.

## Follow-up questions

- [Why do data centers need liquid cooling?](/interview/liquid-cooling/)
- [InfiniBand vs Ethernet for AI clusters](/interview/infiniband-vs-ethernet/)
- [What is a hyperscale data center?](/interview/hyperscale-data-center/)
