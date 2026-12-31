---
title: What is neuromorphic computing?
slug: neuromorphic-computing
topic: Emerging tech
level: Mid
description: Neuromorphic computing explained - brain-inspired chips with spiking neurons and synapses, event-driven processing, memory next to compute, examples like Intel Loihi 2 and Hala Point, IBM TrueNorth and NorthPole, SpiNNaker, event cameras, strengths in low-power sensing, and the software challenges.
answer: Neuromorphic computing builds chips inspired by the brain. Instead of a clock driving every unit, artificial neurons send spikes only when something changes, and memory sits next to the computation like synapses next to neurons. That event-driven style can use far less power than conventional processors for tasks like sensor processing, keyword spotting and robotics. Intel's Loihi 2, IBM's TrueNorth and NorthPole research chips, and the SpiNNaker systems are well-known examples, but programming tools and proven commercial use cases are still maturing.
field_note:
---

## How it differs from conventional chips

| | CPU / GPU | Neuromorphic |
|---|---|---|
| Timing | Global clock | Event-driven, asynchronous |
| Data | Dense numbers every step | Sparse spikes when inputs change |
| Memory | Separate from compute (the "memory wall") | Distributed next to each neuron |
| Model | Standard neural networks | Spiking neural networks (SNNs) |
| Strength | Throughput on big dense workloads | Very low power on sparse, real-time signals |

## Key ideas

- **Spiking neurons** accumulate input and fire a spike when a threshold is crossed, much like biological neurons.
- **Sparsity**: if nothing changes, nothing computes, so idle power is tiny.
- **On-chip learning**: some designs adjust synapses locally (spike-timing-dependent plasticity).
- **Event cameras** (dynamic vision sensors) output pixel changes instead of frames, a natural match.

## Examples

| System | Organisation | Notes |
|---|---|---|
| Loihi 2 / Hala Point | Intel | Research chip; Hala Point system with ~1.15 billion neurons |
| TrueNorth, NorthPole | IBM | NorthPole puts memory and compute together for efficient inference |
| SpiNNaker 2 | University of Manchester / TU Dresden | Many Arm cores simulating spiking networks |
| Akida | BrainChip | Commercial low-power edge neuromorphic processor |

## Good fits

- Always-on sensing (audio wake words, gesture, vibration) at microwatts to milliwatts.
- Robotics and control loops needing fast reaction.
- Processing event-camera data.

## Challenges

- Training spiking networks is harder than training standard networks (spikes aren't differentiable; workarounds exist).
- Software tools (Lava, Nengo, snnTorch) are far less mature than PyTorch on GPUs.
- Mainstream AI keeps improving on GPUs and NPUs, raising the bar.

## Common mistakes

- Claiming neuromorphic chips "work like the brain"; they borrow a few principles.
- Comparing peak TOPS with GPUs; the benefit is energy on sparse, real-time data.
- Assuming any neural network runs efficiently on them without conversion.

## Follow-up questions

- [What is edge AI?](/interview/edge-ai/)
- [What is photonic computing?](/interview/photonic-computing/)
- [Machine learning vs deep learning](/interview/machine-learning-vs-deep-learning/)
