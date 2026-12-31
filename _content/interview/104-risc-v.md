---
title: What is RISC-V, and why does it matter?
slug: risc-v
topic: Emerging tech
level: Mid
description: RISC-V explained - an open, royalty-free instruction set architecture, the base ISA and extensions (I, M, A, F, D, C, V), profiles like RVA23, where it is used today (microcontrollers, storage controllers, AI chips, embedded cores in GPUs), ecosystem maturity, RISC-V vs ARM, and the challenges.
answer: RISC-V is an open instruction set architecture that anyone can implement without paying royalties or asking permission. It has a small base integer ISA plus optional standard extensions (multiply, atomics, floating point, compressed instructions, vectors), so designers can build anything from a tiny microcontroller to a server core and add custom instructions. It is already shipping in billions of embedded cores - microcontrollers, storage and power controllers, and management cores inside larger chips - and is moving into application processors and AI accelerators.
field_note:
---

## The ISA in one table

| Part | Meaning |
|---|---|
| RV32I / RV64I | Base 32-bit or 64-bit integer instructions |
| M | Integer multiply and divide |
| A | Atomic memory operations |
| F, D | Single and double precision floating point |
| C | Compressed 16-bit instructions for smaller code |
| V | Vector extension (variable-length vectors, like Arm SVE) |
| Zicsr, Zifencei, Zb*, Zk* ... | Control registers, bit manipulation, crypto and many more |
| **RVA23** profile | The set of extensions a standard application processor must support, so Linux distributions can target one baseline |

"RV64GC" is shorthand for RV64I + M, A, F, D (G) + C.

## Why companies use it

- **No licence fees** and no approval needed; full control over the core.
- **Custom instructions** for a specific workload (AI, DSP, crypto) without breaking compatibility.
- **Supply-chain independence**: attractive for companies and countries that want to avoid dependence on one IP vendor.
- **Simplicity**: a clean, modern design, easy to teach and verify.

## Where it is used

- Microcontrollers (Espressif ESP32-C series, many MCUs from Chinese and Western vendors).
- Controllers inside SSDs, GPUs and other SoCs (NVIDIA uses RISC-V cores for internal management).
- AI accelerators using RISC-V cores with vector or matrix extensions (Tenstorrent, SiFive, Esperanto and others).
- Application processors and boards running Linux; Android support is in progress.

## RISC-V vs ARM

| | RISC-V | ARM |
|---|---|---|
| Licence | Open, free | Commercial licence and royalties |
| Ecosystem maturity | Growing fast; gaps at the high end | Very mature |
| Customisation | Encouraged | Restricted (architecture licences exist) |
| High-end cores | Emerging | Proven in phones, Macs, servers |

## Challenges

- **Fragmentation**: too many optional extensions; profiles like RVA23 address this.
- **Software**: compilers, Linux and toolchains are solid; optimised libraries, debuggers and commercial apps still catching up.
- **High-performance cores** competitive with top Arm and x86 cores are still arriving.

## Common mistakes

- Thinking RISC-V is a chip or a company. It is a specification; many companies make cores.
- Assuming open ISA means free implementations; many high-end cores are licensed commercially.
- Ignoring the extension set when porting software.

## Follow-up questions

- [ARM vs x86](/interview/arm-vs-x86/)
- [What is an SoC?](/interview/what-is-an-soc/)
- [How does a CPU work?](/interview/how-a-cpu-works/)
