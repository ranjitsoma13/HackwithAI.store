---
title: What is silicon photonics, and what are co-packaged optics?
slug: silicon-photonics
topic: Semiconductors & chipmaking
level: Senior
description: Silicon photonics explained - building optical modulators, waveguides and photodetectors on silicon wafers, pluggable transceivers vs co-packaged optics (CPO), why AI networks need it at 800G and 1.6T, power savings per bit, lasers, and the remaining challenges.
answer: Silicon photonics builds optical components - waveguides, modulators, photodetectors - on silicon wafers using chip-making processes, so light can carry data on and off chips. Today it powers most 400G and 800G pluggable optical transceivers in data centers. Co-packaged optics (CPO) goes further and puts the optical engine right next to the switch or GPU chip, removing the power-hungry electrical path to a pluggable module and cutting energy per bit significantly. AI clusters need this because copper can't reach far enough at 200 Gb/s per lane.
field_note:
---

## Why light

At 100-200 Gb/s per lane, a copper trace or cable loses most of its signal within a metre or two, and driving it takes lots of power for equalization (DSPs, retimers). Optical fibre carries the same data for hundreds of metres with tiny loss. The challenge is converting between electrons and photons cheaply and efficiently.

## The building blocks

| Component | Job |
|---|---|
| **Laser** | Light source; usually III-V material (indium phosphide), bonded or external, since silicon doesn't emit light well |
| **Waveguide** | Silicon "wire" that guides light on the chip |
| **Modulator** | Encodes data by changing the light's phase or intensity (Mach-Zehnder, micro-ring) |
| **Photodetector** | Germanium on silicon; turns light back into current |
| **Multiplexer** | Puts several wavelengths on one fibre (WDM) |

## Pluggables vs co-packaged optics

```
Pluggable:   [switch ASIC] --(~15-25 cm copper + retimer/DSP)--> [optical module in faceplate] --fibre-->
CPO:         [switch ASIC | optical engines on the same package] --fibre-->
```

| | Pluggable transceiver | Co-packaged optics |
|---|---|---|
| Electrical path | Long, needs a DSP | Millimetres |
| Power per 800G port | ~13-16 W | Several times lower per bit |
| Serviceability | Hot-swap a failed module | Failure may affect the whole package; external lasers help |
| Maturity | Industry standard | Shipping in first switches (NVIDIA Quantum-X and Spectrum-X Photonics, Broadcom) |

In a large AI cluster, optical transceivers alone can consume megawatts, so CPO's savings add up fast.

## Where it is heading

- **Optical I/O for GPUs and chiplets**: optical links directly from a processor package, potentially extending NVLink-style scale-up across racks.
- **Linear-drive optics (LPO)**: pluggables without the DSP, a middle step.
- **Optical circuit switches**: Google uses mirror-based optical switches to reconfigure its TPU pod network.

## Challenges

- Lasers fail more often than electronics and are sensitive to heat; external laser sources keep them away from hot chips.
- Packaging and testing optics together with large ASICs is hard and costly.
- Coupling fibre to tiny waveguides with low loss at scale.

## Common mistakes

- Thinking silicon photonics means computing with light. It is about moving data; computing with light is photonic computing.
- Assuming silicon makes the laser; that part is still III-V material.
- Forgetting copper still wins inside a rack for short distances (NVL72's spine is copper).

## Follow-up questions

- [What is an optical interconnect?](/interview/optical-interconnect/)
- [What is Ethernet 800G, and how is it built?](/interview/ethernet-800g/)
- [What is photonic computing?](/interview/photonic-computing/)
