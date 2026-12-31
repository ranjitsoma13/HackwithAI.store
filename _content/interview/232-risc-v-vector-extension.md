---
title: What is the RISC-V Vector extension (RVV)?
slug: risc-v-vector-extension
topic: Emerging tech
level: Senior
description: RISC-V Vector extension explained - vector-length-agnostic programming where code runs on any vector register width, VLEN and vl, vsetvli, LMUL register grouping, masking, strip-mining loops, comparison with fixed-width SIMD (SSE, AVX, NEON) and Arm SVE, RVV 1.0 ratification, compiler and intrinsic support, and uses in AI and DSP.
answer: The RISC-V Vector extension (RVV 1.0, ratified in 2021) adds vector processing to RISC-V in a vector-length-agnostic way. Instead of fixed 128- or 256-bit registers like SSE or AVX, each chip chooses its vector register width (VLEN). Programs ask the hardware how many elements it can process with the vsetvli instruction and loop until all data is done, so the same binary runs efficiently on a small embedded core and on a wide server core. Register grouping (LMUL), masking and widening operations make it suited to DSP, multimedia and AI inference.
field_note:
---

## Vector-length-agnostic loop

```asm
# c[i] = a[i] + b[i], n elements (32-bit)
loop:
  vsetvli t0, a0, e32, m1, ta, ma   # t0 = elements this pass
  vle32.v v0, (a1)
  vle32.v v1, (a2)
  vadd.vv v2, v0, v1
  vse32.v v2, (a3)
  sub a0, a0, t0
  slli t1, t0, 2
  add a1, a1, t1
  add a2, a2, t1
  add a3, a3, t1
  bnez a0, loop
```

No scalar tail loop is needed; the last pass simply processes fewer elements.

## Key concepts

| Term | Meaning |
|---|---|
| VLEN | Bits per vector register (implementation-chosen, e.g. 128-1024+) |
| SEW | Element width (8/16/32/64 bits) |
| vl | Elements processed by current instruction |
| LMUL | Group 2, 4 or 8 registers to act as one longer vector (or fractions) |
| Masking | Per-element predication with v0 |

## Compared with other SIMD

| | x86 AVX / Arm NEON | Arm SVE | RISC-V RVV |
|---|---|---|---|
| Width | Fixed | Agnostic (128-2048) | Agnostic |
| Tail handling | Scalar loop or masks | Predicates | vl |
| Binary portability across widths | No | Yes | Yes |

## Software support

- GCC and LLVM auto-vectorisation and RVV intrinsics.
- Optimised libraries (math, codecs, ML kernels) increasingly target RVV.
- Linux supports saving vector state on context switches.

## AI extensions

Vendors add matrix or dot-product extensions on top of RVV; RISC-V International is standardising matrix extensions.

## Common mistakes

- Hard-coding a vector length and losing portability.
- Ignoring the cost of vector state save/restore in RTOS context switches.

## Follow-up questions

- [What is RISC-V?](/interview/risc-v/)
- [RISC-V privilege modes](/interview/risc-v-privilege-modes/)
- [SIMD vs SIMT](/interview/simd-vs-simt/)
