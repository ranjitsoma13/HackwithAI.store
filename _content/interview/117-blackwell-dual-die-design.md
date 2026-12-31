---
title: Why is the Blackwell B200 made of two dies?
slug: blackwell-dual-die-design
topic: GPUs & NVIDIA
level: Senior
description: The Blackwell B200 dual-die design explained - the reticle limit, two reticle-sized dies joined by the 10 TB/s NV-HBI link, why software sees one GPU, CoWoS-L packaging with local silicon bridges, 8 HBM3E stacks, yield and cost trade-offs, and how this compares with AMD's chiplet approach.
answer: A single chip cannot be larger than the lithography reticle, roughly 26 x 33 mm (about 858 mm²). Hopper was already near that limit, so for Blackwell NVIDIA put two reticle-sized dies side by side in one package, joined by NV-HBI, a 10 TB/s die-to-die link. The link is fast enough that the two dies behave as one GPU with one memory space, so software doesn't need to change. The package uses TSMC's CoWoS-L with silicon bridges and carries eight HBM3E stacks.
field_note:
---

## The reticle limit

Lithography scanners expose one field at a time, about 26 mm x 33 mm. A chip larger than that cannot be printed in one exposure. To get more transistors than one reticle allows, you must either shrink the process or use multiple dies.

## Blackwell's approach

| Feature | B200 |
|---|---|
| Dies | 2 reticle-sized compute dies |
| Transistors | ~208 billion total |
| Die-to-die link | NV-HBI, 10 TB/s |
| Memory | 8 HBM3E stacks (4 per die), 192 GB on B200 |
| Packaging | TSMC CoWoS-L (organic interposer with local silicon interconnect bridges) |
| Process | TSMC 4NP |

## Why software sees one GPU

The die-to-die link has enough bandwidth and low enough latency that caches stay coherent and memory accesses from either die reach any HBM stack. CUDA reports a single device. Some performance work still pays attention to locality, but correctness does not depend on it.

## Trade-offs

- **Pros**: more transistors than one reticle; two smaller dies can be built at reasonable yield.
- **Cons**: expensive, complex packaging; die-to-die link power; packaging capacity becomes a supply bottleneck.

## Comparison with AMD

AMD's Instinct MI300X uses many smaller chiplets: compute dies stacked on I/O dies, plus HBM stacks. NVIDIA chose two large dies with a very wide link. Both approaches beat the reticle limit; they differ in granularity.

## Common mistakes

- Saying B200 is two GPUs; it is one GPU built from two dies.
- Ignoring packaging: CoWoS capacity limited early Blackwell supply.

## Follow-up questions

- [What is chiplet architecture?](/interview/chiplet-architecture/)
- [CoWoS-S vs CoWoS-L](/interview/cowos-s-vs-cowos-l/)
- [NVIDIA B200 vs GB200](/interview/nvidia-b200-vs-gb200/)
