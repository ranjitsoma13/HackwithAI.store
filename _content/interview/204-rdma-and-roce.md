---
title: What is RDMA, and how does RoCE work?
slug: rdma-and-roce
topic: Interconnects & networking
level: Mid
description: RDMA explained - remote direct memory access that lets NICs read and write another server's memory without the remote CPU, kernel bypass and zero copy, verbs (queue pairs, completion queues, memory registration), InfiniBand vs RoCE v2 vs iWARP, lossless Ethernet with PFC and ECN, GPUDirect RDMA, and use in AI and storage.
answer: RDMA (remote direct memory access) lets a network card move data directly between the memory of two computers without involving either operating system's networking stack or copying through the CPU. Applications post work requests to queue pairs on the NIC, which performs the transfer and reports completion, giving microsecond-level latency and very high throughput with little CPU use. RDMA runs natively on InfiniBand, and over Ethernet as RoCE (RDMA over Converged Ethernet), which needs carefully configured congestion control. GPUDirect RDMA extends it straight into GPU memory, making it central to AI clusters.
field_note:
---

## Why RDMA is fast

- **Kernel bypass**: the application talks to the NIC directly after setup.
- **Zero copy**: data goes from registered memory straight to the wire.
- **Offloaded transport**: reliability and ordering handled in NIC hardware.
- **One-sided operations**: RDMA READ/WRITE don't involve the remote CPU at all.

## Verbs basics

| Object | Purpose |
|---|---|
| Protection domain, memory region | Register memory the NIC may access (pinned, with keys) |
| Queue pair (QP) | Send and receive queues for a connection |
| Completion queue (CQ) | Where the NIC reports finished work |
| Operations | SEND/RECV, RDMA WRITE, RDMA READ, atomics |

## Transports

| | InfiniBand | RoCE v2 | iWARP |
|---|---|---|---|
| Network | InfiniBand fabric | Routable Ethernet (UDP/IP) | Ethernet over TCP |
| Loss handling | Credit-based, lossless | Needs PFC/ECN (or newer loss-tolerant NICs) | TCP handles loss |
| Use | HPC, AI | AI, storage, cloud | Less common |

## Making RoCE work

- **PFC** (priority flow control) pauses traffic to avoid drops; misconfiguration can cause deadlocks or head-of-line blocking.
- **ECN + DCQCN** congestion control slows senders before queues overflow.
- Newer NICs and the Ultra Ethernet work add selective retransmission and packet spraying to tolerate loss.

## In AI

- **GPUDirect RDMA**: NIC reads/writes GPU memory over PCIe without CPU staging.
- NCCL uses RDMA for inter-node collectives.
- NVMe-oF over RDMA for storage.

## Common mistakes

- Deploying RoCE without end-to-end QoS configuration.
- Placing GPU and NIC under different PCIe root complexes, hurting GPUDirect performance.

## Follow-up questions

- [InfiniBand vs Ethernet for AI clusters](/interview/infiniband-vs-ethernet/)
- [What is the Ultra Ethernet Consortium?](/interview/ultra-ethernet-consortium/)
- [What is all-reduce?](/interview/all-reduce-nccl/)
