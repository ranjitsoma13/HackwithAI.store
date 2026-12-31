---
title: What is a qubit? Superposition, entanglement and measurement explained
slug: qubits-superposition-entanglement
topic: Emerging tech
level: Junior
description: Qubits explained simply - how a qubit differs from a bit, superposition and amplitudes, measurement and probability, entanglement, interference as the source of quantum speedups, physical qubit types (superconducting, trapped ion, neutral atom, photonic, spin), coherence time and gate fidelity.
answer: A classical bit is 0 or 1. A qubit can be in a superposition - a weighted combination of 0 and 1 described by complex amplitudes - until it is measured, when it gives 0 or 1 with probabilities set by those amplitudes. Several qubits can be entangled, so their states can't be described separately and n qubits span 2^n amplitudes. Quantum algorithms use interference to boost the amplitudes of correct answers and cancel wrong ones. Real qubits are fragile: noise destroys their state within microseconds to seconds, so error rates and coherence times matter as much as qubit counts.
field_note:
---

## Bit vs qubit

| | Bit | Qubit |
|---|---|---|
| States | 0 or 1 | α|0⟩ + β|1⟩ with |α|² + |β|² = 1 |
| Reading | Reads the value | Measurement gives 0 with probability |α|², 1 with |β|²; the superposition collapses |
| Copying | Free | Impossible to copy an unknown state (no-cloning) |

## The three key ideas

- **Superposition**: a register of n qubits holds amplitudes for all 2^n bit strings at once.
- **Entanglement**: correlations stronger than any classical system; e.g. two qubits always measured equal even though each alone is random.
- **Interference**: amplitudes can add or cancel. Algorithms like Grover's and Shor's arrange gates so wrong answers cancel out.

Superposition alone is not "trying all answers in parallel": measuring gives one random result, so interference is what makes speedups possible.

## Physical qubits

| Type | Examples | Notes |
|---|---|---|
| Superconducting circuits | Google, IBM, Rigetti | Fast gates; need ~10 mK dilution refrigerators |
| Trapped ions | Quantinuum, IonQ | High fidelity, slower gates |
| Neutral atoms | QuEra, Pasqal, Atom Computing | Large arrays held by laser tweezers |
| Photonic | PsiQuantum, Xanadu | Room-temperature photons, need lots of components |
| Spin qubits | Intel, Diraq | Built with semiconductor processes |

## What to look at

Gate fidelity (error rate per operation), coherence time, connectivity between qubits, and the number of **logical** (error-corrected) qubits - not just physical qubit count.

## Common mistakes

- Saying a qubit "is 0 and 1 at the same time" without explaining measurement.
- Comparing machines only by qubit count.

## Follow-up questions

- [What is quantum computing?](/interview/quantum-computing/)
- [What is quantum error correction?](/interview/quantum-error-correction/)
- [What is photonic computing?](/interview/photonic-computing/)
