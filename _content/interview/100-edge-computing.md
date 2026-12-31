---
title: What is edge computing, and how is it different from cloud computing?
slug: edge-computing
topic: Emerging tech
level: Junior
description: Edge computing explained - processing data close to where it is generated, device edge vs on-premises edge vs network (telco) edge, benefits for latency, bandwidth, privacy and resilience, typical hardware and software (Kubernetes at the edge), use cases, and how edge and cloud work together.
answer: Edge computing processes data close to where it is created - on the device, in a factory or store, or at a nearby cell site - instead of sending everything to a distant cloud data center. That reduces latency, saves network bandwidth, keeps sensitive data local and keeps working if the connection drops. The cloud is still used for heavy processing, long-term storage, training models and managing the fleet, so most real systems are a hybrid of edge and cloud.
field_note:
---

## Where "the edge" is

| Tier | Example | Latency to user |
|---|---|---|
| Device edge | Phone, camera, car, robot | Microseconds to ms |
| On-premises edge | Server in a factory, hospital, store | ~1-5 ms |
| Network / telco edge | Compute at cell sites or metro data centers (MEC) | ~5-20 ms |
| Regional cloud | Hyperscale data center | ~20-100+ ms |

## Why use it

- **Latency**: industrial control, AR/VR, autonomous machines.
- **Bandwidth**: a few hundred video cameras would overwhelm an uplink; analyse locally and send results.
- **Privacy and sovereignty**: keep patient or customer data on site.
- **Resilience**: a store or ship keeps working offline.

## Typical stack

- Hardware: rugged small servers, gateways, embedded AI modules, sometimes with GPUs.
- Software: containers and lightweight Kubernetes (K3s, MicroK8s, KubeEdge), plus fleet management from the cloud.
- Data: local buffering, filtering and aggregation before upload.

## Use cases

- Manufacturing quality inspection with computer vision.
- Retail checkout-free stores and inventory tracking.
- Smart grids and energy management.
- Content caching and CDN (one of the oldest edge workloads).
- 5G applications using multi-access edge computing.

## Challenges

- Managing and updating thousands of distributed sites securely.
- Limited power, space and cooling at each site.
- Physical security; devices are outside protected data centers.

## Common mistakes

- Assuming the edge replaces the cloud; they complement each other.
- Underestimating fleet management and security effort.
- Placing compute at the edge without a clear latency, bandwidth or privacy reason.

## Follow-up questions

- [What is edge AI?](/interview/edge-ai/)
- [5G-Advanced and 6G](/interview/5g-advanced-and-6g/)
- [What is a hyperscale data center?](/interview/hyperscale-data-center/)
