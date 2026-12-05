---
title: What is in a PCIe TLP header?
slug: pcie-tlp-structure
topic: PCIe & DMA
level: Mid
description: PCIe Transaction Layer Packet structure - 3DW vs 4DW headers, Fmt and Type, Length, Requester ID, Tag, byte enables, completions, MPS, MRRS and why small TLPs waste bandwidth.
answer: A TLP has a 3 or 4 DW header, an optional data payload, and an optional ECRC. The header's Fmt/Type fields say what the packet is (memory read, write, config, completion, message), Length gives the payload in DWs, and requests carry a Requester ID and Tag so the completer can send completions back. 4 DW headers are used for 64-bit addresses.
field_note:
---

## Layout

```
+-----------------------+-------------------+-----------+
| Header: 3 or 4 DW     | Data: 0-1024 DW   | ECRC (opt)|
+-----------------------+-------------------+-----------+
```

On the wire the data link layer adds a sequence number in front and a 4-byte LCRC behind, and the physical layer adds framing.

## Key header fields (memory request)

| Field | What it means |
|---|---|
| **Fmt** | 3 DW or 4 DW header, with or without data |
| **Type** | MRd, MWr, CfgRd0/1, CfgWr0/1, IORd/Wr, Msg, Cpl/CplD, AtomicOps |
| **TC** | Traffic class, mapped to a virtual channel |
| **Attr** | Relaxed Ordering, No Snoop, ID-based Ordering |
| **TD / EP** | ECRC present / poisoned data |
| **Length** | Payload size in DWs (1 DW = 4 bytes; 0 means 1024) |
| **Requester ID** | Bus/Device/Function of the requester |
| **Tag** | Identifies this outstanding request (10-bit tags allow up to 768 outstanding) |
| **First/Last DW BE** | Byte enables, for transfers that don't start or end on a DW boundary |
| **Address** | 32-bit (3 DW header) or 64-bit (4 DW header) |

## Completions

A non-posted request gets one or more **completions** routed back by Requester ID. A completion header has the Completer ID, Requester ID, Tag, Byte Count remaining, Lower Address and a **status**:

- **SC** - successful completion
- **UR** - unsupported request
- **CA** - completer abort
- **CRS** - configuration request retry status (device not ready yet after reset)

A large read can be split into several completions on **Read Completion Boundary** (RCB, 64 or 128 bytes) boundaries. The requester matches them by Tag and reassembles.

## Size limits that matter for performance

- **MPS (Max Payload Size):** largest payload in any TLP, 128 to 4096 bytes. Must be set consistently along the path; Linux picks it at enumeration (`pci=pcie_bus_safe`, `pcie_bus_perf`).
- **MRRS (Max Read Request Size):** largest read a device may request in one TLP.

Every TLP carries about **20 to 30 bytes** of overhead (framing, sequence number, 12 to 16 byte header, LCRC, optional ECRC). With MPS = 128 bytes and a 4 DW header, about 20% of the link goes to overhead. With 256 bytes it's about 10%. That is why MPS is a common tuning knob for NVMe and NICs.

```bash
lspci -vv -s 01:00.0 | grep -E 'MaxPayload|MaxReadReq'
```

## Common mistakes

- Saying Length is in bytes. It is in **DWs**; byte enables trim the ends.
- Forgetting that writes don't get completions, so the requester never learns that a write failed. Errors show up through AER instead.
- Assuming MRRS limits the completion size. Completions are limited by MPS and split on RCB.

## Follow-up questions

- [Posted vs non-posted transactions](/interview/pcie-posted-vs-non-posted/)
- [How credit-based flow control works](/interview/pcie-flow-control-credits/)
- [What happens when a completion comes back with UR or CA?](/interview/pcie-aer-error-handling/)
