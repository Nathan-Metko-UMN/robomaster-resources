# autoaim_sentry_2025: ROS 2 sentry auto-aim, Hello World (Zhejiang University), 2025

<!-- source: https://github.com/Polyacetone/autoaim_sentry_2025 -->
<!-- section: vision/auto-aim -->
<!-- about: Hello World (Zhejiang University) 2025 sentry auto-aim on ROS 2 Jazzy and OpenVINO for armor plates and the power rune; deployment steps are incomplete. -->

Auto-aim code for the 2025 season sentry of team Hello World, Zhejiang University. It covers the path from camera image to gimbal target and fire flag, for armor plates and the power rune. The authors say deployment is not fully documented and suggest reading it for ideas.

[Repository](https://github.com/Polyacetone/autoaim_sentry_2025) · C · Hello World (Zhejiang University) · 2025 · license: not stated · last change 2026-09-12

## What you need

- ROS 2 Jazzy
- OpenCV (version not stated)
- Eigen3
- OpenVINO (version not stated)
- Intel GPU and NPU for inference
- Hikvision camera and its driver (model not stated)
- `hw_sentry_interfaces` package with custom ROS 2 message types, needed at compile time
- A TF tree giving the camera pose in the world frame, normally maintained by the navigation software

## Build and run

1. Install ROS 2 Jazzy, OpenCV, Eigen3, OpenVINO and the Hikvision camera driver.
2. Add the `hw_sentry_interfaces` package to the build. The README does not say where to get it.
3. In the project root run `colcon build --symlink-install --cmake-args -DCMAKE_EXPORT_COMPILE_COMMANDS=ON -DCMAKE_BUILD_TYPE=Release`.
4. Provide the TF tree: run the team's navigation software, or for debugging run `hw_sentry_robot_descriptions` and `hw_sentry_serial_driver`, with the serial driver sending fake IMU data.
5. Start the nodes through the `autoaim_launcher` package, which loads them into one `component_container_mt`. The exact launch command is not given.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Polyacetone/autoaim_sentry_2025/blob/main/README.md) | Node overview, build command and runtime dependencies (Chinese) |
| [`src/`](https://github.com/Polyacetone/autoaim_sentry_2025/tree/main/src) | Source code. The listing does not show its contents; the README names packages for camera, detector, selector, locator, predictor, recorder, send_enemy, common_libs and launcher |
| [`.clang-format`](https://github.com/Polyacetone/autoaim_sentry_2025/blob/main/.clang-format) | Code formatting rules |
| [`.clang-tidy`](https://github.com/Polyacetone/autoaim_sentry_2025/blob/main/.clang-tidy) | Static analysis rules |

## Good to know

- Main chain: `autoaim_camera` captures images, `autoaim_detector` runs inference, `autoaim_selector` filters results, `autoaim_locator` solves pose with PnP, and `autoaim_predictor` tracks and outputs the gimbal target and fire flag.
- The selector filters armor plates by enemy color and target number, and power rune results by color and not-yet-activated type.
- All nodes are composable and share one container, so large image messages can use ROS 2 intra-process communication and avoid congestion. The launcher can put every topic under a namespace.
- `autoaim_send_enemy` reports all visible enemies to the sentry's decision software using its own simple tracker. The README says robots with an operator, such as infantry, can delete this package.
- `autoaim_recorder` saves raw video and a second video annotated with detection labels and tracker information.
- `hw_sentry_interfaces`, `hw_sentry_robot_descriptions` and `hw_sentry_serial_driver` are referred to as separate packages, and the README gives no links. Without the interfaces package the project will not build as described.
- The README does not cover camera calibration, parameter tuning, model files or training, or the serial protocol. It reports no accuracy, frame rate or latency figures.
- No license is stated. Ask the authors before reusing code.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
