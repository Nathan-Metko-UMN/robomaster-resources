# RM_PKA_vision: ROS2 Humble auto-aim in C++ (team not stated, 2026)

<!-- source: https://github.com/qjhvlp460/RM_PKA_vision -->
<!-- section: vision/auto-aim -->
<!-- about: C++ ROS2 Humble auto-aim with classical armor plate detection, a 10-state Kalman filter, drag compensation, spinning-target logic and serial gimbal output. -->

Auto-aim software for RoboMaster robots: armor plate detection, PnP, extended Kalman filter tracking, trajectory compensation, aiming at spinning targets, and serial output to the gimbal. The README names no team or robot type and gives no match or test results.

[Repository](https://github.com/qjhvlp460/RM_PKA_vision) · C++ · 2026 · license: not stated · last change 2026-03-07

## What you need

- Ubuntu 22.04
- ROS2 Humble desktop, with cv-bridge, image-transport and rviz2
- OpenCV 4.5+
- Eigen3 and Boost
- Camera opened by device ID; sample config is 640x480 at 60 fps, model not stated
- Serial link to the embedded controller, default `/dev/ttyUSB0` at 115200 baud

## Build and run

1. Install ROS2 Humble desktop, `cv-bridge`, `image-transport`, `rviz2`, `libopencv-dev` and `libeigen3-dev` with apt. The README writes the packages as `ros-Humble-...`; apt package names are lowercase, so use `ros-humble-...`.
2. Create the workspace: `mkdir -p ~/auto-aim/src`, then `cd ~/auto-aim/src` and `git clone https://github.com/qjhvlp460/RM_PKA_vision`.
3. Build from `~/auto-aim`: `colcon build --symlink-install --cmake-args -DCMAKE_BUILD_TYPE=Release`, then `source install/setup.bash`.
4. Put your own camera calibration (`camera_matrix`, `distortion_coefficients`) in `camera_driver_params.yaml`.
5. Set `detect_color` (0 blue, 1 red) and `binary_threshold` (default 90, suggested 80-120) in `detector_params.yaml`.
6. Set the measured `bullet_speed` (default 30.0 m/s) and `resistance` (default 0.092) in `solver_params.yaml`. Set `port_name` and `baud_rate` in `serial_driver_params.yaml`.
7. Start everything: `ros2 launch rm_bringup bringup.launch.py`.
8. Check the output with `ros2 topic echo` on `/detector/armors`, `/solver/target` and `/solver/gimbal_cmd`, or view it in RViz.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/qjhvlp460/RM_PKA_vision/blob/main/README.md) | Architecture, message definitions, sample parameters, tuning table and troubleshooting, in Chinese |
| [`RM_PKA_Version3/`](https://github.com/qjhvlp460/RM_PKA_vision/tree/main/RM_PKA_Version3) | The only folder at the top level; presumably holds the code. The paths below come from the README tree and were not checked against it |
| `src/rm_interfaces/` | Messages Armor, Armors, Target, GimbalCmd and the SetMode service |
| `src/rm_auto_aim/detector/` | Light bar detection, armor plate matching and PnP solver |
| `src/rm_auto_aim/solver/` | Extended Kalman filter, armor tracker, trajectory compensator and solver node |
| `src/rm_hardware_driver/` | Camera and serial driver nodes, plus the fixed-length packet header |
| `src/rm_bringup/` | `bringup.launch.py` and the YAML parameter files |
| `src/rm_robot_description/` | Robot URDF and meshes |

## Good to know

- The README tree does not match the repository's top level, which holds only `README.md` and `RM_PKA_Version3/`. Confirm that the packages exist and where they sit before building.
- Detection is classical: threshold, contours, light bar geometry and color, then PnP with IPPE_SQUARE. The config has a classifier confidence of 0.7, but the README does not explain the classifier or name a model file.
- The filter has 10 states: rotation center position and velocity on 3 axes, yaw, yaw rate, radius and a Z offset. The tracker moves between LOST, DETECTING, TRACKING and TEMP_LOST, and needs 3 consecutive frames to start tracking.
- Aiming at spinning targets switches on a yaw rate threshold of 60 deg/s, with a coming angle of 1.222 rad (about 70 deg) and a leaving angle of 0.524 rad (about 30 deg).
- Trajectory compensation uses gravity of 9.82 m/s2 and air drag, and adjusts pitch step by step, halving the step each time.
- The serial config sets header 0xFF, tail 0x0D, a data length of 17 bytes and an XOR checksum; the embedded controller must match. `serial_driver_params.yaml` and the SerialReceiveData message are described but missing from the README tree.
- The README claims 1 kHz serial traffic at 115200 baud. With standard 10-bit framing that baud rate carries at most about 680 packets of 17 bytes per second, so the claim does not hold at the default setting.
- The table of contents lists performance figures, but that section is missing: no accuracy, latency or hit rate is given. The topic table lists 50 Hz detection and 100 Hz gimbal commands. The onboard computer is not named.
- No license is stated, so ask the author before reusing code. The repository was created 2026-02-22 and last changed 2026-03-07.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
