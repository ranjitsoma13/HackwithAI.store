---
title: What is a digital twin?
slug: digital-twin
topic: Emerging tech
level: Junior
description: Digital twins explained - virtual models of physical assets, processes or systems kept in sync with real data, the parts (sensors, data pipeline, simulation, visualisation), uses in manufacturing, data centers, cities and healthcare, platforms like NVIDIA Omniverse, and the difference from ordinary simulation.
answer: A digital twin is a virtual model of a physical object, process or system that is continuously updated with real-world data from sensors. Unlike a one-off simulation, it stays in sync with the real thing, so engineers can monitor it, predict failures, test changes safely and optimise operations. Factories, power grids, data centers, aircraft engines, cities and even human organs are being modelled this way, increasingly with physics simulation and AI combined.
field_note:
---

## Simulation vs digital twin

| | Simulation | Digital twin |
|---|---|---|
| Data | Assumed inputs | Live data from the real asset |
| Lifetime | Run once for a design question | Lives alongside the asset for years |
| Direction | One way | Two way: insights can feed back to control the asset |
| Example | Crash test simulation of a new car | A model of a specific running wind turbine |

## The building blocks

1. **Sensors and IoT**: temperature, vibration, position, power, cameras.
2. **Data pipeline**: streaming data to the twin (edge gateways, cloud, time-series databases).
3. **Model**: physics simulation, CAD geometry, machine learning, or a mix.
4. **Visualisation**: 3D views, dashboards, AR/VR.
5. **Actions**: alerts, maintenance tickets, or automated control changes.

## Where they are used

- **Manufacturing**: plan and validate production lines before building them; spot bottlenecks.
- **Predictive maintenance**: detect bearing wear in motors or turbines before failure.
- **Data centers**: model airflow, power and cooling before installing new GPU racks.
- **Robotics and autonomous vehicles**: train and test in simulated worlds (sim-to-real).
- **Cities and infrastructure**: traffic, utilities, building energy use.
- **Healthcare**: patient-specific models of hearts or treatments (research stage).

## Platforms and standards

NVIDIA Omniverse (built on OpenUSD), Siemens Xcelerator, Azure Digital Twins, AWS IoT TwinMaker, Dassault 3DEXPERIENCE and others. **OpenUSD** is becoming a common format for exchanging 3D scene data.

## Challenges

- Keeping data accurate and synchronised; a stale twin gives wrong answers.
- Integrating data from many vendors and systems.
- Cost of building high-fidelity models; start with the decisions that matter.
- Security, since twins connect to operational systems.

## Common mistakes

- Calling any 3D model or dashboard a digital twin.
- Building maximum fidelity everywhere instead of focusing on decisions.
- Ignoring how the twin's insights will actually change operations.

## Follow-up questions

- [What are robotics and autonomous systems built from?](/interview/robotics-autonomous-systems/)
- [What is edge computing?](/interview/edge-computing/)
- [How does ray tracing work? (used in realistic twin visualisation)](/interview/ray-tracing/)
