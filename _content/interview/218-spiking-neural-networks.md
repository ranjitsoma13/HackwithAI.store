---
title: What are spiking neural networks?
slug: spiking-neural-networks
topic: Emerging tech
level: Mid
description: Spiking neural networks explained - neurons that communicate with discrete spikes over time, leaky integrate-and-fire models, event-driven sparse computation, temporal coding, training methods (surrogate gradients, ANN-to-SNN conversion, STDP), neuromorphic hardware (Intel Loihi, SpiNNaker, BrainChip Akida), event cameras, and where SNNs make sense.
answer: Spiking neural networks (SNNs) model neurons more like the brain does: instead of passing continuous numbers every step, each neuron accumulates input over time and sends a discrete spike when its internal voltage crosses a threshold. Computation happens only when spikes occur, so activity is sparse and event-driven, which can save a lot of energy on suitable hardware. SNNs are harder to train than standard networks because spikes aren't differentiable, but surrogate-gradient methods and conversion from trained networks make them practical for low-power sensing tasks, especially with event cameras and neuromorphic chips.
field_note:
---

## Leaky integrate-and-fire neuron

```
V(t+1) = decay x V(t) + sum(weights x input_spikes)
if V > threshold: emit spike, reset V
```

## SNN vs standard ANN

| | Standard ANN | SNN |
|---|---|---|
| Signals | Real-valued activations | Binary spikes over time |
| Computation | Dense matrix multiplies every step | Event-driven, sparse |
| Time | Usually no explicit time | Timing carries information |
| Hardware | GPUs, NPUs | Neuromorphic chips (also simulated on GPUs) |
| Training | Backpropagation | Surrogate gradients, conversion, STDP |

## Training approaches

- **Surrogate gradients**: replace the spike's non-differentiable step with a smooth function during backpropagation through time.
- **ANN-to-SNN conversion**: train a normal network, then map activations to spike rates.
- **STDP** (spike-timing-dependent plasticity): local, biologically inspired learning rule.

## Hardware and sensors

- **Neuromorphic chips**: Intel Loihi 2, SpiNNaker 2, BrainChip Akida, IBM research chips.
- **Event cameras** (dynamic vision sensors) output per-pixel brightness-change events, a natural match for SNNs.

## Where they make sense

- Always-on sensing at microwatt-milliwatt power (keyword spotting, gesture, anomaly detection).
- Robotics with event-based vision and low latency.
- Brain research and simulation.

## Common mistakes

- Expecting SNNs to beat GPUs on large-scale AI accuracy today.
- Measuring energy on GPUs simulating SNNs; benefits appear only on event-driven hardware.

## Follow-up questions

- [What is neuromorphic computing?](/interview/neuromorphic-computing/)
- [What is in-memory computing?](/interview/in-memory-computing/)
- [What is TinyML?](/interview/tinyml-microcontrollers/)
