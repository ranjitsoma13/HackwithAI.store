---
week: 3
title: PCIe DMA transfer - what's wrong?
topic: PCIe & DMA
description: Predict the Bug #3 - a Linux PCIe driver unmaps its DMA buffer too early. Find the race, see why it only fails under load, and get the fix.
A: Missing cache flush before DMA
B: DMA unmapped before transfer completes
C: Wrong DMA direction flag
D: Integer overflow on len
correct: B
verdict: Writing DMA_START only kicks off the transfer, but dma_unmap_single() runs immediately afterwards while the device may still be reading the buffer. Wait for the completion interrupt (or poll the status register) before unmapping.
---

```c
static int dma_transfer(struct device *dev, void *buf, size_t len)
{
    dma_addr_t dma_handle;

    dma_handle = dma_map_single(dev, buf, len, DMA_TO_DEVICE);
    if (dma_mapping_error(dev, dma_handle))
        return -ENOMEM;

    write_reg(DMA_ADDR_LOW,  dma_handle & 0xFFFFFFFF);
    write_reg(DMA_ADDR_HIGH, dma_handle >> 32);
    write_reg(DMA_LEN, len);
    write_reg(DMA_CTRL, DMA_START);

    /* transfer complete - unmap */
    dma_unmap_single(dev, dma_handle, len, DMA_TO_DEVICE);
    return 0;
}
```

<!-- answer -->

## What goes wrong

Writing `DMA_START` only **starts** the transfer. The function then calls `dma_unmap_single()` straight away, while the device may still be reading the buffer.

- **With an IOMMU**, the mapping disappears mid-transfer. You see IOMMU faults or PCIe AER errors in `dmesg`.
- **On non-coherent systems**, the CPU can reuse or overwrite the buffer while the DMA engine is still reading it, so the device sends corrupted data.

It works on your desk with small, fast transfers, and corrupts data under load.

## The fix

Wait for the hardware to finish before unmapping:

```c
    write_reg(DMA_CTRL, DMA_START);

    /* wait for the completion IRQ (or poll the status register) */
    if (!wait_for_completion_timeout(&priv->dma_done, msecs_to_jiffies(100))) {
        dmaengine_terminate_sync(chan);   /* or reset your engine */
        ret = -ETIMEDOUT;
    }
    dma_unmap_single(dev, dma_handle, len, DMA_TO_DEVICE);
    return ret;
```

## Why not the other options?

- **A.** `dma_map_single()` already does the cache maintenance needed for `DMA_TO_DEVICE`, so a manual flush isn't needed.
- **C.** `DMA_TO_DEVICE` is right: the device reads from memory.
- **D.** `len` is a `size_t`; a real driver should check it against the engine's maximum, but nothing overflows here.

Want the background? See [dma_map_single() vs dma_alloc_coherent()](/interview/dma-map-single-vs-dma-alloc-coherent/).
