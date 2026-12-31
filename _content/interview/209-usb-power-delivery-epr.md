---
title: What is USB Power Delivery, and how does EPR reach 240 W?
slug: usb-power-delivery-epr
topic: Interconnects & networking
level: Junior
description: USB Power Delivery explained - negotiating voltage and current over the USB-C CC wire, standard power range up to 100 W (20 V x 5 A), Extended Power Range up to 240 W (48 V x 5 A), PPS programmable supplies for fast phone charging, e-marked cables, safety, and what embedded designers need to know.
answer: USB Power Delivery (PD) lets a USB-C charger and device negotiate how much power to transfer. They talk over the cable's CC (configuration channel) wire: the charger advertises what it can supply, the device requests a voltage and current, and only then does the voltage rise above the default 5 V. The standard range goes up to 100 W (20 V at 5 A). Extended Power Range (EPR), added in USB PD 3.1, allows 28 V, 36 V and 48 V for up to 240 W, enough for gaming laptops and monitors. Higher currents need e-marked cables that identify their rating.
field_note:
---

## Power levels

| Range | Voltages | Max current | Max power |
|---|---|---|---|
| Default USB-C | 5 V | 1.5/3 A | 15 W |
| PD Standard Power Range (SPR) | 5, 9, 15, 20 V | 3 A (5 A with e-marked cable) | 100 W |
| PD Extended Power Range (EPR) | 28, 36, 48 V | 5 A | 140, 180, 240 W |
| PPS (programmable) | ~3.3-21 V in 20 mV steps | Set by charger | Used for direct phone battery charging |
| AVS (EPR adjustable) | 15-48 V | | |

## Negotiation

1. Cable attached; CC pins detect orientation and roles (source/sink).
2. Source sends Source Capabilities.
3. Sink sends a Request for one option.
4. Source accepts, changes voltage, sends PS_RDY.
5. EPR needs an extra entry sequence and EPR-rated cables.

## Cables

- Up to 3 A: any compliant USB-C cable.
- 5 A: requires an e-marker chip in the cable.
- EPR: cables rated for 50 V and 5 A, marked accordingly.

## For embedded designers

- Use a PD controller IC (or MCU with UCPD peripheral) to negotiate; don't hard-wire assumptions.
- Plan for the default 5 V until negotiation completes; handle hot unplug and voltage transitions.
- Protect against over-voltage if a negotiation fails or a bad charger is used.
- Dual-role devices (power banks, laptops) can switch between source and sink.

## Common mistakes

- Assuming any USB-C charger gives 20 V; it depends on capabilities and the cable.
- Using non-e-marked cables for 5 A loads.

## Follow-up questions

- [Thunderbolt 5 vs USB4](/interview/thunderbolt-5-vs-usb4/)
- [How does USB4 tunneling work?](/interview/usb4-tunneling/)
- [What is a VRM?](/interview/vrm-motherboard-power/)
