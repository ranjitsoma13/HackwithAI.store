---
title: What is photonic computing, and can light replace electronics for AI?
slug: photonic-computing
topic: Emerging tech
level: Senior
description: Photonic computing explained - using light to perform computation, optical matrix multiplication with interferometers and microrings, why it suits neural network maths, energy and speed claims, challenges (precision, conversion, memory, nonlinearity), companies in the field, and how it differs from silicon photonics for data movement.
answer: Photonic computing uses light, not electrons, to perform calculations. The most promising approach does analog matrix multiplication - the core operation of neural networks - by encoding numbers in the amplitude or phase of light and passing it through meshes of interferometers or arrays of microring resonators, so a whole matrix-vector product happens as light travels through the chip. That promises very high speed and low energy per operation. The hard parts are limited precision, the cost of converting between electrical and optical signals, and the lack of optical memory, so practical systems are hybrids that pair photonic cores with electronic control.
field_note:
---

## Moving data vs computing with light

| | Silicon photonics (data movement) | Photonic computing |
|---|---|---|
| Purpose | Send bits between chips and racks | Do the maths itself |
| Maturity | In production (transceivers, CPO) | Research and early products |
| Signal | Digital bits | Often analog values |

## How optical matrix multiplication works

1. Input values are encoded onto light (amplitude, phase or wavelength) by modulators.
2. Light passes through a **programmable mesh** of Mach-Zehnder interferometers, or through **microring** weight banks, set to represent the weight matrix.
3. Interference adds and scales the signals as they propagate - the multiply-adds happen physically.
4. Photodetectors read the outputs back as electrical signals.

## Why it is attractive

- Computation happens at the speed of light through the chip, with very low latency.
- Many wavelengths can run in parallel through the same hardware.
- Potentially far less energy per multiply-accumulate than digital logic, for the right workloads.

## The challenges

- **Precision**: analog optics typically give the equivalent of a few bits; noise and drift need calibration.
- **Conversion overhead**: DACs and ADCs at each boundary can eat the energy savings.
- **No good optical memory**: weights and activations live in electronic memory.
- **Nonlinear functions** (activations) are hard to do optically.
- **Size**: optical components are much larger than transistors.

## Where it stands

Startups and research labs (for example Lightmatter, which pivoted mainly to photonic interconnect, Lightelligence, and university groups) have shown photonic processors running neural networks. Most commercial momentum today is in photonic **interconnect**, while photonic compute remains promising for specific inference workloads.

## Common mistakes

- Confusing photonic computing with quantum computing; photonic quantum computers are a separate field.
- Assuming optical means digital; most photonic compute is analog.
- Ignoring the electronic parts around the photonic core when estimating energy.

## Follow-up questions

- [What is silicon photonics?](/interview/silicon-photonics/)
- [What is neuromorphic computing?](/interview/neuromorphic-computing/)
- [What is quantum computing?](/interview/quantum-computing/)
