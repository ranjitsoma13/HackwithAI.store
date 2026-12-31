---
title: What is AMD Threadripper, and how does it differ from Ryzen and EPYC?
slug: amd-threadripper
topic: Computer hardware
level: Mid
description: AMD Threadripper explained - high-end desktop and workstation CPUs with up to 96 Zen 5 cores, memory channels and PCIe lanes compared with Ryzen and EPYC, TRX50 vs WRX90 platforms, who needs one, and the Intel Xeon W alternative.
answer: Threadripper is AMD's workstation CPU line, sitting between desktop Ryzen and server EPYC. The Zen 5-based Threadripper 9000 series offers up to 96 cores, four or eight channels of DDR5 and up to 128 PCIe 5.0 lanes, versus Ryzen's 16 cores, two memory channels and about 24 usable lanes. It is built for rendering, simulation, compiling, VFX and local AI work that need many cores, lots of memory and several GPUs.
field_note:
---

## Ryzen vs Threadripper vs EPYC

| | Ryzen 9000 (desktop) | Threadripper 9000 | EPYC 9005 (server) |
|---|---|---|---|
| Max cores | 16 | 96 | 192 |
| Memory channels | 2 (DDR5) | 4 (TRX50) or 8 (WRX90, PRO models) | 12 per socket |
| ECC registered memory | No (unbuffered only) | Yes | Yes |
| PCIe 5.0 lanes | ~24 usable | up to 128 (PRO) | 128 per socket |
| Sockets | 1 | 1 | 1 or 2 |
| Typical use | Gaming, general desktop | Workstations | Data centers |

## Why the platform matters as much as the cores

- **Memory bandwidth**: eight DDR5 channels feed 96 cores; two channels would starve them.
- **Memory capacity**: registered ECC DIMMs allow up to terabytes of RAM for simulations and large datasets.
- **PCIe lanes**: enough for several GPUs at full x16 plus fast NVMe storage and 100G networking.

## Platforms

- **TRX50**: HEDT boards, 4 memory channels, fewer lanes, lower cost.
- **WRX90**: workstation boards for Threadripper PRO, 8 memory channels, full 128 lanes, remote management features.

## Who should buy one

- 3D rendering, VFX, CAD/CAE simulation, chip design (EDA), large code builds.
- Local AI development with two to four GPUs and big datasets.

Who shouldn't: gamers (games use few cores, and the high-core chips clock lower), and anyone whose software is mostly single-threaded.

## Alternatives

Intel's workstation line is **Xeon W** (W-2500 and W-3500 series) on the W790 platform, also with up to 8 memory channels.

## Common mistakes

- Buying for cores when the software can't use them.
- Putting fewer DIMMs than channels and losing bandwidth.
- Forgetting cooling and power: top models draw around 350 W.

## Follow-up questions

- [What hardware goes into a data center server?](/interview/data-center-hardware/)
- [Intel Core Ultra vs AMD Ryzen](/interview/intel-core-ultra-vs-amd-ryzen/)
- [What are chiplets?](/interview/chiplet-architecture/)
