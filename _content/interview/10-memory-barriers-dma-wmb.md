---
title: Why do drivers need memory barriers like wmb() and dma_wmb()?
slug: memory-barriers-dma-wmb
topic: Interrupts & concurrency
level: Senior
description: Memory barriers in Linux drivers explained with a DMA descriptor ring example - dma_wmb vs wmb, writel vs writel_relaxed, dma_rmb, and smp_ barriers.
answer: Compilers and weakly ordered CPUs can reorder memory accesses, so a device might see a descriptor's ownership bit before the descriptor's contents. Barriers enforce order. Use dma_wmb()/dma_rmb() between accesses to coherent DMA memory, wmb() or a non-relaxed writel() before an MMIO doorbell, and smp_* barriers for CPU-to-CPU ordering.
field_note:
---

## The problem

A DMA descriptor ring is shared memory between the CPU and the device. Handing a descriptor to the hardware looks like this:

```c
desc->addr = cpu_to_le64(buf_dma);
desc->len  = cpu_to_le32(len);
desc->ctrl = cpu_to_le32(DESC_OWN);   /* device may now use it */
writel(tail, regs + TX_TAIL);         /* doorbell */
```

On ARM, RISC-V or PowerPC the CPU may make the `ctrl` write visible before `addr` and `len`. If the device is polling the ring, it sees `DESC_OWN`, reads a stale address and DMAs garbage. On x86 this rarely shows up, which is why these bugs survive until the driver runs on ARM.

## The fix

```c
desc->addr = cpu_to_le64(buf_dma);
desc->len  = cpu_to_le32(len);
dma_wmb();                            /* contents before ownership */
desc->ctrl = cpu_to_le32(DESC_OWN);
writel(tail, regs + TX_TAIL);         /* writel orders prior memory writes before the MMIO write */
```

And the receive side, where the device hands buffers back:

```c
if (!(le32_to_cpu(desc->ctrl) & DESC_OWN)) {   /* device finished */
        dma_rmb();                             /* read status first, then contents */
        len = le32_to_cpu(desc->len);
        ...
}
```

## Which barrier when

| Barrier | Orders | Typical use |
|---|---|---|
| `dma_wmb()` / `dma_rmb()` | CPU accesses to coherent DMA memory | Descriptor contents vs ownership bit |
| `wmb()` / `rmb()` / `mb()` | All memory and I/O accesses (heavier) | Normal memory vs `writel_relaxed()` doorbell |
| `writel()` | Implies a barrier **before** the MMIO write | Doorbells after filling descriptors |
| `writel_relaxed()` | No ordering against normal memory | Bulk register setup where order vs RAM doesn't matter |
| `smp_wmb()` / `smp_rmb()` / `smp_mb()` | CPU-to-CPU only; compile out on UP | Lockless data structures between CPUs |
| `barrier()` | Compiler only | Stopping compiler reordering, no CPU effect |

## Barriers come in pairs

A write barrier on the producer side only helps if the consumer uses a matching read barrier (or a dependency) on its side. Interviewers like candidates who say this unprompted.

## Common mistakes

- Using `writel_relaxed()` for the doorbell with no `wmb()` before it.
- Using `smp_wmb()` to order against a device. On a uniprocessor kernel it compiles to nothing.
- Sprinkling `mb()` everywhere "to be safe": it hides the real ordering requirement and costs performance.
- Thinking `volatile` is a barrier.

## Follow-up questions

- What do acquire and release semantics mean, and how do `smp_load_acquire()` / `smp_store_release()` help?
- Why doesn't x86 need most of these at the hardware level? (TSO memory model; stores are not reordered with other stores.)
- Where would you read more? (`Documentation/memory-barriers.txt` in the kernel tree.)
