---
title: Thunderbolt 5 vs USB4 - what is the difference?
slug: thunderbolt-5-vs-usb4
topic: Interconnects & networking
level: Junior
description: Thunderbolt 5 vs USB4 explained - 80 Gb/s symmetric and 120 Gb/s Bandwidth Boost, USB4 v1 (40 Gb/s) vs USB4 v2 (80 Gb/s), PCIe and DisplayPort tunnelling, minimum requirements, charging, cables and USB-C, and which one matters for docks, eGPUs and displays.
answer: Both use the USB-C connector and are built on the same underlying technology. USB4 is the USB-IF standard - USB4 version 1 runs at 40 Gb/s and version 2 at 80 Gb/s (up to 120 Gb/s in one direction) - but many features are optional. Thunderbolt 5 is Intel's certification built on USB4 v2. It guarantees the full set - 80 Gb/s both ways, 120 Gb/s Bandwidth Boost for displays, PCIe tunnelling for fast storage and eGPUs, and at least 140 W charging - so a Thunderbolt 5 port is a USB4 v2 port with every option turned on.
field_note:
---

## Side by side

| | USB4 v1 | USB4 v2 | Thunderbolt 4 | **Thunderbolt 5** |
|---|---|---|---|---|
| Max speed | 40 Gb/s (20 allowed) | 80 Gb/s, 120 asymmetric | 40 Gb/s | 80 Gb/s, 120 Gb/s boost |
| PCIe tunnelling | Optional | Optional | Required (32 Gb/s) | Required (PCIe 4.0 x4, 64 Gb/s) |
| DisplayPort | Up to DP 1.4a / 2.x | DP 2.1 | 2 x 4K | DP 2.1, e.g. multiple 8K or very high refresh |
| Charging | Varies | Varies | 100 W min on laptops | **140 W min, up to 240 W** |
| Certification | USB-IF, many options | USB-IF | Intel, all features | Intel, all features |

## How it works

All of them **tunnel** several protocols over one USB-C cable: USB 3.x data, DisplayPort video and PCIe. A hub or dock splits them back out. USB4 v2 and Thunderbolt 5 use **PAM3** signalling to reach 80 Gb/s over the same connector, and can switch to an asymmetric mode (three lanes one way, one back) for 120 Gb/s toward a display.

## What each speed is good for

- **External NVMe SSDs**: PCIe tunnelling gives ~6 GB/s on Thunderbolt 5 versus ~3 GB/s on Thunderbolt 4.
- **eGPUs**: the doubled PCIe bandwidth helps, though still far below an internal x16 slot.
- **Multi-monitor docks**: Bandwidth Boost drives high-resolution, high-refresh displays.
- **Everyday USB devices**: no difference.

## Cables

- Passive 80 Gb/s cables are limited to about 1 metre; longer runs need active cables.
- Look for the logo and speed on the cable; a USB-C cable may only do USB 2.0.

## Common mistakes

- Assuming every USB4 port supports PCIe, displays or 40 Gb/s; check the device specs.
- Using a cheap USB-C cable and getting USB 2 speeds.
- Thinking Thunderbolt 5 makes an eGPU equal to a desktop slot.

## Follow-up questions

- [What is the bandwidth of each PCIe generation?](/interview/pcie-generations-bandwidth/)
- [NVMe vs SATA SSD](/interview/nvme-vs-sata-ssd/)
- [What does a motherboard chipset do?](/interview/motherboard-chipset/)
