---
title: What are the three layers of the PCIe protocol stack?
slug: pcie-protocol-layers
topic: PCIe & DMA
level: Junior
description: The PCIe transaction, data link and physical layers explained - what each layer adds to a packet, what it is responsible for, and how encoding changed from Gen1 to Gen6.
answer: The transaction layer builds and consumes TLPs (reads, writes, completions, messages) and handles flow control credits. The data link layer adds a sequence number and LCRC and guarantees reliable delivery with ACK/NAK replay. The physical layer does framing, encoding, scrambling, lane striping and link training (LTSSM).
field_note:
---

## The stack on one slide

| Layer | Unit | Adds | Responsible for |
|---|---|---|---|
| Transaction | TLP | Header (3 or 4 DW), optional ECRC | Request/completion protocol, routing, ordering, flow control credits |
| Data link | DLLP + wrapped TLPs | 12-bit sequence number, 32-bit LCRC | Reliable delivery: ACK/NAK, replay buffer, link power DLLPs |
| Physical | Symbols / blocks | Framing tokens, encoding, scrambling | Electrical signalling, lane striping, link training and speed changes |

A TLP is built at the transaction layer, wrapped by the data link layer, and framed and serialised by the physical layer. The receiver strips the layers in reverse order.

## Transaction layer

- Builds **TLPs**: memory read/write, config read/write, I/O, messages, completions, AtomicOps.
- Splits requests into **posted** and **non-posted** and tracks outstanding non-posted requests by Tag.
- Enforces **ordering rules** between posted, non-posted and completion traffic.
- Owns **credit-based flow control**: it never sends a TLP unless the receiver has advertised buffer space.

## Data link layer

- Adds a **sequence number** and **LCRC** to every TLP.
- Keeps each sent TLP in a **replay buffer** until the receiver ACKs it; a NAK or a timeout causes a replay.
- Sends its own small packets, **DLLPs**: ACK/NAK, flow-control updates (InitFC/UpdateFC), and power management requests.
- DLLPs are link-local: they never pass through a switch.

## Physical layer

- **Encoding:** 8b/10b at Gen1/Gen2 (20% overhead), 128b/130b at Gen3 to Gen5 (~1.5%). Gen6 moves to **PAM4** signalling with fixed 256-byte **FLITs** protected by FEC plus CRC.
- **Scrambling** to keep the signal DC-balanced and spread the spectrum.
- **Lane striping** across x1 to x16 links, and de-skew at the receiver.
- **LTSSM**: detects the partner, trains the link, negotiates width and speed, handles equalization and low-power states.

| Gen | Rate per lane | Encoding | ~Usable per lane, each direction |
|---|---|---|---|
| 1 | 2.5 GT/s | 8b/10b | 250 MB/s |
| 2 | 5 GT/s | 8b/10b | 500 MB/s |
| 3 | 8 GT/s | 128b/130b | ~985 MB/s |
| 4 | 16 GT/s | 128b/130b | ~1.97 GB/s |
| 5 | 32 GT/s | 128b/130b | ~3.94 GB/s |
| 6 | 64 GT/s | PAM4, FLIT + FEC | ~7.5 GB/s |

These are raw link numbers. Real throughput is lower because of TLP header overhead, DLLP traffic and payload size.

## Common mistakes

- Saying the **transaction layer** detects bit errors. Link errors are caught by the **LCRC** at the data link layer. ECRC is an optional end-to-end check at the transaction layer.
- Thinking ACK/NAK runs end to end. It is **per link**; each switch hop has its own replay buffer.
- Forgetting that Gen6 changed the framing (FLIT mode), not just the speed.

## Follow-up questions

- [What fields are in a TLP header?](/interview/pcie-tlp-structure/)
- [How does ACK/NAK replay work?](/interview/pcie-ack-nak-replay/)
- [How does credit-based flow control work?](/interview/pcie-flow-control-credits/)
- [What does the LTSSM do?](/interview/pcie-ltssm/)
- [What is the bandwidth of each PCIe generation?](/interview/pcie-generations-bandwidth/)
