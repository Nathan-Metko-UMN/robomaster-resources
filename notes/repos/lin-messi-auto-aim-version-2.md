# Auto-aim-version-2: ROS2 auto-aim with classical detection and a 10-state EKF (2026)

<!-- source: https://github.com/lin-messi/Auto-aim-version-2 -->
<!-- section: vision/auto-aim -->
<!-- about: ROS2 C++ auto-aim workspace with light-bar detection, PnP, a 10-state EKF, air-drag trajectory compensation and serial output, but no digit classifier. -->

A ROS2 C++ workspace that finds armor plates in a camera image, tracks one target with an EKF, and sends yaw, pitch and fire commands to the embedded controller over serial. Published by GitHub user lin-messi; team and robot type are not stated. The README describes the full pipeline but says the digit classifier is missing.

[Repository](https://github.com/lin-messi/Auto-aim-version-2) · C++ · 2026 · license: not stated · last change 2026-03-04

## What you need

- ROS2 with colcon (distribution not stated)
- A camera supplying BGR images (model not stated; the driver is described as generic)
- A serial link to an embedded controller that returns muzzle speed
- No GPU needed for detection

## Build and run

1. Place the workspace at `~/auto-aim` and enter it: `cd ~/auto-aim`
2. Build: `colcon build --symlink-install`
3. Load the environment: `source install/setup.bash`
4. Set the parameters of each node in the YAML files under `src/rm_bringup/config/node_params/`
5. Start all nodes: `ros2 launch rm_bringup bringup.launch.py`

## Where things are

| Path | What is there |
|---|---|
| `src/rm_auto_aim/detector/` | Light-bar detection, armor plate matching, PnP solver and the detector node; `types.hpp` holds data structures and detection parameters |
| `src/rm_auto_aim/solver/` | EKF, tracker state machine, trajectory compensation and the solver node |
| `src/rm_auto_aim/solver/trajectory_compensator.hpp` | Trajectory compensation with air drag |
| `src/rm_hardware_driver/` | Serial driver node (heartbeat and automatic reconnect) and generic camera driver node |
| `src/rm_hardware_driver/fixed_packet.hpp` | Fixed-length serial packet; read this first to match your embedded controller |
| `src/rm_interfaces/` | Custom messages (Armor, Armors, Target, GimbalCmd and others) and the SetMode service |
| `src/rm_bringup/launch/bringup.launch.py` | Launch file for the full system |
| `src/rm_bringup/config/node_params/` | YAML parameters for each node; changes need no recompile |
| `src/rm_robot_description/` | URDF robot description |

## Good to know

- There is no digit classifier: every plate is output as "unknown", so the system cannot tell robots apart by number. You would have to add an SVM or CNN.
- Detection subtracts color channels, thresholds, then filters and pairs light bars. Strong light or reflections can cause false detections, and unlit or partly lit plates are missed.
- PnP uses IPPE_SQUARE and keeps the solution with the lower reprojection error. Plate constants are 133, 227 and 56 mm. README limits: unstable beyond 5 m, yaw degrades at large plate angles, and corners are not corrected for lens distortion.
- The EKF assumes constant velocity, constant spin rate, a fixed radius and evenly spaced plates. It reacts slowly to sudden starts or turns and is inaccurate for asymmetric robots such as the engineer. Q and R noise values are fixed.
- Only one target is tracked at a time, through four states: LOST, DETECTING, TRACKING and TEMP_LOST.
- The solver compensates for system delay and flight time and has anti-spin logic. Newton-Raphson usually takes 3 to 5 iterations, and a manual compensation table is supported. Vertical air drag is ignored, so error grows at long range or high elevation.
- The README has no measured hit rate, frame rate or latency. It also says there are no unit tests, no offline replay tool and no automatic calibration.
- The README does not give the ROS2 distribution, dependency list, camera model, serial settings or embedded firmware. Check the source before planning a port.
- No license is stated, so ask the author about reuse terms. The repository was created and last changed on 2026-03-04.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
