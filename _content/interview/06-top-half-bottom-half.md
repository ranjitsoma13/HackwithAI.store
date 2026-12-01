---
title: What are top halves and bottom halves? Threaded IRQs vs workqueues vs tasklets
slug: top-half-bottom-half
topic: Linux device drivers
level: Mid
description: Linux interrupt handling explained - what belongs in the hard IRQ handler, and when to defer work to a threaded IRQ, workqueue, tasklet or softirq.
answer: The top half is the hard interrupt handler. It does the minimum (acknowledge the device, capture status) and runs with interrupts disabled. The bottom half does the rest later. Prefer a threaded IRQ or workqueue when the work may sleep; softirqs and tasklets run in atomic context and cannot.
field_note:
---

## Why split the work

While a hard interrupt handler runs, that interrupt line is masked and, on Linux, local interrupts are disabled. A slow handler adds latency to every other interrupt and to the scheduler. So the handler should do only what **must** happen immediately:

- Read and clear the interrupt status so the line deasserts.
- Grab any data that would be lost (a FIFO that will overflow).
- Schedule the rest.

## The options

| Mechanism | Context | Can sleep? | Use for |
|---|---|---|---|
| Threaded IRQ (`request_threaded_irq`) | Kernel thread per IRQ | Yes | Most new drivers; I2C/SPI devices behind slow buses |
| Workqueue (`schedule_work`) | Kernel worker thread | Yes | Deferred work not tied to one IRQ, longer jobs |
| Softirq | Softirq context | No | High-rate core subsystems: networking (NAPI), block, timers |
| Tasklet | Softirq context | No | Older drivers; being phased out in favor of threaded IRQs/workqueues |

## Threaded IRQ example

```c
static irqreturn_t sensor_hardirq(int irq, void *data)
{
        /* nothing urgent to do here; just wake the thread */
        return IRQ_WAKE_THREAD;
}

static irqreturn_t sensor_thread(int irq, void *data)
{
        struct sensor *s = data;
        int status = i2c_smbus_read_byte_data(s->client, REG_STATUS); /* sleeps */

        if (status < 0)
                return IRQ_NONE;
        if (status & DATA_READY)
                sensor_push_sample(s);
        return IRQ_HANDLED;
}

ret = devm_request_threaded_irq(dev, irq, sensor_hardirq, sensor_thread,
                                IRQF_ONESHOT, "sensor", s);
```

`IRQF_ONESHOT` keeps the line masked until the thread finishes. That is required for level-triggered interrupts from devices you can only clear from the thread, such as an I2C sensor; otherwise the interrupt fires again immediately. You can also pass `NULL` as the hard handler and the core supplies a default one.

## Points that impress interviewers

- **Return `IRQ_NONE`** if your device did not raise the interrupt. On shared lines this tells the kernel to try other handlers, and lets it detect stuck interrupts.
- **Threaded handlers are schedulable.** You can give them RT priority, and on PREEMPT_RT almost all handlers are forced into threads.
- **NAPI** is the networking bottom-half model: disable the device interrupt, poll packets in softirq context with a budget, re-enable when the queue is drained. That avoids interrupt storms at high packet rates.

## Common mistakes

- Doing I2C/SPI transfers or `msleep()` in the hard handler.
- Forgetting `IRQF_ONESHOT` with a NULL primary handler (the kernel refuses the request).
- Using a tasklet for work that needs to sleep.
- Not clearing the interrupt source, causing an interrupt storm.

## Follow-up questions

- How would you measure how long your handler runs? (ftrace `irq_handler_entry`/`exit` events.)
- What happens if two CPUs receive the same interrupt?
- What are the trade-offs between a dedicated workqueue and the system workqueue?
