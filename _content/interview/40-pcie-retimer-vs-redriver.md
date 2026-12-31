---
title: What is the difference between a PCIe retimer and a redriver?
slug: pcie-retimer-vs-redriver
topic: PCIe & DMA
level: Mid
description: PCIe retimers vs redrivers - analog equalization vs full clock and data recovery, channel loss budgets at Gen4 and Gen5, latency, link training participation, when each one is needed, and how they differ from switches.
answer: A redriver is an analog amplifier and equalizer. It boosts a weak signal but also boosts the noise and jitter, adds almost no latency, and knows nothing about the protocol. A retimer recovers the clock and data, then sends a fresh, clean signal. It takes part in link training and equalization, resets the channel loss budget, and adds some latency. At Gen4 and Gen5, long traces and connectors often need retimers.
field_note:
---

## Side by side

| | Redriver | Retimer |
|---|---|---|
| Works on | Analog signal (CTLE equalization, gain) | Recovered bits: full clock and data recovery |
| Protocol aware? | No | Yes: takes part in LTSSM and equalization |
| Jitter and noise | Passed on, even amplified | Removed; a fresh signal is sent |
| Loss budget | Extends it a little | Splits the channel into two full budgets |
| Latency | Sub-nanosecond | Tens of nanoseconds |
| Visible to software? | No | Not in config space; usually has SMBus/I2C registers |
| Cost and power | Low | Higher |

## Why they became necessary

The faster the link, the more a board trace loses. Typical channel loss budgets:

| Gen | Rate | Loss budget (approx.) |
|---|---|---|
| 3 | 8 GT/s | ~22 dB |
| 4 | 16 GT/s | ~28 dB |
| 5 | 32 GT/s | ~36 dB |

At Gen4 and Gen5, a long motherboard trace plus a riser and a connector can exceed the budget. Servers with GPUs and NVMe at the front of the chassis often need a retimer on the motherboard or the riser.

## How a retimer joins link training

- The specification allows **up to two retimers** on one link.
- During equalization each retimer tunes both of its sides, so equalization covers two separate channel segments instead of one long one.
- Retimers forward training sets and adjust certain bits so both ends know a retimer is present.

## Redrivers today

Redrivers still work for shorter reaches and for Gen3 and some Gen4 designs. But because they don't take part in equalization, the end devices tune their equalization as if the redriver were part of the channel, and that is hard to get right at high speeds.

## Retimer vs switch

A switch also regenerates the signal, but it is a full PCIe component: it has ports, config space and bus numbers, routes packets, and fans one link out to many. A retimer is transparent and only extends one link.

## Common mistakes

- Treating a redriver as a cheaper retimer. It cannot remove jitter.
- Forgetting retimer latency in a latency-sensitive design.
- Calling a retimer a switch. It has no routing or config space.

## Follow-up questions

- [What is the bandwidth of each PCIe generation?](/interview/pcie-generations-bandwidth/)
- [A link trains at Gen1 x1 instead of Gen3 x4. How do you debug it?](/interview/pcie-link-downtraining/)
- [What does LTSSM equalization do?](/interview/pcie-ltssm/)
