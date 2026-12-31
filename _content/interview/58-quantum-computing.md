---
title: What is quantum computing, and what can it actually do?
slug: quantum-computing
topic: Emerging tech
level: Junior
description: Quantum computing explained for engineers - qubits, superposition and entanglement, gates and measurement, why qubits are noisy, error correction and logical qubits, the main hardware types (superconducting, trapped ion, neutral atom, photonic), real use cases, and what it means for encryption.
answer: A quantum computer uses qubits, which can be in a superposition of 0 and 1 and can be entangled with each other. Algorithms use interference to make wrong answers cancel and right answers reinforce, so certain problems - simulating molecules, factoring large numbers, some optimisation - could be solved far faster than on classical computers. Today's machines have hundreds to a few thousand noisy physical qubits; useful large-scale computing needs error-corrected logical qubits, which are only starting to be demonstrated.
field_note:
---

## The core ideas

| Idea | What it means |
|---|---|
| **Qubit** | A two-level quantum system; its state is a combination of 0 and 1 with complex amplitudes |
| **Superposition** | The qubit holds both amplitudes until measured |
| **Entanglement** | Qubits share a joint state; n qubits describe 2^n amplitudes at once |
| **Interference** | Algorithms arrange amplitudes so wrong answers cancel out |
| **Measurement** | Gives a single classical result and destroys the superposition |

A quantum computer is not a faster classical computer. It only helps for problems with structure that interference can exploit.

## Why it is hard: noise

Qubits lose their state (**decoherence**) in microseconds to seconds, and every gate has a small error rate. Long algorithms need **quantum error correction**: many physical qubits (often hundreds to a thousand or more) combined into one reliable **logical qubit**. Recent demonstrations of below-threshold error correction (logical errors falling as codes get bigger) are the key milestone the field is building on.

## Hardware approaches

| Type | Examples | Strengths | Challenges |
|---|---|---|---|
| Superconducting | Google, IBM, Rigetti | Fast gates, chip fabrication | Needs ~10 mK dilution refrigerators, wiring |
| Trapped ion | Quantinuum, IonQ | High fidelity, all-to-all connectivity | Slower gates, scaling traps |
| Neutral atom | QuEra, Pasqal, Atom Computing | Thousands of qubits, flexible layout | Gate speed, atom loss |
| Photonic | PsiQuantum, Xanadu | Room-temperature parts, fibre networking | Photon loss, needs huge scale |
| Spin / silicon | Intel, Diraq | Uses semiconductor fabs | Early stage |

## What it is good for

- **Chemistry and materials**: simulating molecules and catalysts, the most natural fit.
- **Cryptography**: Shor's algorithm could break RSA and elliptic-curve cryptography on a large error-corrected machine.
- **Optimisation and machine learning**: promising, but clear advantages over classical methods are not yet proven.

Not good for: everyday computing, web servers, or simply "running AI faster".

## What it means for security now

Data encrypted today could be stored and decrypted later ("harvest now, decrypt later"). NIST published **post-quantum cryptography** standards in 2024 (ML-KEM, ML-DSA, SLH-DSA), and migration to them has already started in browsers, operating systems and VPNs.

## Common mistakes

- Saying a qubit "tries all answers at once". Measurement returns one answer; the trick is interference.
- Counting physical qubits as if they were usable. Logical qubits are what matter.
- Assuming quantum computers will replace GPUs. They are specialised co-processors, often working alongside classical HPC.

## Follow-up questions

- [What is high performance computing (HPC)?](/interview/high-performance-computing/)
- [What is neuromorphic computing?](/interview/neuromorphic-computing/)
- [What is photonic computing?](/interview/photonic-computing/)
