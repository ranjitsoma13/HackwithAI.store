---
week: 4
title: Driver stats lock - why does this hang under load?
topic: Linux device drivers
date: 2026-12-04
description: Predict the Bug #4 - a Linux driver shares a spinlock between its interrupt handler and a sysfs file, and the machine locks up under traffic. Find the deadlock and the fix.
A: Reading a u64 is not atomic on 32-bit CPUs, so the value can tear
B: The sysfs path takes the lock without disabling interrupts
C: sysfs_emit() must be called while still holding the lock
D: readl() in the interrupt handler needs a memory barrier
correct: B
verdict: The sysfs show() runs in process context and takes stats_lock with plain spin_lock(). If the device interrupts that same CPU while the lock is held, the handler spins forever on a lock its own CPU owns. Use spin_lock_irqsave() in rx_bytes_show().
---

```c
static DEFINE_SPINLOCK(stats_lock);
static u64 rx_bytes;

static irqreturn_t mydev_irq(int irq, void *data)
{
    u32 n = readl(regs + RX_COUNT);

    spin_lock(&stats_lock);
    rx_bytes += n;
    spin_unlock(&stats_lock);
    return IRQ_HANDLED;
}

static ssize_t rx_bytes_show(struct device *dev,
                             struct device_attribute *attr, char *buf)
{
    u64 val;

    spin_lock(&stats_lock);
    val = rx_bytes;
    spin_unlock(&stats_lock);
    return sysfs_emit(buf, "%llu\n", val);
}
```

<!-- answer -->

## What goes wrong

`stats_lock` is shared between two contexts:

- `mydev_irq()` runs in **hard interrupt** context.
- `rx_bytes_show()` runs in **process context**, whenever someone reads the sysfs file (a monitoring script polling every second is enough).

`spin_lock()` does not disable interrupts. So this sequence is possible on a single CPU:

1. A process reads the sysfs file. `rx_bytes_show()` takes `stats_lock`.
2. Before it unlocks, the device raises an interrupt **on the same CPU**.
3. `mydev_irq()` calls `spin_lock(&stats_lock)` and spins, waiting for the lock.
4. The lock holder can never run again, because the interrupt handler is running on top of it on that CPU.

That CPU is now stuck with interrupts effectively blocked. Soon the soft-lockup or hard-lockup detector fires, or the whole machine freezes. The window is a few instructions wide, so it can take hours of traffic plus a monitoring script to hit it. That's why it passes bench testing.

## The fix

In process context, take the lock with interrupts disabled:

```c
static ssize_t rx_bytes_show(struct device *dev,
                             struct device_attribute *attr, char *buf)
{
    unsigned long flags;
    u64 val;

    spin_lock_irqsave(&stats_lock, flags);
    val = rx_bytes;
    spin_unlock_irqrestore(&stats_lock, flags);
    return sysfs_emit(buf, "%llu\n", val);
}
```

The interrupt handler can keep using plain `spin_lock()`: hard interrupt handlers already run with local interrupts disabled.

## How you'd catch it before shipping

Turn on lockdep (`CONFIG_PROVE_LOCKING`). The first time both paths run, even without hitting the deadlock, it reports an **"inconsistent lock state"** warning: the lock is taken in hardirq context and also with interrupts enabled. Lockdep finds this whole class of bug in seconds, so run it in CI or on a debug build.

## Why not the other options?

- **A.** A torn 64-bit read on a 32-bit CPU is a real problem in general, but here every access to `rx_bytes` is inside the lock, so it can't tear.
- **C.** `val` is a local copy. Formatting it after unlocking is correct and keeps the critical section short.
- **D.** `readl()` already includes the ordering a driver needs for MMIO. The register read isn't the problem.

More on this: [Spinlock vs mutex in the Linux kernel](/interview/spinlock-vs-mutex/).
