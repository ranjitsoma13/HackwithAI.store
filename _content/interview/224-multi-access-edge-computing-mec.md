---
title: What is multi-access edge computing (MEC)?
slug: multi-access-edge-computing-mec
topic: Emerging tech
level: Mid
description: Multi-access edge computing explained - running applications inside or next to mobile operator networks, ETSI MEC standards and APIs, 5G user plane function (UPF) local breakout, latency benefits, use cases (industrial automation, video analytics, cloud gaming, V2X), private 5G, hyperscaler edge zones, and challenges.
answer: Multi-access edge computing puts compute and storage inside the telecom network - at cell sites, central offices or regional hubs - so applications run close to mobile and fixed users instead of in distant cloud regions. In 5G, a local user plane function routes selected traffic straight to the edge servers, cutting latency to a few milliseconds and keeping data local. ETSI standardises MEC APIs that expose network information such as location and radio conditions. It's used for factory automation on private 5G, video analytics, AR, cloud gaming and connected vehicles.
field_note:
---

## How traffic reaches the edge

```
device -> radio -> local UPF (breakout) -> MEC servers
                                  \-> core network -> internet/cloud (other traffic)
```

## What MEC adds over generic edge

| Feature | Benefit |
|---|---|
| Local breakout in 5G core | Low latency, data stays on site |
| Network information APIs | Location, radio quality, bandwidth hints |
| Mobility support | Application state follows users between edge sites |
| Operator integration | Billing, QoS, network slicing |

## Deployment options

- **Operator edge**: telco data centers near cities.
- **Hyperscaler edge zones** inside operator networks (cloud providers' wavelength/edge services).
- **On-premises private 5G** with MEC in factories, ports, mines and campuses.

## Use cases

- Machine vision and robot control on factory floors.
- Video analytics for safety and retail.
- AR/VR offload and cloud gaming.
- V2X and smart traffic systems.

## Challenges

- Many small sites are costly to run and maintain.
- Application portability across operators.
- Business models: who pays for edge capacity.
- Latency benefit only matters if the app truly needs it.

## Common mistakes

- Assuming MEC is required for all low-latency apps; a nearby cloud region is often enough.
- Ignoring orchestration complexity across many sites.

## Follow-up questions

- [What is edge computing?](/interview/edge-computing/)
- [Kubernetes at the edge](/interview/kubernetes-at-the-edge/)
- [What is Open RAN?](/interview/open-ran/)
