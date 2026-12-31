---
title: What is a network-on-chip (NoC) in an SoC?
slug: noc-network-on-chip
topic: Semiconductors & chipmaking
level: Senior
description: Network-on-chip explained - why shared buses and crossbars don't scale in large SoCs, packetised on-chip interconnects with routers and links, mesh and ring topologies, coherent vs non-coherent NoCs (Arm CMN, CoreLink), AXI/CHI protocols, quality of service, deadlock avoidance, and how NoCs connect CPUs, GPUs, memory controllers and accelerators.
answer: A modern SoC has dozens of blocks - CPU clusters, GPU, NPU, memory controllers, PCIe, display, media engines - that all need to talk to memory and each other. A single shared bus can't handle that traffic, and a full crossbar gets too large. A network-on-chip connects blocks through small routers and links, sending transactions as packets, much like a tiny data network. Topologies such as meshes and rings scale to many agents, and NoCs provide quality-of-service controls, cache coherence for CPUs, and isolation between traffic classes.
field_note:
---

## Bus vs crossbar vs NoC

| | Shared bus | Crossbar | NoC |
|---|---|---|---|
| Scalability | Poor | Moderate (area grows fast) | Good |
| Concurrency | One transfer at a time | Many | Many |
| Wiring | Simple | Dense | Distributed, regular |
| Used for | Small MCUs | Medium SoCs | Large SoCs, server CPUs, GPUs |

## Building blocks

- **Network interfaces** translate block protocols (AXI, ACE, CHI) into packets.
- **Routers** forward packets; **links** connect routers.
- **Topologies**: mesh (server CPUs, many-core chips), ring (older Intel client CPUs), tree or custom.

## Coherent vs non-coherent

| Type | Example | Used for |
|---|---|---|
| Coherent mesh | Arm CMN (Coherent Mesh Network) with CHI | CPU clusters, caches, system-level cache |
| Non-coherent NoC | Arteris FlexNoC, Arm NI-700 | Peripherals, media, accelerators |

## Design concerns

- **Quality of service**: display and audio need guaranteed bandwidth; CPUs need low latency.
- **Deadlock avoidance**: virtual channels and routing rules.
- **Clock and power domains**: crossing between them safely.
- **Physical design**: long wires across big dies; NoCs split them into pipelined hops.
- **Security**: firewalls between masters and memory regions.

## Common mistakes

- Treating interconnect as an afterthought; it often limits SoC performance.
- Ignoring QoS, leading to display underruns when GPUs saturate memory.

## Follow-up questions

- [What is an SoC?](/interview/what-is-an-soc/)
- [How does SoC power management (DVFS) work?](/interview/soc-power-management-dvfs/)
- [What is cache coherence?](/interview/cpu-cache-coherence/)
