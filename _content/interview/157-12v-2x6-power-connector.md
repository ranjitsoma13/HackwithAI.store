---
title: What is the 12V-2x6 GPU power connector, and why did 12VHPWR connectors melt?
slug: 12v-2x6-power-connector
topic: GPUs & NVIDIA
level: Junior
description: The 12V-2x6 and 12VHPWR GPU power connectors explained - one 16-pin connector carrying up to 600 W, sense pins, why some connectors overheated (partial insertion, uneven current per pin, small safety margin), what changed in 12V-2x6, and safe installation practices for high-power GPUs like the RTX 5090.
answer: 12VHPWR, introduced with the RTX 40 series, is a 16-pin connector (12 power pins plus 4 sense pins) that delivers up to 600 W to a GPU from one cable, replacing several 8-pin PCIe connectors. Some connectors melted, mainly when plugs were not fully inserted or when current spread unevenly across pins, because the design has a small safety margin at 600 W. The revised 12V-2x6 connector shortens the sense pins and lengthens the power pins so a card won't draw full power unless the plug is fully seated. Careful installation remains important on 575-600 W cards.
field_note:
---

## The connector

| Item | Detail |
|---|---|
| Pins | 12 power (6 x 12 V, 6 x ground) + 4 sense |
| Max power | 600 W (sense pins tell the GPU what the cable/PSU can supply: 150, 300, 450 or 600 W) |
| Per-pin current at 600 W | ~8.3 A, near the terminal rating |
| Replaces | Up to four 8-pin PCIe connectors (150 W each) |

## Why some melted

- **Partial insertion**: a plug not fully latched has high contact resistance; heat builds up at the pins.
- **Uneven current**: if some pins carry more than their share, they exceed their rating. GPUs that combine all 12 V pins into one rail can't detect this.
- **Small margin**: the old 8-pin connector was rated far above 150 W; 12VHPWR runs much closer to its limit.
- **Tight bends** near the connector can loosen contacts.

## What 12V-2x6 changed

- Sense pins are shorter and power pins longer, so the sense signal disconnects first if the plug is loose and the card limits power.
- Same mating shape; cables are largely compatible.

## Safe practice

- Push the connector until it clicks and no gap is visible.
- Avoid sharp bends within a few centimetres of the plug.
- Use a native ATX 3.x power supply cable rather than daisy-chained adapters.
- Check the connector periodically on 450 W+ cards; some PSUs and tools now monitor per-pin current.

## Common mistakes

- Using cheap extension adapters.
- Ignoring discoloration or a burning smell.

## Follow-up questions

- [GeForce RTX 5090 vs RTX 5080](/interview/nvidia-rtx-5090-vs-5080/)
- [What is a VRM?](/interview/vrm-motherboard-power/)
- [Consumer vs data center GPUs](/interview/consumer-vs-datacenter-gpu/)
