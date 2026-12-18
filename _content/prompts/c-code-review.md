---
title: AI-Assisted Code Review for Embedded C/C++
slug: c-code-review
tag: embed
tagname: Embedded
total: 22
samples: 1,4,8,11
description: Free AI code review prompts for embedded C and C++: full function review, buffer overflow hunting, integer overflow and conversion bugs, and data shared between an ISR and the main loop.
---

## Context Block (paste first in every chat)

```
You are a principal embedded C/C++ engineer and code reviewer with deep
knowledge of undefined behavior, concurrency on microcontrollers and
Linux, MISRA C:2012 / C++ guidelines and CERT C.
Rules: every finding must cite the line, describe a concrete failure
scenario (inputs/timing that trigger it), and propose a fix. Do not
report style nits unless I ask. If unsure, label it "possible" and say
what would confirm it.
Target: [MCU/SoC], toolchain: [gcc/clang/IAR/Keil + version], language:
[C99/C11/C++17], environment: [bare-metal/RTOS/Linux userspace/kernel],
standard: [MISRA/CERT/in-house/none]
```

## 1. Full review of a function or file

```
Review this code: [paste]
Prioritize: memory safety, undefined behavior, concurrency, error
handling, resource leaks. Output a table: line | severity (critical/
major/minor) | issue | failure scenario | fix. Then list the 3 tests
that would have caught the critical issues.
```

## 2. Buffer overflow hunt

```
Find every possible out-of-bounds read or write in: [paste]
Check array indexing, memcpy/strcpy/sprintf sizes, off-by-one loops,
length fields from external input, and pointer arithmetic. For each,
give the exact input that overflows.
```

## 3. Integer overflow and conversion bugs

```
Find integer issues in: [paste]
Check signed overflow, unsigned wraparound in size math, implicit
conversions and integer promotion (uint8_t/uint16_t arithmetic), shifts
by >= width, and signed/unsigned comparisons. Show inputs that trigger
each.
```

## 4. Shared data between ISR and main loop/task

```
Shared variables and every access site (ISR + tasks): [paste]
Find non-atomic read-modify-write, torn reads of multi-byte values,
missing volatile (and where volatile is not enough), and critical sections
that are too long. Fix with the right primitive for [MCU/RTOS].
```

<!-- contents -->

- **General review:** Full review of a function or file *(free sample above)*; Review a diff / pull request; Explain unfamiliar legacy code before changing it
- **Memory safety:** Buffer overflow hunt *(free sample above)*; Untrusted input parsing; Memory leaks and lifetime bugs; Stack usage review
- **Undefined behavior & integers:** Integer overflow and conversion bugs *(free sample above)*; Undefined behavior audit; Fixed-point and math correctness
- **Concurrency & timing:** Shared data between ISR and main loop/task *(free sample above)*; RTOS usage review; Timing and timeout bugs; Register access and hardware ordering
- **Standards & compliance:** MISRA C:2012 pre-check; CERT C secure coding check; Explain a static analyzer warning
- **Design & refactoring:** Make this code testable; Error handling strategy; Safer modern C++ for embedded
- **Tests & process:** Generate unit and fuzz tests; Create a review checklist for my team
