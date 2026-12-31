---
title: What is the difference between a PCIe root complex, endpoint, switch and bridge?
slug: pcie-root-complex-endpoint-switch
topic: PCIe & DMA
level: Junior
description: PCIe device types explained - root complex and root ports, endpoints, switches with upstream and downstream ports, PCIe-to-PCI bridges, RCiEPs, and how TLPs are routed between them.
answer: The root complex connects the CPU and memory to the PCIe tree and has one or more root ports. Endpoints are the devices at the leaves (NICs, SSDs, GPUs) and use a Type 0 config header with BARs. A switch fans one upstream port out to several downstream ports; each switch port looks to software like a PCI-to-PCI bridge with a Type 1 header. Bridges translate to another bus, such as legacy PCI.
field_note:
---

## The four roles

| Component | What it does | Config header |
|---|---|---|
| **Root complex (RC)** | Connects CPU and memory to PCIe; issues config requests; receives DMA and MSIs | Root ports are Type 1 (bridge) |
| **Endpoint (EP)** | Does the actual work; has BARs; can master DMA and raise interrupts | Type 0 |
| **Switch** | One upstream port, several downstream ports, routes TLPs between them | Each port is Type 1 |
| **Bridge** | PCIe to PCI or PCI-X | Type 1 |

A **Root Complex Integrated Endpoint (RCiEP)** is an endpoint built into the root complex itself, such as an integrated GPU or an on-die accelerator. It has no link and no LTSSM.

## What a switch looks like to software

```
 Root port 00:1c.0
   └─ Switch upstream port      01:00.0  (bridge)
        ├─ Downstream port       02:00.0  (bridge) ── NVMe 03:00.0
        ├─ Downstream port       02:01.0  (bridge) ── NIC  04:00.0
        └─ Downstream port       02:02.0  (bridge) ── (empty slot)
```

The switch has an internal virtual bus (bus 02 above). Each port is a virtual PCI-to-PCI bridge, which is why `lspci -t` shows switches as a little tree of bridges.

## How TLPs find their way

- **Address routing**: memory and I/O requests. Each bridge forwards a TLP downstream if the address falls inside its memory window; otherwise it sends it upstream.
- **ID routing**: config requests and completions, by bus/device/function. Each bridge forwards if the bus number is between its secondary and subordinate bus numbers.
- **Implicit routing**: messages such as interrupts and power-management events go "to the root", "broadcast from root" or "to the local port".

Because a switch routes by address, two endpoints under the same switch can talk **peer to peer** without the traffic going through the root complex, unless ACS settings redirect it upstream.

## Root complex vs endpoint on an SoC

Many SoC PCIe controllers are **dual-mode**: the same block can be a root complex (the SoC is the host) or an endpoint (the SoC is the card plugged into another host). Linux has a separate **PCI endpoint framework** (`drivers/pci/endpoint`) for the endpoint role.

## Common mistakes

- Calling a retimer a switch. A retimer only cleans up the signal; it has no ports, no config space and does no routing.
- Thinking a root port is an endpoint. It is a bridge, with bus number registers and windows.
- Assuming endpoints under different root ports can always do peer-to-peer. Many root complexes don't support it.

## Follow-up questions

- [How does enumeration assign bus numbers and bridge windows?](/interview/pcie-topology-enumeration/)
- [What is the difference between a retimer and a redriver?](/interview/pcie-retimer-vs-redriver/)
- [How does peer-to-peer DMA work, and what is ACS?](/interview/pcie-p2p-dma/)
