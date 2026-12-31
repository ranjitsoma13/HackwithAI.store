---
title: What is quantum error correction, and what is a logical qubit?
slug: quantum-error-correction
topic: Emerging tech
level: Senior
description: Quantum error correction explained - why physical qubits are too noisy, encoding one logical qubit in many physical qubits, the surface code and syndrome measurements, the error threshold, below-threshold demonstrations, overhead estimates, decoders, qLDPC codes, and what fault tolerance means for useful quantum computing.
answer: Physical qubits fail roughly once every thousand operations or so, but useful algorithms need billions of operations. Quantum error correction spreads one logical qubit across many physical qubits and repeatedly measures parity checks ("syndromes") that reveal errors without disturbing the stored information. A classical decoder works out which errors happened and corrects them. If physical error rates are below a threshold (around 1% for the surface code), making the code larger lowers the logical error rate exponentially. Recent experiments have shown this below-threshold scaling, but practical machines need thousands of logical qubits, meaning very large physical-qubit counts.
field_note:
---

## Why you can't just copy qubits

Classical error correction repeats bits. Quantum states can't be copied (no-cloning) and measuring them destroys superposition. QEC instead entangles data qubits with helper (ancilla) qubits and measures only parities, which reveal errors but not the data.

## The surface code

- Qubits on a 2D grid; data qubits and measurement qubits alternate.
- Each cycle measures X-type and Z-type parity checks.
- **Code distance d**: the logical qubit survives up to roughly (d-1)/2 errors; it needs about 2d² physical qubits.
- Below threshold, each increase of d by 2 reduces logical error by a constant factor.

## Overheads

| Item | Rough scale |
|---|---|
| Physical qubits per logical qubit (surface code) | Hundreds to ~1,000+ depending on error rates and target |
| Logical qubits for chemistry or breaking RSA-2048 | Thousands |
| Total physical qubits | Hundreds of thousands to millions (estimates keep falling) |

## Recent progress

- Google demonstrated surface-code logical qubits whose error falls as the code grows (below threshold) on its Willow chip in 2024.
- Neutral-atom and trapped-ion groups have shown dozens of logical qubits running simple circuits.
- **qLDPC codes** (used in IBM's roadmap) promise much lower overhead than the surface code but need longer-range connections.

## Decoders

Syndrome data streams out every microsecond on superconducting machines; decoders (on FPGAs, ASICs or GPUs) must keep up in real time.

## Common mistakes

- Equating physical qubits with usable qubits.
- Ignoring decoder speed and classical control as bottlenecks.

## Follow-up questions

- [What is a qubit?](/interview/qubits-superposition-entanglement/)
- [What is quantum computing?](/interview/quantum-computing/)
- [What is high performance computing?](/interview/high-performance-computing/)
