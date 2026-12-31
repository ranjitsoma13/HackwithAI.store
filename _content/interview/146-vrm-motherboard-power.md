---
title: What is a VRM on a motherboard, and why does it matter?
slug: vrm-motherboard-power
topic: Computer hardware
level: Mid
description: Motherboard VRMs explained - converting 12 V to about 1 V for the CPU, multiphase buck converters, phases, power stages and controllers, transient response, why high-core-count CPUs and GPUs need strong VRMs, VRM thermals, and how this relates to server and GPU power delivery.
answer: A CPU core runs at around 1 V but can draw well over 200 A. The voltage regulator module (VRM) on the motherboard converts the 12 V from the power supply down to that voltage, using several buck converter phases working in parallel and interleaved. More and better phases share the current, reduce ripple, run cooler and react faster when the CPU suddenly changes load. A weak VRM overheats and throttles the CPU, which is why high-end CPUs, GPUs and AI accelerators have large, carefully designed power stages next to the chip.
field_note:
---

## How a buck converter works

A power stage switches the 12 V input on and off hundreds of thousands of times per second; an inductor and capacitors smooth it into a low DC voltage. The duty cycle sets the output: roughly 1 V / 12 V ≈ 8% on-time.

## Multiphase design

| Term | Meaning |
|---|---|
| Phase | One power stage + inductor; phases switch in turn |
| Power stage (smart power stage) | MOSFETs and driver in one package, rated e.g. 70-110 A |
| PWM controller | Coordinates phases, talks to the CPU (SVID/SVI3) |
| Doublers / teamed phases | Ways to drive more power stages from a controller |

More phases spread current and heat, and the interleaving cancels ripple.

## Why transients matter

CPUs and GPUs jump from idle to full load in microseconds. The VRM and output capacitors must hold the voltage within tight limits; otherwise the chip crashes or must run at higher voltage (more power) for safety margin.

## In servers and AI accelerators

- GPUs and accelerators drawing 1,000 W+ at under 1 V need 1,000+ A: many phases placed directly around or under the package.
- Data center designs move toward 48-54 V distribution to the board and vertical power delivery under the chip to cut losses.

## Choosing boards

For high-core-count CPUs (Threadripper, top Ryzen/Core), look for VRM thermal tests and heatsinks, not just phase counts in marketing.

## Common mistakes

- Judging VRMs only by phase count; component quality and cooling matter.
- Running sustained all-core loads on budget boards with no VRM airflow.

## Follow-up questions

- [What does a motherboard chipset do?](/interview/motherboard-chipset/)
- [How many PCIe lanes come from the CPU vs the chipset?](/interview/pcie-lanes-cpu-vs-chipset/)
- [What is the 12V-2x6 GPU power connector?](/interview/12v-2x6-power-connector/)
