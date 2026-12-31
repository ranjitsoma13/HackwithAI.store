---
title: How do signal integrity limits shape PCIe at 64 GT/s and beyond?
slug: pcie-signal-integrity-at-64gt
topic: Interconnects & networking
level: Senior
description: PCIe signal integrity at high speed - insertion loss budgets, why PAM4 has less noise margin than NRZ, equalisation (CTLE, DFE, transmitter presets), crosstalk and reflections, board materials, connectors and retimers, and how link training adapts the channel.
answer: Above 32 GT/s, the copper channel - PCB traces, vias, connectors and cables - loses so much high-frequency signal that the receiver sees a blurred, attenuated eye. PCIe 6.0 switched to PAM4, which halves the frequency for a given data rate but splits the voltage swing into three eyes, each with a third of the margin. To make it work, links rely on a strict insertion-loss budget, transmitter and receiver equalisation tuned during link training, forward error correction, low-loss board materials, and retimers when the channel is too long.
field_note:
---

## The main impairments

| Impairment | Cause | Mitigation |
|---|---|---|
| Insertion loss | Dielectric and conductor loss rise with frequency | Low-loss laminates, shorter traces, retimers |
| Reflections | Impedance discontinuities at vias, connectors, stubs | Back-drilled vias, careful connector choice |
| Crosstalk | Coupling between neighbouring lanes | Spacing, ground vias, routing |
| Jitter and noise | Clock and power noise | Clean reference clocks, power integrity |

## Why PAM4 is harder

NRZ sends 1 bit per symbol with two levels. PAM4 sends 2 bits per symbol with four levels, so each eye is roughly one third the height. The raw error rate is much higher (around 10^-6 before correction), which is why PCIe 6.0 added lightweight FEC and CRC in FLIT mode.

## Equalisation

- **Transmitter presets**: de-emphasis and pre-shoot that boost high-frequency content.
- **CTLE** (continuous-time linear equaliser) at the receiver boosts high frequencies.
- **DFE** (decision feedback equaliser) subtracts inter-symbol interference using previous decisions.
- **Link training** (LTSSM Recovery.Equalization phases) lets each side request presets and measure results, per lane.

## Design practice

- Simulate the full channel (package, board, connector, card) against the spec's loss budget at Nyquist frequency.
- Use retimers on long server channels, riser cards and cables.
- Validate with compliance testing and margining tools; Lane Margining at the Receiver lets software measure how much eye margin is left.

## Common mistakes

- Treating a link that trains as a link with margin; check error counters and margining.
- Using a redriver where a retimer is required at Gen5/Gen6 rates.
- Ignoring the package and connector, which can take a large share of the loss budget.

## Follow-up questions

- [Retimer vs redriver](/interview/pcie-retimer-vs-redriver/)
- [What is PCIe LTSSM?](/interview/pcie-ltssm/)
- [PCIe 7.0 and 8.0 roadmap](/interview/pcie-7-and-8-roadmap/)
