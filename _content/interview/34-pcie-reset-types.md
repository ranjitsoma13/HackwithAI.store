---
title: What reset types does PCIe have (cold, warm, hot reset, FLR)?
slug: pcie-reset-types
topic: PCIe & DMA
level: Mid
description: PCIe resets explained - cold and warm reset with PERST#, in-band hot reset through Secondary Bus Reset, link disable, Function Level Reset, the 100 ms rule, CRS retry, and how Linux resets a device.
answer: Conventional reset comes in three forms - cold (power applied, PERST# released), warm (PERST# toggled with power kept) and hot reset (sent in-band over the link, usually by setting Secondary Bus Reset on the upstream bridge). Function Level Reset (FLR) resets a single function through its own config space without touching the link. After a conventional reset, software must wait about 100 ms before the first config access and be ready for Configuration Retry Status responses.
field_note:
---

## The reset types

| Reset | How it is triggered | Scope | Link retrains? |
|---|---|---|---|
| **Cold** | Main power applied, then PERST# deasserted | Whole device | Yes |
| **Warm** | PERST# asserted with power kept on | Whole device | Yes |
| **Hot reset** | TS1 ordered sets with the Hot Reset bit, usually from setting **Secondary Bus Reset** in the upstream bridge | Everything below that port | Yes |
| **Link disable** | Link Disable bit in the downstream port's Link Control | Everything below | Yes, when re-enabled |
| **FLR** | Initiate Function Level Reset bit in the function's Device Control | One function | No |

Cold, warm and hot reset together are called **conventional reset**. FLR is optional; check the `FLReset+` flag in Device Capabilities (`lspci -vv`).

## What survives

- Conventional reset clears almost everything, including BAR assignments and the Command register. The OS must restore config space afterwards.
- **Sticky bits** (for example AER error status) survive hot and warm reset so you can read what went wrong. Only a cold reset clears them.
- FLR clears the function's state but leaves the link up and other functions untouched, which is what you want for passing one function to a VM.

## The timing rules

- After conventional reset, wait **100 ms** before sending a config request (for links faster than 5 GT/s, 100 ms after link training completes).
- A device that is not ready can answer with **CRS (Configuration Request Retry Status)**. With CRS Software Visibility enabled, a Vendor ID read returns `0x0001` and software retries.
- FLR must complete within **100 ms**; software waits, then checks the device is back.

## Linux

```bash
cat /sys/bus/pci/devices/0000:03:00.0/reset_method   # e.g. flr bus
echo 1 > /sys/bus/pci/devices/0000:03:00.0/reset      # reset using the first method
```

```c
pci_save_state(pdev);
ret = pci_reset_function(pdev);   /* tries FLR, PM reset, then bus reset */
pci_restore_state(pdev);
```

## Common mistakes

- Using Secondary Bus Reset on a port with several devices below it: every one of them resets.
- Touching the device right after reset and reading `0xFFFFFFFF` or `0x0001`.
- Forgetting to restore BARs and MSI-X state, so the device "works" but never interrupts.
- Releasing PERST# before the reference clock and power are stable, which often shows up as a link that trains at the wrong speed.

## Follow-up questions

- [What does the LTSSM do during hot reset?](/interview/pcie-ltssm/)
- [What is SR-IOV, and why does FLR matter for VFs?](/interview/pcie-sr-iov/)
- [What happens when a completion times out?](/interview/pcie-completion-timeout/)
