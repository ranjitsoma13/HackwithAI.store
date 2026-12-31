---
title: Walk me through the probe function of a Linux PCIe driver.
slug: pcie-linux-driver-probe
topic: PCIe & DMA
level: Mid
description: Writing a Linux PCI driver step by step - the pci_device_id table, probe order (enable, request regions, iomap, bus master, DMA mask, IRQ vectors), error unwinding, remove, and how to bind a device to your driver.
answer: The driver registers a pci_driver with an ID table. In probe it enables the device, claims and maps its BARs, turns on bus mastering, sets the DMA mask, allocates MSI or MSI-X vectors and requests the IRQ, then initialises the hardware. Every step that can fail must be undone in reverse order, either with goto labels or by using the managed pcim_* and devm_* helpers. Remove undoes it all.
field_note:
---

## The skeleton

```c
static const struct pci_device_id mydev_ids[] = {
        { PCI_DEVICE(0x1234, 0x5678) },
        { }
};
MODULE_DEVICE_TABLE(pci, mydev_ids);      /* lets udev autoload the module */

static int mydev_probe(struct pci_dev *pdev, const struct pci_device_id *id)
{
        struct mydev *md;
        int ret, nvec;

        md = devm_kzalloc(&pdev->dev, sizeof(*md), GFP_KERNEL);
        if (!md)
                return -ENOMEM;

        ret = pci_enable_device(pdev);                 /* 1. power up, enable decoding */
        if (ret)
                return ret;

        ret = pci_request_regions(pdev, "mydev");       /* 2. claim the BARs */
        if (ret)
                goto err_disable;

        md->regs = pci_iomap(pdev, 0, 0);              /* 3. map BAR0 */
        if (!md->regs) {
                ret = -ENOMEM;
                goto err_release;
        }

        pci_set_master(pdev);                          /* 4. allow DMA */

        ret = dma_set_mask_and_coherent(&pdev->dev, DMA_BIT_MASK(64));
        if (ret)
                goto err_unmap;                        /* 5. DMA addressing */

        nvec = pci_alloc_irq_vectors(pdev, 1, 8, PCI_IRQ_MSIX | PCI_IRQ_MSI);
        if (nvec < 0) {
                ret = nvec;
                goto err_unmap;
        }
        ret = request_irq(pci_irq_vector(pdev, 0), mydev_irq, 0, "mydev", md);
        if (ret)
                goto err_vectors;                      /* 6. interrupts */

        pci_set_drvdata(pdev, md);
        return mydev_hw_init(md);                      /* 7. device-specific setup */

err_vectors:
        pci_free_irq_vectors(pdev);
err_unmap:
        pci_iounmap(pdev, md->regs);
err_release:
        pci_release_regions(pdev);
err_disable:
        pci_disable_device(pdev);
        return ret;
}

static struct pci_driver mydev_driver = {
        .name     = "mydev",
        .id_table = mydev_ids,
        .probe    = mydev_probe,
        .remove   = mydev_remove,   /* free_irq, free vectors, iounmap, release, disable */
};
module_pci_driver(mydev_driver);
```

## Why the order matters

- **Enable before touching BARs.** `pci_enable_device()` sets Memory Space Enable in the Command register; before that, BAR accesses are not decoded.
- **Request regions** so no other driver (or `/dev/mem` user) maps the same BARs.
- **Bus master before the device starts DMA**, and the **DMA mask before the first mapping**.
- **Request the IRQ before enabling interrupts in the device**, or the first interrupt arrives with no handler.
- In remove, **quiesce the device first** (stop DMA, mask interrupts), then free in reverse order.

## Managed version

`pcim_enable_device()` plus `devm_request_irq()` and friends register cleanup automatically, so most `goto` labels disappear. The trade-off: resources live until the driver detaches, and you must not mix managed and manual frees of the same resource.

## Binding and debugging

```bash
lspci -nnk -s 03:00.0                          # IDs and which driver is bound
echo 1234 5678 > /sys/bus/pci/drivers/mydev/new_id
echo 0000:03:00.0 > /sys/bus/pci/drivers/mydev/bind
```

## Common mistakes

- Missing `MODULE_DEVICE_TABLE`, so the module never autoloads.
- Using the legacy INTx line number in `pdev->irq` after allocating MSI-X vectors. Use `pci_irq_vector()`.
- Leaking regions on an error path, so the next probe fails with -EBUSY.
- Freeing the IRQ in remove while the device can still raise it.

## Follow-up questions

- [What are devm managed resources and what are the pitfalls?](/interview/devm-managed-resources/)
- [What is a BAR and how does the driver access it?](/interview/pcie-bar-mmio/)
- [How does PCIe DMA work end to end?](/interview/how-pcie-dma-works/)
