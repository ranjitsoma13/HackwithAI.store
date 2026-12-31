---
title: How does NVMe work under the hood?
slug: nvme-protocol
topic: Interconnects & networking
level: Mid
description: The NVMe protocol explained - submission and completion queues in host memory, doorbell registers in a PCIe BAR, 64-byte commands, PRPs and SGLs, MSI-X interrupt per queue, admin vs I/O queues, namespaces, NVMe over Fabrics (RDMA, TCP), and how Linux uses it.
answer: NVMe is a storage protocol designed for flash over PCIe. The host creates pairs of submission and completion queues in its own memory, typically one pair per CPU core. To issue I/O, the driver writes a 64-byte command into a submission queue and writes the new tail index to a doorbell register in the drive's BAR. The drive fetches the command by DMA, moves the data directly to or from host memory, writes a 16-byte completion entry, and raises an MSI-X interrupt for that queue. No locks are shared between cores, which is why NVMe scales to millions of IOPS.
field_note:
---

## The data path

```
CPU core 3                              NVMe SSD
1. write 64-byte cmd into SQ3 (host RAM)
2. writel(tail, BAR0 + SQ3 doorbell)  ──>  3. DMA-read the command
                                          4. DMA data to/from the buffers (PRP/SGL)
                                          5. DMA-write completion into CQ3
6. MSI-X vector 3 fires        <──────────  (interrupt)
7. read CQ3 entry, check phase bit, update CQ3 head doorbell
```

## Key concepts

| Concept | Meaning |
|---|---|
| **Admin queue** | Queue 0, for management: create queues, identify, firmware, logs |
| **I/O queues** | Up to 65,535 pairs, each up to 65,536 entries |
| **Doorbell** | MMIO register the host writes to signal new commands or consumed completions |
| **Phase tag** | Bit in each completion that flips every pass round the queue, so the host can tell new entries from old without a read of the device |
| **PRP / SGL** | Lists of physical (DMA) addresses describing where the data lives |
| **Namespace** | A logical volume on the drive (`/dev/nvme0n1`) |

## Why it is fast

- **Per-core queues**: no cross-core locking; the completion interrupt lands on the core that submitted.
- **One MMIO write per batch** of commands, instead of many register accesses as in AHCI.
- **Direct DMA** between host memory and flash; the CPU never copies data.
- **Polling mode** (`io_uring` with polled queues) can skip interrupts entirely for the lowest latency.

## NVMe over Fabrics

The same command set carried over a network:

- **NVMe/RDMA** (RoCE, InfiniBand): microsecond-level added latency.
- **NVMe/TCP**: runs on ordinary Ethernet, easy to deploy.
- **NVMe/FC**: over Fibre Channel SANs.

## Linux tools

```bash
nvme list
nvme id-ctrl /dev/nvme0 | grep -E 'mn|fr|sqes|cqes'
nvme smart-log /dev/nvme0
cat /sys/block/nvme0n1/queue/nr_requests
```

## Common mistakes

- Benchmarking at queue depth 1 and calling the drive slow; NVMe shines with many outstanding commands.
- Ignoring thermal throttling on Gen4/Gen5 drives.
- Assuming NVMe means PCIe only; NVMe-oF runs over networks.

## Follow-up questions

- [NVMe vs SATA SSD](/interview/nvme-vs-sata-ssd/)
- [How does PCIe DMA work?](/interview/how-pcie-dma-works/)
- [Why use MSI-X instead of MSI?](/interview/msi-vs-msix/)
