---
title: What does a motherboard chipset do?
slug: motherboard-chipset
topic: Computer hardware
level: Junior
description: Motherboards and chipsets explained - what connects directly to the CPU (memory, GPU lanes, M.2) vs through the chipset, the CPU-to-chipset link and its bottleneck, Intel Z890 and AMD X870E/B850 examples, VRMs, form factors and what to check when choosing a board.
answer: The motherboard connects every part of a PC and delivers power to it. Modern CPUs talk directly to memory, the main x16 graphics slot and usually one or two M.2 NVMe slots. The chipset is a separate hub that hangs off the CPU through a single link (Intel DMI or AMD's PCIe x4 link) and provides extra USB, SATA, networking and PCIe lanes. Everything behind the chipset shares that one link, so the chipset decides how much you can plug in, not how fast the CPU is.
field_note:
---

## What connects where

```
            DDR5 DIMMs
                |
  GPU x16 ---- [ CPU ] ---- M.2 NVMe (x4, CPU lanes)
                |
        CPU-chipset link (DMI 4.0 x8 / PCIe 4.0 x4)
                |
           [ Chipset ] ---- extra M.2 slots, SATA, USB, Wi-Fi, 2.5/5/10G LAN, PCIe x1/x4 slots
```

## What the chipset decides

| Feature | Decided by |
|---|---|
| CPU performance | The CPU itself |
| Memory channels and speed | CPU (board quality affects stability) |
| Overclocking | Chipset tier (for example Intel Z-series, AMD X and B series) |
| Number of USB, SATA and extra M.2 ports | Chipset and board design |
| PCIe generation of the main slots | CPU and board wiring |

## Current examples

| Platform | Socket | Chipsets |
|---|---|---|
| Intel Core Ultra 200S desktop | LGA 1851 | Z890 (overclocking, most lanes), B860, H810 |
| AMD Ryzen 7000/9000 | AM5 | X870E (two chipset chips, most I/O), X870, B850, B840 |

AMD's top chipsets daisy-chain two chipset chips for more ports, but they still share one PCIe 4.0 x4 link to the CPU.

## Other parts of the board that matter

- **VRMs** (voltage regulator modules): convert 12 V to ~1 V for the CPU. Weak VRMs throttle high-core-count CPUs.
- **Form factor**: ATX, micro-ATX, mini-ITX. Smaller boards have fewer slots.
- **BIOS/UEFI**: firmware that trains memory, sets PCIe bifurcation and boots the OS.
- **Lane sharing**: using one M.2 slot may disable a SATA port or drop the GPU slot to x8. Check the manual.

## In servers

Server CPUs (AMD EPYC, Intel Xeon) put nearly all I/O on the CPU itself (128+ PCIe lanes), so the chipset is minimal or gone, and a BMC chip handles remote management.

## Common mistakes

- Expecting a better chipset to make the CPU faster.
- Putting a fast NVMe drive in a chipset-attached slot and sharing bandwidth with USB and network traffic.
- Ignoring lane-sharing rules, then losing a slot or port.

## Follow-up questions

- [How does a CPU work?](/interview/how-a-cpu-works/)
- [What are lane bifurcation and lane reversal?](/interview/pcie-bifurcation-lane-reversal/)
- [DDR5 vs DDR4](/interview/ddr5-vs-ddr4/)
