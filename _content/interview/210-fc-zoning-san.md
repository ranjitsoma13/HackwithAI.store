---
title: How does a Fibre Channel SAN work? Fabrics, zoning and LUN masking
slug: fc-zoning-san
topic: Interconnects & networking
level: Mid
description: Fibre Channel SANs explained - hosts with HBAs, FC switches forming fabrics, storage array ports, WWNs and fabric login, zoning on switches vs LUN masking on arrays, dual-fabric redundancy and multipathing, buffer-to-buffer credits for lossless delivery, speeds from 32GFC to 128GFC, and day-to-day operations.
answer: A Fibre Channel SAN connects servers to shared storage arrays over a dedicated network. Each server has host bus adapters (HBAs), each storage array has target ports, and FC switches form a fabric between them. Every port has a World Wide Name (WWN). Zoning on the switches controls which host ports can see which storage ports, and LUN masking on the array controls which hosts can access which volumes. Production SANs use two completely separate fabrics, with multipath software on each host, so a switch or cable failure doesn't interrupt storage.
field_note:
---

## Components

| Component | Role |
|---|---|
| HBA | Host adapter, speaks FC (often 32GFC or 64GFC) |
| FC switch / director | Builds the fabric; provides name server, zoning |
| Storage array | Presents LUNs (volumes) on target ports |
| WWNN / WWPN | Unique node and port names, like MAC addresses |

## Access control layers

| Layer | Where | What it does |
|---|---|---|
| Zoning | Fabric switches | Which initiator ports can talk to which target ports |
| LUN masking | Storage array | Which hosts may access each LUN |

Best practice: single-initiator, single-target (or single-initiator, multi-target) zones, usually by WWPN.

## Redundancy

- Two fabrics (A and B), never connected together.
- Each host has at least one HBA port per fabric; each array has ports on both.
- Host multipathing (Linux dm-multipath, Windows MPIO, vendor software) balances I/O and fails over.

## Lossless by design

FC uses buffer-to-buffer credits: a port sends a frame only when the receiver has advertised buffer space, so frames are never dropped for congestion. Slow-drain devices that return credits slowly can still congest the fabric.

## Speeds

16GFC, 32GFC, 64GFC, with 128GFC in the roadmap; NVMe/FC runs NVMe commands over the same fabric.

## Common mistakes

- Zoning everything into one big zone.
- Connecting both HBA ports to the same fabric, defeating redundancy.

## Follow-up questions

- [What is Fibre Channel?](/interview/fibre-channel/)
- [iSCSI vs Fibre Channel vs NVMe-oF](/interview/iscsi-vs-fc-vs-nvme-of/)
- [What is NVMe over Fabrics?](/interview/nvme-over-fabrics/)
