---
title: What is the difference between INTx, MSI and MSI-X?
slug: msi-vs-msix
topic: PCIe & DMA
level: Mid
description: PCIe interrupts compared - legacy INTx messages, MSI with up to 32 vectors, MSI-X with up to 2048 vectors and a table in a BAR, per-vector masking, CPU affinity, and the Linux pci_alloc_irq_vectors API.
answer: INTx emulates the old shared, level-triggered interrupt lines with Assert/Deassert messages. MSI and MSI-X are memory writes to an address the OS programs, so they are edge-like, unshared and ordered after the device's DMA writes. MSI allows up to 32 vectors with one address and consecutive data values; MSI-X allows up to 2048 vectors, each with its own address, data and mask bit, kept in a table inside a BAR.
field_note:
---

## Side by side

| | INTx | MSI | MSI-X |
|---|---|---|---|
| Mechanism | Assert/Deassert **Msg** TLPs | Memory write | Memory write |
| Vectors | 1 (INTA-D) | 1-32, power of two | 1-2048 |
| Shared | Often | No | No |
| Address/data | - | One address, data low bits vary per vector | Per-vector address and data |
| Masking | Interrupt Disable bit | Optional per-vector mask bits | Per-vector mask, always |
| Where configured | Config header | MSI capability in config space | Table + Pending Bit Array **in a BAR** |
| Per-vector CPU affinity | No | Limited (one address) | Yes |

## Why MSI is better than INTx

- **No sharing**, so no need to read a status register to find out "was it me?"
- **Ordering**: an MSI is a posted memory write, so it can't pass the device's earlier DMA writes. When the handler runs, the data is already in memory. With INTx (a message on a different path) the driver traditionally had to read a register to flush DMA.
- **Multiple vectors**: one per queue, so each queue's interrupt goes to the CPU that processes it. This is how NVMe and multi-queue NICs scale.

## MSI-X details

- The **MSI-X table** sits in a BAR at an offset given by the capability. Each 16-byte entry holds Message Address (64-bit), Message Data and Vector Control (mask bit).
- The **PBA** (Pending Bit Array) records interrupts that fired while masked.
- Because entries are independent, the OS can point each vector at a different CPU through the interrupt controller (or IOMMU interrupt remapping).

## Linux driver code

```c
int nvec = pci_alloc_irq_vectors(pdev, 1, nr_queues + 1,
                                 PCI_IRQ_MSIX | PCI_IRQ_MSI | PCI_IRQ_INTX);
if (nvec < 0)
    return nvec;

for (i = 0; i < nvec; i++) {
    ret = request_irq(pci_irq_vector(pdev, i), mydev_queue_irq,
                      0, "mydev", &priv->q[i]);
    ...
}
/* teardown: free_irq() each, then pci_free_irq_vectors(pdev) */
```

- The flags list fallbacks in order of preference; you may get fewer vectors than asked.
- Add `PCI_IRQ_AFFINITY` to have the kernel spread vectors across CPUs automatically.
- Always use `pci_irq_vector()`; never assume `pdev->irq + i`.

## Common mistakes

- Asking for exactly N MSI vectors when N isn't a power of two. MSI rounds; MSI-X doesn't care.
- Forgetting `pci_set_master()`. MSIs are memory writes, so without Bus Master Enable the device can't send them.
- Returning `IRQ_NONE` for an MSI because a status register looks clear. With MSI the interrupt is already proof the device sent it.

## Follow-up questions

- [Posted vs non-posted ordering rules](/interview/pcie-posted-vs-non-posted/)
- [Edge vs level-triggered interrupts](/interview/edge-vs-level-interrupts/)
- [Top half vs bottom half](/interview/top-half-bottom-half/)
