# gary_chassis: ROS 2 chassis control package, GMaster (Xi'an Jiaotong-Liverpool Univ.)

<!-- source: https://github.com/GMasterEmbeddedGroup/gary_chassis -->
<!-- section: embedded/chassis-control -->
<!-- about: GMaster's C++ ROS 2 chassis package: remote teleop, mecanum and omni wheel solvers with odometry, and an undocumented power control part. -->

C++ ROS 2 package from GMaster's GARY software that turns remote control input into wheel speed setpoints for four-wheel mecanum or omni wheel chassis. It also publishes odometry and has a power control part that the README names but does not document.

[Repository](https://github.com/GMasterEmbeddedGroup/gary_chassis) · C++ · GMaster (Xi'an Jiaotong-Liverpool University) · license: not stated · last change 2025-03-14

## What you need

- ROS 2 with lifecycle nodes (distribution not stated in the README)
- Four-wheel mecanum wheel or omni wheel chassis with wheel speed feedback
- Yaw motor encoder data on `/dynamic_joint_states`
- Remote control data on `/remote_control`
- Separate PID controllers that accept the four wheel speed setpoints
- `gary_bringup`, the GARY package where parameters are set

## Build and run

1. Set the node parameters in `gary_bringup`, which is not part of this repository.
2. For `chassis_teleop`, set `x_max_speed`, `y_max_speed` (default 2), `rotate_max_speed` (default 1) and `yaw_encoder_bias` for your robot.
3. For `mecanum_chassis_solver` or `omni_chassis_solver`, set `a`, `b` and `r` (motor spacing and wheel radius), the four wheel output topics and the four motor hardware IDs.
4. Make the velocity topics match: `chassis_teleop` publishes to `/cmd_vel` by default, while the solver listens on `~/cmd_vel`, which is private to the node.
5. Start and stop the nodes with ROS 2 lifecycle commands. The README does not give the exact commands.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/GMasterEmbeddedGroup/gary_chassis/blob/main/README.md) | Node descriptions and parameter lists, in Chinese |
| [`src/`](https://github.com/GMasterEmbeddedGroup/gary_chassis/tree/main/src) | C++ sources (individual files not listed here) |
| [`include/`](https://github.com/GMasterEmbeddedGroup/gary_chassis/tree/main/include) | C++ headers |
| [`package.xml`](https://github.com/GMasterEmbeddedGroup/gary_chassis/blob/main/package.xml) | ROS package manifest; check it for dependencies |
| [`CMakeLists.txt`](https://github.com/GMasterEmbeddedGroup/gary_chassis/blob/main/CMakeLists.txt) | Build targets and required packages |

## Good to know

- `chassis_teleop` converts remote input to mode changes or velocity, and does the frame transforms for chassis-follows-gimbal and spinning. It updates at 200 by default (unit not given, presumably Hz).
- A first-order filter smooths operator input so acceleration is gentler. It is tuned with `x_max_accel` and `y_max_accel` (default 1) and `use_break` (default true).
- The solvers use inverse kinematics for the wheel speed setpoints and forward kinematics for odometry on `/odom`. The README calls the resulting position, relative to the start point, rough.
- `yaw_encoder_bias` is the converted yaw encoder value when the gimbal faces chassis forward. The listed value, 1.960427, is the team's current one, so measure it again on your robot.
- The solvers read `/diagnostics_agg` to check that the lifecycle node is running normally. The `motor_(wheel)_hw_id` parameters are used to flag whether each wheel motor is offline.
- Power control (`chassis_powercontrol`) is mentioned only in the introduction. Its algorithm, parameters and inputs are not explained, so read the source before relying on it.
- The README gives no build steps, ROS 2 distribution, dependency list, target robot, season or test results.
- No license is stated. Ask the team before reusing the code.
- The repository was created 2023-02-08 and last changed 2025-03-14.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
