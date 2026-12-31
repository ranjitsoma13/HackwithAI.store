---
title: How do digital twins enable predictive maintenance?
slug: predictive-maintenance-digital-twin
topic: Emerging tech
level: Mid
description: Predictive maintenance with digital twins explained - reactive vs preventive vs predictive maintenance, sensor data (vibration, temperature, current, acoustic), feature extraction and anomaly detection, remaining useful life models, physics-based vs data-driven twins, edge vs cloud processing, integration with maintenance systems, and measuring ROI.
answer: Predictive maintenance fixes equipment just before it is likely to fail, rather than after breakdowns (reactive) or on a fixed schedule (preventive). Sensors on machines stream data such as vibration, temperature and motor current to a digital twin that models normal behaviour. Machine-learning or physics-based models detect anomalies - like the vibration signature of a worn bearing - and estimate remaining useful life. The system then creates maintenance work orders at the right time, cutting unplanned downtime and spare-parts costs.
field_note:
---

## Maintenance strategies

| Strategy | When work happens | Downside |
|---|---|---|
| Reactive | After failure | Unplanned downtime, collateral damage |
| Preventive | Fixed intervals | Replaces healthy parts, still misses early failures |
| Predictive | When data shows degradation | Needs sensors, data and models |

## The pipeline

1. **Sensors**: accelerometers, thermocouples, current clamps, acoustic, oil quality.
2. **Edge processing**: sampling at kHz rates, FFT/spectral features, filtering; send summaries upstream.
3. **Models**:
   - Anomaly detection (autoencoders, isolation forests, statistical thresholds).
   - Fault classification (bearing, misalignment, imbalance).
   - Remaining useful life (RUL) regression.
4. **Digital twin**: combines models with asset context (load, operating hours, maintenance history).
5. **Action**: alerts and work orders in the CMMS/EAM system.

## Physics-based vs data-driven

| | Physics-based | Data-driven |
|---|---|---|
| Needs | Engineering models | Lots of labelled or normal-operation data |
| Strength | Works with little failure data, explainable | Learns complex patterns |
| Common approach | Hybrid: physics features + ML | |

## Practical challenges

- Few recorded failures to learn from.
- Sensor placement, calibration and connectivity in harsh environments.
- False alarms erode trust; tune thresholds with maintenance teams.
- Integrating with existing maintenance workflows.

## Measuring success

Reduced unplanned downtime, maintenance cost per asset, mean time between failures, and spare-parts inventory.

## Common mistakes

- Collecting data without a clear failure mode to detect.
- Sending raw high-rate vibration data to the cloud instead of features.

## Follow-up questions

- [What is a digital twin?](/interview/digital-twin/)
- [What is TinyML?](/interview/tinyml-microcontrollers/)
- [What is edge computing?](/interview/edge-computing/)
