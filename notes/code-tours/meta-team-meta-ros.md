# Code tour: Meta-ROS: ROS 2 control stack for hero, sentry, infantry and engineer, Team Meta

<!-- source: https://github.com/Meta-Team/Meta-ROS -->
<!-- section: embedded/robot-code -->
<!-- about: ROS 2 robot control code from Team Meta with ros2_control chassis, gimbal and shooter controllers, a hero launch file, Gazebo simulation, and an older topic-based stack for other robots. -->

Runs robot control on a Linux computer with ROS 2 Humble or Jazzy, from operator input to motor commands. It holds two generations: an older topic-based motor path and a newer ros2_control path used by `hero.launch.py`. The hero path looks the most complete; several other packages are stubs or broken.

[Repository](https://github.com/Meta-Team/Meta-ROS) · Meta (ZJU-UIUC Institute, Zhejiang University) · license: not stated · commit `3a89a83` of 2025-10-08

## How it runs

1. Setup: `tools/install.sh` installs udev rules and `tools/setupcan.sh` is run after plugging in the peripheral board. Then `ros2 launch meta_bringup hero.launch.py` starts the hero (`README.md`).
2. `meta_bringup/launch/hero.launch.py` expands `urdf/hero/hero.xacro` and starts `ros2_control_node` with `config/hero.yaml`. With `enable_simulation:=true` it starts Gazebo with `rmuc2024.sdf` instead.
3. The same file loads, in fixed order: `joint_state_broadcaster`, `wheels_pid_controller`, `gimbal_position_controller`, `omni_chassis_controller`, `shoot_controller`, `dm_imu_sensor_broadcaster`.
4. It also starts `referee_serial_node`, `hero_vehicle_node` and `super_capacitor_node`. In `perception/referee_serial`, `src/robot_state.cpp` decodes referee system command 0x0201 (HP, heat limit, chassis power limit).
5. `decision/hero_vehicle/src/hero_vehicle.cpp` subscribes to `dbus_control`, `video_link_key_mouse` and `vt03_msg` and passes them to `DbusInterpreter`.
6. `decision/hero_vehicle/src/dbus_interpreter.cpp` runs `update()` in its own thread to build `Move`, `Aim`, `Shoot` and `Chassis`. The node publishes them every 15 ms while active.
7. `meta_chassis_controller/src/omni_chassis_controller.cpp` takes a twist and `/chassis_cmd`, applies the mode (chassis, gimbal, follow, spinning), and `omni_wheel_kinematics.cpp` turns it into wheel velocities.
8. `meta_gimbal_controller/src/gimbal_position_controller.cpp` reads the IMU. Yaw: angle PID to a velocity command. Pitch: motor encoder position plus IMU error, sent as a position command.
9. `meta_shoot_controller/src/shoot_controller.cpp` runs three velocity PIDs, two friction wheels and one feeder wheel, and writes effort commands. `execution/meta_hardware` appears to be the motor driver layer (source not shown).
10. Older path: nodes such as `auto_sentry.cpp` or `km_vehicle.cpp` publish `move`, `aim`, `shoot`. `omni_chassis.cpp`, `agv_chassis.cpp` or `mecanum_chassis.cpp` convert `move` to `motor_goal`, apparently for `execution/motor_controller`.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/Meta-Team/Meta-ROS/blob/3a89a838db0783fe993bee14121ee980df12039c/README.md) | Dependencies, build steps, deploy steps, link to the documentation site |
| [`meta_bringup/launch/hero.launch.py`](https://github.com/Meta-Team/Meta-ROS/blob/3a89a838db0783fe993bee14121ee980df12039c/meta_bringup/launch/hero.launch.py) | Main entry point for the newer stack; shows every node and controller the hero uses |
| [`meta_bringup/config/`](https://github.com/Meta-Team/Meta-ROS/tree/3a89a838db0783fe993bee14121ee980df12039c/meta_bringup/config) | One YAML per launch file, including `hero.yaml`, plus `ros_gz_bridge.yaml` (contents not shown) |
| [`decomposition/metav_description/urdf/`](https://github.com/Meta-Team/Meta-ROS/tree/3a89a838db0783fe993bee14121ee980df12039c/decomposition/metav_description/urdf) | Robot models: `hero`, `sentry`, `sentry25`, `standard`, `standard_omni`, and `playground` for motor tests |
| [`decision/hero_vehicle/src/`](https://github.com/Meta-Team/Meta-ROS/tree/3a89a838db0783fe993bee14121ee980df12039c/decision/hero_vehicle/src) | Hero operator input: node in `hero_vehicle.cpp`, control mapping in `dbus_interpreter.cpp` |
| [`decomposition/meta_chassis_controller/src/`](https://github.com/Meta-Team/Meta-ROS/tree/3a89a838db0783fe993bee14121ee980df12039c/decomposition/meta_chassis_controller/src) | ros2_control chassis controllers for omni wheel and swerve (called AGV), with kinematics and parameter YAML |
| [`decomposition/meta_gimbal_controller/src/`](https://github.com/Meta-Team/Meta-ROS/tree/3a89a838db0783fe993bee14121ee980df12039c/decomposition/meta_gimbal_controller/src) | `gimbal_controller.cpp` (effort output, IMU from a topic) and `gimbal_position_controller.cpp` (used by the hero) |
| [`decomposition/meta_shoot_controller/src/`](https://github.com/Meta-Team/Meta-ROS/tree/3a89a838db0783fe993bee14121ee980df12039c/decomposition/meta_shoot_controller/src) | Friction wheel and feeder wheel controller |
| [`execution/meta_hardware/`](https://github.com/Meta-Team/Meta-ROS/tree/3a89a838db0783fe993bee14121ee980df12039c/execution/meta_hardware) | Hardware layer of the newer stack: CAN, Modbus RTU, motor drivers, motor networks, Unitree SDK headers |
| [`perception/`](https://github.com/Meta-Team/Meta-ROS/tree/3a89a838db0783fe993bee14121ee980df12039c/perception) | Input drivers: `dbus_control`, `wfly_control`, `referee_serial`, `ahrs_feedback`, `engineer_vision` |
| [`interfaces/`](https://github.com/Meta-Team/Meta-ROS/tree/3a89a838db0783fe993bee14121ee980df12039c/interfaces) | Message definitions: `behavior_interface`, `device_interface`, `operation_interface`, `vision_interface` |
| [`meta_bringup/launch/single_motor.launch.py`](https://github.com/Meta-Team/Meta-ROS/blob/3a89a838db0783fe993bee14121ee980df12039c/meta_bringup/launch/single_motor.launch.py) | Bench test for one motor with `motor_tester`; `dm_motor`, `multiple_motors` and `shooter` launch files are similar |
| [`application/`](https://github.com/Meta-Team/Meta-ROS/tree/3a89a838db0783fe993bee14121ee980df12039c/application) | Launch files and YAML for the older stack: infantry, sentry, engineer, SCARA arm, wheel-legged |
| [`decision/auto_sentry/src/`](https://github.com/Meta-Team/Meta-ROS/tree/3a89a838db0783fe993bee14121ee980df12039c/decision/auto_sentry/src) | Simple sentry logic: search sweep, follow `auto_aim`, constant chassis spin |
| decomposition/omni_chassis/, agv_chassis/, mecanum_chassis/ | Older chassis nodes that publish `motor_goal` |
| [`execution/motor_controller/`](https://github.com/Meta-Team/Meta-ROS/tree/3a89a838db0783fe993bee14121ee980df12039c/execution/motor_controller) | Older motor node; `config/motor_config.yaml` has sample entries for DM, Unitree, DJI 6020 and MI motors |

## To run it on your robot

- Chassis size, in the `meta_bringup/config/` YAML: `omni_wheel_joints`, `omni_wheel_forward_angles` and `omni_wheel_sliding_angles` (degrees), `omni_wheel_center_x`, `omni_wheel_center_y`, `omni_wheel_radius`. Lists follow wheel order.
- Robot model: make a folder under `metav_description/urdf/` and point a copy of `hero.launch.py` at it. The shooter joints must be `fric1_shooter_joint`, `fric2_shooter_joint` and `loader_shooter_joint`, fixed in `shoot_controller.cpp`.
- Topics, in the robot YAML: set `enable_ros2_control` to true, or `hero_vehicle` publishes `move` instead of `omni_chassis_controller/reference`. `aim_topic` and `shoot_topic` must match each controller's `~/reference`.
- Gimbal signs in `gimbal_position_controller.cpp`: pitch reference and IMU pitch are negated for a CyberGear motor and a DM IMU. Check the signs before enabling torque on other parts.
- Gains, in the robot YAML: `follow_pid_gains` (chassis), `gains.<yaw joint>_pos2vel` (gimbal), `gains.friction_wheel1_joint_vel2eff`, `friction_wheel2_joint_vel2eff` and `bullet_loader_joint_vel2eff` (shooter). Set `friction_wheel.velocity`, default 0.0.
- Operator limits, in the robot YAML: `control.trans_vel` (default 2.0 m/s), `control.rot_vel` (3.0 rad/s), `control.stick_sens` (1.57 rad/s), `control.deadzone` (0.05). `dbus_interpreter.cpp` hard-codes +/- 45 degree pitch and feed speed 5.0.
- Older stack, `application/config/*.yaml`: the `motor` lists set name, hardware ID, port, brand, type and PID gains by column. Where present, `chassis` sets `wheel_radius` 0.076 m, `deceleration_ratio` 20.0 and sometimes `yaw_offset`.
- Serial ports: the FDILink IMU uses `/dev/tty_IMU` at 921600 baud in `ahrs_driver.launch.py`, which `hero.launch.py` leaves out. Some older YAML files set `referee_port` or `dbus_port`, and the names differ by robot.

## Worth reusing

- `omni_wheel_kinematics.cpp`: inverse kinematics for any number of wheels from angles, positions and radius. Needs only Eigen.
- `OmniChassisController`: chainable ros2_control controller with four chassis modes and a 0.1 s default command timeout. Needs `behavior_interface`, `control_toolbox` and a yaw joint position.
- `GimbalController`: cascaded angle and velocity PID on IMU feedback with effort output and a debug state topic. Needs an IMU topic (default `/gimbal_imu`) and effort-controlled motors.
- `agv_kinematics.cpp`: swerve steering that counts turns and reverses the wheel when that is the shorter move. Needs the `Move` and `MotorGoal` messages.
- Motor bench launch files such as `single_motor.launch.py`, with `motor_tester` and a small URDF: a way to test one motor before building a robot.
- `meta_gazebo.launch.py`: starts Gazebo, spawns a robot at a set position and starts the ROS bridge. Needs `ros_gz_sim` and `ros_gz_bridge`.

## Watch out

- No timeout on firing: `shoot_controller.cpp` keeps its last command if messages stop, so friction wheels and feeder wheel can keep running. The gimbal and shoot controllers also do not zero their outputs on deactivation.
- Hero link loss: in `dbus_interpreter.cpp` the last stick values and `cns_` have no timeout. The node can keep publishing old motion, which also defeats the chassis controller's 0.1 s timeout.
- The hero `apply_deadzone()` clamps input to +/- `deadzone` instead of zeroing small values. With the defaults (0.05 and 2.0 m/s), stick speed tops out at 0.1 m/s.
- `hero.launch.py` has `dbus_control_node` commented out, but only `dbus_control` messages set `rsw`, which controls firing. The VT03 input path shown never changes the shoot command.
- First activation: `Aim` starts at default values and is sent as an absolute IMU angle, so the gimbal may swing to yaw 0. Spinning speed is fixed at 4.0 rad/s in `gyro_mode()`.
- Broken or empty: `referee_vehicle` writes `active != (...)` instead of assigning, so it never publishes. `cc_arm.cpp` builds `EndVel` but never publishes it. `duo_gimbal.cpp` is an empty node.
- The newer swerve code (`agv_wheel_kinematics.cpp`) omits the 1/sqrt(2) factor used in the older `agv_kinematics.cpp`, so a square chassis would spin about 1.41 times too fast. It also has a FIXME on steering reversal.
- Unused in the controllers shown: `friction_wheel.inverse`, `bullet_loader.velocity`, `control_mode`, and `max_power` in `Chassis`. `hero.launch.py` does not start the `power_limit` package. No repository license is stated.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
