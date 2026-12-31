---
title: What hardware goes into a data center server?
slug: data-center-hardware
topic: Computer hardware
level: Mid
description: Data center hardware explained - CPUs (EPYC, Xeon, Arm), memory and CXL, storage (NVMe, EDSFF), NICs, SmartNICs and DPUs, GPU and accelerator servers, BMC and out-of-band management, racks, power supplies and cooling, and how hyperscalers design their own.
answer: A data center server has one or two server CPUs (AMD EPYC, Intel Xeon, or Arm chips like Graviton), lots of registered ECC DDR5, NVMe flash, and fast network cards, with a BMC for remote management. AI servers add 4 to 8 GPUs or accelerators, or come as whole liquid-cooled racks. Servers sit in racks with power distribution, top-of-rack switches and cooling, and hyperscalers increasingly design their own hardware, often through the Open Compute Project.
field_note:
---

## Inside a typical server

| Part | Typical choice | Note |
|---|---|---|
| CPU | AMD EPYC 9005, Intel Xeon 6, Arm (Graviton, Grace, Axion, Cobalt) | Up to 128-192+ cores per socket |
| Memory | DDR5 RDIMM with ECC, 12 channels per socket; MRDIMMs; CXL expanders | Often 512 GB to several TB |
| Storage | NVMe SSDs in U.2/U.3 or EDSFF (E1.S, E3.S) | Hot-swappable at the front |
| Network | 25-400 Gb/s NICs; SmartNICs or DPUs | DPUs offload networking, storage and security |
| Accelerators | GPUs, inference cards, FPGAs | 4-8 per AI server, or rack-scale systems |
| Management | **BMC** (baseboard management controller) | Remote power, console, sensors via IPMI/Redfish |
| Power | Redundant hot-swap PSUs | 2-10+ kW per AI server |

## Server types

- **General compute**: 1U/2U, two CPUs, web services and databases.
- **Storage servers**: many drives, modest CPU.
- **GPU servers**: 8-GPU HGX baseboards with NVSwitch; 10+ kW each.
- **Rack-scale systems**: NVIDIA GB200/GB300 NVL72, where the whole rack is the unit you buy.

## DPUs and SmartNICs

A **DPU** (data processing unit) like NVIDIA BlueField or AMD Pensando is a network card with its own Arm cores. It runs the virtual switching, storage protocols, encryption and isolation that would otherwise eat CPU cores, which lets cloud providers sell every host core to customers.

## Rack level

- Top-of-rack switches connect servers to the network fabric.
- Power distribution units (PDUs), often with busbars at 48-54 V in OCP racks.
- Cooling: air for general servers; direct liquid cooling for dense GPU racks.

## Hyperscaler designs

Google, Meta, Microsoft and AWS build custom boards, racks, CPUs (Axion, Cobalt, Graviton) and accelerators (TPU, MTIA, Maia, Trainium). The **Open Compute Project** shares many of these designs.

## Common mistakes

- Treating servers as big desktops. ECC, redundancy, remote management and serviceability are the point.
- Ignoring power and cooling limits per rack when planning GPU deployments.
- Forgetting the BMC is a security-critical computer of its own.

## Follow-up questions

- [What is inside an AI data center?](/interview/ai-data-center/)
- [Why use CXL memory?](/interview/cxl-memory-expansion/)
- [What is a hyperscale data center?](/interview/hyperscale-data-center/)
