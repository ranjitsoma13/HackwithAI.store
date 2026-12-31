---
title: What is an optical interconnect, and when does it replace copper?
slug: optical-interconnect
topic: Interconnects & networking
level: Mid
description: Optical interconnects explained - why copper reach shrinks at high data rates, multimode vs single-mode fibre, transceivers and DSPs, active optical cables, wavelength multiplexing, optical circuit switches, co-packaged optics, and how AI clusters mix copper and optics.
answer: An optical interconnect sends data as light through fibre instead of electrical signals through copper. Copper is cheap and low power over short distances, but at 100-200 Gb/s per lane its reach falls to a metre or two. Optics carry the same data for hundreds of metres to kilometres with low loss, at the cost of transceivers that convert between electrical and optical signals and use power. AI data centers use copper inside a rack and optics between racks, and are moving optics closer to the chips.
field_note:
---

## Copper vs optics

| | Copper (DAC, backplane) | Optical fibre |
|---|---|---|
| Reach at 100-200G per lane | ~1-3 m passive, ~7 m active | 100 m to 10+ km |
| Power | Very low (passive) | Several watts per 400-800G transceiver |
| Cost | Low | Higher |
| Latency | Lowest | Slightly more (DSP, FEC) |
| Weight and bulk | Heavy, thick cables | Thin, light |
| Typical use | Inside a rack (e.g. NVL72 spine) | Between racks, rows and buildings |

## The pieces of an optical link

- **Transceiver**: laser and modulator to send, photodetector to receive, plus a **DSP** that cleans up signals.
- **Fibre**: multimode (short reach, cheaper optics) or single-mode (long reach, standard in modern data centers).
- **WDM**: several wavelengths on one fibre multiply capacity.
- **Active optical cables (AOC)**: fibre with transceivers built in at both ends.

## New approaches

| Approach | Idea |
|---|---|
| **Linear pluggable optics (LPO)** | Remove the DSP; the switch chip drives the optics directly, saving power |
| **Co-packaged optics (CPO)** | Put optical engines next to the switch or GPU chip |
| **Optical circuit switches (OCS)** | Mirrors redirect light between ports to reconfigure the network; used in Google TPU pods |
| **Optical I/O chiplets** | Light directly out of a processor package |

## Why AI drives it

A 100,000-GPU cluster can need hundreds of thousands of transceivers. Their cost, power and failure rates are a significant part of the cluster budget, which drives the push for lower-power optics and for keeping as much traffic as possible on copper inside the rack.

## Common mistakes

- Assuming optics are always better; for short runs copper is cheaper, lower power and more reliable.
- Forgetting to clean fibre connectors; dirt is a leading cause of link errors.
- Mixing multimode and single-mode optics and fibre.

## Follow-up questions

- [What is silicon photonics?](/interview/silicon-photonics/)
- [What is 800G Ethernet?](/interview/ethernet-800g/)
- [What is photonic computing?](/interview/photonic-computing/)
