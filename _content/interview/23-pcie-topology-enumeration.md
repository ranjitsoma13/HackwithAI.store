---
title: How does PCIe enumeration work across switches and bridges?
slug: pcie-topology-enumeration
topic: PCIe & DMA
level: Mid
description: PCIe topology and enumeration - root complex, root ports, switches as virtual PCI-to-PCI bridges, Bus/Device/Function, depth-first bus numbering, bridge windows, and address vs ID routing.
answer: PCIe is a tree. The root complex has root ports; a switch looks to software like an upstream bridge plus one bridge per downstream port. Firmware or the OS walks the tree depth first, giving each bridge a secondary and subordinate bus number and sizing BARs to program bridge memory windows. Memory TLPs are then routed by address, config and completions by ID (bus/device/function).
field_note:
---

## The pieces

- **Root complex (RC):** connects the CPU and memory to the PCIe hierarchy.
- **Root port:** a virtual PCI-to-PCI bridge (Type 1 header) at the top of each link.
- **Switch:** one **upstream port** bridge, an internal virtual bus, and one bridge per **downstream port**.
- **Endpoint:** a device with a Type 0 header and BARs.

```
   Root port (bus 0, dev 1)  sec=1 sub=4
        |
   Switch upstream port (bus 1, dev 0)  sec=2 sub=4
        |------ internal bus 2 ------|
   Downstream port 2:0.0          Downstream port 2:1.0
     sec=3 sub=3                    sec=4 sub=4
        |                              |
   NVMe 03:00.0                   NIC 04:00.0
```

## Bus/Device/Function

- **Bus** 8 bits (256), **Device** 5 bits (32), **Function** 3 bits (8).
- On a PCIe link there is only **device 0** below a downstream port. With **ARI**, the device and function bits combine into 256 functions, which SR-IOV uses.

## Enumeration, depth first

1. Read Vendor ID at each BDF. `0xFFFF` means nothing there.
2. On finding a bridge: set its **primary** bus, assign the next free number as **secondary**, temporarily set **subordinate** to 0xFF.
3. Recurse into the secondary bus.
4. On return, set subordinate to the highest bus number found below.
5. For every endpoint, **size its BARs**; then program each bridge's **memory window** (non-prefetchable base/limit, prefetchable base/limit) to cover everything below it.
6. Set Memory Space Enable and Bus Master Enable as drivers bind.

## Routing

| Method | Used for |
|---|---|
| **Address routing** | Memory and I/O requests: forwarded if the address is inside a bridge window |
| **ID routing** | Config requests and completions: forwarded if the bus number is between secondary and subordinate |
| **Implicit routing** | Messages: "to root complex", "broadcast from root", "local" |

Peer-to-peer traffic between two endpoints under the same switch can turn at the switch without going to the root complex, unless **ACS** redirects it upstream for isolation (needed for safe device assignment with an IOMMU).

## Linux view

```bash
lspci -tv                 # the tree
lspci -s 00:01.0 -vv      # bridge: Bus: primary=00, secondary=01, subordinate=04
echo 1 > /sys/bus/pci/rescan   # re-enumerate after a hotplug
```

Linux usually keeps the firmware's bus numbers and windows. Hotplug slots need spare bus numbers and window space (`pci=hpbussize=`, `hpmmiosize=`), or a newly added device can't be assigned.

## Common mistakes

- Thinking a switch is invisible. Software sees it as a set of bridges.
- Forgetting bridge windows. A BAR outside its parent's window is unreachable.
- Assuming peer-to-peer always works. ACS and root complex support decide.

## Follow-up questions

- [What is in PCIe configuration space?](/interview/pcie-config-space/)
- [How does a BAR map device memory?](/interview/pcie-bar-mmio/)
- What does ACS do and why do IOMMU groups depend on it?
