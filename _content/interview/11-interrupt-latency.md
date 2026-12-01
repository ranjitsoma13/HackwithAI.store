---
title: What contributes to interrupt latency, and how do you measure and reduce it?
slug: interrupt-latency
topic: Interrupts & concurrency
level: Mid
description: Interrupt latency in embedded systems and Linux - where the time goes, measuring with a GPIO and oscilloscope, cyclictest and the ftrace irqsoff tracer, and how to reduce it.
answer: Latency is the time from the device raising the interrupt to your handler running. The usual causes are code running with interrupts disabled, higher-priority interrupts, context saving, cache and flash wait states and, on Linux, IRQ thread scheduling. Measure it externally with a GPIO and a scope, then attack the longest interrupts-off sections first.
field_note:
---

## Where the time goes

From signal edge to the first useful instruction of your handler:

1. **Hardware path**: the pin synchronizer, the interrupt controller (NVIC, GIC, PLIC), and priority arbitration.
2. **Interrupts disabled**: critical sections in drivers or the RTOS kernel that mask interrupts. This is usually the **largest and most variable** part.
3. **Higher or equal priority handlers** already running.
4. **CPU entry cost**: finishing or abandoning the current instruction, stacking registers (around 12 cycles on Cortex-M with no wait states), and the vector fetch.
5. **Memory**: cache misses, flash wait states, and TLB misses on application processors.
6. **OS overhead**: generic IRQ dispatch and, for threaded handlers, the wakeup and scheduling of the IRQ thread.

Interviewers care about **worst case**, not average. A system that's 2 µs typical and 400 µs once an hour fails a real-time requirement.

## Measuring

**Bare metal / RTOS**: drive a test signal into the interrupt pin and toggle a spare GPIO as the first instruction of the handler. Put both on a scope or logic analyzer in persistence/histogram mode and leave it running under realistic load. The spread between the two edges is your latency distribution.

**Linux**:

```bash
# scheduling latency of an RT thread, the usual RT benchmark
sudo cyclictest --mlockall --smp --priority=80 --interval=200 --distance=0 -D 10m

# find the longest stretch with interrupts disabled
echo irqsoff | sudo tee /sys/kernel/tracing/current_tracer
echo 0 | sudo tee /sys/kernel/tracing/tracing_max_latency
sleep 60; sudo cat /sys/kernel/tracing/trace
```

The `irqsoff` tracer shows the exact call chain that held interrupts off the longest.

## Reducing it

- Shorten interrupts-disabled sections. Use finer-grained locks, or mask only the specific interrupt instead of all of them.
- Set priorities deliberately. On Cortex-M, use BASEPRI so critical interrupts are never masked by RTOS critical sections.
- Keep handlers short and defer work (see top half / bottom half).
- Put hot handlers and vector tables in TCM or RAM to avoid flash wait states.
- On Linux: PREEMPT_RT, IRQ affinity and `isolcpus`/`nohz_full` to keep a core quiet, RT priority for the IRQ thread, and avoiding deep CPU idle states (C-states add wakeup latency).

## Follow-up questions

- What is tail chaining on Cortex-M?
- What is the difference between interrupt latency and scheduling latency?
- How do power-saving idle states affect latency?
