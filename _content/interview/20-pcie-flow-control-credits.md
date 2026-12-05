---
title: How does PCIe credit-based flow control work?
slug: pcie-flow-control-credits
topic: PCIe & DMA
level: Senior
description: PCIe flow control credits explained - PH, PD, NPH, NPD, CplH and CplD, InitFC and UpdateFC DLLPs, credit units, infinite completion credits, and how credit starvation limits throughput.
answer: Each receiver advertises how much buffer space it has, in credits, separately for posted, non-posted and completion headers and data. The transmitter only sends a TLP if it has enough credits for both the header and the payload, and the receiver returns credits with UpdateFC DLLPs as it frees buffers. This means PCIe never drops a TLP for lack of buffer space.
field_note:
---

## Six credit types

Per virtual channel, each receiver tracks:

| Credit | Covers |
|---|---|
| **PH** / **PD** | Posted request headers / data (memory writes, messages) |
| **NPH** / **NPD** | Non-posted request headers / data (reads, config, AtomicOps) |
| **CplH** / **CplD** | Completion headers / data |

- **1 header credit** = one TLP header (plus ECRC).
- **1 data credit** = 4 DW = **16 bytes** of payload.

A 256-byte memory write costs 1 PH and 16 PD credits.

## The protocol

1. **Init:** after the link reaches L0, both sides exchange **InitFC1/InitFC2 DLLPs** to advertise their initial credits. A value of 0 means **infinite**.
2. **Send:** the transmitter keeps a running count of credits consumed. It sends a TLP only if enough credits remain for both header and data. Otherwise that TLP waits; other types may still go if ordering rules allow.
3. **Return:** as the receiver's transaction layer drains its buffers, it sends **UpdateFC DLLPs** with the new credit limit. The counters are modular, so the transmitter compares "consumed" against "limit".

Flow control is **per link** and lives in the transaction layer, but the update packets are DLLPs.

## Infinite completion credits

An endpoint must advertise **infinite completion credits**. It only issues reads it has buffer space to receive, so it must never refuse its own completions. If completions could block, a read could deadlock the link.

The practical result: **a device's outstanding read size is limited by its own completion buffer**, not by flow control. This is a real design constraint for DMA engines.

## Why it shows up as a performance problem

- **Too few posted data credits** at a root port or switch: a fast DMA writer stalls waiting for UpdateFC, and throughput drops even though the link is idle part of the time.
- **Credit return latency:** credits come back only after a round trip, so the receiver needs enough buffering for the **bandwidth-delay product** of the link. Long retimer chains and higher speeds make this worse.
- **Small TLPs** eat header credits before data credits run out.

Analyzer traces show this as gaps between TLPs while the transmitter waits for UpdateFC.

## Common mistakes

- Thinking PCIe drops packets when buffers are full, like Ethernet. It never sends without credits.
- Mixing up flow control (buffer space, transaction layer) with ACK/NAK (link reliability, data link layer).
- Forgetting the six types are separate: running out of NPH blocks reads but not writes. This is how writes can pass reads.

## Follow-up questions

- [Posted vs non-posted ordering rules](/interview/pcie-posted-vs-non-posted/)
- [How does ACK/NAK replay work?](/interview/pcie-ack-nak-replay/)
- What happens if a receiver sees a TLP that exceeds its advertised credits? (Receiver Overflow, a fatal error by default.)
