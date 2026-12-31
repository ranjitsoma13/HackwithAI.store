---
title: iSCSI vs Fibre Channel vs NVMe-oF - which block storage network?
slug: iscsi-vs-fc-vs-nvme-of
topic: Interconnects & networking
level: Mid
description: Block storage protocols compared - iSCSI over TCP/IP Ethernet, Fibre Channel SANs, and NVMe over Fabrics (RDMA, TCP, FC), latency, CPU overhead, cost, operational skills, lossless requirements, use cases in enterprise virtualisation, databases and AI, and migration paths.
answer: All three let servers use remote storage as local block devices. iSCSI carries SCSI commands over ordinary TCP/IP Ethernet - cheap and easy, but with higher latency and CPU use. Fibre Channel runs on a dedicated lossless network with specialised switches and HBAs - very reliable and predictable, common in enterprise data centers, but more expensive and needing specific skills. NVMe over Fabrics carries the leaner NVMe command set over RDMA, TCP or Fibre Channel, giving the lowest latency and best fit for flash storage. New deployments increasingly choose NVMe/TCP or NVMe/RDMA, while existing FC SANs move to NVMe/FC.
field_note:
---

## Comparison

| | iSCSI | Fibre Channel (SCSI) | NVMe-oF |
|---|---|---|---|
| Network | Standard Ethernet | Dedicated FC fabric | Ethernet (RDMA/TCP) or FC |
| Command set | SCSI | SCSI | NVMe |
| Latency added | Higher (~100+ µs typical) | Low | Lowest (RDMA ~10-20 µs) |
| CPU overhead | Higher (unless offloaded) | Low (HBA offload) | Low (RDMA) / moderate (TCP) |
| Cost | Lowest | Highest | Moderate |
| Skills | General networking | SAN specialists | Networking + NVMe; RDMA tuning |

## When to choose each

- **iSCSI**: small to mid environments, cost-sensitive, existing Ethernet skills.
- **Fibre Channel**: large enterprises with established SAN teams, strict isolation and predictable performance, mainframes.
- **NVMe/TCP**: modern all-flash arrays over standard Ethernet with minimal tuning.
- **NVMe/RDMA**: lowest latency, AI and HPC storage, disaggregated flash.
- **NVMe/FC**: upgrade path for existing FC investments.

## AI storage note

AI training usually reads data through parallel file systems or object storage rather than raw block protocols, but the underlying flash systems often use NVMe-oF internally, and GPUDirect Storage benefits from RDMA paths.

## Common mistakes

- Comparing protocols on synthetic peak numbers without tail latency.
- Running iSCSI or NVMe/TCP on congested shared networks without QoS.

## Follow-up questions

- [How does a Fibre Channel SAN work?](/interview/fc-zoning-san/)
- [What is NVMe over Fabrics?](/interview/nvme-over-fabrics/)
- [What is RDMA and RoCE?](/interview/rdma-and-roce/)
