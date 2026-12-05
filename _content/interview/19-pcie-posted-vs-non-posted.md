---
title: What is the difference between posted and non-posted PCIe transactions?
slug: pcie-posted-vs-non-posted
topic: PCIe & DMA
level: Mid
description: Posted vs non-posted PCIe requests - which TLPs need a completion, the PCIe ordering rules between writes, reads and completions, Relaxed Ordering, and why it matters to driver code.
answer: Posted requests (memory writes and messages) get no completion; the sender fires and forgets. Non-posted requests (memory reads, config and I/O reads and writes, AtomicOps) must get a completion back. PCIe ordering rules let posted writes pass non-posted requests, but reads and completions may not pass earlier posted writes, which is why a read flushes writes and an MSI arrives after the DMA data.
field_note:
---

## Which is which

| Posted (no completion) | Non-posted (needs a completion) |
|---|---|
| Memory write (MWr) | Memory read (MRd) |
| Messages (MSI is a memory write; INTx, PME and error messages are Msg TLPs) | Config read and **config write** |
| | I/O read and **I/O write** |
| | AtomicOps (FetchAdd, Swap, CAS) |

Config and I/O **writes** are non-posted, so software knows when they have taken effect. Memory writes are posted because they are by far the most common and must be fast.

## The ordering rules worth knowing

With default attributes, inside one traffic class:

1. **Posted writes stay in order** with each other.
2. **A read request may not pass a posted write.** Basis of the "read back to flush" pattern.
3. **A completion may not pass a posted write.** So when the CPU reads a status register, the data the device wrote by DMA before that completion is already in memory.
4. **A posted write may pass a non-posted request.** Required to avoid deadlock: writes must always make progress even if read buffers are full.

Rule 2 is why a driver does `writel()` then `readl()` when it needs the write to have landed. Rules 1 and 3 are why a device can DMA data and then send an **MSI** (also a posted write) with no extra handshake. The interrupt cannot overtake the data.

## Relaxed Ordering and ID-based Ordering

- **Relaxed Ordering (RO)** lets a write or completion pass earlier writes. Good for throughput, but the device must not set RO on the last write before an MSI or a "done" flag.
- **ID-based Ordering (IDO)** relaxes ordering only between traffic from different requesters.

Some root complexes have had RO bugs; Linux disables RO for those platforms with quirks.

## Why it matters for driver code

```c
/* Device DMA-writes a buffer, then a completion entry, then an MSI. */
irqreturn_t mydev_irq(int irq, void *p)
{
    struct cq_entry *e = &cq[head];

    if (!READ_ONCE(e->valid))   /* posted writes in order: data is there */
        return IRQ_NONE;
    dma_rmb();                  /* CPU-side ordering for reading the rest */
    process(e);
    ...
}
```

PCIe ordering makes the data reach memory in order. The CPU can still reorder its own loads, which is why `dma_rmb()` is needed on weakly ordered CPUs.

## Common mistakes

- Saying all writes are posted. **Config and I/O writes are not.**
- Thinking a read to device B flushes writes to device A. Ordering only holds along the same path.
- Thinking an MSI needs a read-back to "flush" DMA data. It doesn't, unless the device used Relaxed Ordering on the data.

## Follow-up questions

- [Why do drivers read back a register after writing it?](/interview/pcie-posted-writes-read-back/)
- [Why do posted writes need their own flow control credits?](/interview/pcie-flow-control-credits/)
- [What is the difference between MSI and MSI-X?](/interview/msi-vs-msix/)
