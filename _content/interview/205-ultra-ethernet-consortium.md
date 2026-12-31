---
title: What is the Ultra Ethernet Consortium (UEC)?
slug: ultra-ethernet-consortium
topic: Interconnects & networking
level: Senior
description: Ultra Ethernet explained - an industry effort to optimise Ethernet for AI and HPC, the UEC 1.0 specification (2025), Ultra Ethernet Transport with packet spraying, out-of-order delivery, selective retransmission and modern congestion control, how it compares with RoCE v2 and InfiniBand, and vendor adoption.
answer: The Ultra Ethernet Consortium, formed in 2023 under the Linux Foundation by companies including AMD, Arista, Broadcom, Cisco, HPE, Intel, Meta and Microsoft, aims to make Ethernet the best network for AI and HPC. Its 1.0 specification, released in 2025, defines Ultra Ethernet Transport (UET), a new RDMA-capable transport that sprays packets across all network paths, accepts out-of-order arrival, retransmits only lost packets and uses modern congestion control, so it doesn't rely on lossless Ethernet with PFC like RoCE v2. It's designed to scale to very large clusters on standard Ethernet hardware.
field_note:
---

## Problems with RoCE v2 at scale

- Assumes in-order delivery, so traffic for a connection follows one path (ECMP hashing): poor load balancing for large, few flows typical of AI.
- Relies on PFC for losslessness: pause storms and head-of-line blocking.
- Go-back-N retransmission wastes bandwidth when a packet is lost.

## What UET changes

| Feature | Benefit |
|---|---|
| Packet spraying across paths | Uses all links evenly |
| Out-of-order delivery to memory | No need for single-path ordering |
| Selective retransmission | Only lost packets resent |
| Sender- and receiver-based congestion control | Fast reaction to incast |
| Optional link-level retry and in-network features | Reliability with less dependence on PFC |
| Security built in | Encryption and authentication per job |

## Versus alternatives

| | RoCE v2 | InfiniBand | Ultra Ethernet |
|---|---|---|---|
| Ecosystem | Ethernet | Mostly NVIDIA | Ethernet, multi-vendor |
| Lossless requirement | PFC | Credit-based | Not required |
| Multipath | Limited | Adaptive routing | Native |

Several vendors already ship similar ideas (NVIDIA Spectrum-X adaptive routing, proprietary transports on hyperscaler NICs); UEC standardises them for interoperability.

## Adoption

NICs and switches advertising UEC compliance appeared after the 1.0 spec; large deployments will take time as software (libfabric, collective libraries) matures.

## Common mistakes

- Thinking UEC is new physical Ethernet; it mainly defines transport and related layers on standard Ethernet.
- Assuming existing RoCE NICs are UEC-compatible.

## Follow-up questions

- [What is RDMA and RoCE?](/interview/rdma-and-roce/)
- [InfiniBand vs Ethernet for AI clusters](/interview/infiniband-vs-ethernet/)
- [What are NVLink Fusion and UALink?](/interview/nvlink-fusion-and-ualink/)
