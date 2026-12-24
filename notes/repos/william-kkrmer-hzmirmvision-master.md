# HZMIR Vision System: auto-aim and sentry navigation, Hertz Matrix, 2025 season

<!-- source: https://github.com/William-kkRMer/hzmirmvision-master -->
<!-- section: vision/auto-aim -->
<!-- about: C++ auto-aim for infantry, hero, sentry and drone, with ROS 2 lidar navigation for the sentry, by Hertz Matrix (Shenyang University of Technology), 2025 season. -->

C++ vision code from team Hertz Matrix (Shenyang University of Technology) for infantry, hero, sentry and drone. It detects and tracks armor plates, solves the trajectory and sends aim commands over serial. Sentry mode adds ROS 2 navigation. The README reports no accuracy or match results.

[Repository](https://github.com/William-kkRMer/hzmirmvision-master) · C++ · Hertz Matrix (Shenyang University of Technology) · 2025 · license: MulanPSL-2.0 in the LICENSE file; the README says MIT · last change 2026-01-14

## What you need

- Ubuntu 22.04 LTS
- OpenCV 4.x
- OpenVINO 2024, set to run on CPU or GPU
- Camera: HikRobot, MindVision or USB webcam
- Serial link to the embedded controller, default `/dev/ttyACM0`
- Sentry only: ROS 2 Humble with Nav2
- Sentry only: Livox MID360 lidar and Livox SDK2

## Build and run

1. Clone the GitHub repository. The clone address in the README is a placeholder (`your-repo` on Gitee).
2. Install dependencies with `./build.sh install`.
3. For a HikRobot camera, run `./scripts/install_hikrobot_mvs.sh`.
4. For sentry mode, run `./scripts/install_all.sh` to install ROS 2 and the navigation packages.
5. Build with `./build.sh`. Use `./build.sh clean` to clear the build.
6. Edit `config.yaml`: `run_mode`, `our_color`, `bullet_speed`, `camera_type`, `serial_port`, `enable_serial` (serial on or off), `exposure_ms`, `gain`, `device`.
7. Choose `run_mode`: 1 demo video, 2 sentry navigation simulation, 3 infantry, 4 hero, 5 sentry match, 6 sentry mapping. Then start with `./run.sh`.
8. To calibrate, run `cmake -B build -DBUILD_CALIBRATION=ON` and `make -C build`, then `./build/capture`, `./build/calibrate_camera` and `./build/calibrate_handeye`.

## Where things are

| Path | What is there |
|---|---|
| [`config.yaml`](https://github.com/William-kkRMer/hzmirmvision-master/blob/main/config.yaml) | Main settings: run mode, team color, muzzle speed, camera, serial port, inference device |
| `src/apps/` | Main programs: `infantry.cpp` (also the general one), `sentry.cpp`, `uav.cpp` for the drone |
| `src/core/` | Armor plate detector, EKF tracker, aimer, PnP solver, fire decision, YOLO detector |
| `src/drivers/` | HikRobot and MindVision cameras, serial port, ROS 2 interface |
| `src/utils/` | Trajectory solver, extended Kalman filter, math tools |
| `src/calibration/` | Camera intrinsic and hand-eye calibration tools |
| [`assets/`](https://github.com/William-kkRMer/hzmirmvision-master/tree/main/assets) | Model files |
| [`ros2_ws/`](https://github.com/William-kkRMer/hzmirmvision-master/tree/main/ros2_ws) | ROS 2 workspace for the sentry |
| [`fast_lio/`](https://github.com/William-kkRMer/hzmirmvision-master/tree/main/fast_lio) | By its name, the FAST-LIO lidar-inertial odometry used for sentry mapping |
| [`maps/`](https://github.com/William-kkRMer/hzmirmvision-master/tree/main/maps) | Map files |
| [`simulation/`](https://github.com/William-kkRMer/hzmirmvision-master/tree/main/simulation) | Simulation environment |
| [`docs/`](https://github.com/William-kkRMer/hzmirmvision-master/tree/main/docs) | Guides on setup, serial protocol, sentry navigation and code structure; file names are Chinese |

## Good to know

- Armor plate detection: color segmentation finds light bars, geometry rules pair them, PCA refines the corners and a CNN reads the digit. The PCA step is credited to FYT2024_vision.
- The EKF tracker state is position, velocity, yaw, yaw rate and radius (9 values). It detects switches between armor plates and adapts its noise settings.
- The trajectory solver has two models: one without drag, and one with air drag integrated by RK4. The sample config sets muzzle speed to 27.0 m/s, so set your own value.
- Serial frame to embedded control: header 0xAA 0x55, yaw and pitch as floats in radians, distance as a float in meters, a 1-byte fire flag, tail 0xBB 0x66. That is 17 bytes; the table lists no checksum.
- Sentry navigation uses FAST-LIO for mapping, AMCL for localization and Nav2 with the DWB controller. Its decision logic is only patrol or retreat, based on robot health.
- Mode 1 plays a demo video and lists no dependencies on a camera, serial link or ROS 2, so it is the easiest first test.
- The sample config uses `run_mode: 5` (sentry match), which needs ROS 2, lidar and a camera. Change it before a first run on another robot.
- License conflict: the README says MIT, but GitHub detects MulanPSL-2.0. Read the `LICENSE` file before reusing code.
- The README gives no frame rate, latency, hit rate or recommended computer. The GitHub repository was created and last changed on 2026-01-14, so it shows no later maintenance.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
