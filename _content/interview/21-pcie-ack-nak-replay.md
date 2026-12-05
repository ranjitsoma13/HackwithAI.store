---
title: How does PCIe ACK/NAK and replay work?
slug: pcie-ack-nak-replay
topic: PCIe & DMA
level: Senior
description: The PCIe data link layer retry protocol - sequence numbers, LCRC, the replay buffer, ACK coalescing, NAK, the replay timer, REPLAY_NUM rollover, and the AER errors each failure produces.
answer: The data link layer gives every TLP a 12-bit sequence number and an LCRC and keeps a copy in a replay buffer. The receiver checks the LCRC and sequence, then sends an ACK (which can cover several TLPs) or a NAK. On a NAK or a replay timer timeout the sender resends everything after the last ACKed TLP. If replays keep failing, the link goes to Recovery to retrain.
field_note:
---

## Transmit side

1. Assign the next **sequence number** (12 bits, wraps at 4096).
2. Compute a 32-bit **LCRC** over the sequence number and TLP.
3. Put a copy in the **replay buffer** and start the **replay timer** if it isn't running.
4. Send it.

When an ACK for sequence N arrives, every TLP up to and including N is purged from the buffer. ACKs are **cumulative**, so one ACK can cover many TLPs.

## Receive side

For each TLP it checks:

- **LCRC good and sequence number = expected:** accept, pass up, schedule an ACK. ACKs are **coalesced** and sent when the ACK latency timer expires, to save bandwidth.
- **LCRC bad**, or sequence number **ahead** of expected (a TLP was lost): discard, send a **NAK** with the last good sequence number. Only one NAK until a good TLP arrives.
- Sequence number **behind** expected (a duplicate from a replay): discard and ACK it again.

## Replay

The sender replays **all** unACKed TLPs, in order, when:

- it receives a **NAK**, or
- the **replay timer** expires (for example the ACK itself was lost).

A 2-bit **REPLAY_NUM** counts consecutive replays of the same TLP. When it **rolls over** (after the fourth replay fails), the data link layer tells the physical layer to retrain: the LTSSM goes to **Recovery**. This is a big reason links with marginal signal integrity drop speed.

## How it looks in AER

These are all **correctable** errors in the AER Correctable Error Status register:

| Bit | Meaning |
|---|---|
| Receiver Error | Physical layer symbol/framing error |
| Bad TLP | LCRC failure or bad sequence number |
| Bad DLLP | DLLP CRC failure |
| Replay Timer Timeout | No ACK/NAK before the timer expired |
| REPLAY_NUM Rollover | Replays failed repeatedly, link retrained |

```bash
# Counters per device in recent kernels
cat /sys/bus/pci/devices/0000:01:00.0/aer_dev_correctable
```

A slow trickle of Bad TLP is normal on a long channel. A steady rise usually means signal integrity trouble: a bad riser, cable, or equalization.

## Gen6 and FLIT mode

At 64 GT/s PAM4 the raw error rate is much higher, so Gen6 adds a lightweight **FEC** per FLIT to correct most errors, and does **retry per FLIT** rather than per TLP. The ACK/NAK idea stays, at a different granularity.

## Common mistakes

- Saying ACK/NAK is end to end. It is **per link**; a switch ACKs the TLP itself and forwards it on its own link.
- Saying replays cause uncorrectable errors. Replay is **invisible to software**, apart from latency and correctable error counters.
- Confusing ACK/NAK with completions. Writes are ACKed at every hop but never get a completion.

## Follow-up questions

- [What are the three layers of the PCIe stack?](/interview/pcie-protocol-layers/)
- [What does the LTSSM do in Recovery?](/interview/pcie-ltssm/)
- [How does AER classify errors?](/interview/pcie-aer-error-handling/)
