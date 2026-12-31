---
title: How does PCIe DMA work, end to end?
slug: how-pcie-dma-works
topic: PCIe & DMA
level: Mid
description: PCIe bus-master DMA step by step - descriptor rings, doorbells, the device's memory read and write TLPs, completion write-back, MSI-X ordering, and what the Linux driver must do at each step.
answer: The driver puts buffer addresses into a descriptor ring in host memory and writes a doorbell register in the device's BAR. The device then masters the bus itself - it reads the descriptors and data with memory read TLPs, writes results with memory write TLPs, writes a completion status, and finally sends an MSI-X. PCIe ordering guarantees the data writes reach memory before the MSI, so the driver can trust the status when the interrupt arrives.
field_note:
---

## The sequence

```
 Driver (CPU)                      Device
 1. dma_map_single(buf)  ->  bus address (IOVA)
 2. write descriptor {addr, len} into ring in host RAM
 3. dma_wmb(); writel(tail, BAR0 + DOORBELL)   ── MWr ──>
                                   4. MRd descriptor   <── completions
                                   5. MRd buf (TX) or MWr buf (RX)
                                   6. MWr status / write-back into ring
 8. IRQ: read status,       <── 7. MWr to MSI-X address (the interrupt)
    dma_unmap_single(), process
```

Every step after the doorbell is the **device** acting as bus master. The CPU is not copying anything.

## What each direction costs

- **Device writes to host memory** (RX data, status write-back, MSI-X) are **posted**: fire and forget, so they stream at close to link speed.
- **Device reads from host memory** (descriptors, TX data) are **non-posted**: each read needs completions back. Throughput depends on how many reads the device keeps in flight (tags) and the round-trip latency. This is why good devices prefetch descriptors in batches.

## Why the MSI-X can be trusted

An MSI-X is just a memory write. PCIe ordering rules say a posted write cannot pass an earlier posted write in the same direction, so the data and status writes reach the root complex **before** the interrupt write. When the handler runs, the data is in memory. (Relaxed Ordering on the data writes weakens this, which is why the MSI itself is never sent with Relaxed Ordering.)

## What the driver must get right

```c
pci_set_master(pdev);                                   /* allow bus mastering */
dma_set_mask_and_coherent(&pdev->dev, DMA_BIT_MASK(64));
ring = dma_alloc_coherent(&pdev->dev, size, &ring_dma, GFP_KERNEL);
writeq(ring_dma, regs + RING_BASE);                     /* device learns the ring */

/* per buffer */
dma = dma_map_single(&pdev->dev, buf, len, DMA_TO_DEVICE);
if (dma_mapping_error(&pdev->dev, dma))
        return -ENOMEM;
desc->addr = cpu_to_le64(dma);
desc->len  = cpu_to_le32(len);
dma_wmb();                                              /* descriptor before doorbell */
writel(tail, regs + DOORBELL);
```

On completion, check the status field, use `dma_rmb()` before reading the rest of the descriptor, then `dma_unmap_single()`.

## Common mistakes

- Forgetting `pci_set_master()`: the device's DMA requests are blocked and nothing happens.
- Giving the device `virt_to_phys()` addresses. With an IOMMU the device needs the IOVA from the DMA API.
- No `dma_wmb()` between filling a descriptor and ringing the doorbell, so the device can fetch a half-written descriptor.
- Not setting a DMA mask on a 32-bit device, then corrupting memory above 4 GB.

## Follow-up questions

- [dma_map_single() vs dma_alloc_coherent(): when do you use which?](/interview/dma-map-single-vs-dma-alloc-coherent/)
- [Why do drivers need memory barriers like wmb() and dma_wmb()?](/interview/memory-barriers-dma-wmb/)
- [Which PCIe transactions are posted, and what are the ordering rules?](/interview/pcie-posted-vs-non-posted/)
- [Why use MSI-X instead of MSI?](/interview/msi-vs-msix/)
