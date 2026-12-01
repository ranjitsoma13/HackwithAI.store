---
title: Spinlock vs mutex in the Linux kernel - when do you use each?
slug: spinlock-vs-mutex
topic: Linux device drivers
level: Junior
description: When to use a spinlock or a mutex in a Linux driver - atomic vs process context, spin_lock_irqsave with interrupt handlers, what you cannot do while holding a spinlock, and PREEMPT_RT.
answer: Use a mutex when the critical section may sleep and you are always in process context. Use a spinlock when you may be in atomic context (an interrupt handler, softirq, or already holding a spinlock) or the critical section is very short, and never sleep while holding it.
field_note:
---

## The core difference

- A **mutex** puts the waiting task to sleep and schedules something else. Sleeping is only allowed in **process context**.
- A **spinlock** busy-waits until the lock is free and disables preemption while held. It works in **any context**, including hard interrupt handlers, but wastes CPU while waiting.

## Decision rules

| Situation | Use |
|---|---|
| Data shared with an interrupt handler | `spin_lock_irqsave()` in process context, `spin_lock()` in the handler |
| Data shared with a softirq/tasklet/timer | `spin_lock_bh()` in process context |
| Critical section calls something that can sleep (`copy_to_user()`, `kmalloc(GFP_KERNEL)`, `msleep()`, I2C/SPI transfers) | `mutex` |
| Long critical section, process context only | `mutex` |
| A few instructions, possibly atomic context | spinlock |

## Example: sharing state with an IRQ handler

```c
static irqreturn_t mydev_irq(int irq, void *data)
{
        struct mydev *p = data;

        spin_lock(&p->lock);            /* IRQs already off on this CPU */
        p->events |= readl(p->regs + STATUS);
        spin_unlock(&p->lock);
        return IRQ_HANDLED;
}

static u32 mydev_take_events(struct mydev *p)
{
        unsigned long flags;
        u32 ev;

        spin_lock_irqsave(&p->lock, flags);  /* must block the IRQ here */
        ev = p->events;
        p->events = 0;
        spin_unlock_irqrestore(&p->lock, flags);
        return ev;
}
```

Why `irqsave` in process context: if you take the lock with plain `spin_lock()` and the interrupt fires on the same CPU, the handler spins forever on a lock its own CPU holds. That is a deadlock.

## Common mistakes

- **Sleeping under a spinlock.** `kmalloc(GFP_KERNEL)`, `mutex_lock()`, `copy_from_user()` inside a spinlock. Enable `CONFIG_DEBUG_ATOMIC_SLEEP` to catch it ("BUG: sleeping function called from invalid context").
- **Using a mutex in an interrupt handler.** Not allowed; handlers can't sleep.
- **Plain `spin_lock()` on data shared with an IRQ.** Deadlocks under the right timing.
- **Holding a spinlock across a slow operation**, adding latency for every other CPU spinning on it.

## PREEMPT_RT twist

On a PREEMPT_RT kernel, `spinlock_t` becomes a sleeping lock (an rt_mutex) so that critical sections are preemptible. `raw_spinlock_t` keeps true spinning behavior for the few places that really need it, such as interrupt controller code.

## Follow-up questions

- What does lockdep do, and what is an "inconsistent lock state" report?
- When would you use a rwlock, seqlock or RCU instead?
- Why does a mutex have an owner, and why can't a semaphore replace it everywhere?
