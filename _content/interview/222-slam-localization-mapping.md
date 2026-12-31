---
title: What is SLAM in robotics?
slug: slam-localization-mapping
topic: Emerging tech
level: Mid
description: SLAM (simultaneous localization and mapping) explained - building a map while tracking a robot's position in it, sensors (lidar, cameras, IMU, wheel odometry), front end vs back end, feature matching and scan matching, loop closure, pose-graph optimisation, visual-inertial odometry, common libraries, and failure modes.
answer: SLAM is how a robot builds a map of an unknown place while working out where it is on that map at the same time. It combines motion estimates from wheel encoders or an IMU with observations from lidar or cameras. The front end matches new scans or image features against earlier ones to estimate movement; the back end optimises all poses and landmarks together so errors don't accumulate. When the robot recognises a place it has seen before (loop closure), the whole map is corrected. SLAM underpins robot vacuums, warehouse robots, drones and AR headsets.
field_note:
---

## Why it is hard

Small motion errors accumulate (drift). Without a map you can't localise precisely, and without precise localisation you can't build a good map - hence doing both together.

## Sensors

| Sensor | Strength | Weakness |
|---|---|---|
| 2D/3D lidar | Accurate geometry, works in darkness | Cost, struggles with glass and long featureless corridors |
| Cameras (mono, stereo, RGB-D) | Cheap, rich information | Lighting, motion blur, scale (mono) |
| IMU | High rate motion | Drifts quickly alone |
| Wheel odometry | Simple | Slip on smooth or uneven floors |

## Pipeline

1. **Front end**: feature extraction and matching (ORB features, scan matching such as ICP or NDT), producing relative motion and landmark observations.
2. **Back end**: pose-graph or factor-graph optimisation (g2o, GTSAM, Ceres) minimises error across all constraints.
3. **Loop closure**: place recognition (bag-of-words, scan descriptors) adds constraints between distant poses.
4. **Map output**: occupancy grid for navigation, point cloud or mesh for 3D.

## Common systems

- 2D lidar: Cartographer, slam_toolbox (ROS 2).
- Visual/visual-inertial: ORB-SLAM3, VINS-Fusion, OpenVINS.
- Lidar-inertial: LIO-SAM, FAST-LIO.

## Failure modes

- Featureless or repetitive environments.
- Dynamic scenes with many moving people.
- Wrong loop closures that warp the map.
- Poor time sync or calibration between sensors.

## Common mistakes

- Skipping sensor extrinsic calibration and time synchronisation.
- Confusing localisation in a known map (AMCL) with full SLAM.

## Follow-up questions

- [What is robotics and autonomous systems engineering?](/interview/robotics-autonomous-systems/)
- [What is ROS 2?](/interview/ros2-robot-operating-system/)
- [What is a digital twin?](/interview/digital-twin/)
