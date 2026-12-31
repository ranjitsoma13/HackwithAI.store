---
title: What is Fibre Channel, and is it still used?
slug: fibre-channel
topic: Interconnects & networking
level: Mid
description: Fibre Channel explained - the dedicated storage area network (SAN) protocol, lossless credit-based flow control, speeds from 16GFC to 128GFC, fabrics, zoning and WWNs, FC vs iSCSI vs NVMe/TCP, NVMe over Fibre Channel, and where FC SANs remain in enterprises.
answer: Fibre Channel is a high-speed network protocol built specifically for storage - connecting servers to shared disk arrays in a storage area network (SAN). It is lossless by design using buffer-to-buffer credits, delivers predictable low latency, and isolates storage traffic from the regular network. Speeds have grown from 1 Gb/s to 64GFC in common use and 128GFC defined. It remains common in banks, healthcare and large enterprise data centers, and now also carries NVMe (NVMe/FC), while newer deployments often choose Ethernet-based iSCSI or NVMe/TCP instead.
field_note:
---

## How it works

- **Separate fabric**: dedicated FC switches, host bus adapters (HBAs) in servers, and storage array ports.
- **Lossless**: each link has **buffer-to-buffer credits**; a sender only transmits when the receiver has room, so frames are never dropped for congestion.
- **Addressing**: devices have World Wide Names (WWNs), like MAC addresses.
- **Zoning**: switches limit which servers can see which storage ports; **LUN masking** on the array limits which volumes each server sees.
- Carries **SCSI commands** (FCP) or, more recently, **NVMe** commands.

## Speeds

| Generation | Line rate (approx.) |
|---|---|
| 16GFC | 14 Gb/s usable |
| 32GFC | 28 Gb/s |
| 64GFC | 57 Gb/s |
| 128GFC | Next generation |

## FC vs Ethernet storage

| | Fibre Channel | iSCSI | NVMe/TCP | NVMe/RoCE |
|---|---|---|---|---|
| Network | Dedicated FC | Ethernet | Ethernet | Ethernet with RDMA |
| Lossless | Built in | No (TCP retransmits) | No (TCP) | Needs PFC/ECN |
| Latency | Low, predictable | Higher | Low | Lowest |
| Skills and cost | Specialised, separate gear | Common | Common | More tuning |

## Why enterprises keep it

- Proven reliability and predictable performance for databases and virtualisation.
- Storage traffic is isolated from the general network, which simplifies troubleshooting and security.
- Existing investment in arrays, HBAs and staff knowledge.

## Where it is losing ground

Cloud and hyperscale environments use Ethernet everywhere; new on-premises builds increasingly choose NVMe/TCP for its simplicity on standard networks.

## Common mistakes

- Thinking Fibre Channel requires fibre optics; the name is historical and copper links exist.
- Confusing FCoE (Fibre Channel over Ethernet) with native FC.
- Forgetting zoning when adding a host, then wondering why it can't see storage.

## Follow-up questions

- [How does NVMe work under the hood?](/interview/nvme-protocol/)
- [InfiniBand vs Ethernet](/interview/infiniband-vs-ethernet/)
- [What hardware goes into a data center server?](/interview/data-center-hardware/)
