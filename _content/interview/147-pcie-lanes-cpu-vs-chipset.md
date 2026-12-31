---
title: How many PCIe lanes come from the CPU vs the chipset?
slug: pcie-lanes-cpu-vs-chipset
topic: Computer hardware
level: Junior
description: PCIe lanes on desktops and workstations explained - CPU lanes for the GPU and fast NVMe, chipset lanes shared over the DMI or chipset link, typical lane counts on Intel Core Ultra, AMD Ryzen, Threadripper and server CPUs, slot bifurcation, and why lanes limit how many GPUs and SSDs you can run at full speed.
answer: A desktop CPU provides a limited number of PCIe lanes directly - typically about 20-28 usable lanes, enough for one x16 graphics card and one or two x4 NVMe SSDs. The chipset adds more lanes for extra SSDs, USB, networking and Wi-Fi, but all chipset devices share one uplink to the CPU (roughly the bandwidth of a PCIe 4.0 x4-x8 link), so they can bottleneck when used together. Workstation and server CPUs offer far more direct lanes: 88-128 on Threadripper and EPYC-class platforms.
field_note:
---

## Typical lane budgets

| Platform | CPU PCIe lanes (approx.) | Notes |
|---|---|---|
| Mainstream desktop (Intel Core Ultra 200S, AMD Ryzen 9000) | ~20-28 usable | x16 GPU + 1-2 x4 NVMe |
| HEDT/workstation (Threadripper PRO) | Up to 128 PCIe 5.0 | Many GPUs and SSDs at full speed |
| Server (AMD EPYC, Intel Xeon) | 64-128+ per socket | Plus CXL on the same lanes |

## The chipset uplink

| Platform | Uplink |
|---|---|
| Intel desktop | DMI 4.0 x8 (~16 GB/s each way) |
| AMD AM5 | PCIe 4.0 x4 (~8 GB/s each way) |

Everything behind the chipset - extra M.2 slots, SATA, USB, LAN - shares that link.

## Practical effects

- A second GPU often runs at x8 (split with the first) or x4 through the chipset.
- Populating certain M.2 slots may disable SATA ports or reduce a slot's lane count; check the manual.
- For multi-GPU AI workstations, choose a platform with enough CPU lanes.

## Bifurcation

A CPU x16 slot can often be split into x8/x8 or x4/x4/x4/x4 (BIOS setting) to run several NVMe drives on a carrier card.

## Common mistakes

- Assuming every x16-sized slot is wired x16.
- Putting the boot SSD and a busy capture card both behind the chipset and blaming the SSD for slowness.

## Follow-up questions

- [What does a motherboard chipset do?](/interview/motherboard-chipset/)
- [What is PCIe bifurcation?](/interview/pcie-bifurcation-lane-reversal/)
- [What is AMD Threadripper?](/interview/amd-threadripper/)
