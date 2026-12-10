---
week: 5
title: I2C bus timeout - why does recovery sometimes hang?
topic: Embedded C
date: 2026-12-11
description: Predict the Bug #5 - a Cortex-M I2C driver polls with a 16-bit timer timeout that never fires after the counter wraps. Find the integer promotion bug and the fix.
A: The status register read needs a __DSB() barrier, or the loop can keep seeing a stale value
B: Reading the 16-bit counter can tear unless interrupts are disabled around it
C: The subtraction is done in int, so after the counter wraps the elapsed time goes negative and the timeout never fires
D: A uint16_t timeout_us silently truncates any timeout longer than 65 ms
correct: C
verdict: Both uint16_t values are promoted to a 32-bit int before the subtraction, so when the counter wraps during the wait, timer_us() - start is negative and never reaches timeout_us. If the bus is stuck at that moment, the function spins forever. Cast the difference back to uint16_t.
---

```c
#include <stdbool.h>
#include <stdint.h>

/* 16-bit free-running hardware timer, 1 tick = 1 us, wraps every 65.536 ms */
static inline uint16_t timer_us(void)
{
    return (uint16_t)TIMER->COUNT;
}

/* Poll an I2C status flag. Returns false on timeout so the caller can
 * reset the peripheral and clock out a stuck slave. */
bool i2c_wait_flag(volatile uint32_t *sr, uint32_t flag, uint16_t timeout_us)
{
    uint16_t start = timer_us();

    while (!(*sr & flag)) {
        if (timer_us() - start >= timeout_us)
            return false;
    }
    return true;
}
```

<!-- answer -->

## What goes wrong

On a Cortex-M (or any target where `int` is 32 bits), C promotes both `uint16_t` operands to `int` before subtracting. So `timer_us() - start` is a signed 32-bit result, not a 16-bit one, and `timeout_us` is promoted to `int` too.

As long as the counter doesn't wrap during the wait, the difference is a small positive number and everything works. Now take `start = 65000` and `timeout_us = 1000`:

1. While the counter runs from 65000 to 65535, the difference is 0..535. No timeout yet.
2. The counter wraps to 0. The difference is now `0 - 65000 = -65000`, which is less than 1000.
3. It stays negative until the counter climbs back to 65000, then the cycle repeats. The difference never gets past 535.

If the flag arrives, the loop exits normally, so the normal path never shows the bug. It only bites when the bus is actually stuck (a slave holding SDA low after a brown-out or a glitch) **and** the wait started within `timeout_us` of the wrap. With a 1 ms timeout that is about 1.5% of stuck-bus events. Your bench test of the recovery path passes almost every time. In the field, the board that should have reset the I2C peripheral and carried on hangs until the watchdog fires (if there is one).

The same code is correct on 16-bit MCUs such as MSP430 or AVR. There `int` is 16 bits and cannot hold every `uint16_t` value, so the operands are promoted to `unsigned int` and the subtraction wraps modulo 65536 as intended. Code ported from a 16-bit part to a 32-bit one is a common way to pick up this bug.

## The fix

Convert the difference back to the counter's width, so it wraps the way the counter does:

```c
    while (!(*sr & flag)) {
        if ((uint16_t)(timer_us() - start) >= timeout_us)
            return false;
    }
```

Converting a negative `int` to `uint16_t` is well defined (it is reduced modulo 65536), so `(uint16_t)(5 - 65000)` is 541, the real elapsed time. This is correct as long as the timeout is shorter than one counter period and the loop gets to check at least once per period. If it can be preempted for longer than 65 ms, use a 32-bit timer instead.

A small helper keeps the cast in one place:

```c
static inline uint16_t elapsed_us(uint16_t start)
{
    return (uint16_t)(timer_us() - start);
}
```

## How you'd catch it before shipping

- Unit test the elapsed-time logic on your host with values that straddle the wrap, e.g. `start = 0xFFF0`, `now = 0x0010`. A desktop compiler has a 32-bit `int` too, so it reproduces the bug.
- On the target, write the timer counter to a value just below `0xFFFF` before running the stuck-bus test (most MCU timers let you write the count register). That turns a 1.5% failure into 100%.

## Why not the other options?

- **A.** `sr` points to `volatile`, so every loop iteration does a real load from the register. Device memory on Cortex-M isn't cached, so polling a status bit doesn't need a barrier.
- **B.** A 32-bit CPU reads the counter register with a single load, so it can't tear. The counter is updated by hardware, not by an interrupt handler, so there is nothing to protect.
- **D.** True, the largest timeout is 65535 µs, but that's a limit of the API, set by the 16-bit counter anyway. It doesn't explain a hang.

More on this: [What will this C code print? Integer promotion and signed/unsigned pitfalls](/interview/integer-promotion-pitfalls/).
