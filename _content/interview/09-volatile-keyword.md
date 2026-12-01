---
title: What does volatile do in C, and what does it not do?
slug: volatile-keyword
topic: Interrupts & concurrency
level: Junior
description: The volatile keyword in embedded C explained - hardware registers and ISR flags, why volatile is not atomic or a memory barrier, and what the Linux kernel uses instead.
answer: volatile tells the compiler that every read and write of the object is observable, so it must not cache the value in a register, remove accesses or merge them. It does not make an access atomic, does not stop the CPU from reordering memory operations, and is not a substitute for a lock or a memory barrier.
field_note:
---

## The classic bug volatile fixes

```c
bool data_ready;                 /* set by an ISR */

void wait_for_data(void)
{
        while (!data_ready)      /* optimizer reads it once... */
                ;                /* ...and loops forever */
}
```

The compiler sees no write to `data_ready` inside the loop, so it may load it once and spin on a register. Declaring it `volatile bool data_ready;` forces a fresh load on every iteration.

The same applies to memory-mapped hardware registers on bare metal:

```c
#define UART_SR   (*(volatile uint32_t *)0x40011000u)
#define UART_DR   (*(volatile uint32_t *)0x40011004u)

while (!(UART_SR & TXE))
        ;
UART_DR = c;
```

Without `volatile`, polling loops get optimized away, and two writes to the same register get merged into one.

## What volatile does not do

**Not atomic.** `volatile uint32_t counter; counter++;` is still a load, an add and a store. An ISR between the load and store loses an increment. On an 8-bit MCU even reading a 16-bit volatile can be torn.

**Not a CPU barrier.** `volatile` constrains the compiler only. A weakly ordered CPU (ARM, RISC-V, PowerPC) can still reorder normal memory accesses, and on multi-core systems other cores may see writes in a different order. Volatile accesses are not ordered against non-volatile ones either.

**Not a lock.** Shared data structures need a critical section: disable interrupts, a mutex, or a spinlock.

## Correct patterns

```c
/* bare-metal, single core: flag + data handoff */
static volatile bool ready;
static uint16_t sample;

void ADC_IRQHandler(void) { sample = ADC->DR; ready = true; }

uint16_t get_sample(void)
{
        while (!ready) ;
        __disable_irq();          /* make the read and clear one step */
        uint16_t s = sample;
        ready = false;
        __enable_irq();
        return s;
}
```

In the **Linux kernel**, `volatile` is discouraged (see *volatile-considered-harmful*). Use `READ_ONCE()` / `WRITE_ONCE()` for lockless flags, `atomic_t` for counters, proper locks, and `readl()` / `writel()` for registers.

## Follow-up questions

- Can a variable be both `const` and `volatile`? (Yes: a read-only status register.)
- What about C11 `_Atomic` and `stdatomic.h`?
- Why can volatile hurt performance?
