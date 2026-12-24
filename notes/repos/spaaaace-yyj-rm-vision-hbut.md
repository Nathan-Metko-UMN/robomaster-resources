# RM_vision_HBUT: ROS 2 auto-aim, Hubei University of Technology, 2025-2026

<!-- source: https://github.com/Spaaaace-yyj/RM_vision_HBUT -->
<!-- section: vision/auto-aim -->
<!-- about: Hubei University of Technology's ROS 2 Humble C++ auto-aim for MindVision cameras, with reprojection-based yaw refinement for targets at 4-5 m. -->

ROS 2 Humble auto-aim code in C++ from Hubei University of Technology (HBUT). It has detector, solver, gimbal control and MindVision camera nodes, and rebuilds target yaw by reprojection for long range. The README does not name a target robot, but a sentry communication command and `SENTRY_PLAN.md` point to sentry use.

[Repository](https://github.com/Spaaaace-yyj/RM_vision_HBUT) · C++ · Lichuang (Hubei University of Technology) · 2026 · license: not stated · last change 2026-12-18

## What you need

- ROS 2 Humble with `colcon` and `rosdep`
- `ros-humble-asio-cmake-module` (apt package)
- MindVision camera (driver package `mindvision_camera`)
- 8 mm lens (the one named in the long-range yaw notes)
- Calibration checkerboard: `7x10`, 0.02 m squares
- `camera_calibration` ROS package for calibration
- `rosbridge_server` for multi-machine communication (sentry, by the README wording)

## Build and run

1. Install dependencies from the repository root: `rosdep install --from-paths src --ignore-src -r -y`, then `sudo apt-get install ros-humble-asio-cmake-module`.
2. Build with `./build.sh`. The README also lists `colcon build --cmake-args -DCMAKE_EXPORT_COMPILE_COMMANDS=ON`.
3. Start the camera node: `ros2 launch mindvision_camera mv_launch.py`.
4. Calibrate the camera: `ros2 run camera_calibration cameracalibrator --size 7x10 --square 0.02000 image:=/image_raw`.
5. Start auto-aim: `ros2 launch bringup armor_launch.py` or `bash armor_bringup.sh`.
6. Load detector parameters into the running node: `ros2 param load /armor_detector src/bringup/config/params.yaml`.
7. For multi-machine communication: `ros2 launch rosbridge_server rosbridge_websocket_launch.xml`.
8. To start at boot, write `/etc/systemd/system/rm_vision_launch.service`, run `sudo systemctl daemon-reload`, then `sudo systemctl enable rm_vision_launch.service`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Spaaaace-yyj/RM_vision_HBUT/blob/main/README.md) | Build, calibration, autostart, yaw notes and C++ style rules (Chinese) |
| [`src/`](https://github.com/Spaaaace-yyj/RM_vision_HBUT/tree/main/src) | ROS 2 packages |
| `src/bringup/config/params.yaml` | Parameters loaded into the `/armor_detector` node |
| [`armor_bringup.sh`](https://github.com/Spaaaace-yyj/RM_vision_HBUT/blob/main/armor_bringup.sh) | Script that starts auto-aim |
| [`build.sh`](https://github.com/Spaaaace-yyj/RM_vision_HBUT/blob/main/build.sh) | Build script |
| [`setup.sh`](https://github.com/Spaaaace-yyj/RM_vision_HBUT/blob/main/setup.sh) | Setup script by name; not described in the README |
| [`armor_debug.sh`](https://github.com/Spaaaace-yyj/RM_vision_HBUT/blob/main/armor_debug.sh) | Debug script by name; not described in the README |
| [`armor_ros_bag_debug.sh`](https://github.com/Spaaaace-yyj/RM_vision_HBUT/blob/main/armor_ros_bag_debug.sh) | By name, debugging from a recorded ROS bag |
| [`mock_mcu.py`](https://github.com/Spaaaace-yyj/RM_vision_HBUT/blob/main/mock_mcu.py) | By name, a stand-in for the embedded controller |
| [`SENTRY_PLAN.md`](https://github.com/Spaaaace-yyj/RM_vision_HBUT/blob/main/SENTRY_PLAN.md) | By name, a plan for the sentry; contents not reviewed |
| [`doc/`](https://github.com/Spaaaace-yyj/RM_vision_HBUT/tree/main/doc) | Documentation folder; contents not reviewed |

## Good to know

- At 4-5 m with an 8 mm lens, the light bars cover very few pixels, so PnP position and rotation are noisy. The code rebuilds yaw by reprojection with reduced dimensions, based on Tongji University's 2024 open-source auto-aim.
- The team reports better observed yaw at 5 m after this change. The README text gives no error figures; the results are in pictures. It also shows a yaw plot for a rotating target at 3 m.
- Open item: the trajectory calculation inside `gimbal_control` still needs optimization.
- Open item: the detector needs to be faster. The authors suspect that ROS 2 image messages are queuing on receipt.
- Open item: detector and solver debug messages are due to move into a separate process.
- The README does not give the onboard computer, camera model, frame rate, serial protocol or the contents of the systemd service file. Look for these in `src/` and the scripts.
- For another robot, expect to recalibrate the camera and review `params.yaml`. A different camera brand would need another driver node.
- No license is stated, so ask the authors before reusing the code.
- The README title says 2025, but the last change was on 2026-12-18, so parts of the README may be older than the code.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
