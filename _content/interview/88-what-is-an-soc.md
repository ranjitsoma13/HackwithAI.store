---
title: What is an SoC (system on a chip)?
slug: what-is-an-soc
topic: Semiconductors & chipmaking
level: Junior
description: System on a chip explained - what is integrated (CPU, GPU, NPU, memory controller, I/O, modems, ISP), SoC vs CPU vs microcontroller, examples from phones, Apple M-series, automotive and embedded, benefits in power and size, and how SoCs are designed from IP blocks.
answer: An SoC puts most of a computer's components on one chip - CPU cores, GPU, NPU, memory controllers, image and video processors, security blocks and I/O controllers, sometimes the modem. Integration cuts power, size and cost and speeds up communication between blocks. Every smartphone runs on an SoC, as do Apple M-series Macs, cars, TVs, routers and embedded devices. A desktop CPU still relies on a separate chipset and graphics card, which is the main contrast.
field_note:
---

## What an SoC typically contains

| Block | Job |
|---|---|
| CPU cores | General computing; often big and little cores |
| GPU | Graphics and parallel compute |
| NPU | AI inference at low power |
| ISP | Camera image processing |
| Video codecs | Hardware encode and decode (H.264, HEVC, AV1) |
| Memory controller | LPDDR5X / DDR interface |
| Interconnect (NoC) | Connects all blocks inside the chip |
| I/O | USB, PCIe, display, storage (UFS/NVMe), Wi-Fi/Bluetooth |
| Security | Secure enclave, crypto engines, secure boot |
| Modem (some) | 5G cellular |

## SoC vs CPU vs microcontroller

| | Desktop CPU | SoC | Microcontroller (MCU) |
|---|---|---|---|
| Integration | Cores + some I/O | Nearly whole system | Whole tiny system incl. flash and RAM |
| Memory | External DIMMs | External LPDDR, often on-package | On-chip, KB to MB |
| Runs | Windows, Linux | Android, iOS, Linux, macOS | Bare metal or an RTOS |
| Examples | Core Ultra desktop, Ryzen 9000 | Snapdragon, Apple A/M, MediaTek Dimensity, NXP i.MX | STM32, ESP32, RP2040 |

## Benefits and trade-offs

- **Power and speed**: on-chip communication uses far less energy than going across a board.
- **Size and cost**: one chip instead of many; fewer board parts.
- **Trade-offs**: harder to upgrade one part (memory is often fixed), long design cycles, and one big die means yield risk - leading some designs to split into chiplets.

## How SoCs are designed

Teams combine licensed **IP blocks** (Arm or RISC-V cores, GPU, USB and PCIe controllers, memory PHYs) with their own custom blocks, connect them with a network-on-chip, then verify the whole system. Software (bootloader, device tree, drivers) is developed in parallel.

## Common mistakes

- Treating "SoC" and "CPU" as synonyms.
- Assuming an SoC means low performance; Apple M-series and NVIDIA Grace-class designs compete with desktops and servers.
- Forgetting the board still needs power management chips, memory (unless on package) and radios.

## Follow-up questions

- [ARM vs x86](/interview/arm-vs-x86/)
- [What is chiplet architecture?](/interview/chiplet-architecture/)
- [ASIC vs FPGA vs GPU](/interview/asic-vs-fpga-vs-gpu/)
