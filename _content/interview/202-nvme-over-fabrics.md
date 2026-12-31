---
title: What is NVMe over Fabrics (NVMe-oF)?
slug: nvme-over-fabrics
topic: Interconnects & networking
level: Mid
description: NVMe over Fabrics explained - extending the NVMe command set across a network, transports (RDMA over RoCE or InfiniBand, TCP, Fibre Channel), latency vs local NVMe, discovery and namespaces, disaggregated storage, use in AI clusters with GPUDirect Storage, and comparison with iSCSI.
answer: NVMe over Fabrics lets a server use NVMe storage on another machine across a network as if it were a local NVMe drive. It carries the same NVMe commands and queue model over a transport: RDMA (RoCE or InfiniBand), TCP, or Fibre Channel. RDMA transports add only around 10-20 microseconds over local access, far less than older protocols like iSCSI. That enables disaggregated storage - pools of flash shared by many servers - and fast shared storage for AI clusters, especially combined with GPUDirect Storage.
field_note:
---

## Transports

| Transport | Network | Notes |
|---|---|---|
| NVMe/RDMA | RoCE v2 Ethernet, InfiniBand | Lowest latency, needs RDMA NICs and tuned networks |
| NVMe/TCP | Standard Ethernet | Easy to deploy, slightly higher latency and CPU use |
| NVMe/FC | Fibre Channel | Fits existing enterprise SANs |

## Concepts

- **Host** (initiator) and **subsystem** (target) with **namespaces** (like LUNs).
- **Discovery controller** lists available subsystems.
- **Multipath** (ANA) for redundancy and load balancing.

```bash
nvme discover -t tcp -a 10.0.0.5 -s 8009
nvme connect -t tcp -n nqn.2024-01.io.example:storage1 -a 10.0.0.5 -s 4420
nvme list
```

## Why it matters

- **Disaggregation**: scale storage and compute independently; avoid stranded SSD capacity in servers.
- **Shared fast storage** for databases, VMs and AI data pipelines.
- **GPUDirect Storage**: data moves from NVMe-oF targets into GPU memory via RDMA, bypassing CPU bounce buffers.

## vs iSCSI

| | iSCSI | NVMe-oF |
|---|---|---|
| Command set | SCSI | NVMe (multi-queue, lean) |
| Queues | Limited | Up to 64K queues |
| Latency | Higher | Lower, especially with RDMA |

## Common mistakes

- Running NVMe/RoCE on a network without proper congestion control (PFC/ECN), causing latency spikes.
- Expecting NVMe/TCP to match RDMA latency.

## Follow-up questions

- [How does NVMe work under the hood?](/interview/nvme-protocol/)
- [What is RDMA and RoCE?](/interview/rdma-and-roce/)
- [iSCSI vs Fibre Channel vs NVMe-oF](/interview/iscsi-vs-fc-vs-nvme-of/)
