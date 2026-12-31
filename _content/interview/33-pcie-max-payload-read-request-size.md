---
title: What are PCIe Max Payload Size and Max Read Request Size?
slug: pcie-max-payload-read-request-size
topic: PCIe & DMA
level: Mid
description: PCIe MPS and MRRS explained - what each one limits, how they are negotiated along the path, packet efficiency maths, Read Completion Boundary, Linux pcie_bus_* options, and the malformed TLP errors a wrong setting causes.
answer: Max Payload Size (MPS) is the largest data payload a TLP may carry - it limits writes and completions. Max Read Request Size (MRRS) is the largest amount a device may ask for in one read request. MPS must be set no higher than what every device along the path supports, or receivers reject the packets as malformed. Larger values cut header overhead and raise throughput; MRRS also affects fairness between devices.
field_note:
---

## The two settings

| | Max Payload Size (MPS) | Max Read Request Size (MRRS) |
|---|---|---|
| Limits | Data bytes in one TLP (memory writes, completions) | Bytes requested by one memory read |
| Values | 128 B to 4096 B | 128 B to 4096 B |
| Capability | Device Capabilities: Max_Payload_Size Supported | (no capability; any value allowed) |
| Setting | Device Control | Device Control |
| Must match path? | **Yes**: must not exceed any receiver on the path | No, but completions are split by MPS |

```bash
sudo lspci -vv -s 03:00.0 | grep -E 'DevCap:|MaxPayload|MaxReadReq'
#   DevCap: MaxPayload 512 bytes ...
#   DevCtl: ... MaxPayload 256 bytes, MaxReadReq 512 bytes
```

## Why size matters: the overhead maths

Each TLP carries roughly 20 to 28 bytes of overhead on the wire (header, sequence number, LCRC, framing).

| Payload | Efficiency (approx.) |
|---|---|
| 64 B | ~72% |
| 128 B | ~84% |
| 256 B | ~91% |
| 512 B | ~95% |

Most PC platforms run MPS at 128 or 256 bytes, which is one reason big DMA transfers top out below the link's headline bandwidth.

## How reads get split

A 4 KB read with MRRS = 512 needs **8 read requests**. Each request comes back as one or more completions, each no larger than MPS and split at the **Read Completion Boundary** (64 or 128 bytes). With MPS = 256, a 512-byte request returns at least two completions.

## Choosing the values

- **MPS** is a path property. The OS or firmware sets each device's MPS no higher than its upstream port's, usually the smallest value in the subtree.
- **MRRS** is per device. Larger means fewer requests and higher throughput for that device, but one device's big reads can hog the root complex and add latency for others.

Linux kernel options:

| Option | Behaviour |
|---|---|
| `pci=pcie_bus_safe` | Smallest MPS supported by any device in the hierarchy |
| `pci=pcie_bus_perf` | Largest MPS each port allows; MRRS limited to MPS |
| `pci=pcie_bus_peer2peer` | 128 B everywhere so any device can talk to any other |
| `pci=pcie_bus_tune_off` | Keep whatever firmware set |

In a driver: `pcie_get_mps()`, `pcie_set_readrq()`.

## What goes wrong

- A device sends a TLP bigger than the receiver's MPS: the receiver logs a **Malformed TLP** (uncorrectable AER error) and drops it. Classic after hot-plugging a card into a slot whose port was set to a smaller MPS.
- Peer-to-peer between devices with different MPS settings fails the same way.
- An FPGA design that ignores MRRS and issues 4 KB reads anyway.

## Follow-up questions

- [What is in a PCIe TLP header?](/interview/pcie-tlp-structure/)
- [How does credit-based flow control work?](/interview/pcie-flow-control-credits/)
- [How does AER report a Malformed TLP?](/interview/pcie-aer-error-handling/)
