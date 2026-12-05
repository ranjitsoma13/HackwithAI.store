---
title: Why do drivers read back a register right after writing it?
slug: pcie-posted-writes-read-back
topic: PCIe & DMA
level: Mid
description: PCIe posted writes explained - why writel() can return before the device sees the write, how a read-back flushes it, and when drivers really need one.
answer: PCIe memory writes are posted, so writel() returns before the write reaches the device and may sit in a bridge buffer. A read from the same device cannot pass earlier posted writes, so reading any register back guarantees the write has landed before the CPU moves on.
field_note:
---

## Posted vs non-posted

PCIe memory writes are **posted transactions**: the requester sends the TLP and does not wait for a completion. The CPU's `writel()` retires as soon as the write leaves the core. It can then sit in the root complex, a switch, or a bridge buffer for some time.

Reads are **non-posted**: the CPU stalls until the completion comes back. PCIe ordering rules say a read request may not pass a posted write travelling in the same direction. So when the read completes, every earlier write to that device has already arrived.

## When the read-back matters

```c
/* 1. Disable device interrupts, then free the handler's resources */
writel(0, regs + IRQ_ENABLE);
readl(regs + IRQ_ENABLE);       /* flush: interrupts really are off now */
free_irq(irq, priv);

/* 2. Reset with a required hold time */
writel(CTRL_RESET, regs + CTRL);
readl(regs + CTRL);             /* write has reached the device...       */
udelay(10);                     /* ...so the delay actually measures 10us */
writel(0, regs + CTRL);
```

Without the read-back:

- The interrupt-disable write could still be in flight when you tear down the handler, so an interrupt arrives for a handler that no longer exists.
- The delay could start before the reset write lands, so the reset pulse is shorter than the datasheet requires.

Other cases: clearing an interrupt status bit before returning from the handler (otherwise a level interrupt can fire again spuriously), and before measuring time between two register writes.

## Read back the same device, not just any address

The ordering guarantee is along the path to that device. Reading another device's register does not flush writes queued for yours. Reading a harmless register on the **same** device is enough; many drivers read an ID or status register.

## What a read-back does not solve

- It does not order writes to **normal memory** (DMA descriptors) against the MMIO write. That is the job of `writel()`'s built-in barrier, or `dma_wmb()` when you use `writel_relaxed()`.
- It is not free. An MMIO read costs a full round trip, often around a microsecond on PCIe. Don't put one after every write in a hot path; use it where correctness depends on the write having arrived.
- Reading a register that has read side effects (clear-on-read status) can lose events.

## Follow-up questions

- [What are the PCIe transaction ordering rules for posted writes, reads and completions?](/interview/pcie-posted-vs-non-posted/)
- What does the Relaxed Ordering attribute change?
- How does this relate to `wmb()` and `mmiowb()`-style concerns on weakly ordered CPUs?
