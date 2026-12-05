---
title: What does the PCIe LTSSM do during link training?
slug: pcie-ltssm
topic: PCIe & DMA
level: Senior
description: The PCIe Link Training and Status State Machine - Detect, Polling, Configuration, L0, Recovery, equalization, low-power states, and how to debug a link that won't train or trains at the wrong speed.
answer: The LTSSM brings a link up and keeps it up. It detects a receiver (Detect), gets bit and symbol lock with TS1/TS2 ordered sets at 2.5 GT/s (Polling), negotiates width and lane numbers (Configuration), and enters L0 to carry traffic. Speed changes, equalization and error recovery happen in Recovery. It also manages L0s, L1 and L2, Hot Reset, Disabled and Loopback.
field_note:
---

## The main path

```
Detect -> Polling -> Configuration -> L0
                                       |  ^
                                       v  |
                                     Recovery  (speed change, EQ, errors)
```

| State | What happens |
|---|---|
| **Detect** | Transmitter checks for a receiver's termination on each lane. No partner, no training. |
| **Polling** | Exchange **TS1/TS2 ordered sets**, get bit lock and symbol/block lock, set polarity. Always at **2.5 GT/s**. |
| **Configuration** | Agree on **link width**, lane numbering and **lane reversal**. Link number assigned. |
| **L0** | Normal operation. Data link layer comes up and exchanges InitFC. |
| **Recovery** | Retrain without going back to Detect: change speed, run equalization, or recover from errors. |

## Getting to full speed

A link **always trains at Gen1** first. Both sides advertise their supported speeds in TS1/TS2. Then the LTSSM goes **L0 → Recovery → L0** to switch to a higher rate.

From Gen3 on, moving to 8 GT/s and up requires **equalization**, done in the Recovery.Equalization substate in four phases:

- **Phase 0/1:** downstream port sends transmitter presets; both sides get to a working error rate.
- **Phase 2/3:** each side tunes the other's transmitter coefficients until its receiver eye is good.

Equalization failure is a classic cause of a link that trains at Gen3 instead of Gen4/Gen5.

## Other states

- **L0s:** fast, one direction standby (removed from Gen6 FLIT mode).
- **L1:** both directions idle; exit needs Recovery. With L1 PM substates (L1.1/L1.2) the clocks and PLLs can turn off too.
- **L2/L3:** main power off (aux power / no power).
- **Hot Reset:** in-band reset, triggered by the Secondary Bus Reset bit on the bridge above.
- **Disabled:** link held down by software (Link Disable bit).
- **Loopback:** test mode for compliance and lab debug.

## Debugging from software

```bash
lspci -vv -s 01:00.0 | grep -E 'LnkCap|LnkSta'
#  LnkCap: Speed 16GT/s, Width x16
#  LnkSta: Speed 8GT/s (downgraded), Width x8 (downgraded)
```

- **Link Status:** current speed and negotiated width; the Link Training bit shows training in progress.
- **Link Control:** Retrain Link bit to force Recovery; Target Link Speed in Link Control 2 to cap the speed.
- **AER/Lane Error Status:** which lanes saw errors.
- Many root ports have vendor registers showing the current LTSSM state. Stuck in Detect means no receiver seen; stuck cycling Polling/Configuration often means a lane or reference clock problem.

## Common mistakes

- Thinking the link trains directly at its top speed.
- Thinking Recovery means something broke. It is also the normal path for every **speed change**.
- Forgetting the downstream port drives equalization. Fixing the endpoint alone may not help.

## Follow-up questions

- [Why does a PCIe link train at a lower width or speed?](/interview/pcie-link-downtraining/)
- [What triggers Recovery from the data link layer?](/interview/pcie-ack-nak-replay/)
- [What are L1 substates and ASPM?](/interview/pcie-power-management/)
