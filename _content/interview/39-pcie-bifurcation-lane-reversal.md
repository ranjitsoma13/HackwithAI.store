---
title: What are PCIe lane bifurcation, lane reversal and polarity inversion?
slug: pcie-bifurcation-lane-reversal
topic: PCIe & DMA
level: Mid
description: PCIe link width explained - x1 to x16 links, how width is negotiated, bifurcation of an x16 root port into x8x8 or x4x4x4x4, lane reversal and polarity inversion for board routing, and how to check them in Linux.
answer: Bifurcation splits one wide root port into several narrower links, such as x16 into four x4, so one slot can host several devices without a switch; the root complex and firmware must support it. Lane reversal lets lane 0 on one end connect to the highest lane on the other, and polarity inversion lets a lane's D+ and D- be swapped; both are detected during link training so board designers can route traces more easily.
field_note:
---

## Link width basics

- A link is x1, x2, x4, x8 or x16 lanes. Each lane is one transmit pair and one receive pair.
- During training (the Configuration state of the LTSSM) both ends agree on the widest width they both support and that actually works.
- A **physical x16 slot may be wired as x4 or x8**. `LnkCap` shows what the port can do; `LnkSta` shows what was negotiated.

```bash
sudo lspci -vv -s 03:00.0 | grep -E 'LnkCap|LnkSta'
#  LnkCap: Port #0, Speed 16GT/s, Width x16
#  LnkSta: Speed 16GT/s, Width x8 (downgraded)
```

## Bifurcation

An x16 root port can often be split into **x8x8**, **x8x4x4** or **x4x4x4x4**.

- Use case: a passive carrier card with four M.2 NVMe drives in one x16 slot.
- Needs: root complex support for that split, and the setting enabled in BIOS or firmware. The card has no switch, so the host has to provide four separate root ports.
- Without bifurcation enabled, the host trains one link on lanes 0-3 and you see **only the first drive**.
- Alternative: a card with its own **PCIe switch** works in any slot, at extra cost and power.

## Lane reversal

- Lane numbering on one end may be the reverse of the other (lane 0 to lane 15, lane 1 to lane 14 and so on).
- It is detected during the Configuration state and handled in hardware.
- It exists so layout engineers don't need to cross every trace on the board.

## Polarity inversion

- Inside one lane, D+ and D- can be swapped.
- The receiver detects inverted training sequences during the **Polling** state and flips the bits.
- Allowed per lane, independently, at every speed.

Neither of these swaps transmit with receive. TX on one end must always connect to RX on the other.

## When lanes fail

If some lanes don't train, the link comes up **narrower** (for example x16 becomes x8 or x4). That points at a connector, a damaged trace, or a reversal the device doesn't support.

## Common mistakes

- Expecting a passive quad-M.2 card to show four drives without enabling bifurcation.
- Confusing lane reversal (order of lanes) with polarity inversion (inside one lane).
- Assuming every device supports lane reversal; check the datasheet before relying on it in layout.

## Follow-up questions

- [A link trains at Gen1 x1 instead of Gen3 x4. How do you debug it?](/interview/pcie-link-downtraining/)
- [What does the LTSSM do in Polling and Configuration?](/interview/pcie-ltssm/)
- [What is the difference between a retimer and a redriver?](/interview/pcie-retimer-vs-redriver/)
