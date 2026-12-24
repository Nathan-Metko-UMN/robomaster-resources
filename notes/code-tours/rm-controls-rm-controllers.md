# Code tour: rm_controllers: ROS 1 ros_control controllers for RoboMaster robots (rm-controls)

<!-- source: https://github.com/rm-controls/rm_controllers -->
<!-- section: embedded/frameworks -->
<!-- about: ROS 1 ros_control plugins in C++ for RoboMaster chassis (omni, mecanum, swerve, balancing, wheel-legged), gimbal with trajectory solvers, and shooter. -->

C++ ros_control plugins that drive the chassis, gimbal, shooter and wheel-legged balancing of RoboMaster robots from an onboard computer running ROS 1. It needs `rm_common` and `rm_msgs`, which are not in this repository. The main controllers are full implementations; the test configs are partly out of date.

[Repository](https://github.com/rm-controls/rm_controllers) · license: BSD-3-Clause · commit `e536d99` of 2026-12-13

## How it runs

1. Start-up: a launch file such as `rm_chassis_controllers/test/load_controllers.launch` loads a YAML file and calls `controller_manager load`. Each controller is a pluginlib class with `init()` and `update()`, some also `starting()`.
2. Robot state: `robot_state_controller/src/robot_state_controller.cpp` builds a KDL tree from `robot_description`, computes all transforms from joint positions, registers the `robot_state` handle that other controllers look up, and publishes TF.
3. Chassis input: `rm_chassis_controllers/src/chassis_base.cpp` takes `cmd_vel` (`Twist`) and `/cmd_chassis` (`rm_msgs::ChassisCmd`) through realtime buffers. Speeds go to zero when `cmd_vel` is older than `timeout`.
4. Chassis modes: `ChassisBase::update()` in `chassis_base.cpp` ramps the command, updates odometry, runs `raw()`, `follow()` or `twist()`, then calls `moveJoint()` and `powerLimit()` of the drive type.
5. Wheels: `omni.cpp` maps chassis speed to wheels with a matrix built from each wheel's pose, radius and roller angle. `swerve.cpp` computes pivot angle and wheel speed per module. Both then scale torque to fit `ChassisCmd.power_limit`.
6. Wheel-legged: `bipedal_wheel_controller/controller.cpp` estimates state from IMU, leg geometry and a Kalman filter, then runs the mode picked by `ModeManager`. `controller_mode/normal.cpp` applies LQR gains fitted against leg length.
7. Gimbal: `rm_gimbal_controllers/src/gimbal_base.cpp` reads `command` (`rm_msgs::GimbalCmd`), looks up `odom` transforms and runs `RATE`, `TRACK`, `DIRECT`, `TRAJ` or `POSE`. Each axis has a position PID and a joint velocity controller.
8. Auto-aim: `gimbal_base.cpp` takes targets from `/sp_vision/track`. `bullet_solver.cpp` predicts target motion and picks the armor plate. With `track_solver_type: external_mpc_aim`, it uses `/sp_vision/mpc_gimbal_aim` instead.
9. Shooter: `rm_shooter_controllers/src/standard.cpp` reads `command` (`rm_msgs::ShootCmd`) and runs `STOP`, `READY`, `PUSH`, `BLOCK`. It sets friction wheel speed, steps the feeder wheel by 2*pi/`push_per_rotation` and reverses it on a jam.
10. Outputs: most controllers write joint efforts to `EffortJointInterface`. `rm_dshot_shooter_controllers/src/standard.cpp` sends friction wheel speeds to `VelocityJointInterface`. Shooter state goes out on `state` and `/local_heat_state/shooter_state`.

## Read in this order

| File | What is there |
|---|---|
| [`robot_state_controller/src/robot_state_controller.cpp`](https://github.com/rm-controls/rm_controllers/blob/e536d99e7d37a46d09ace1e5af6bba8c547028ca/robot_state_controller/src/robot_state_controller.cpp) | Transform tree and the `robot_state` handle that chassis and gimbal depend on. Read first. |
| [`rm_chassis_controllers/src/chassis_base.cpp`](https://github.com/rm-controls/rm_controllers/blob/e536d99e7d37a46d09ace1e5af6bba8c547028ca/rm_chassis_controllers/src/chassis_base.cpp) | Shared chassis logic: command input, timeout, ramps, follow and twist modes, odometry, map and odom transforms. |
| [`rm_chassis_controllers/src/omni.cpp`](https://github.com/rm-controls/rm_controllers/blob/e536d99e7d37a46d09ace1e5af6bba8c547028ca/rm_chassis_controllers/src/omni.cpp) | `OmniController`: wheel matrix for omni or mecanum wheels, odometry, power limit. |
| [`rm_chassis_controllers/src/swerve.cpp`](https://github.com/rm-controls/rm_controllers/blob/e536d99e7d37a46d09ace1e5af6bba8c547028ca/rm_chassis_controllers/src/swerve.cpp) | `SwerveController`: pivot and wheel commands, with separate power budgets for pivots and wheels. |
| [`rm_chassis_controllers/test/`](https://github.com/rm-controls/rm_controllers/tree/e536d99e7d37a46d09ace1e5af6bba8c547028ca/rm_chassis_controllers/test) | Example YAML for mecanum, omni, swerve, balance and VMC controllers, plus two launch files. The chassis YAML contents were not shown to this reader. |
| [`rm_gimbal_controllers/src/gimbal_base.cpp`](https://github.com/rm-controls/rm_controllers/blob/e536d99e7d37a46d09ace1e5af6bba8c547028ca/rm_gimbal_controllers/src/gimbal_base.cpp) | Gimbal modes, IMU use, feedforward, track inputs, solver selection. |
| [`rm_gimbal_controllers/src/bullet_solver.cpp`](https://github.com/rm-controls/rm_controllers/blob/e536d99e7d37a46d09ace1e5af6bba8c547028ca/rm_gimbal_controllers/src/bullet_solver.cpp) | Trajectory and armor plate selection for moving and spinning targets. |
| [`rm_gimbal_controllers/src/ballistic_solver.cpp`](https://github.com/rm-controls/rm_controllers/blob/e536d99e7d37a46d09ace1e5af6bba8c547028ca/rm_gimbal_controllers/src/ballistic_solver.cpp) | Drag trajectory solver (RK4 plus Newton) for a target point received on `/base2target`. |
| [`rm_gimbal_controllers/src/dual_yaw_controller.cpp`](https://github.com/rm-controls/rm_controllers/blob/e536d99e7d37a46d09ace1e5af6bba8c547028ca/rm_gimbal_controllers/src/dual_yaw_controller.cpp) | `DualYawController`: adds a second, base yaw joint under the normal gimbal. |
| [`rm_shooter_controllers/src/standard.cpp`](https://github.com/rm-controls/rm_controllers/blob/e536d99e7d37a46d09ace1e5af6bba8c547028ca/rm_shooter_controllers/src/standard.cpp) | Shooter state machine with effort-controlled friction wheels, jam handling and shot detection. |
| [`rm_dshot_shooter_controllers/src/standard.cpp`](https://github.com/rm-controls/rm_controllers/blob/e536d99e7d37a46d09ace1e5af6bba8c547028ca/rm_dshot_shooter_controllers/src/standard.cpp) | Variant of the shooter for friction wheels commanded by speed, with a speed ramp and an extra PID per wheel. |
| [`rm_chassis_controllers/src/balance.cpp`](https://github.com/rm-controls/rm_controllers/blob/e536d99e7d37a46d09ace1e5af6bba8c547028ca/rm_chassis_controllers/src/balance.cpp) | `BalanceController`: 10-state LQR for a two-wheel robot with two moving momentum blocks. |
| [`rm_chassis_controllers/src/bipedal_wheel_controller/controller.cpp`](https://github.com/rm-controls/rm_controllers/blob/e536d99e7d37a46d09ace1e5af6bba8c547028ca/rm_chassis_controllers/src/bipedal_wheel_controller/controller.cpp) | `BipedalController`: wheel-legged state estimate, slip detection, LQR gain calculation. |
| [`rm_chassis_controllers/src/bipedal_wheel_controller/controller_mode/`](https://github.com/rm-controls/rm_controllers/tree/e536d99e7d37a46d09ace1e5af6bba8c547028ca/rm_chassis_controllers/src/bipedal_wheel_controller/controller_mode) | One file per mode: normal (with jump), stand up, sit down, recover, protect, upstairs. |
| [`rm_chassis_controllers/src/bipedal_wheel_controller/series_legged_vmc_controller.cpp`](https://github.com/rm-controls/rm_controllers/blob/e536d99e7d37a46d09ace1e5af6bba8c547028ca/rm_chassis_controllers/src/bipedal_wheel_controller/series_legged_vmc_controller.cpp) | `VMCController`: controls one leg's length and angle. Useful for testing a leg alone. |
| [`rm_calibration_controllers/`](https://github.com/rm-controls/rm_controllers/tree/e536d99e7d37a46d09ace1e5af6bba8c547028ca/rm_calibration_controllers) | Joint calibration controllers, named mechanical, GPIO and differential. Source not shown to this reader. |

## To run it on your robot

- Robot model: `robot_state_controller.cpp` and `gimbal_base.cpp` read `robot_description`. Your URDF must match your joint names, and gimbal axes must be exactly +1 on x, y or z, because the axis index is found that way.
- Frames: `base_link` and `odom` are fixed in code, and `follow_source_frame` and `command_source_frame` default to `yaw` in `chassis_base.cpp`. Name your links to match.
- Wheels: in the chassis YAML set `wheels/<name>/pose`, `roller_angle` and `radius` for `omni.cpp`, or `modules/<name>/position`, `pivot/offset` and `wheel/radius` for `swerve.cpp`, plus the PID gains.
- Power model: set `power/vel_coeff`, `power/effort_coeff` and `power/power_offset` for your motors, plus the `power/pivot_*` values for swerve. The limiter divides by `effort_coeff`, so it must not be zero.
- Shooter: set `push_per_rotation`, the `block_*` and `anti_block_*` values, and a nested `friction/<group>/<wheel>` block in YAML. The first wheel in a group gets the back speed offset, the second gets the front offset.
- Gimbal: set `imu_name`, the PID gains under `controllers/`, and, if you use `feedforward`, all of `mass_origin`, `gravity` and `enable_gravity_compensation`. Set `bullet_solver` drag, `g` and delays; `g` defaults to 0 in `bullet_solver.cpp`.
- Vision topics: `gimbal_base.cpp` subscribes to fixed names: `/sp_vision/track` (`rm_msgs::TrackData`, ignored when `id` is 0) and `/sp_vision/mpc_gimbal_aim` (`rm_msgs::MPCGimbalAimCmd`). Publish these types or remap the topics.
- Wheel-legged: `controller.cpp` fixes the six joint names (`left_hip_joint` and so on), the IMU name `base_imu` and a pi offset on hip angles. The Gazebo offsets are commented out, so switch them by hand for simulation.

## Worth reusing

- Power limiter in `omni.cpp` (`updatePowerStatus()`, `powerLimit()`): solves a quadratic for the torque that fits each wheel's power share. Needs target and measured speed, commanded torque, fitted coefficients.
- Swerve math in `SwerveController::moveJoint()`: shortest pivot turn with wheel reversal and cosine scaling. Needs only the `angles` package and a 2D vector type.
- `BallisticSolver::simulate()` and `solver()`: RK4 flight with drag and a Newton search for pitch. Core math is plain C++; the wrapper uses ROS parameters and messages.
- Shooter state machine in `rm_shooter_controllers/src/standard.cpp`: jam detection by effort, speed and time, then reverse and retry. Needs feeder wheel position, speed and effort feedback.
- `judgeBulletShoot()` in the shooter: detects a shot from the drop in friction wheel speed. Needs a low-pass filter and two thresholds tuned to your control rate.
- `f_spring_force()` in `series_legged_vmc_controller.cpp`: spring support force along the leg as a function of leg length. Plain geometry; needs `l1`, `l2`, `s2`, `s3`, `alpha_s` and the spring force.

## Watch out

- Both shooter test YAML files use `friction_left` and `friction_right`, but the code reads `friction`. With no friction wheels loaded, `judgeBulletShoot()` still reads `ctrls_friction_[0][0]`, which is an invalid access.
- Launch files only `load` controllers; they do not start them. `gpio_controller.launch` points to a `config/` file that sits in `test/`, and the chassis `ekf` option needs `config/localization.yaml`, which is not in the file tree.
- Load `robot_state_controller` before the chassis or gimbal, since they fetch its `robot_state` handle in `init()`. `rm_chassis_controllers/test/load_controllers.launch` does not load it.
- `protect.cpp` uses `joint_handles_[0]` and `[1]` as wheel speeds, but `controller.cpp` fills those slots with the left hip and left knee; wheels are 4 and 5. Check this before using `PROTECT` mode.
- `getResistanceCoefficient()` in `bullet_solver.cpp` always returns `resistance_coff_qd_800`, marked as hero, at any muzzle speed. `reconfigCB()` does not copy that value from the start-up config as it does the others, so check the live value.
- `ballistic_solver.cpp` leaves `gun_offset_x` and `gun_offset_z` out of `reconfigCB()`, so the YAML values are lost when that callback first runs, normally at start-up. If Newton does not converge, it returns the lookup table pitch with no warning.
- The shooter `update()` has no command timeout: the last `ShootCmd` stays active if messages stop. The DShot version feeds once wheels pass about 3.14 rad/s and does not use `push_wheel_speed_threshold` in `push()`.
- Hard-coded values: ramp filters assume a 0.001 s loop, the power limiter assumes 4 wheels, `active_suspension.cpp` fixes leg positions and efforts, and `balance.cpp` drives the blocks at an effort of 80 when stuck.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
