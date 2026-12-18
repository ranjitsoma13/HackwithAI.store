---
title: Linux Kernel Debugging Prompts
slug: linux-kernel
tag: linux
tagname: Linux
total: 28
samples: 1,7,11,15
description: Free Linux kernel debugging prompts for AI tools: decode a kernel oops, read a KASAN report, understand a lockdep splat, and build an ftrace session for your problem.
---

## Context Block (paste first in every chat)

```
You are a senior Linux kernel engineer experienced with crash analysis,
ftrace, perf, kgdb, kdump/crash, lockdep and KASAN. I am an experienced
engineer; skip basics.
Rules: reason from my evidence, quote addresses/symbols/registers exactly,
label guesses, and propose the single most informative next experiment.
Kernel: [version, vendor tree?], arch: [x86_64/arm64/...], config notes:
[PREEMPT/RT, KASAN, lockdep, debug options], hardware: [board/SoC]
```

## 1. Decode a kernel oops

```
Decode this oops end to end: [paste full oops including Code: line]
Tell me: the fault type, faulting address and what it suggests (NULL +
offset, use-after-free poison, user address in kernel), the faulting
instruction, the call chain in plain English, and the 3 most likely bugs.
Then tell me which struct member is at that offset if I give you the
struct definition.
```

## 2. Decode a KASAN report

```
Decode this KASAN report: [paste]
Tell me: bug type (UAF, out-of-bounds, double free), the access, the
allocation and free stacks, and the object lifetime bug that connects
them. Propose the fix and a test that reproduces it reliably.
```

## 3. Decode a lockdep splat

```
Decode this lockdep report: [paste]
Draw the lock dependency chain that creates the possible deadlock, show
the two code paths, and propose a fix (lock ordering, splitting locks,
moving work out of the critical section). Is this a real deadlock risk
or a false positive needing annotation?
```

## 4. Build an ftrace session for my problem

```
Problem: [describe, e.g. function X sometimes takes 50ms].
Write the exact commands (tracefs or trace-cmd) to: trace function_graph
for [function] only, add relevant events, set buffer size, trigger on a
condition, and stop on first occurrence. Then explain how to read the
result.
```

<!-- contents -->

- **Oops, panics & crashes:** Decode a kernel oops *(free sample above)*; Map a crash address to source; Kernel panic at boot; Silent hang (no oops); Analyze a soft lockup / RCU stall; Analyze a vmcore with crash
- **Memory bugs:** Decode a KASAN report *(free sample above)*; Memory leak (kmemleak / slab growth); OOM killer analysis; Page allocation failures
- **Locking & concurrency:** Decode a lockdep splat *(free sample above)*; Real deadlock in the field; "Scheduling while atomic" / "sleeping function called"; Data race (KCSAN)
- **Tracing with ftrace:** Build an ftrace session for my problem *(free sample above)*; Interpret an ftrace function_graph trace; Dynamic probes (kprobes / uprobes); bpftrace one-liners for my question
- **Performance with perf:** CPU hotspot analysis; perf stat interpretation; Scheduling latency; Off-CPU / blocking analysis
- **Drivers & modules:** Module will not load; Probe deferral and ordering; Review driver code for kernel bugs
- **Debuggers & process:** Set up kgdb / gdb for my target; Bisect a kernel regression; Write up the bug for upstream / a team
