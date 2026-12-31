---
title: What is 800G Ethernet, and how is it built?
slug: ethernet-800g
topic: Interconnects & networking
level: Senior
description: 800 Gigabit Ethernet explained - 8 x 100G and 4 x 200G lanes, PAM4 SerDes, IEEE 802.3df and 802.3dj, 51.2 Tb/s switch chips, OSFP and QSFP-DD800 optics, DR8 and FR4 modules, breakout, FEC and latency, power per port, and the road to 1.6T.
answer: 800G Ethernet carries 800 Gb/s per port, built by bonding electrical lanes - 8 lanes of 100 Gb/s PAM4 today, moving to 4 lanes of 200 Gb/s. IEEE standardised 800G with 100G lanes in 802.3df (2024), and 802.3dj adds 200G lanes for 800G and 1.6T. 51.2 Tb/s switch chips offer 64 ports of 800G, and optics come in OSFP or QSFP-DD800 modules. AI clusters adopted 800G first, giving each GPU its own 400-800G connection.
field_note:
---

## How the bandwidth is made

| Port speed | Lanes x rate | Signalling |
|---|---|---|
| 400G | 8 x 50G or 4 x 100G | PAM4 |
| **800G** | 8 x 100G (now) or 4 x 200G (next) | PAM4 at ~53 or ~106 GBaud |
| 1.6T | 8 x 200G | PAM4 |

Each lane is a **SerDes** (serialiser/deserialiser) on the switch chip or NIC. 100G and 200G lanes use PAM4 with strong **forward error correction** (RS-FEC), which adds a little latency.

## Switch silicon

- 51.2 Tb/s chips (Broadcom Tomahawk 5, NVIDIA Spectrum-4, Cisco Silicon One G200, Marvell) = 64 x 800G or 128 x 400G ports.
- 102.4 Tb/s chips with 200G SerDes enable 1.6T ports.

## Optics and cables

| Type | Reach | Note |
|---|---|---|
| DAC (passive copper) | ~1-2 m | Cheapest, in-rack |
| AEC / ACC (active copper) | ~3-7 m | Retimers in the cable |
| SR8 (multimode fibre) | ~50-100 m | Within a row |
| DR8 (single-mode, 8 fibres) | 500 m | Often broken out to 2 x 400G or 8 x 100G |
| FR4 / 2xFR4 | 2 km | Wavelength multiplexing |

Module form factors: **OSFP** (bigger, better cooling, common in AI clusters) and **QSFP-DD800**. An 800G pluggable draws roughly 13-18 W; **linear pluggable optics** (no DSP) and **co-packaged optics** reduce that.

## Breakout

One 800G port can be split into 2 x 400G or 8 x 100G, which helps connect 400G NICs to 800G switches or build larger, flatter networks with fewer switch tiers.

## Why AI pushed it

- A GPU like B200 needs 400-800 Gb/s of scale-out bandwidth; with 8 GPUs per server, that's 6.4 Tb/s per server.
- Higher-radix switches mean fewer tiers, lower latency and less optics in a 100,000-GPU network.

## Common mistakes

- Confusing per-lane rate with port speed.
- Ignoring optics power; in large clusters transceivers can consume megawatts.
- Mixing up 800G Ethernet with 800G InfiniBand (XDR); they share SerDes technology but differ in protocol.

## Follow-up questions

- [InfiniBand vs Ethernet for AI](/interview/infiniband-vs-ethernet/)
- [What is silicon photonics and co-packaged optics?](/interview/silicon-photonics/)
- [What is an optical interconnect?](/interview/optical-interconnect/)
