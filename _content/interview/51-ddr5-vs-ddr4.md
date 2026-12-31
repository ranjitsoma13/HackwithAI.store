---
title: What is DDR5, and how is it different from DDR4?
slug: ddr5-vs-ddr4
topic: Computer hardware
level: Junior
description: DDR5 vs DDR4 explained - data rates, two 32-bit subchannels per DIMM, on-die ECC vs real ECC, on-module power management (PMIC), higher capacities, latency in nanoseconds, MRDIMM and CUDIMM, LPDDR5X, and what to expect from DDR6.
answer: DDR5 doubles DDR4's practical data rates (4800 MT/s at launch, 6400-8000+ MT/s now, versus DDR4's 2133-3200). Each DIMM is split into two independent 32-bit subchannels for better efficiency, voltage regulation moves onto the module with a PMIC, and dies get larger with on-die ECC. CAS latency numbers are higher, but actual latency in nanoseconds is similar while bandwidth is much higher.
field_note:
---

## Side by side

| | DDR4 | DDR5 |
|---|---|---|
| Data rate (JEDEC) | 1600-3200 MT/s | 4800-8800 MT/s |
| Channels per DIMM | One 64-bit channel | **Two 32-bit subchannels** |
| Burst length | 8 | 16 |
| Voltage | 1.2 V | 1.1 V |
| Power regulation | On the motherboard | **PMIC on the DIMM** |
| Max die density | 16 Gb | 64 Gb |
| On-die ECC | No | Yes (internal only) |
| Banks | 16 | 32 |

## Why two subchannels

A 64-bit channel with burst length 16 would fetch 128 bytes, twice a CPU cache line. Two independent 32-bit subchannels with BL16 each fetch exactly 64 bytes, and the memory controller can serve two requests at once. That gives better efficiency under many parallel requests, which matters for multi-core CPUs.

## Latency: the common confusion

Latency in nanoseconds = CAS latency x 2000 / data rate.

- DDR4-3200 CL16: 16 x 2000 / 3200 = **10 ns**
- DDR5-6000 CL30: 30 x 2000 / 6000 = **10 ns**

Same latency, almost twice the bandwidth.

## On-die ECC is not ECC memory

DDR5's on-die ECC fixes bit errors inside the DRAM chip so manufacturers can use denser cells. It doesn't protect data on the way to the CPU or report errors to the OS. Servers still need **ECC DIMMs** (RDIMMs with extra chips) for end-to-end protection.

## Variants

| Type | Used in | Point |
|---|---|---|
| UDIMM | Desktops | Standard unbuffered module |
| **CUDIMM** | Recent desktops | Adds a clock driver for stable 8000+ MT/s |
| RDIMM | Servers | Registered, supports ECC and large capacity |
| **MRDIMM** | Servers | Multiplexes two ranks to reach ~8800 MT/s and beyond |
| LPDDR5X | Laptops, phones, Grace CPU | Soldered, low power, very high speed |

## What about DDR6?

DDR6 is still being defined by JEDEC as of late 2026; products are not expected before the end of the decade. Early reports point to much higher data rates and a further change in channel layout. Until then, server bandwidth gains come from MRDIMMs, more channels per CPU, and CXL memory.

## Common mistakes

- Thinking DDR5 is slower because its CL number is higher.
- Calling DDR5 "ECC memory" because of on-die ECC.
- Mixing four high-speed DIMMs on a desktop board and expecting full speed; two DIMMs usually clock higher.

## Follow-up questions

- [What is HBM, and why do GPUs use it instead of DDR5?](/interview/hbm4-memory/)
- [How does CXL add memory to a server?](/interview/cxl-memory-expansion/)
- [What does the chipset do on a motherboard?](/interview/motherboard-chipset/)
