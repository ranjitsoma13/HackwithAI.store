---
title: kmalloc vs vmalloc - what is the difference?
slug: kmalloc-vs-vmalloc
topic: Linux device drivers
level: Junior
description: kmalloc vs vmalloc in the Linux kernel - physically vs virtually contiguous memory, size limits, GFP flags, DMA, and when to use kvmalloc.
answer: kmalloc() returns physically contiguous memory from the slab allocator. It is fast, usable for DMA, and safe in atomic context with GFP_ATOMIC, but large requests can fail when memory is fragmented. vmalloc() returns memory that is only virtually contiguous. It can be large, but it may sleep, costs more TLB entries, and cannot be handed to a device directly.
field_note:
---

## Side by side

| | `kmalloc()` | `vmalloc()` |
|---|---|---|
| Physical layout | Contiguous | Scattered pages, stitched together in a virtual range |
| Size | Small to medium (large orders become unreliable as memory fragments) | Large allocations fine |
| Granularity | Bytes (slab caches) | Whole pages |
| Speed | Fast | Slower: page table setup, more TLB misses |
| Atomic context | Yes, with `GFP_ATOMIC` | No, may sleep |
| DMA | Yes (with `dma_map_single()`) | Not directly; needs page-by-page scatter-gather |

## Choosing

- **Default to `kmalloc()` / `kzalloc()`** for driver structures and small buffers.
- **Use `vmalloc()`** for big buffers that only the CPU touches: firmware images being parsed, large lookup tables, module code.
- **Use `kvmalloc()`** when the size varies and might be large. It tries `kmalloc()` first and falls back to `vmalloc()`. Free it with `kvfree()`.
- **Use the DMA API** (`dma_alloc_coherent()`, or `kmalloc` plus mapping) for anything a device reads or writes.

## GFP flags matter as much as the function

```c
p = kmalloc(sizeof(*p), GFP_KERNEL);   /* may sleep: process context only */
q = kmalloc(64, GFP_ATOMIC);           /* never sleeps: IRQ handler, spinlock held */
buf = kvmalloc(size, GFP_KERNEL);
...
kvfree(buf);
```

`GFP_ATOMIC` can't wait for reclaim, so it fails more often under memory pressure. Always handle `NULL`.

## Common mistakes

- `kmalloc(GFP_KERNEL)` while holding a spinlock or inside an interrupt handler.
- Passing `vmalloc()` memory to `dma_map_single()`.
- Freeing with the wrong function (`kfree()` on `vmalloc()` memory).
- Allocating multi-megabyte buffers with `kmalloc()` at runtime and being surprised when it fails after hours of uptime. Fragmentation makes large contiguous blocks rare; allocate early or use CMA for large DMA buffers.

## Follow-up questions

- What is the slab allocator and why does it exist?
- What is CMA and when would you reserve memory for it?
- Why can't `vmalloc()` be called from an interrupt handler?
