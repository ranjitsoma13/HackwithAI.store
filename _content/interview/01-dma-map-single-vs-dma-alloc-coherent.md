---
title: What is the difference between dma_map_single() and dma_alloc_coherent()?
slug: dma-map-single-vs-dma-alloc-coherent
topic: PCIe & DMA
level: Mid
description: Streaming vs coherent DMA in Linux explained - when to use dma_map_single() or dma_alloc_coherent(), buffer ownership, cache sync and common driver bugs.
answer: dma_alloc_coherent() allocates a long-lived buffer that the CPU and device can both access at any time without explicit syncs. dma_map_single() maps an existing buffer for one transfer in one direction, and ownership passes to the device until you unmap or sync it.
field_note:
---

## The two DMA models

Linux gives drivers two ways to share memory with a device, and interviewers want to hear that you know **why** both exist.

| | `dma_alloc_coherent()` | `dma_map_single()` |
|---|---|---|
| Kind | Coherent (consistent) | Streaming |
| Who allocates | The DMA API allocates the memory for you | You pass in memory you already have (e.g. `kmalloc`) |
| Lifetime | Usually the whole driver lifetime | One transfer (map, DMA, unmap) |
| CPU access | Any time, no sync calls | Only while the CPU owns it |
| Typical use | Descriptor rings, mailboxes, status blocks | Packet payloads, block I/O data |
| Cost | On non-coherent SoCs the CPU mapping is often uncached, so CPU access is slow | Cache maintenance on map/unmap, then fast cached access |

## Coherent buffers

```c
ring = dma_alloc_coherent(dev, size, &ring_dma, GFP_KERNEL);
if (!ring)
        return -ENOMEM;
writel(lower_32_bits(ring_dma), base + RING_BASE_LO);
writel(upper_32_bits(ring_dma), base + RING_BASE_HI);
```

The device and CPU see the same data without flushes. On a non-coherent ARM SoC that is usually achieved by mapping the buffer uncached, which is why you keep coherent buffers small and use them for control structures, not bulk data.

Coherent does **not** mean ordered: you still need `dma_wmb()` / `dma_rmb()` when the order of writes matters, for example writing a descriptor before flipping its ownership bit.

## Streaming mappings

```c
dma = dma_map_single(dev, buf, len, DMA_TO_DEVICE);
if (dma_mapping_error(dev, dma))
        return -ENOMEM;
/* buffer now belongs to the device: CPU must not touch it */
start_dma(dma, len);
wait_for_completion(&done);
dma_unmap_single(dev, dma, len, DMA_TO_DEVICE);
/* buffer belongs to the CPU again */
```

Mapping performs whatever the platform needs: cache clean for `DMA_TO_DEVICE`, cache invalidate for `DMA_FROM_DEVICE`, IOMMU page table setup, or copying through a swiotlb bounce buffer if the device cannot address the memory. If the CPU needs to peek at a buffer while keeping it mapped, use `dma_sync_single_for_cpu()` and hand it back with `dma_sync_single_for_device()`.

## Common mistakes interviewers look for

- **Not calling `dma_mapping_error()`.** Mapping can fail (IOMMU space exhausted, bounce buffer full).
- **Touching the buffer while the device owns it.** Works on x86 (cache-coherent), corrupts data on many ARM boards.
- **Mapping stack or `vmalloc()` memory.** `dma_map_single()` needs memory from the linear mapping. Stack buffers break with `CONFIG_VMAP_STACK`.
- **Unmapping before the transfer finishes.** The device keeps reading through a mapping that no longer exists. This was the bug in the Predict-the-Bug challenge week #3.
- **Forgetting `dma_set_mask_and_coherent()`** for devices that can address more (or less) than 32 bits.
- **Wrong direction.** `DMA_TO_DEVICE` vs `DMA_FROM_DEVICE` decides which cache operation runs; get it wrong and you read stale data.

## Follow-up questions

- What happens on a system with an IOMMU vs without one?
- What is swiotlb and when does it kick in?
- How would you map a scatter-gather list? (`dma_map_sg()`, and why the returned count can be smaller than the input count.)
- Why might `dma_alloc_coherent()` memory be slow for the CPU to read?
- [How does CXL make device access to host memory coherent?](/interview/cxl-vs-pcie/)
- [How does PCIe DMA work end to end?](/interview/how-pcie-dma-works/)
