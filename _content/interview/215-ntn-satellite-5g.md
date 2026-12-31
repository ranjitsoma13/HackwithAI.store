---
title: What are non-terrestrial networks (NTN)? Satellite 5G and direct-to-device explained
slug: ntn-satellite-5g
topic: Interconnects & networking
level: Mid
description: Non-terrestrial networks explained - 3GPP Release 17+ support for satellites and high-altitude platforms in 5G, NB-IoT/LTE-M NTN for IoT, direct-to-device satellite messaging and data for ordinary phones, LEO vs GEO latency and Doppler challenges, transparent vs regenerative payloads, and what 6G plans for integrated terrestrial-satellite networks.
answer: Non-terrestrial networks bring cellular service from satellites and high-altitude platforms. Starting with 3GPP Release 17, 5G standards handle the long distances, delays and fast-moving satellites involved, so standard chipsets can connect directly. Low-Earth-orbit constellations now offer direct-to-device texting and limited data to ordinary smartphones, and NB-IoT/LTE-M over satellite serves remote sensors. Satellites fill coverage gaps - oceans, rural areas, disasters - rather than replacing ground networks. 6G aims to integrate terrestrial and satellite networks from the start.
field_note:
---

## Orbits

| Orbit | Altitude | One-way delay (approx.) | Notes |
|---|---|---|---|
| LEO | ~500-2,000 km | Few ms | Large constellations, fast movement, handovers |
| MEO | ~8,000-20,000 km | Tens of ms | Fewer satellites |
| GEO | ~36,000 km | ~120+ ms | Fixed position, high latency |

## Technical challenges

- **Doppler shift** from satellites moving ~7 km/s: devices pre-compensate using satellite position (ephemeris) and their GNSS location.
- **Long round-trip times**: timers and HARQ processes extended.
- **Large cells and moving beams**: frequent handovers.
- **Link budget**: phones have small antennas and limited power, so data rates are modest.

## Architectures

| Type | Satellite does | Notes |
|---|---|---|
| Transparent ("bent pipe") | Relays signal to ground station | Simpler satellites |
| Regenerative | Runs base-station functions on board | Lower latency, more complex |

## Use cases

- Emergency messaging and SOS from phones.
- IoT in agriculture, shipping, pipelines.
- Backup connectivity and coverage of remote areas.
- Maritime and aviation.

## Common mistakes

- Expecting satellite direct-to-device to match terrestrial 5G speeds.
- Ignoring regulatory spectrum issues between satellite and mobile operators.

## Follow-up questions

- [What is 5G-Advanced, and what will 6G bring?](/interview/5g-advanced-and-6g/)
- [What is Open RAN?](/interview/open-ran/)
- [What is edge computing?](/interview/edge-computing/)
