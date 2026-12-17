---
week: 6
title: Cortex-M7 UART DMA - why do unrelated variables get corrupted?
topic: Memory & caches
date: 2026-12-18
description: Predict the Bug #6 - a Cortex-M7 UART DMA buffer works on the bench, but in the field other variables lose writes. Find the D-cache bug and the fix.
A: SCB_CleanInvalidateDCache_by_Addr() needs a __DSB() after it, or the DMA can start before the cache write-back has finished
B: frame_ready is shared with an interrupt handler, so the main loop must disable interrupts while it clears the flag
C: The invalidate in the interrupt handler is redundant, because uart_rx_arm() already invalidated the buffer before the transfer started
D: rx_frame is not aligned to or padded out to 32-byte cache lines, so the invalidate also throws away CPU writes to variables that share its first and last line
correct: D
verdict: Cache maintenance works on whole 32-byte lines. rx_frame is 100 bytes with no alignment, so its first and last lines also hold other variables, and invalidating them after the DMA discards any CPU writes made to those variables during the transfer. Align the buffer to 32 bytes and round its size up to a multiple of 32.
---

```c
#include <stdbool.h>
#include <stdint.h>
#include "board.h"   /* CMSIS core_cm7.h, DMA and UART registers */

/* Cortex-M7, D-cache enabled, .bss in write-back cacheable SRAM */
#define FRAME_LEN 100

static uint8_t rx_frame[FRAME_LEN];
static volatile bool frame_ready;

/* main loop: if (frame_ready) { frame_ready = false; parse(rx_frame); uart_rx_arm(); } */

void uart_rx_arm(void)
{
    SCB_CleanInvalidateDCache_by_Addr(rx_frame, FRAME_LEN);
    DMA_CH2->SRC   = (uint32_t)&UART1->RXDR;
    DMA_CH2->DST   = (uint32_t)rx_frame;
    DMA_CH2->COUNT = FRAME_LEN;
    DMA_CH2->CTRL  = DMA_CTRL_EN | DMA_CTRL_TCIE;
}

void DMA_CH2_IRQHandler(void)
{
    DMA_CH2->IFCR = DMA_IFCR_TCIF;
    SCB_InvalidateDCache_by_Addr(rx_frame, FRAME_LEN);
    frame_ready = true;
}
```

<!-- answer -->

## What goes wrong

The Cortex-M7 data cache works in **32-byte lines**. Clean and invalidate can't touch part of a line: `SCB_InvalidateDCache_by_Addr(addr, size)` invalidates every line that overlaps `addr .. addr + size - 1`, whole.

`rx_frame` is a 100-byte `uint8_t` array, so the compiler only guarantees 1-byte alignment. Wherever the linker puts it, the buffer covers 4 or 5 lines, and the first and last of them usually also hold other variables: whatever `.bss` data sits just before and just after it. (Even a 32-byte-aligned start wouldn't save it: 100 is not a multiple of 32, so the last line is always shared.)

Now follow one frame:

1. `uart_rx_arm()` cleans and invalidates the buffer's lines. That part is fine: dirty neighbours are written back first, so nothing is lost here.
2. The DMA is armed and waits for UART bytes. That can take milliseconds, or seconds if the line is quiet.
3. Meanwhile the main loop or another interrupt writes a variable that shares the buffer's last line, say an error counter or a state variable. The cache loads that line from SRAM and the write makes it **dirty**. The new value exists only in the cache.
4. The frame completes. `DMA_CH2_IRQHandler()` invalidates the buffer's lines, including the shared one. The dirty line is thrown away, not written back.
5. The next read of that variable comes from SRAM and sees the old value. The write in step 3 is gone.

The reverse can also happen: if the dirty shared line is evicted while the DMA is still running, the write-back can put the cache's stale copy of the buffer's edge bytes over the data the DMA just wrote, and the first or last few bytes of the frame come out wrong.

Why it passes bench testing: the victim is whatever the linker happens to place next to the buffer, and it only loses a write if that write lands between arm and completion. Add a debug variable, change optimisation level or rebuild with a different toolchain and the victim moves or disappears. In the field you get a counter that occasionally goes backwards, a state machine that forgets a transition, or a flag that "un-sets" itself, in code that has nothing to do with the UART.

## The fix

Give the buffer its own cache lines: align the start to 32 bytes and round the size up to a whole number of lines. The DMA count stays at `FRAME_LEN`.

```c
#define DCACHE_LINE  32
#define FRAME_LEN    100
#define RX_BUF_LEN   ((FRAME_LEN + DCACHE_LINE - 1) & ~(DCACHE_LINE - 1))   /* 128 */

static uint8_t rx_frame[RX_BUF_LEN] __attribute__((aligned(DCACHE_LINE)));

void uart_rx_arm(void)
{
    SCB_CleanInvalidateDCache_by_Addr(rx_frame, RX_BUF_LEN);
    DMA_CH2->SRC   = (uint32_t)&UART1->RXDR;
    DMA_CH2->DST   = (uint32_t)rx_frame;
    DMA_CH2->COUNT = FRAME_LEN;
    DMA_CH2->CTRL  = DMA_CTRL_EN | DMA_CTRL_TCIE;
}

void DMA_CH2_IRQHandler(void)
{
    DMA_CH2->IFCR = DMA_IFCR_TCIF;
    SCB_InvalidateDCache_by_Addr(rx_frame, RX_BUF_LEN);
    frame_ready = true;
}
```

Now no other variable can live in the buffer's lines, so invalidating them can only discard bytes the DMA owns. The CMSIS documentation for the `_by_Addr` functions says the same thing: the address should be aligned to the cache line size and the size should be a multiple of it.

The other common fix is to put all DMA buffers in a dedicated section that the MPU marks as non-cacheable (or in a TCM or SRAM bank the DMA can reach and the cache doesn't cover). Then no cache maintenance is needed at all, at the cost of slower CPU access to those buffers.

Linux deals with the same problem: on non-coherent platforms `kmalloc()` returns buffers aligned to `ARCH_DMA_MINALIGN`, so a buffer you map for DMA doesn't share a cache line with another allocation.

## How you'd catch it before shipping

- Check the alignment at build time or at startup: `_Static_assert(sizeof(rx_frame) % 32 == 0, "...")` for the size, and an assert that `((uintptr_t)rx_frame & 31) == 0` at boot. Grep for every `_by_Addr` call and check each buffer the same way.
- Look at the map file. If a DMA buffer sits in the general `.bss` next to other variables and isn't 32-byte aligned, it's a bug waiting for the right link order.
- To reproduce on purpose, put a canary `uint32_t` right after the buffer in a struct, write it in a tight loop in `main` while frames arrive, and check that it never goes backwards.

## Why not the other options?

- **A.** The CMSIS cache functions already end with `__DSB()` and `__ISB()`, so the write-back has completed before the next instruction, the write to the DMA registers, executes.
- **B.** `frame_ready` is a single byte, and a byte store is atomic. The two sides also never write it at the same time: the interrupt handler only sets it when a frame completes, and the main loop only clears it before re-arming the DMA.
- **C.** The second invalidate is needed. Between arm and completion, the core can bring a buffer line back into the cache, for example through a speculative read or an access to something else in the same line. That copy holds old data, and without the invalidate after the transfer the CPU would read it instead of what the DMA wrote.

More on this: [What is the difference between dma_map_single() and dma_alloc_coherent()?](/interview/dma-map-single-vs-dma-alloc-coherent/)
