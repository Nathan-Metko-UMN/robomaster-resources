# nbut2025_vision: 2025 sentry and infantry auto-aim, Ningbo University of Technology

<!-- source: https://github.com/crabxia/nbut2025_vision -->
<!-- section: vision/auto-aim -->
<!-- about: ROS 2 Humble auto-aim and power rune code for 2025 sentry and infantry, based on FYT2024, with Hikvision camera support and weak fire control on spinning targets. -->

ROS 2 Humble auto-aim and power rune workspace for the 2025 sentry and infantry of New Legends, Ningbo University of Technology. It modifies the FYT2024 Vision Project: changed serial communication, a changed rune recognition model and an added Hikvision camera driver. Fire control on spinning targets is weak.

[Repository](https://github.com/crabxia/nbut2025_vision) · C · New Legends (Ningbo University of Technology) · 2025 · license: Apache-2.0 · last change 2025-06-30

## What you need

- Ubuntu 22.04
- ROS 2 Humble
- Daheng Galaxy or Hikvision industrial camera with its driver
- OpenCV built from source (README test path shows 4.6.0)
- OpenVINO for rune recognition (README links the 2022.3 docs; GPU dependencies recommended)
- Ceres Solver (`libceres-dev`), Eigen, fmt (`libfmt-dev`), pybind11
- Sophus and g2o, both built from source (armor plate yaw optimization)
- Embedded controller that sends gimbal attitude over serial

## Build and run

1. Install ROS 2 Humble, the camera driver, OpenCV, Ceres, Eigen, pybind11, fmt, Sophus, g2o and OpenVINO.
2. Install remaining dependencies: `rosdep install --from-paths src --ignore-src -r -y`
3. In `rm_bringup/config/launch_params.yaml`, choose the functions to start and the camera type.
4. Calibrate the camera and put the result in `rm_bringup/config/camera_info.yaml`. Compare the solved distance with a measured one.
5. Build: `colcon build --symlink-install --parallel-workers 4` (the README advises limiting workers because there are many packages).
6. Start: `source install/setup.bash`, then `ros2 launch rm_bringup bringup.launch.py`
7. Check that gimbal attitude arrives over serial and that its axis directions match the vision code. Then tune the EKF, and only after that the aim offsets.
8. For start at boot, adapt `auto-aim.sh`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/crabxia/nbut2025_vision/blob/main/README.md) | Setup, build, tuning order and season summary, in Chinese |
| [`auto-aim.sh`](https://github.com/crabxia/nbut2025_vision/blob/main/auto-aim.sh) | Example script for automatic start |
| [`src/`](https://github.com/crabxia/nbut2025_vision/tree/main/src) | Source folder; the README project tree lists the packages below |
| `rm_auto_aim/armor_detector` | Armor plate detection |
| `rm_auto_aim/armor_solver` | Armor plate solving |
| `rm_rune` | Power rune aiming |
| `rm_hardware_driver/rm_serial_driver` | Serial link to the embedded controller |
| `rm_hardware_driver/ros2_hik_camera` | Hikvision camera driver added by this team |
| `rm_hardware_driver/rm_camera_driver` | Daheng camera driver; a separate-thread version is in `rm_vision_ros2_galaxy_camera` |
| `rm_bringup` | Launch files and parameters, including `config/armor_solver_params.yaml` |
| `rm_robot_description` | Robot URDF and coordinate frame definitions |
| `rm_utils` | PnP solving, trajectory compensation and the fmt-based logger |

## Good to know

- Reported results: about 8 to 10 cm ranging error at 5 m and about 80 fps for detection plus solving. The README does not name the computer used.
- Main known problem: fire control. Against spinning robots the README says it can do little more than spray projectiles at the target.
- The code applies the spinning-target prediction to every target, even stationary ones. The team lists separate handling as the next improvement.
- EKF tuning: the README gives the measurement noise factor as r = (dZ/4)^2 / Z, where Z is the steady measurement and dZ is its deviation while the gimbal sways at constant speed. Then check the result on a moving, spinning target robot.
- For another robot, change the camera calibration, the `odom2camera` offset in `launch_params.yaml` (set from hits on a still target) and the muzzle speed in `armor_solver_params.yaml`. Also match the serial protocol, which the README does not describe.
- Turn off debug mode and Foxglove for matches; the README says this clearly raises the frame rate.
- Logs and recorded video go to `~/nbut2025-log/` by default. Logging uses the project's own fmt-based library, not the ROS 2 logger.
- The README warns that its dependency list may be incomplete. The calibration guide is an external Chinese page on flowus.cn.
- License: Apache-2.0. Last change listed: 2025-06-30. Compare with the original FYT2024 project before choosing this version.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
