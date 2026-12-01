---
title: What are devm_ managed resources, and what can go wrong with them?
slug: devm-managed-resources
topic: Linux device drivers
level: Mid
description: Linux devres (devm_*) explained - how managed resources simplify probe error handling, release ordering, and the classic devm_request_irq and use-after-free pitfalls.
answer: devm_* functions tie a resource to the device's driver binding, so it is released automatically, in reverse order, when probe fails or the driver is unbound. That removes most error-path cleanup, but resources live until after remove() returns, which causes subtle bugs with interrupts and user-space file handles.
field_note:
---

## Why devm exists

Before devres, every probe function ended in a ladder of `goto err_free_irq; err_unmap: ...` labels, and those error paths were a constant source of leaks. With managed resources, probe gets much shorter:

```c
static int mydev_probe(struct platform_device *pdev)
{
        struct device *dev = &pdev->dev;
        struct mydev *p;
        int irq, ret;

        p = devm_kzalloc(dev, sizeof(*p), GFP_KERNEL);
        if (!p)
                return -ENOMEM;

        p->regs = devm_platform_ioremap_resource(pdev, 0);
        if (IS_ERR(p->regs))
                return PTR_ERR(p->regs);

        p->clk = devm_clk_get_enabled(dev, NULL);
        if (IS_ERR(p->clk))
                return dev_err_probe(dev, PTR_ERR(p->clk), "no clock\n");

        irq = platform_get_irq(pdev, 0);
        if (irq < 0)
                return irq;
        ret = devm_request_irq(dev, irq, mydev_irq, 0, "mydev", p);
        if (ret)
                return ret;

        platform_set_drvdata(pdev, p);
        return 0;
}
```

If any step fails, everything acquired so far is released in **reverse order**. No cleanup labels.

## The pitfalls (this is what the interviewer wants)

**1. Release happens after `remove()`.** Managed resources are freed after your `remove()` callback returns. If `remove()` stops the hardware but the IRQ is still registered (it's `devm`), a late or shared interrupt can run your handler against a device that is already powered down or clocks that are already off. Fix: disable the device's interrupt in `remove()`, or call `devm_free_irq()` / use non-managed `request_irq()` for that resource.

**2. Ordering across managed and unmanaged resources.** Mixing `devm_` allocations with manual ones means the manual ones are freed in `remove()`, before the managed ones. A managed IRQ handler that touches a manually allocated buffer becomes a use-after-free.

**3. Lifetime is the binding, not the file.** `devm_kzalloc()` memory is freed when the driver unbinds. If user space still holds an open file descriptor to your character device, the next `read()` touches freed memory. Objects reachable from open files need reference counting (kref) and should not be device-managed.

**4. Not everything has a devm version.** Workqueues and kthreads need cleanup too; use `devm_add_action_or_reset()` to register a custom release so it stays in the right order.

## Follow-up questions

- What does `dev_err_probe()` do with `-EPROBE_DEFER`?
- How would you test the unbind path? (`echo <dev> > /sys/bus/platform/drivers/mydev/unbind` in a loop while I/O runs.)
- Where are devres entries stored and how would you debug a leak?
