---
title: What is PAM4, and how do 112G and 224G SerDes work?
slug: pam4-and-serdes-224g
topic: Interconnects & networking
level: Senior
description: High-speed SerDes explained - serializer/deserializer basics, NRZ vs PAM4 signalling, baud rate vs bit rate, 112G and 224G per lane (56 and 112 GBaud), equalisation and DSP-based receivers, FEC, channel reach on copper and boards, power per bit, and how lanes combine into 800G and 1.6T Ethernet ports.
answer: A SerDes (serializer/deserializer) turns wide parallel data on a chip into a very fast serial signal on a pair of wires, and back again at the other end. Above roughly 50 Gb/s per lane, links switched from NRZ (two voltage levels, one bit per symbol) to PAM4 (four levels, two bits per symbol), halving the symbol rate needed. A 112G lane runs at about 56 GBaud, a 224G lane at about 112 GBaud. Because PAM4 has less margin, receivers use DSPs with heavy equalisation and links rely on forward error correction. Eight 112G lanes make an 800G port; eight 224G lanes make 1.6T.
field_note:
---

## NRZ vs PAM4

| | NRZ | PAM4 |
|---|---|---|
| Levels | 2 | 4 |
| Bits per symbol | 1 | 2 |
| Eye height | Full | ~1/3 per eye |
| SNR penalty | - | ~9.5 dB |
| Used for | Up to ~56 Gb/s lanes, PCIe ≤ 5.0 | 56G, 112G, 224G lanes, PCIe 6.0+ |

## Lane speeds

| Lane | Baud rate | Ports built from it |
|---|---|---|
| 56G PAM4 | ~28 GBaud | 200G/400G |
| 112G PAM4 | ~56 GBaud | 400G (4 lanes), 800G (8 lanes) |
| 224G PAM4 | ~112 GBaud | 800G (4 lanes), 1.6T (8 lanes) |

## Inside a modern SerDes

- **Transmitter**: FFE (feed-forward equaliser) shapes the signal.
- **Receiver**: CTLE, ADC, then DSP with FFE/DFE, clock and data recovery.
- **FEC**: Reed-Solomon codes (e.g. RS(544,514)) correct errors; raw BER of ~10^-4 to 10^-5 becomes effectively error-free.

## The reach problem

At 112 GBaud, PCB traces lose signal fast. Options: better board materials, shorter traces, cabled backplanes ("flyover" cables), retimers, linear or co-packaged optics.

## Power

SerDes power is a large share of switch and accelerator power. Energy per bit has fallen each generation, but total power still rises as bandwidth doubles.

## Common mistakes

- Confusing baud rate with bit rate.
- Assuming FEC is free; it adds latency (tens to ~100+ ns).

## Follow-up questions

- [What is 800G Ethernet?](/interview/ethernet-800g/)
- [OSFP vs QSFP-DD](/interview/osfp-vs-qsfp-dd/)
- [How do signal integrity limits shape PCIe?](/interview/pcie-signal-integrity-at-64gt/)
