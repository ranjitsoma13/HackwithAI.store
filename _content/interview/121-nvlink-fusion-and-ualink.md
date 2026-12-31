---
title: What are NVLink Fusion and UALink?
slug: nvlink-fusion-and-ualink
topic: Interconnects & networking
level: Mid
description: NVLink Fusion and UALink explained - NVIDIA opening NVLink to third-party CPUs and custom accelerators, the open UALink scale-up standard backed by AMD, Intel, Google, Meta, Microsoft and others (UALink 1.0 at 200 Gb/s per lane, up to 1,024 accelerators), how they compare with Ethernet-based scale-up, and what it means for the market.
answer: Both are about scale-up: connecting many accelerators into one high-bandwidth, memory-semantic domain. NVLink Fusion, announced in 2025, lets other companies' CPUs and custom accelerators plug into NVIDIA's NVLink fabric and racks. UALink (Ultra Accelerator Link) is an open alternative from a consortium including AMD, Intel, Google, Meta, Microsoft and Broadcom; its 1.0 specification (2025) defines 200 Gb/s lanes and pods of up to 1,024 accelerators with load/store memory access. Ethernet-based scale-up designs compete with both.
field_note:
---

## Scale-up vs scale-out

| | Scale-up | Scale-out |
|---|---|---|
| Purpose | Make many accelerators act like one big one | Connect many servers or racks |
| Traffic | Memory loads/stores, tensor parallel, all-to-all | Data parallel gradients, pipeline stages |
| Examples | NVLink, UALink, AMD Infinity Fabric | InfiniBand, Ethernet (RoCE, Ultra Ethernet) |
| Reach | Rack or a few racks | Whole data center |

## NVLink Fusion

- NVIDIA licenses NVLink chiplets/IP so a partner's custom CPU or AI accelerator can join an NVLink domain with NVIDIA GPUs and switches.
- Lets hyperscalers mix their own chips into NVIDIA rack designs.
- The fabric, switches and rack architecture remain NVIDIA's.

## UALink

- Open specification from the UALink Consortium.
- 1.0 spec: 200 GT/s-class lanes, up to 1,024 accelerators in a pod, memory-semantic (load, store, atomic) operations between accelerators.
- Reuses Ethernet-style physical layers to lower cost; dedicated UALink switches are expected from several vendors.
- Aimed at AMD, Intel and custom accelerators that want an NVLink-like fabric without depending on NVIDIA.

## Ethernet for scale-up

Some vendors push scale-up over Ethernet (for example Broadcom's scale-up Ethernet work), betting on Ethernet's ecosystem and switch roadmap.

## What to watch

- Real products and switch availability.
- Software support: collective libraries (NCCL, RCCL) and memory models.
- Whether hyperscalers standardise on one approach.

## Common mistakes

- Treating UALink as a replacement for Ethernet scale-out; it targets scale-up.
- Assuming NVLink Fusion makes NVLink an open standard; it is licensing, not an open spec.

## Follow-up questions

- [How does an NVL72 rack work?](/interview/nvlink-switch-and-nvl72/)
- [What is the Ultra Ethernet Consortium?](/interview/ultra-ethernet-consortium/)
- [What is NVIDIA NVLink?](/interview/nvidia-nvlink/)
