---
title: What is a PCIe completion timeout, and how do you debug one?
slug: pcie-completion-timeout
topic: PCIe & DMA
level: Mid
description: PCIe completion timeouts explained - what triggers them, the timeout ranges in Device Control 2, why CPU reads return 0xFFFFFFFF or crash on ARM, common causes, and a step-by-step debugging checklist.
answer: Every non-posted request (memory read, config access) expects a completion. If none arrives within the programmed timeout, the requester logs a Completion Timeout, an uncorrectable AER error. For CPU reads, the root complex usually returns all ones (0xFFFFFFFF), though some SoCs raise a bus abort instead. Causes include a hung device, a link that went down, a device in D3 or deep L1, and FPGA logic that never answers.
field_note:
---

## What triggers it

```
CPU: readl(BAR0 + 0x10)  ── MRd, tag 5 ──>  device
                          ...  no CplD with tag 5 ...
Root port: timer expires -> Completion Timeout
```

The timer runs on the **requester**. For a CPU read, that is the root port; for device DMA reads, it is the device.

## Timeout values

- Configured in **Device Control 2**; the supported ranges are listed in **Device Capabilities 2**.
- Default range: **50 us to 50 ms**. Devices may support longer ranges, up to seconds, for slow paths.
- **Completion Timeout Disable** exists, but turning it off means a dead device can hang the requester forever.

## What the CPU sees

| Platform | Result of a timed-out MMIO read |
|---|---|
| Most x86 | Read returns `0xFFFFFFFF`; AER logs the error |
| Many ARM SoCs | Synchronous external abort or SError, often a kernel oops or panic |

This is why drivers check reads for all ones:

```c
u32 v = readl(md->regs + STATUS);
if (v == ~0U && !pci_device_is_present(md->pdev)) {
        dev_err(&md->pdev->dev, "device fell off the bus\n");
        return -ENODEV;
}
```

## Common causes

- **Device hung** or its firmware crashed.
- **Link went down** (surprise removal, signal problems, power).
- **Power states**: the device is in D3hot/D3cold, or slow L1.2 exit errata.
- **Memory decoding off**: Memory Space Enable cleared after a reset.
- **FPGA or custom IP** that drops some reads, mishandles tags, or blocks reads behind posted writes it cannot sink.
- **Long internal latency** on the device that exceeds the programmed range.

Note: an address that no device claims gives an **Unsupported Request**, not a timeout.

## Debug checklist

```bash
sudo lspci -vv -s 03:00.0 | grep -E 'UESta|LnkSta|Status:|DevCtl2'
# UESta: ... CmpltTO+    <- timeout logged
dmesg | grep -i -E 'aer|completion timeout'
cat /sys/bus/pci/devices/0000:03:00.0/power_state
```

1. Is the link up, at the expected speed? (`LnkSta`, `DLActive+` on the downstream port)
2. Is the device in D0 with memory decoding enabled?
3. Does it happen only after idle? Try `pcie_aspm=off`.
4. Which address timed out? Narrow it to one register or BAR region.
5. On an FPGA, add an ILA on the request/completion interface and count tags in flight.

## Follow-up questions

- [How does AER report and recover from errors?](/interview/pcie-aer-error-handling/)
- [Which transactions are posted and non-posted?](/interview/pcie-posted-vs-non-posted/)
- [How does PCIe power management (ASPM, L1.2) cause timeouts?](/interview/pcie-power-management/)
