---
title: How are AI training cluster networks laid out? Rail-optimized fat trees explained
slug: ai-cluster-network-topology
topic: AI & machine learning
level: Senior
description: AI cluster network design explained - separate scale-up (NVLink) and scale-out (InfiniBand or Ethernet) networks, one NIC per GPU, rail-optimized leaf switches, non-blocking fat-tree (Clos) topologies, frontend vs backend vs storage networks, oversubscription, congestion control, and failure domains.
answer: Large AI clusters use several networks. Inside a server or rack, GPUs talk over NVLink. Between servers, each GPU usually has its own 400 or 800 Gb/s NIC on a dedicated backend network of InfiniBand or RoCE Ethernet, built as a non-blocking fat tree (Clos topology). In a rail-optimized design, GPU number k in every server connects to the same leaf switch ("rail k"), so the most common collective traffic stays one hop away. Separate frontend and storage networks carry user traffic, data loading and checkpoints.
field_note:
---

## The networks

| Network | Connects | Typical technology |
|---|---|---|
| Scale-up | GPUs inside a server or rack | NVLink, NVLink Switch |
| Backend (compute) | GPU NICs across servers | InfiniBand NDR/XDR or 400/800G RoCE Ethernet |
| Frontend | Servers to users, services, control plane | Standard data center Ethernet |
| Storage | Servers to parallel file systems/object stores | Ethernet or InfiniBand |
| Management | BMCs, out-of-band | 1/10G Ethernet |

## Rail-optimized fat tree

```
Server 1: GPU0 GPU1 ... GPU7
Server 2: GPU0 GPU1 ... GPU7
            |     |        |
         Leaf0  Leaf1 ... Leaf7     (rail switches)
            \     |        /
              Spine switches
```

- GPUs with the same index in different servers share a leaf: data-parallel collectives between them take one hop.
- Traffic between different rails goes through NVLink inside the server first, or up to the spine.
- **Non-blocking**: spine capacity equals leaf capacity, so any GPU can talk to any other at full rate.

## Scale

A two-tier Clos with 64-port switches supports a few thousand GPUs; larger clusters add a third tier or use higher-radix switches (for example 512-port 800G-class platforms) and multi-plane designs.

## Congestion and reliability

- All-reduce and all-to-all create bursty, synchronised traffic: InfiniBand credit-based flow control or Ethernet with ECN/PFC, adaptive routing and packet spraying.
- One slow link slows the entire job, so monitoring and fast isolation matter.

## Common mistakes

- Oversubscribing the backend network to save cost; collective-heavy jobs stall.
- Mixing storage and compute traffic on the same fabric without isolation.

## Follow-up questions

- [InfiniBand vs Ethernet for AI clusters](/interview/infiniband-vs-ethernet/)
- [What is all-reduce?](/interview/all-reduce-nccl/)
- [What is RDMA and RoCE?](/interview/rdma-and-roce/)
