---
title: What is ROS 2, and how does it differ from ROS 1?
slug: ros2-robot-operating-system
topic: Emerging tech
level: Mid
description: ROS 2 explained - a middleware framework for robot software, nodes, topics, services and actions, DDS-based communication and QoS profiles, launch files and parameters, no central master, real-time and embedded support (micro-ROS), Nav2 and MoveIt, differences from ROS 1, and common pitfalls.
answer: ROS 2 (Robot Operating System 2) isn't an operating system but a set of libraries and tools for building robot software from many cooperating processes called nodes. Nodes exchange data through publish-subscribe topics, request-response services and long-running actions. Unlike ROS 1, which relied on a central master, ROS 2 uses DDS middleware for peer-to-peer discovery and communication, with quality-of-service settings for reliability and latency. It adds better security, real-time support, multi-robot setups and microcontroller support through micro-ROS, and has an ecosystem of packages for navigation (Nav2), manipulation (MoveIt) and simulation.
field_note:
---

## Core concepts

| Concept | Purpose |
|---|---|
| Node | One process or component (driver, planner, controller) |
| Topic | Streaming publish/subscribe messages (sensor data, commands) |
| Service | Request/response calls |
| Action | Long tasks with feedback and cancellation (navigate to pose) |
| Parameters | Per-node configuration |
| Launch files | Start and configure many nodes together (Python, XML, YAML) |
| tf2 | Coordinate frame transforms over time |

```bash
ros2 run demo_nodes_cpp talker
ros2 topic list
ros2 topic echo /chatter
```

## ROS 1 vs ROS 2

| | ROS 1 | ROS 2 |
|---|---|---|
| Discovery | Central roscore master | Decentralised DDS |
| QoS | Minimal | Reliability, durability, deadlines, history |
| Real-time | Limited | Designed with real-time executors in mind |
| Security | None built in | SROS2 (DDS security) |
| Embedded | Not supported | micro-ROS on MCUs |
| Status | End of life (Noetic, 2025) | Active (LTS releases such as Humble, Jazzy) |

## QoS pitfalls

A publisher with "best effort" and a subscriber requiring "reliable" won't connect. Sensor data typically uses best effort; commands and maps use reliable and transient-local durability.

## Ecosystem

- **Nav2**: autonomous navigation (localisation, planners, controllers, behaviour trees).
- **MoveIt 2**: motion planning for arms.
- **Simulation**: Gazebo, Isaac Sim.
- **ros2_control**: hardware abstraction for controllers.

## Common mistakes

- Mismatched QoS profiles causing silent no-data.
- Large messages over Wi-Fi with default DDS settings; tune or use zero-copy/shared memory locally.

## Follow-up questions

- [What is SLAM?](/interview/slam-localization-mapping/)
- [What is robotics and autonomous systems engineering?](/interview/robotics-autonomous-systems/)
- [What is priority inversion?](/interview/priority-inversion/)
