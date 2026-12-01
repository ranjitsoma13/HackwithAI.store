---
title: Edge-triggered vs level-triggered interrupts - what is the difference?
slug: edge-vs-level-interrupts
topic: Interrupts & concurrency
level: Junior
description: Edge vs level-triggered interrupts explained - missed and coalesced edges, interrupt storms, shared interrupt lines, and the right order to clear the source.
answer: An edge-triggered interrupt fires on a transition and is latched as pending. Edges that arrive while one is already pending merge into one. A level-triggered interrupt stays asserted for as long as the source is active. It can't be missed and works on shared lines, but if the handler doesn't clear the source it fires forever.
field_note:
---

## Edge-triggered

The controller detects a rising or falling transition and sets a pending bit.

- **Pros**: one event, one interrupt. Simple for buttons, pulse outputs, and timer-style signals.
- **Cons**: multiple edges while the interrupt is pending collapse into one, so you must handle "more than one thing happened". A glitch shorter than the synchronizer can be missed. Edges can't be shared reliably between devices, because two devices asserting at nearly the same time produce one edge.

## Level-triggered

The controller sees the line as active for as long as it is held high or low.

- **Pros**: can't be missed: if the device still needs service, the line is still asserted. Works for **shared lines** (legacy PCI INTx is level-triggered and shareable).
- **Cons**: the handler must clear the condition at the device. Otherwise the interrupt re-fires the moment it is unmasked, an **interrupt storm** that locks up the CPU. Linux detects this ("irq N: nobody cared") and disables the line.

## Handler order matters

```c
static irqreturn_t mydev_irq(int irq, void *data)
{
        struct mydev *p = data;
        u32 st = readl(p->regs + IRQ_STATUS);

        if (!st)
                return IRQ_NONE;                 /* shared line: not ours */

        writel(st, p->regs + IRQ_STATUS);        /* W1C: clear what we saw */
        readl(p->regs + IRQ_STATUS);             /* flush the posted write */

        if (st & RX_DONE)
                mydev_rx(p);                     /* loop until FIFO empty */
        return IRQ_HANDLED;
}
```

- **Clear, then process.** If you process first and clear after, an event that arrives during processing gets cleared without being handled.
- For edge interrupts from FIFOs, **drain until empty** rather than reading one item per interrupt; merged edges otherwise leave data behind.

## In Linux

Request the trigger type when needed (`IRQF_TRIGGER_RISING`, `IRQF_TRIGGER_HIGH`, ...) or let the device tree specify it. The core uses `handle_edge_irq` or `handle_level_irq` flow handlers. The level handler masks the line while your handler runs.

## Follow-up questions

- How does MSI change this? (An MSI is an in-band memory write, effectively edge-like and never shared.)
- Why do GPIO interrupt controllers sometimes emulate both edges in software?
- How would you debounce a button interrupt?
