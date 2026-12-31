---
title: How do robots and autonomous systems work? Perception, planning and control explained
slug: robotics-autonomous-systems
topic: Emerging tech
level: Mid
description: Robotics and autonomous systems explained - the sense-think-act loop, sensors (cameras, lidar, radar, IMU), perception and SLAM, planning and control, embedded compute (NVIDIA Jetson, automotive SoCs), ROS 2, simulation and sim-to-real, foundation models for robots, levels of driving autonomy, and safety.
answer: An autonomous system repeatedly senses its environment, decides what to do and acts. Sensors such as cameras, lidar, radar and IMUs feed perception software that detects objects and estimates the robot's position (localisation and mapping). A planner chooses a path or action, and controllers drive motors to follow it, all under real-time and safety constraints. Modern robots run this on embedded AI computers like NVIDIA Jetson or automotive SoCs, train heavily in simulation, and increasingly use large vision-language-action models.
field_note:
---

## The sense-think-act loop

```
Sensors -> Perception -> Localisation & mapping -> Planning -> Control -> Actuators
   ^                                                                      |
   └───────────────────────── environment ◄────────────────────────────────┘
```

## Sensors

| Sensor | Strength | Weakness |
|---|---|---|
| Camera | Rich detail, cheap | Depth estimation, poor light |
| Lidar | Accurate 3D distance | Cost, rain and fog |
| Radar | Works in bad weather, measures speed | Low resolution |
| IMU | Fast motion sensing | Drifts over time |
| GNSS | Global position outdoors | Not indoors, multipath |
| Encoders, force/torque | Joint position and contact | Local only |

**Sensor fusion** (Kalman filters, learned fusion) combines them.

## The software layers

- **Perception**: detection, segmentation, tracking with neural networks.
- **SLAM**: building a map while locating yourself in it.
- **Planning**: route, behaviour (yield, overtake) and motion (smooth, collision-free trajectories).
- **Control**: PID, model predictive control, or learned policies, running at hundreds to thousands of Hz.
- **Middleware**: ROS 2 for communication between components.

## Compute

| Platform | Use |
|---|---|
| NVIDIA Jetson Orin / Thor | Robots, humanoids, drones |
| NVIDIA DRIVE, Qualcomm Snapdragon Ride, Mobileye | Cars |
| Microcontrollers and real-time cores | Motor control, safety loops |

## New trends

- **Foundation models for robots** (vision-language-action models) let robots follow natural-language instructions and generalise across tasks.
- **Simulation and synthetic data** (Isaac Sim, digital twins) to train policies before real-world deployment.
- **Humanoid robots** from several companies aiming at factories and warehouses.

## Levels of driving automation (SAE)

Level 0-2: driver assistance, human responsible. Level 3: car drives in limited conditions, human must take over when asked. Level 4: no human needed within a defined area (robotaxis). Level 5: anywhere, any condition (not yet achieved).

## Safety

Functional safety standards (ISO 26262 for cars, IEC 61508 industrial), redundancy, fail-safe states and extensive testing. Learned components make verification harder.

## Common mistakes

- Treating perception as solved; edge cases (weather, unusual objects) dominate the work.
- Ignoring real-time constraints; a correct answer that arrives late is wrong.
- Trusting simulation results without real-world validation.

## Follow-up questions

- [What is edge AI?](/interview/edge-ai/)
- [What is a digital twin?](/interview/digital-twin/)
- [What is priority inversion? (a classic real-time bug in robots)](/interview/priority-inversion/)
