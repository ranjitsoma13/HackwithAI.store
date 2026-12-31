---
title: How does USB4 tunneling work for PCIe, DisplayPort and USB?
slug: usb4-tunneling
topic: Interconnects & networking
level: Mid
description: USB4 tunneling explained - the USB4 fabric carrying PCIe, DisplayPort and USB 3 traffic as packets over one USB-C cable, bandwidth sharing and allocation, routers in hosts, hubs and docks, Thunderbolt compatibility, USB4 v2 at 80 and 120 Gb/s, eGPUs and NVMe enclosures, and security (IOMMU, DMA protection).
answer: USB4 is built on Thunderbolt 3 technology and works like a small packet network inside a cable. Instead of dedicating wires to one protocol, a USB4 router in the computer wraps PCIe, DisplayPort and USB 3 traffic into packets and sends them over the same high-speed lanes, sharing the bandwidth dynamically. At the far end, a dock or device unwraps them into real PCIe, DisplayPort or USB connections. This lets one cable drive monitors, an external SSD or GPU, and USB peripherals at once. USB4 version 2 raises speed to 80 Gb/s, or 120 Gb/s in one direction for displays.
field_note:
---

## Tunneled protocols

| Protocol | Use |
|---|---|
| DisplayPort | Monitors; video gets priority |
| PCIe | NVMe enclosures, eGPUs, high-speed NICs, docks |
| USB 3.x | Normal USB devices (through the dock's USB hub) |
| USB4 host-to-host | Networking between computers |

## Bandwidth

- USB4 20/40 Gb/s and USB4 v2 80 Gb/s symmetric, or asymmetric 120/40 Gb/s (three lanes one way) for high-resolution displays.
- DisplayPort streams reserve bandwidth first; PCIe and USB share the rest.
- PCIe tunneling is optional in base USB4 but required for Thunderbolt 4/5 certification, which also sets minimum PCIe bandwidth.

## Topology

USB4 routers sit in the host, hubs and docks; devices can be daisy-chained or branched. The host's connection manager (in the OS or firmware) sets up paths and allocates bandwidth.

## Security

PCIe tunneling gives external devices DMA access. Operating systems use the IOMMU (Kernel DMA Protection on Windows, Thunderbolt security levels and IOMMU on Linux) to restrict what external devices can access.

## Practical tips

- A "USB-C" port isn't necessarily USB4; check the specification and logo.
- Cable quality matters: passive cables longer than ~1 m may drop to lower speeds.
- eGPUs over USB4/Thunderbolt are limited by the PCIe tunnel bandwidth (roughly PCIe 3.0/4.0 x4 equivalents).

## Common mistakes

- Expecting full PCIe x16 performance from an external GPU.
- Assuming every USB4 port supports PCIe tunneling.

## Follow-up questions

- [Thunderbolt 5 vs USB4](/interview/thunderbolt-5-vs-usb4/)
- [What is USB Power Delivery EPR?](/interview/usb-power-delivery-epr/)
- [How does PCIe DMA work?](/interview/how-pcie-dma-works/)
