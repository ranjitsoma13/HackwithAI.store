---
title: What is cache coherence? The MESI protocol explained
slug: cpu-cache-coherence
topic: Computer hardware
level: Senior
description: CPU cache coherence explained - why multiple cores' caches must agree, the MESI states (Modified, Exclusive, Shared, Invalid) and transitions, snooping vs directory protocols, MOESI and MESIF variants, false sharing, coherence vs memory ordering, and coherence with devices (DMA, CXL).
answer: Each CPU core has private caches, so the same memory address can be cached in several places. Cache coherence guarantees that all cores see a single, up-to-date value for each address. The MESI protocol tracks each cache line as Modified (dirty, only copy), Exclusive (clean, only copy), Shared (clean, other copies may exist) or Invalid. Before a core writes, it must gain exclusive ownership, which invalidates other copies. Hardware does this automatically by snooping or with directories, but the traffic it generates - for example from false sharing - can hurt performance.
field_note:
---

## MESI states

| State | Dirty? | Other copies? | Can write without asking? |
|---|---|---|---|
| Modified | Yes | No | Yes |
| Exclusive | No | No | Yes (silently becomes M) |
| Shared | No | Maybe | No - must invalidate others first |
| Invalid | - | - | No |

## Typical transitions

- Core A reads a line nobody has → **E**.
- Core B reads it too → both **S**.
- Core A writes → sends invalidate; B goes **I**, A goes **M**.
- Core B reads again → A supplies the data (and writes back or shares), both end up **S** (or O in MOESI).

## Snooping vs directories

| | Snooping | Directory |
|---|---|---|
| How | Broadcast requests; all caches check | A directory tracks which caches hold each line |
| Scales to | Few cores | Many cores, multi-socket, chiplets |
| Used in | Small systems | Modern servers (often with snoop filters) |

Variants: **MOESI** (AMD) adds Owned to share dirty data without writing back; **MESIF** (Intel) adds Forward to pick one sharer to respond.

## False sharing

```c
struct { long a; long b; } counters;   // same 64-byte line
// thread 1 increments a, thread 2 increments b -> line ping-pongs between cores
```

Fix: pad or align per-thread data to separate cache lines (`alignas(64)`).

## Coherence vs memory ordering

Coherence is about one address. Memory ordering (consistency) is about the order in which writes to **different** addresses become visible; that is why memory barriers exist.

## Devices

DMA from devices may or may not be coherent with CPU caches depending on the platform; CXL.cache and NVLink-C2C extend coherence to accelerators.

## Common mistakes

- Thinking coherence makes multithreaded code correct without barriers or atomics.
- Ignoring false sharing in per-thread counters and queues.

## Follow-up questions

- [What are memory barriers?](/interview/memory-barriers-dma-wmb/)
- [How does NUMA work on multi-chiplet CPUs?](/interview/numa-on-multi-chiplet-cpus/)
- [What is branch prediction?](/interview/branch-prediction/)
