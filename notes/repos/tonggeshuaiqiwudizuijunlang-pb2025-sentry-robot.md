# pb2025_sentry_robot: ROS 2 workspace for a 2025 sentry, based on Polar Bear and FYT code

<!-- source: https://github.com/tonggeshuaiqiwudizuijunlang/pb2025_sentry_robot -->
<!-- section: autonomy/sentry-navigation -->
<!-- about: ROS 2 Humble workspace for a 2025 sentry with YOLO auto-aim, Point-LIO and Nav2 navigation, behavior tree decisions, a serial link and a Gazebo simulation. -->

ROS 2 Humble workspace for a fully autonomous RoboMaster 2025 sentry. It combines YOLO auto-aim, Point-LIO mapping, Nav2 patrol, behavior tree decisions, a serial link to the embedded controller and a Gazebo field simulation. The author's team is not named; some core algorithms and frameworks are adapted from other teams' code.

[Repository](https://github.com/tonggeshuaiqiwudizuijunlang/pb2025_sentry_robot) · C++ · 2025 · license: Apache-2.0 (README badge says MIT) · last change 2026-05-02

## What you need

- Ubuntu 22.04
- ROS 2 Humble with colcon and rosdep
- Nav2 (navigation and behavior tree)
- 3D LiDAR for Point-LIO (model not stated in the README)
- Camera using the `hik_camera` driver package (model not stated)
- Embedded controller connected by serial port (board not stated)

## Build and run

1. Put the repository contents in the `src` folder of a workspace, for example `~/pb2025_sentry_ws/src`.
2. From the workspace root, install dependencies: `rosdep install --from-paths src --ignore-src -r -y`
3. Build the message packages first: `colcon build --packages-select auto_aim_interfaces interfaces`
4. Build auto-aim: `colcon build --packages-select armor_detector armor_tracker hik_camera rm_vision_bringup`
5. Build the serial link and decision code: `colcon build --packages-select standard_robot_pp_ros2 pb2025_sentry_behavior`
6. Start navigation with SLAM off: `ros2 launch pb2025_sentry_bringup rm_navigation_reality_launch.py slam:=False`
7. Start the serial link: `ros2 launch standard_robot_pp_ros2 standard_robot_pp_ros2.launch.py`
8. Start auto-aim: `ros2 launch rm_vision_bringup vision_bringup.launch.py`

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/tonggeshuaiqiwudizuijunlang/pb2025_sentry_robot/blob/main/README.md) | Feature list, folder layout, build and launch commands, upstream credits (Chinese) |
| [`FYT/`](https://github.com/tonggeshuaiqiwudizuijunlang/pb2025_sentry_robot/tree/main/FYT) | Auto-aim modules: camera driver, armor plate detection, prediction |
| [`pb2025_sentry_nav/`](https://github.com/tonggeshuaiqiwudizuijunlang/pb2025_sentry_robot/tree/main/pb2025_sentry_nav) | Mapping and navigation, including Point-LIO |
| [`pb2025_nav2_patrol/`](https://github.com/tonggeshuaiqiwudizuijunlang/pb2025_sentry_robot/tree/main/pb2025_nav2_patrol) | Autonomous patrol node built on Nav2 |
| [`pb2025_sentry_behavior/`](https://github.com/tonggeshuaiqiwudizuijunlang/pb2025_sentry_robot/tree/main/pb2025_sentry_behavior) | Behavior tree decision logic with action and condition plugins |
| [`pb2025_sentry_bringup/`](https://github.com/tonggeshuaiqiwudizuijunlang/pb2025_sentry_robot/tree/main/pb2025_sentry_bringup) | Launch files for the whole robot |
| [`standard_robot_pp_ros2/`](https://github.com/tonggeshuaiqiwudizuijunlang/pb2025_sentry_robot/tree/main/standard_robot_pp_ros2) | Serial communication between the onboard computer and the embedded controller |
| [`pb2025_robot_description/`](https://github.com/tonggeshuaiqiwudizuijunlang/pb2025_sentry_robot/tree/main/pb2025_robot_description) | URDF/Xacro robot model |
| [`rmu_gazebo_simulator/`](https://github.com/tonggeshuaiqiwudizuijunlang/pb2025_sentry_robot/tree/main/rmu_gazebo_simulator) | Gazebo simulation of the RMU field and robots |
| [`tools/`](https://github.com/tonggeshuaiqiwudizuijunlang/pb2025_sentry_robot/tree/main/tools) | Debugging scripts, including TF tree generation and trajectory plots |
| Auto-aim debugging guide (.md in the top folder, Chinese file name) | Guide to debugging the auto-aim system |
| Common commands guide (.md in the top folder, Chinese file name) | Frequently used sentry commands and autostart setup |

## Good to know

- Auto-aim uses YOLO to find armor plates and their keypoints, then an adaptive extended Kalman filter to track and predict them. Trajectory compensation can switch between a drag-free model and an air-drag model.
- The behavior tree handles self-checks, switches priority between auto-aim and navigation, and controls automatic firing through `pub_shoot`.
- The listed build commands do not cover the navigation, patrol, bringup, robot description or simulator packages, although the launch step uses bringup. Expect to build these too. The README advises building in parts to avoid running out of memory.
- The README does not name the LiDAR, camera, onboard computer or main controller, and does not mention embedded firmware. It also gives no simulator launch command.
- The README gives no measured results: no frame rate, latency, hit rate or localization error.
- For another robot, expect to review the robot model, camera and LiDAR setup, serial protocol, maps and patrol points. The README does not explain how to change them.
- License information conflicts: the repository is listed as Apache-2.0, but the README badge links to the MIT license. Check the license of each bundled package before reuse.
- Credited sources include Polar Bear, FYT, rmoss_core, TUP, rm_vision-OpenVINO, rm.cv.fans, Point-LIO and Nav2. Compare with the Polar Bear and FYT originals, since the README does not list what was changed.
- The repository was created and last changed on the same day, 2026-05-02, and has 1 star, so there is no sign of ongoing maintenance.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
