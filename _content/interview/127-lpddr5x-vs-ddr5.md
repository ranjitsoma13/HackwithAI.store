---
title: LPDDR5X vs DDR5 - what is the difference?
slug: lpddr5x-vs-ddr5
topic: Computer hardware
level: Mid
description: LPDDR5X vs DDR5 compared - low-power mobile DRAM vs standard desktop and server memory, speeds, channel width, power saving features, soldered vs socketed (DIMM, SODIMM, CAMM2, LPCAMM2, SOCAMM), where each is used (phones, laptops, Apple silicon, NVIDIA Grace, servers), and the trade-offs.
answer: LPDDR5X is low-power DRAM designed for phones, laptops and other battery or power-limited devices. It runs at higher data rates per pin than mainstream DDR5 (up to about 8.5-10.7 Gb/s), uses narrower 16-bit channels, lower voltages and aggressive power-saving modes, and is usually soldered next to the processor. DDR5 is the standard for desktops and servers, sold as replaceable DIMMs with higher capacity per module and, in servers, ECC and registered buffering. New modular formats like LPCAMM2 and SOCAMM bring LPDDR to replaceable modules.
field_note:
---

## Comparison

| | LPDDR5X | DDR5 |
|---|---|---|
| Typical speed | 7.5-10.7 Gb/s per pin | 4.8-8+ Gb/s per pin (servers 5.6-6.4+, faster with MRDIMM) |
| Channel width | 16-bit channels (often many in parallel) | 2 x 32-bit subchannels per DIMM |
| Voltage | ~1.05 V core / 0.5 V I/O | 1.1 V |
| Power saving | Deep sleep, dynamic voltage/frequency, partial array refresh | Basic power-down modes |
| Form factor | Soldered package-on-package or on board; LPCAMM2, SOCAMM modules | DIMM, SODIMM, CAMM2 |
| Max capacity | Lower per device | High: 64-256 GB RDIMMs in servers |
| ECC | Optional link ECC; not standard DIMM ECC | ECC RDIMMs in servers |

## Where each is used

- **LPDDR5X**: phones, thin laptops, Apple silicon Macs (unified memory), Snapdragon X PCs, NVIDIA Grace CPUs (up to ~480 GB per CPU) and Jetson modules.
- **DDR5**: desktops, workstations, servers (Intel Xeon, AMD EPYC), gaming PCs.

## Why data center chips use LPDDR

NVIDIA Grace chose LPDDR5X for bandwidth per watt and density close to the CPU. The trade-off was soldered memory; SOCAMM modules aim to make it replaceable.

## Trade-offs

- LPDDR: better bandwidth per watt, smaller board area, but usually not upgradeable and harder to scale capacity.
- DDR5: upgradeable, huge capacities, mature server RAS features, but more power and board space.

## Common mistakes

- Assuming LPDDR is slower because it is "low power"; per-pin speeds are often higher.
- Forgetting that laptop RAM is often soldered when LPDDR is used.

## Follow-up questions

- [What is DDR5 on-die ECC and the PMIC?](/interview/ddr5-on-die-ecc-and-pmic/)
- [What is DDR5?](/interview/ddr5-vs-ddr4/)
- [What is Apple silicon's unified memory?](/interview/apple-silicon-unified-memory/)
