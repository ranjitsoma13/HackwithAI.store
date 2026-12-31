---
title: What are linear pluggable optics (LPO), and how do they differ from DSP transceivers?
slug: linear-pluggable-optics-lpo
topic: Semiconductors & chipmaking
level: Senior
description: Linear pluggable optics explained - removing the DSP retimer from optical transceivers, relying on the host switch SerDes to equalise, power and latency savings, LRO (linear receive optics) as a middle ground, interoperability limits, reach, and how LPO compares with DSP-based modules and co-packaged optics.
answer: A conventional 400G or 800G optical transceiver contains a DSP chip that retimes and equalises the electrical signal before driving the laser and after the photodetector. Linear pluggable optics remove that DSP and use only linear analog drivers and amplifiers, relying on the powerful SerDes in the host switch or NIC to clean up the signal. That cuts module power substantially and lowers latency, but it only works when host and module are designed and tested together and over shorter reaches. Linear receive optics (LRO) keep a DSP on one direction as a compromise.
field_note:
---

## Three approaches

| | DSP-based pluggable | LPO | Co-packaged optics |
|---|---|---|---|
| DSP in module | Yes (both directions) | No | No module; optics in package |
| Power | Highest | Roughly half or less of DSP module | Lowest |
| Latency | Adds DSP delay | Lower | Lowest |
| Interoperability | Standardised, multi-vendor | Needs tuned host + module pairs | Vendor-specific |
| Serviceability | Hot-swappable | Hot-swappable | Harder |

## Why remove the DSP

- The DSP is a large share of module power at 100G/200G per lane.
- Switch SerDes already include strong equalisation (FFE, CTLE, DFE).
- For short links inside AI clusters (within a row), the channel is good enough.

## Limits

- Channel budget: the host SerDes must compensate for the board trace, connector and the optics together.
- Reach: best for short-reach links (tens to a few hundred metres).
- Interop testing: mixing module and switch vendors is risky; LPO MSA groups define specifications to help.
- Harder at 200G per lane, where signal margins shrink further.

## LRO middle ground

Linear receive optics keep a DSP on the transmit side and go linear on receive, trading some power savings for more robustness.

## Common mistakes

- Assuming any switch works with any LPO module.
- Comparing module power without counting extra host SerDes power.

## Follow-up questions

- [What are co-packaged optics?](/interview/co-packaged-optics-cpo/)
- [OSFP vs QSFP-DD](/interview/osfp-vs-qsfp-dd/)
- [What is PAM4 and 224G SerDes?](/interview/pam4-and-serdes-224g/)
