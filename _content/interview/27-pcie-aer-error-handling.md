---
title: How does PCIe error handling (AER) work?
slug: pcie-aer-error-handling
topic: PCIe & DMA
level: Mid
description: PCIe Advanced Error Reporting explained - correctable, non-fatal and fatal errors, error messages, the header log, Linux pci_error_handlers recovery, DPC, and why MMIO reads return 0xFFFFFFFF.
answer: PCIe errors are correctable (fixed in hardware, like an LCRC error that was replayed), uncorrectable non-fatal (a transaction failed but the link is fine, like an Unsupported Request or Completion Timeout) or uncorrectable fatal (the link or protocol is no longer reliable). The detecting device logs the error in its AER registers and sends ERR_COR, ERR_NONFATAL or ERR_FATAL to the root port, which interrupts the OS. Linux then calls the driver's pci_error_handlers to recover, resetting the link if needed.
field_note:
---

## Three classes

| Class | Examples | Who fixes it |
|---|---|---|
| **Correctable** | Receiver Error, Bad TLP, Bad DLLP, Replay Timer Timeout, REPLAY_NUM Rollover | Hardware (replay). Software just counts. |
| **Uncorrectable non-fatal** | Unsupported Request, Completion Timeout, Completer Abort, Unexpected Completion, Poisoned TLP, ECRC error | The transaction is lost. The driver must recover. |
| **Uncorrectable fatal** | Data Link Protocol Error, Surprise Down, Malformed TLP, Receiver Overflow, Flow Control Protocol Error | The link is unreliable. Needs a reset. |

The **Uncorrectable Error Severity** register decides whether each uncorrectable type is reported as fatal or non-fatal, so platforms can tune it.

## What happens in hardware

1. The device sets a bit in its Correctable or Uncorrectable **Error Status** register.
2. For uncorrectable errors it saves the first failing TLP header in the **Header Log**, the most useful debugging data AER has.
3. It sends an **ERR_COR / ERR_NONFATAL / ERR_FATAL** message upstream (unless masked).
4. The root port records the source ID in its **Root Error Status / Error Source ID** registers and raises an interrupt.

## Linux recovery flow

```c
static const struct pci_error_handlers mydev_err_handlers = {
    .error_detected = mydev_error_detected, /* stop I/O, return NEED_RESET or CAN_RECOVER */
    .mmio_enabled   = mydev_mmio_enabled,   /* MMIO works again, DMA still blocked */
    .slot_reset     = mydev_slot_reset,     /* after link reset: re-init the device */
    .resume         = mydev_resume,         /* restart I/O */
};

static struct pci_driver mydev_driver = {
    ...
    .err_handler = &mydev_err_handlers,
};
```

For fatal errors the AER driver resets the link (Secondary Bus Reset on the port above). A driver without handlers is usually removed and re-probed, or left broken.

**DPC (Downstream Port Containment):** on an uncorrectable error, the downstream port immediately takes the link down so bad data can't spread. Software then recovers the same way. NVMe hot-plug relies heavily on DPC.

## Why reads return 0xFFFFFFFF

When a read gets no completion (device gone, link down, Completion Timeout) or a UR/CA completion, most root complexes **synthesize all ones** for the CPU rather than raising a machine check. So:

```c
u32 v = readl(regs + STATUS);
if (v == ~0U && !pci_device_is_present(pdev))
    return -ENODEV;    /* device fell off the bus: stop touching it */
```

A driver that uses that value as real status will loop or corrupt state. Checking for all ones on important reads is good practice.

```bash
dmesg | grep -i aer
cat /sys/bus/pci/devices/0000:01:00.0/aer_dev_fatal
```

## Common mistakes

- Treating correctable errors as harmless forever. A rising rate predicts link failure.
- Ignoring the **header log**. It tells you exactly which TLP (address, requester, tag) failed.
- Thinking a write error will show up as a write failure. Writes are posted; the requester never hears about it.

## Follow-up questions

- [How does ACK/NAK replay produce correctable errors?](/interview/pcie-ack-nak-replay/)
- [What is a completion and what are UR and CA?](/interview/pcie-tlp-structure/)
- What is the difference between AER, DPC and EDR (firmware-first)?
- [What is a completion timeout and how do you debug one?](/interview/pcie-completion-timeout/)
