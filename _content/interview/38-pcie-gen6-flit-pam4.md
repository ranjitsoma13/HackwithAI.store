---
title: What changed in PCIe 6.0 - PAM4, FLIT mode and FEC?
slug: pcie-gen6-flit-pam4
topic: PCIe & DMA
level: Senior
description: PCIe 6.0 explained for interviews - why it moved to PAM4 signalling, the 256-byte FLIT layout (TLP, DLP, CRC, FEC bytes), lightweight forward error correction, per-FLIT retry, L0p, and what it means for link and controller design.
answer: PCIe 6.0 doubles the rate to 64 GT/s by switching from NRZ to PAM4 signalling - four voltage levels carrying 2 bits per symbol at the same 32 GBaud as Gen5. PAM4's smaller eyes cause far more bit errors, so Gen6 adds lightweight forward error correction and moves to fixed 256-byte FLITs, with CRC and retry handled per FLIT instead of per TLP. It also adds L0p, a low-power mode that turns off lanes without retraining.
field_note:
---

## Why PAM4

Doubling NRZ to 64 GBaud would push the signal's frequency to 32 GHz, where channel loss on a circuit board is extreme. **PAM4** keeps the symbol rate at 32 GBaud (like Gen5) and sends 2 bits per symbol using four voltage levels.

The cost: three stacked eyes, each about a third of the height of one NRZ eye, so a much worse signal-to-noise ratio. The error rate the link is allowed before correction rises from about 10^-12 to about 10^-6 per bit, which needs error correction.

## The FLIT

Every FLIT is **256 bytes**:

| Bytes | Content |
|---|---|
| 236 | TLP data (whole TLPs or pieces of them) |
| 6 | Data link layer payload (ACK/NAK, flow-control information) |
| 8 | CRC |
| 6 | FEC (three interleaved ECC groups) |

- **FEC** fixes most errors with very low added latency (a couple of nanoseconds), because it is deliberately simple.
- **CRC** catches what FEC cannot fix, and the receiver asks for a **retry of that FLIT**.
- Per-TLP sequence numbers, LCRC and start/end framing go away; the FLIT carries them once. This makes small TLPs more efficient than in Gen5.

## FLIT mode vs non-FLIT mode

- FLIT mode is **required at 64 GT/s** and also usable at lower speeds when both ends support it.
- In FLIT mode the TLP header format changes too: a new layout with optional header content instead of the old prefix system.
- A Gen6 link that trains down to Gen5 speed can keep running in FLIT mode.

## L0p

**L0p** lets a link shrink its active width (for example x16 to x4) while traffic keeps flowing, and grow it back without full retraining. Older width changes needed the link to go through Recovery and stop traffic.

## Gen7

PCIe 7.0 (128 GT/s) keeps PAM4 and FLITs and doubles the symbol rate again.

## Common mistakes

- Saying Gen6 doubled the clock. The symbol rate stayed at 32 GBaud; the bits per symbol doubled.
- Thinking FEC replaces retry. FEC handles most errors; CRC plus retry is still the backstop.
- Assuming FLIT mode only exists at 64 GT/s.

## Follow-up questions

- [What is the bandwidth of each PCIe generation?](/interview/pcie-generations-bandwidth/)
- [How does ACK/NAK replay work before FLIT mode?](/interview/pcie-ack-nak-replay/)
- [What does the LTSSM do during equalization?](/interview/pcie-ltssm/)
