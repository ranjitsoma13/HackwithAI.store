---
title: How can light multiply matrices? Photonic neural network hardware explained
slug: mzi-mesh-photonic-neural-network
topic: Emerging tech
level: Senior
description: Photonic matrix multiplication explained - Mach-Zehnder interferometer (MZI) meshes implementing unitary matrices, singular value decomposition to build any matrix, wavelength-division approaches and microring weight banks, analog accuracy limits, data conversion costs (DAC/ADC), and where photonic accelerators stand today.
answer: Light can perform matrix multiplication as it passes through an optical circuit. In one approach, a mesh of Mach-Zehnder interferometers - tiny devices that split, phase-shift and recombine light - is tuned so that light entering on N waveguides leaves as a linear combination of the inputs, implementing a matrix. Any matrix can be built from two such meshes plus a row of attenuators using singular value decomposition. Other designs encode values on different wavelengths and weight them with microring resonators. The multiply itself is fast and low-energy, but converting data between electronics and light, and analog noise, limit real gains.
field_note:
---

## MZI basics

An MZI splits light into two arms, applies a controllable phase shift to one (by heating or electro-optic effect), and recombines them. The two outputs are a 2x2 unitary transform of the inputs. Arranging many MZIs in a triangular or rectangular mesh gives an N x N unitary matrix (Reck or Clements layouts).

## Building any matrix

`M = U Σ V†` (singular value decomposition)

- U and V† implemented by MZI meshes.
- Σ (scaling) implemented by attenuators or amplifiers on each waveguide.

## Wavelength-based designs

- Encode each input on a separate wavelength.
- Microring resonators tuned to each wavelength set weights.
- Photodetectors sum the weighted light (incoherent approach).

## The real costs

| Step | Cost |
|---|---|
| Electrical → optical (DACs, modulators) | Energy and area per input |
| Optical matrix multiply | Very low energy, speed of light |
| Optical → electrical (photodetectors, ADCs) | Energy per output, precision limits |
| Calibration and thermal stabilisation | Ongoing power |

Unless the same optical setup is reused for large matrices at high speed, conversion costs can wipe out the gains.

## Accuracy

Analog optics suffer from fabrication variation, thermal drift, noise and limited ADC precision, typically equivalent to a few to about eight bits - fine for some inference, hard for training.

## Status

Startups and research groups have demonstrated photonic accelerators for inference; several companies have pivoted toward optical interconnect, where photonics is already commercially valuable.

## Common mistakes

- Comparing optical multiply energy without counting converters.
- Assuming photonic compute can run arbitrary nonlinear functions optically; nonlinearities are usually done electronically.

## Follow-up questions

- [What is photonic computing?](/interview/photonic-computing/)
- [What are the main challenges for optical computing?](/interview/optical-computing-challenges/)
- [What is a systolic array?](/interview/systolic-array/)
