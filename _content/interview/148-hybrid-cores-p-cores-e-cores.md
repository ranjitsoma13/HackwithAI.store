---
title: What are P-cores and E-cores? Hybrid CPU architecture explained
slug: hybrid-cores-p-cores-e-cores
topic: Computer hardware
level: Mid
description: Hybrid CPU designs explained - performance cores and efficiency cores in Intel Core Ultra, Arm big.LITTLE and Apple silicon, AMD's Zen 5c compact cores, why mix core types, how the OS scheduler and Intel Thread Director place work, low-power island cores, and implications for benchmarks and real-time software.
answer: Hybrid CPUs combine large, fast performance cores (P-cores) with smaller, more power-efficient cores (E-cores) on one chip. P-cores handle demanding single-threaded and latency-sensitive work; E-cores run background tasks and add multi-threaded throughput using less area and power. The operating system decides where each thread runs, helped by hardware feedback such as Intel Thread Director. Arm phones pioneered this as big.LITTLE, Apple silicon and Intel Core Ultra use it, and AMD offers compact Zen "c" cores with the same instruction set but smaller caches and lower clocks.
field_note:
---

## Who does what

| Vendor | Big cores | Small cores | Notes |
|---|---|---|---|
| Intel (Core 12th gen onward, Core Ultra) | P-cores | E-cores, plus low-power E-cores on some designs | Thread Director gives scheduler hints |
| Apple silicon | Performance cores | Efficiency cores | Tight OS integration |
| Arm phones/PCs | Cortex-X / big cores | Little cores | big.LITTLE / DynamIQ |
| AMD | Zen 5 | Zen 5c (same ISA, compact) | Same features, smaller area, lower clocks |

## Why mix cores

- Most time is spent on light tasks; small cores do them at a fraction of the power.
- For multithreaded throughput, several small cores fit in the area of one big core and deliver more total work per watt.
- Big cores keep single-thread responsiveness high.

## Scheduling

- The OS scheduler (Windows, Linux, macOS) uses core capability information and runtime hints to place threads.
- Foreground, latency-sensitive threads go to P-cores; background and low-priority work to E-cores.
- Misplacement causes stutter or slow builds; older OS versions handled hybrid CPUs poorly.

## Practical implications

- **Benchmarks**: single-thread scores depend on P-cores; multithreaded scores include E-cores.
- **Real-time and HPC**: pin critical threads to P-cores (CPU affinity) for consistent latency.
- **Virtualisation**: mixing core types complicates VM sizing.
- **Instruction sets**: Intel disabled AVX-512 on hybrid client chips because E-cores lacked it.

## Common mistakes

- Counting cores without asking which kind.
- Assuming threads always land on P-cores.

## Follow-up questions

- [Intel Core Ultra vs AMD Ryzen](/interview/intel-core-ultra-vs-amd-ryzen/)
- [What is AMD 3D V-Cache?](/interview/amd-3d-vcache/)
- [How does a CPU work?](/interview/how-a-cpu-works/)
