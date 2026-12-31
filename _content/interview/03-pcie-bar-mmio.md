---
title: What is a PCIe BAR and how does a Linux driver access it?
slug: pcie-bar-mmio
topic: PCIe & DMA
level: Junior
description: PCIe Base Address Registers explained - how BAR sizing works, memory vs I/O and prefetchable BARs, and how a Linux driver maps and accesses BAR registers safely.
answer: A Base Address Register in config space describes a window of device registers or memory. Firmware or the OS assigns it a bus address, and the driver maps it with pci_iomap() or pcim_iomap_regions() and accesses it only through readl()/writel()-style accessors.
field_note:
---

## What a BAR is

Every PCIe function has up to six **Base Address Registers** in its configuration space header. Each BAR describes one address window the device responds to: control registers, a mailbox, on-board memory.

The device decides the **size and type**; the system decides the **address**.

## How sizing works

Enumeration software (BIOS, UEFI, or the kernel) sizes each BAR like this:

1. Write all 1s to the BAR.
2. Read it back. The device hardwires the low address bits to 0, so the read-back value reveals the size.
3. Assign an address aligned to that size and write it into the BAR.

Example: reading back `0xFFFF0000` on a 32-bit memory BAR (after masking the low flag bits) means a 64 KB window.

The low bits also describe the BAR:

- **Bit 0**: memory space (0) or I/O space (1). I/O BARs are legacy; most modern devices only use memory BARs.
- **Bits 2:1**: 32-bit or 64-bit. A 64-bit BAR uses two consecutive BAR slots.
- **Bit 3**: prefetchable. Reads have no side effects, so the CPU or bridges may merge and prefetch. Fine for memory, **never** for registers where a read clears a status bit.

## Accessing a BAR in a Linux driver

```c
static int mydev_probe(struct pci_dev *pdev, const struct pci_device_id *id)
{
        void __iomem *regs;
        int ret;

        ret = pcim_enable_device(pdev);
        if (ret)
                return ret;

        ret = pcim_iomap_regions(pdev, BIT(0), "mydev");  /* map BAR0 */
        if (ret)
                return ret;
        regs = pcim_iomap_table(pdev)[0];

        pci_set_master(pdev);                  /* allow the device to DMA */
        dev_info(&pdev->dev, "id=%08x\n", readl(regs + REG_ID));
        return 0;
}
```

Key points to mention:

- `pci_resource_start()` / `pci_resource_len()` give the assigned bus address and size.
- The returned pointer is `void __iomem *`. **Never dereference it directly.** Use `readl()`, `writel()`, `ioread32()`. They handle endianness (PCI is little-endian), add the right barriers, and keep the compiler from merging or reordering accesses.
- The managed (`pcim_*`) versions undo the mapping automatically on probe failure or remove.

## Common mistakes

- Dereferencing the `__iomem` pointer like normal memory (sparse will warn).
- Using `ioremap_wc()` (write-combining) on a register BAR. Write combining belongs on frame buffers or bulk memory, not registers.
- Forgetting `pci_set_master()`, then wondering why DMA never happens.
- Assuming BAR0 is always the registers. Read the datasheet; some devices put registers in BAR2 or BAR4.

## Follow-up questions

- Why must the BAR address be aligned to its size?
- What is the difference between the BAR's bus address and the CPU physical address? (They differ on some SoCs with address translation in the host bridge.)
- What does Resizable BAR do, and why do GPUs care?
- [What else is in PCIe configuration space?](/interview/pcie-config-space/)
- [How does enumeration assign BAR addresses and bridge windows?](/interview/pcie-topology-enumeration/)
- [Walk me through the probe function of a Linux PCIe driver.](/interview/pcie-linux-driver-probe/)
