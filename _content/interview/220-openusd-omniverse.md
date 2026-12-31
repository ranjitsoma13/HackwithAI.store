---
title: What is OpenUSD, and how is it used in NVIDIA Omniverse digital twins?
slug: openusd-omniverse
topic: Emerging tech
level: Mid
description: OpenUSD explained - Pixar's Universal Scene Description for composing 3D scenes from layers and references, non-destructive edits, schemas for geometry, materials, physics and simulation, the Alliance for OpenUSD, NVIDIA Omniverse as a platform built on USD for digital twins, connectors to CAD and simulation tools, and real-time ray-traced visualisation.
answer: OpenUSD (Universal Scene Description) is a framework and file format, originally created by Pixar, for describing complex 3D scenes and combining contributions from many tools and teams. Scenes are composed from layers and references, so one team can edit lighting while another edits geometry without overwriting each other. Its schemas cover geometry, materials, cameras, physics and more, and the Alliance for OpenUSD (including Pixar, Apple, NVIDIA, Adobe and Autodesk) is standardising it. NVIDIA Omniverse is built on OpenUSD and uses it to assemble factory, robot and data center digital twins from CAD, simulation and sensor data.
field_note:
---

## Core ideas

| Concept | Meaning |
|---|---|
| Stage | The composed scene you view |
| Layer | A file contributing opinions (edits) |
| Composition | Rules for combining layers: sublayers, references, payloads, variants, inherits |
| Prim | A scene object (mesh, light, camera, transform) |
| Schema | Typed definitions (UsdGeom, UsdShade, UsdPhysics) |

Stronger layers override weaker ones without changing the original files: non-destructive collaboration.

## Why digital twins use it

- Factories and data centers combine data from many sources: architectural CAD, mechanical CAD, PLC data, robot models, sensor streams.
- USD composes them into one scene that can be updated incrementally.
- Large scenes load selectively with payloads and level-of-detail variants.

## Omniverse

- Platform and SDKs (Kit, RTX renderer, PhysX) built around USD.
- Connectors to tools such as Autodesk, Siemens, PTC and Bentley products.
- Used for factory planning, robot simulation (Isaac Sim), autonomous vehicle simulation and data center design with physical simulation.

## Beyond Omniverse

USD is used in film and VFX pipelines, Apple's AR tools (USDZ), game engines and many 3D apps.

## Common mistakes

- Treating USD as just another mesh format; its power is composition.
- Building huge flattened files instead of layered, referenced assets.

## Follow-up questions

- [What is a digital twin?](/interview/digital-twin/)
- [How do digital twins enable predictive maintenance?](/interview/predictive-maintenance-digital-twin/)
- [How does ray tracing work?](/interview/ray-tracing/)
