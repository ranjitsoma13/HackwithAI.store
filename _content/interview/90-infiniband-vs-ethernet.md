---
title: InfiniBand vs Ethernet for AI clusters - what is the difference?
slug: infiniband-vs-ethernet
topic: Interconnects & networking
level: Mid
description: InfiniBand vs Ethernet for AI and HPC - RDMA, credit-based lossless flow control vs RoCE with PFC and ECN, speeds (NDR 400G, XDR 800G), latency, in-network computing (SHARP), NVIDIA Spectrum-X, the Ultra Ethernet Consortium, cost and operations.
answer: InfiniBand is a network built for HPC - lossless by design with credit-based flow control, native RDMA, very low latency, and features like in-network reduction (SHARP), managed by a central subnet manager. Ethernet is the universal data center network; for AI it uses RDMA over Converged Ethernet (RoCE) plus congestion control to approach InfiniBand's behaviour. InfiniBand led AI training clusters, but AI-tuned Ethernet (NVIDIA Spectrum-X, Broadcom, Ultra Ethernet) is now widely used because of cost, scale and operator familiarity.
field_note:
---

## Side by side

| | InfiniBand | Ethernet for AI (RoCE) |
|---|---|---|
| Speeds per port | NDR 400 Gb/s, XDR 800 Gb/s | 400G, 800G, 1.6T coming |
| Loss handling | Lossless by design (link-level credits) | Lossy by default; PFC, ECN and congestion control make it near-lossless |
| RDMA | Native | RoCE v2 (over UDP/IP) |
| Latency (switch) | Very low (~100-200 ns) | Low, slightly higher |
| Management | Subnet manager, centralised routing | Standard distributed protocols (BGP etc.) |
| In-network computing | SHARP reductions in switches | Emerging in some products |
| Vendors | Mostly NVIDIA | Many: Arista, Cisco, Broadcom, NVIDIA, Juniper |
| Ops skills | Specialised | Common |

## Why AI training cares

Training jobs repeatedly run **collective operations** (all-reduce, all-gather, all-to-all) across thousands of GPUs. The slowest flow decides when every GPU can continue, so **tail latency and congestion** matter more than average bandwidth. A dropped packet that triggers a retransmit can stall the whole job.

## How Ethernet caught up

- **RoCE v2** gives RDMA (direct memory-to-memory transfers that bypass the CPU) over IP networks.
- **PFC** pauses traffic per priority to avoid drops; **ECN/DCQCN** and newer schemes slow senders before queues overflow.
- **Adaptive routing and packet spraying** spread flows across all paths (Spectrum-X, Broadcom Tomahawk/Jericho).
- **Ultra Ethernet Consortium (UEC)** published its 1.0 specification in 2025: a new transport designed for AI and HPC over Ethernet.

## Choosing

| Choose InfiniBand when | Choose Ethernet when |
|---|---|
| Maximum training performance at moderate scale with a proven stack | Very large scale, multi-vendor, or reuse of existing skills |
| HPC codes tuned for it | Cost and supply flexibility matter |
| You want SHARP and tight NVIDIA integration | You need one network for AI, storage and front-end |

## Common mistakes

- Running RoCE without properly configured PFC/ECN and getting poor all-reduce performance.
- Comparing only port speed; congestion behaviour and topology matter more.
- Mixing up the scale-up fabric (NVLink) with the scale-out network (IB/Ethernet).

## Follow-up questions

- [What is Ethernet 800G?](/interview/ethernet-800g/)
- [What is NVLink?](/interview/nvidia-nvlink/)
- [What is inside an AI data center?](/interview/ai-data-center/)
