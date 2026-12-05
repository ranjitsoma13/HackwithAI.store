---
title: What is in PCIe configuration space?
slug: pcie-config-space
topic: PCIe & DMA
level: Junior
description: PCIe configuration space explained - the 256-byte legacy header, 4 KB extended space, ECAM addressing, the Command register, capability lists, and how to read config space from Linux.
answer: Every PCIe function has 4 KB of configuration space. The first 64 bytes are the standard header (Vendor/Device ID, Command, Status, Class code, BARs, capability pointer). The rest of the first 256 bytes holds a linked list of capabilities (PCIe, power management, MSI, MSI-X), and offsets 0x100 to 0xFFF hold extended capabilities such as AER, SR-IOV and ACS. The CPU reaches it through ECAM, a memory-mapped window.
field_note:
---

## Layout

```
0x000 - 0x03F   Standard header (Type 0 endpoint / Type 1 bridge)
0x040 - 0x0FF   Capability list (legacy PCI compatible)
0x100 - 0xFFF   Extended capability list (PCIe only)
```

## Type 0 header fields to know

| Offset | Field |
|---|---|
| 0x00 / 0x02 | Vendor ID / Device ID |
| 0x04 | **Command** |
| 0x06 | Status (bit 4 = capability list present) |
| 0x08 | Revision ID, Class code (3 bytes) |
| 0x0E | Header type (0 = endpoint, 1 = bridge; bit 7 = multi-function) |
| 0x10 - 0x24 | **BAR0 - BAR5** |
| 0x2C / 0x2E | Subsystem Vendor ID / Subsystem ID |
| 0x34 | Capabilities pointer |
| 0x3C / 0x3D | Interrupt Line / Interrupt Pin (INTx) |

**Command register bits:**

- bit 0 - I/O Space Enable
- bit 1 - **Memory Space Enable**: device responds to its memory BARs
- bit 2 - **Bus Master Enable**: device may start DMA and send MSIs
- bit 10 - **Interrupt Disable**: masks INTx

A device that "does nothing" after probe is often missing `pci_enable_device()` (sets Memory Space Enable) or `pci_set_master()` (sets Bus Master Enable).

## Capabilities

Each capability starts with an ID and a pointer to the next.

- **Legacy list:** PCI Express capability (Device/Link Control and Status), Power Management, MSI, MSI-X, Vendor-specific.
- **Extended list (from 0x100):** AER, ACS, SR-IOV, LTR, L1 PM Substates, Resizable BAR, DPC, Device Serial Number.

## ECAM

The **Enhanced Configuration Access Mechanism** maps all config space into one memory region (from the ACPI MCFG table):

```
addr = ecam_base + (bus << 20) | (dev << 15) | (fn << 12) | offset
```

That's 4 KB per function, 1 MB per bus, 256 MB for 256 buses. The legacy x86 `0xCF8/0xCFC` I/O ports only reach the first 256 bytes.

## From Linux

```c
u16 cmd;
pci_read_config_word(pdev, PCI_COMMAND, &cmd);

u16 lnksta;
pcie_capability_read_word(pdev, PCI_EXP_LNKSTA, &lnksta);

int aer = pci_find_ext_capability(pdev, PCI_EXT_CAP_ID_ERR);
```

```bash
lspci -xxxx -s 01:00.0                 # dump all 4 KB (as root)
setpci -s 01:00.0 COMMAND              # read a named register
```

## Common mistakes

- Hard-coding capability offsets. They differ per device: always walk the list (`pci_find_capability()`).
- Treating Vendor ID `0xFFFF` as a valid device. It means no device, or the device has dropped off the bus.
- Writing config space from user space while a driver is bound. The driver's cached state goes stale.

## Follow-up questions

- [How does a BAR map device memory, and how is it sized?](/interview/pcie-bar-mmio/)
- [How does enumeration assign bus numbers?](/interview/pcie-topology-enumeration/)
- [Where do MSI and MSI-X live in config space?](/interview/msi-vs-msix/)
