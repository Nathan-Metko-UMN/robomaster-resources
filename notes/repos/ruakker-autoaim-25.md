# autoaim_25: ROS 2 auto-aim stack with classical armor detection and 9-state EKF

<!-- source: https://github.com/Ruakker/autoaim_25 -->
<!-- section: vision/auto-aim -->
<!-- about: ROS 2 Humble auto-aim stack in C++ with classical armor plate detection, g2o yaw refinement, a 9-state EKF, drag-model trajectory solving, a Hikrobot camera driver and serial time sync. -->

C++ auto-aim system on ROS 2 for RoboMaster robots in general. It detects armor plates, estimates the motion of the whole enemy robot, solves the trajectory and sends gimbal yaw/pitch and fire advice over serial. Team and season are not stated. The README covers the full chain from camera driver to serial link.

[Repository](https://github.com/Ruakker/autoaim_25) · C · license: MIT; rm_auto_aim part Apache-2.0 · last change 2026-12-06

## What you need

- Ubuntu with ROS 2 Humble and colcon
- Hikrobot industrial camera; MVS SDK is bundled for x86_64 and aarch64
- Embedded controller that sends gimbal attitude, muzzle speed and match state over serial
- Serial device at `/dev/usbttl`, 460800 baud
- OpenCV 4, Eigen3, Sophus
- Ceres Solver and g2o
- TBB, fmt, Boost.Asio
- pm2 for process supervision

## Build and run

1. Install the dependencies first; the README lists them but gives no install commands.
2. Build the workspace: `colcon build --symlink-install`
3. Load the environment: `source install/setup.bash`
4. Set camera intrinsics and tuning values in the YAML/XML files under `src/config/`; launch files and parameters are in `src/rm_bringup/`.
5. Normal start, with pm2 restarting crashed processes: `bash scripts/enable_watchdog.sh`
6. Debug start in several terminals: `bash scripts/run_debug.sh`. It launches `usart`, `rm_camdrv`, `rm_bringup` and rviz2, and runs `params_auto_reload.py` to reload parameters live.

## Where things are

| Path | What is there |
|---|---|
| `src/rm_auto_aim/armor_detector/` | Light-bar pairing, digit classification, PnP and g2o yaw refinement |
| `src/rm_auto_aim/armor_solver/` | Whole-robot EKF, trajectory solving, plate selection, gimbal commands |
| `src/rm_auto_aim/rm_serial_driver/` | Virtual serial port for the older protocol |
| `src/rm_camdrv/` | Hikrobot camera driver, with the vendor SDK in `hikSDK` |
| `src/usart/` | Serial protocol and image/IMU time alignment |
| `src/rm_utils/` | Shared EKF, PnP, trajectory and logging library |
| `src/tool/` | Coordinate transforms, trajectory solver, ring queue |
| `src/rm_bringup/` | Launch files and parameters |
| `src/config/` | Camera intrinsics and tuning files |
| `src/rm_robot_description/` | Gimbal URDF |
| `src/rm_interfaces/` | Custom auto-aim messages; see also `interfaces` and `serial_interfaces` in `src/` |
| [`scripts/`](https://github.com/Ruakker/autoaim_25/tree/master/scripts) | pm2 startup, recording, live tuning and cleanup scripts |

## Good to know

- Plate detection uses no neural network: thresholding, contour extraction, geometric light-bar pairing, then a color check. Corners come from brightness jumps along each bar's PCA axis. Only digit classification is learned: LeNet-5 in ONNX, 28x28 input, run by OpenCV DNN.
- Yaw refinement in g2o assumes plate roll of 0 and pitch of 15 degrees, which holds for non-balancing robots on flat ground. Expect the assumption to fail for balancing infantry or tilted targets.
- The EKF state is x, y, z and their velocities, yaw, yaw rate and radius. Motion models are constant velocity, constant rotation, both combined, or static. Ceres autodiff supplies the Jacobians.
- Modes are `AIMBOT`, `OUTPOST`, `BASE` and `HIT_FARAWAY`, each with its own EKF noise and solving strategy; the outpost uses fixed rotation, the base zero speed. Spinning targets are detected by yaw rate, then the best plate is chosen. No power rune support is described.
- Gimbal commands go out at 250 Hz. Trajectory solving combines an ideal model, a drag model and a manual angle correction table, with settings for controller delay, prediction delay and firing zone width.
- For another robot, expect to change camera intrinsics, the gimbal URDF, delays, the angle correction table and the serial device. Your embedded controller must also match the custom `Readpack` and `Sendpack` frames, whose layout the README does not give.
- The README gives no measured accuracy, latency or hit rate, and no calibration or tuning guide.
- The team's own code is MIT. `rm_auto_aim` derives from FYT Vision Group's rm_vision (https://gitlab.com/rm_vision) and is under Apache License 2.0. The bundled camera SDK remains Hikrobot's copyright.
- The repository was created and last changed on the same day, 2026-12-06, and has 0 stars, so there is no public sign of maintenance or outside use yet.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
