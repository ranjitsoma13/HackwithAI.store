---
week: 8
title: Runtime PM sensor read - why does the first read after idle fail?
topic: Power management
date: 2027-01-01
description: Predict the Bug #8 - a Linux driver read works in a tight test loop, but in the field reads after an idle period time out. Find the runtime PM bug and the fix.
A: On the error path, pm_runtime_put_noidle() drops a usage count that the failed pm_runtime_get() never took, so the count underflows after the first error
B: pm_runtime_put_autosuspend() can gate the clock before the readl() of SENS_DATA reaches the block, so the returned value is sometimes garbage
C: pm_runtime_get() only queues an asynchronous resume and returns, so when the device has autosuspended the register accesses hit a block whose clock is still gated
D: writel() is posted, so the START write can reach the block after the first STATUS read, and a wmb() is needed between the write and the polling loop
correct: C
verdict: When the device is suspended, pm_runtime_get() only queues a resume on the PM workqueue and returns 0. The START write and the status polling then reach a block whose clock is still off, so the read times out. Use pm_runtime_resume_and_get(), which waits until the resume callback has finished.
---

```c
#include <linux/iopoll.h>
#include <linux/pm_runtime.h>
/* SENS_* register offsets and bits come from the driver's header.
 * probe(): pm_runtime_set_autosuspend_delay(dev, 2000);
 *          pm_runtime_use_autosuspend(dev); devm_pm_runtime_enable(dev);
 * runtime_suspend gates the block's clock, runtime_resume ungates it.
 * sens_read() is called from a sysfs show() handler. */

struct sens_priv { struct device *dev; void __iomem *base; };
static int sens_read(struct sens_priv *p, u32 *val)
{
	u32 st;
	int ret;

	ret = pm_runtime_get(p->dev);
	if (ret < 0) {
		pm_runtime_put_noidle(p->dev);
		return ret;
	}

	writel(SENS_CTRL_START, p->base + SENS_CTRL);
	ret = readl_poll_timeout(p->base + SENS_STATUS, st,
				 st & SENS_STATUS_READY, 10, 1000);
	if (!ret)
		*val = readl(p->base + SENS_DATA);

	pm_runtime_mark_last_busy(p->dev);
	pm_runtime_put_autosuspend(p->dev);
	return ret;
}
```

<!-- answer -->

## What goes wrong

`pm_runtime_get()` is the **asynchronous** version. It increments the usage count and then:

- if the device is already active, returns 1 straight away;
- if the device is suspended, queues a resume request on the PM workqueue (`pm_wq`) and returns 0, **without waiting** for the resume callback to run;
- if a resume is already in progress, returns `-EINPROGRESS`, also without waiting.

So when the device has autosuspended, the driver goes on to `writel(SENS_CTRL_START, ...)` while the block's clock is still gated. What a gated block does with that access depends on the SoC: often the write is dropped and reads return 0, on some SoCs the access never completes and the CPU takes an external abort (an SError on arm64). In the first case `STATUS_READY` never shows up, because the START write was lost, and the read fails with `-ETIMEDOUT`. On a multi-core system the queued resume can run on another CPU at the same moment, so sometimes the clock is back on in time and the read works. That makes the failure look random.

Why it passes bench testing: a test script usually reads the sensor in a loop or several times in a row. Each read is less than 2 seconds after the last one, so the device never reaches its autosuspend delay, stays `RPM_ACTIVE`, and `pm_runtime_get()` returns 1. In the field a daemon reads once a minute, so nearly every read finds the device suspended. A retry right after a failure works, because by then the queued resume has run, which can hide the bug behind a "retry once" workaround.

## The fix

Use the synchronous call. `pm_runtime_resume_and_get()` runs the resume callback (or waits for one already in progress) before it returns, returns 0 on success, and drops the usage count itself on failure:

```c
	ret = pm_runtime_resume_and_get(p->dev);
	if (ret < 0)
		return ret;

	writel(SENS_CTRL_START, p->base + SENS_CTRL);
	...
```

`pm_runtime_get_sync()` also waits for the resume, but it leaves the usage count incremented on failure, so the caller has to call `pm_runtime_put_noidle()` on the error path, as the original code does. `pm_runtime_resume_and_get()` exists to remove that trap.

The async `pm_runtime_get()` is still useful when the caller doesn't touch the hardware right away, for example to start a resume early in an interrupt handler or atomic context and do the register work later, from code that runs after the resume callback.

## How you'd catch it before shipping

- Test with reads spaced further apart than the autosuspend delay, or set the delay to 0 during testing: `echo 0 > /sys/bus/.../devices/<dev>/power/autosuspend_delay_ms`. Then every access goes through the resume path.
- Check `power/runtime_status` in sysfs during testing. If it always says `active`, the resume path was never tested.
- In review, flag any `pm_runtime_get()` that is followed directly by register access.

## Why not the other options?

- **A.** `pm_runtime_get()` increments the usage count before it tries to resume, and doesn't undo that on failure. The `pm_runtime_put_noidle()` on the error path is required to balance it, not an extra decrement.
- **B.** `readl()` returns only after the device has answered, and `pm_runtime_put_autosuspend()` is called after that. The put doesn't gate the clock directly either: with autosuspend, the suspend runs from the workqueue once the device has been idle for the 2-second delay.
- **D.** `readl()` and `writel()` to the same device are ordered with respect to each other, so the STATUS read can't overtake the START write. `wmb()` orders memory writes, not MMIO against a later MMIO read. And the poll loop retries for 1 ms, so a slightly late START write would still be seen.
