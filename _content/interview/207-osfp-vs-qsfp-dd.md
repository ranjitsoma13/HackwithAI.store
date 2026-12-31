---
title: OSFP vs QSFP-DD - which optical module form factor?
slug: osfp-vs-qsfp-dd
topic: Interconnects & networking
level: Mid
description: Pluggable transceiver form factors compared - QSFP28, QSFP56, QSFP-DD and OSFP, electrical lanes and lane speeds, power and cooling limits, port density, backward compatibility with QSFP, 800G and 1.6T modules, twin-port OSFP in AI clusters, and how to choose.
answer: QSFP-DD and OSFP are the two main pluggable module shapes for 400G and 800G Ethernet and InfiniBand. Both carry eight electrical lanes. QSFP-DD is backward compatible with older QSFP modules and cages, which helps data centers upgrade gradually. OSFP is slightly larger and handles more power and heat, making it better suited to 800G and 1.6T optics; it isn't backward compatible with QSFP. AI clusters, especially NVIDIA-based ones, widely use OSFP, including twin-port 2x400G modules.
field_note:
---

## Form factors

| Form factor | Lanes | Typical speeds | Notes |
|---|---|---|---|
| QSFP28 | 4 x 25G | 100G | Older generation |
| QSFP56 | 4 x 50G | 200G | |
| QSFP112 | 4 x 100G | 400G | |
| QSFP-DD | 8 lanes | 400G, 800G | Backward compatible with QSFP |
| OSFP | 8 lanes | 400G, 800G, 1.6T | Larger, better thermals; integrated heat sink options |

## Power and cooling

- 800G DSP-based optics draw roughly 14-18 W; 1.6T more.
- OSFP's larger body and optional finned top dissipate more heat, important as power rises.
- QSFP-DD800 pushes the format to 800G with thermal improvements.

## Density

Both fit 32-36 ports in a 1RU switch front panel. OSFP's size can limit density slightly, but higher power headroom usually matters more at 800G+.

## Compatibility

- QSFP-DD cages accept QSFP28/56 modules at lower speeds: easier migration.
- OSFP needs adapters for older QSFP gear.

## In AI clusters

NVIDIA's Quantum-2/Quantum-X and Spectrum-X switches and ConnectX NICs use OSFP (often twin-port 2 x 400G on switch side, single-port on NIC side). Copper DACs and active copper cables use the same form factors for short links.

## Common mistakes

- Buying modules that don't match the host cage or vendor coding.
- Ignoring module power in switch thermal and power budgets.

## Follow-up questions

- [What is 800G Ethernet?](/interview/ethernet-800g/)
- [What are linear pluggable optics?](/interview/linear-pluggable-optics-lpo/)
- [Active copper cables and DACs](/interview/active-copper-and-dac-cables/)
