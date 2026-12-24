# Code tour: reATRM: ROS 2 robot control on RMCS, JinGang (Hebei Normal University), 2026

<!-- source: https://github.com/JinGangRobo/reATRM -->
<!-- section: embedded/robot-code -->
<!-- about: ROS 2 C++ control stack based on RMCS that runs infantry, sentry and hero gimbal, chassis, shooter and referee UI at 1 kHz on the onboard computer. -->

C++ ROS 2 stack that runs gimbal, chassis, shooter and referee system control at 1000 Hz on the onboard computer. USB-attached C boards pass CAN, UART, remote and IMU data. It has configs for two infantry, a dual-yaw sentry and a hero. The README still marks it as under construction.

[Repository](https://github.com/JinGangRobo/reATRM) · JINGANG (Hebei Normal University) · 2026 · license: not stated · commit `041829a` of 2026-09-05

## How it runs

1. `src/bringup/launch/rmcs.launch.py` reads the `robot` argument, loads `config/<robot>.yaml`, and starts `rmcs_executor`. For the four robot configs it also starts `rmcs_auto_aim_v2_runtime`. Both respawn 1 s after an exit.
2. `src/tasks/system_ctrl/rmcs_executor/src/main.cpp` reads the `components` list. Each `plugin -> name` entry is loaded through pluginlib and added to the `Executor`. The robot YAML files set `update_rate: 1000.0`.
3. `hardware/model/hero.cpp` opens two C boards by USB PID, `TopBoard` and `BottomBoard`. Each has a thread running `handle_events()`, whose callbacks store CAN, DBUS, UART1 and IMU data. `update()` publishes it as named interfaces.
4. `referee/status.cpp` reads `/referee/serial`, checks CRC8 and CRC16, and outputs game stage, heat limit, power limit, hurt data and muzzle speed. After a robot status timeout it uses 45 W, heat limit 50 and cooling 40.
5. `controller/gimbal/simple_gimbal_controller.cpp` picks the auto-aim direction, a scan pattern, or stick and mouse input. `two_axis_gimbal_solver.hpp` applies the pitch limits and outputs yaw and pitch angle errors.
6. Single-yaw robots feed those errors to `ErrorPidController` and then `PidController`. Dual-yaw robots split yaw in `dual_yaw_solver.cpp`; `dual_yaw_controller.cpp` runs PID on the top yaw and sliding mode control on the bottom yaw.
7. `controller/chassis/chassis_controller.cpp` turns sticks, keys or autopilot data into `/chassis/control_velocity`. `chassis_power_controller.cpp` sets `/chassis/control_power_limit` from the referee limit, supercapacitor and a virtual energy buffer.
8. `controller/chassis/omni_wheel_controller.cpp` computes four wheel torques. `qcp_solver.hpp` limits them by motor power and tire friction. If any wheel motor is not alive, all outputs go to 0 for at least 1 s.
9. `controller/shooting/heat_controller.cpp` tracks barrel heat locally and outputs the allowed shot count. `bullet_feeder_controller_17mm.cpp` or `bullet_feeder_controller_42mm.cpp` uses it to drive the feeder wheel and handle jams.
10. In `hardware/model/hero.cpp`, the partner component `HeroCommand` calls `command_update()`, which packs motor torques into CAN frames. `referee/command.cpp` sends operator UI frames at 25 Hz at most.

## Read in this order

| File | What is there |
|---|---|
| [`README.MD`](https://github.com/JinGangRobo/reATRM/blob/041829a59f8b3d9ff9a6fb80682eb4782224f742/README.MD) | Clone command (`--recursive`), Docker notes, udev rule for the C boards, and a gimbal drift checklist. |
| [`src/bringup/launch/rmcs.launch.py`](https://github.com/JinGangRobo/reATRM/blob/041829a59f8b3d9ff9a6fb80682eb4782224f742/src/bringup/launch/rmcs.launch.py) | Entry point. Selects the robot YAML and lists which robots start auto-aim. |
| [`src/bringup/config/`](https://github.com/JinGangRobo/reATRM/tree/041829a59f8b3d9ff9a6fb80682eb4782224f742/src/bringup/config) | One YAML per robot: `dual-infantry`, `dual-sentry`, `mec-hero`, `mini-infantry`, plus `pid-tune-tool`. Holds the component list, USB PIDs, motor zero points and gains. |
| [`src/tasks/system_ctrl/rmcs_executor/`](https://github.com/JinGangRobo/reATRM/tree/041829a59f8b3d9ff9a6fb80682eb4782224f742/src/tasks/system_ctrl/rmcs_executor) | Plugin loader and update loop. Read `src/main.cpp`, then `include/rmcs_executor/component.hpp` for the input and output interface API (header not shown to this tour). |
| [`src/core/utils/system_ctrl/rmcs_core/src/hardware/model/`](https://github.com/JinGangRobo/reATRM/tree/041829a59f8b3d9ff9a6fb80682eb4782224f742/src/core/utils/system_ctrl/rmcs_core/src/hardware/model) | One class per robot: motors, CAN IDs, IMU axis mapping and TF links. `hero.cpp` is a good first read. `legacy/` holds old models saved as `.cpp_`. |
| [`src/core/utils/system_ctrl/rmcs_core/src/hardware/device/`](https://github.com/JinGangRobo/reATRM/tree/041829a59f8b3d9ff9a6fb80682eb4782224f742/src/core/utils/system_ctrl/rmcs_core/src/hardware/device) | Drivers, judged by file name only: DJI, DM and LK motors, BMI088 and HiPNUC IMUs, DR16 receiver, supercapacitor, buzzer, Benewake rangefinder and GY-614 temperature sensor. |
| [`src/core/utils/system_ctrl/rmcs_core/src/controller/gimbal/`](https://github.com/JinGangRobo/reATRM/tree/041829a59f8b3d9ff9a6fb80682eb4782224f742/src/core/utils/system_ctrl/rmcs_core/src/controller/gimbal) | Gimbal input logic, two-axis solver, dual-yaw solver and controller, and `player_viewer.cpp` for a movable operator view and scope. |
| [`src/core/utils/system_ctrl/rmcs_core/src/controller/chassis/`](https://github.com/JinGangRobo/reATRM/tree/041829a59f8b3d9ff9a6fb80682eb4782224f742/src/core/utils/system_ctrl/rmcs_core/src/controller/chassis) | Chassis modes, power limit, omni wheel and swerve controllers, `QcpSolver`, and `operate_logic.cpp`, an assist mode toggled with the E key (loaded only by `dual-infantry.yaml`). |
| [`src/core/utils/system_ctrl/rmcs_core/src/controller/shooting/`](https://github.com/JinGangRobo/reATRM/tree/041829a59f8b3d9ff9a6fb80682eb4782224f742/src/core/utils/system_ctrl/rmcs_core/src/controller/shooting) | Friction wheel, heat, 17 mm feeder, 42 mm feeder and shot logging components. |
| [`src/core/utils/system_ctrl/rmcs_core/src/controller/pid/`](https://github.com/JinGangRobo/reATRM/tree/041829a59f8b3d9ff9a6fb80682eb4782224f742/src/core/utils/system_ctrl/rmcs_core/src/controller/pid) | Generic PID components wired by interface name in YAML, plus scalar and matrix PID calculators. |
| [`src/core/utils/system_ctrl/rmcs_core/src/referee/`](https://github.com/JinGangRobo/reATRM/tree/041829a59f8b3d9ff9a6fb80682eb4782224f742/src/core/utils/system_ctrl/rmcs_core/src/referee) | `status.cpp` parses incoming referee data, `command.cpp` sends outgoing frames, and `app/ui/` draws one operator UI per robot. |
| [`src/core/utils/system_ctrl/autopilot_client/`](https://github.com/JinGangRobo/reATRM/tree/041829a59f8b3d9ff9a6fb80682eb4782224f742/src/core/utils/system_ctrl/autopilot_client) | UDP link between the control loop and a separate navigation program. Only `dual-sentry.yaml` loads it. |
| [`src/core/utils/system_ctrl/rmcs_utility/`](https://github.com/JinGangRobo/reATRM/tree/041829a59f8b3d9ff9a6fb80682eb4782224f742/src/core/utils/system_ctrl/rmcs_utility) | Header-only helpers: DJI CRC, ring buffer, double buffer, tick timer and packet receive. |
| [`src/interface/rmcs_msgs/`](https://github.com/JinGangRobo/reATRM/tree/041829a59f8b3d9ff9a6fb80682eb4782224f742/src/interface/rmcs_msgs) | Shared enums and types: `ChassisMode`, `ShootMode`, `GimbalMode`, `RobotId`, `SerialInterface`, and ROS messages. |
| [`src/core/utils/system_ctrl/rmcs_auto_aim_v2`](https://github.com/JinGangRobo/reATRM/blob/041829a59f8b3d9ff9a6fb80682eb4782224f742/src/core/utils/system_ctrl/rmcs_auto_aim_v2) | Auto-aim package. It appears in the tree as a single entry with no files, so its contents are not covered here. |

## To run it on your robot

- Board IDs: set `usb_pid_top_board` and `usb_pid_bottom_board` in `src/bringup/config/<robot>.yaml`. On Linux, also add the README udev rule for USB vendor `0d00`.
- Zero points: publish a `std_msgs/Int32` on `/gimbal/calibrate`. `hero.cpp` logs new yaw and pitch offsets; copy them to `yaw_motor_zero_point` and `pitch_motor_zero_point`. Dual-yaw configs have separate top and bottom yaw values.
- CAN IDs are in `hardware/model/<robot>.cpp`. Hero feedback IDs: friction wheels 0x201-0x203 on top CAN1, pitch 0x219 on top CAN2, wheels 0x201-0x204 on bottom CAN1, yaw 0x212, feeder 0x214 and supercapacitor 0x20c on bottom CAN2. Command IDs differ.
- Motor type, direction and reduction ratio are set in the constructors in `hardware/model/<robot>.cpp`. The hero uses M3508 wheels and friction wheels, and J4310 pitch, yaw and feeder motors.
- IMU axes: edit the `set_coordinate_mapping` lambda in `hardware/model/<robot>.cpp`. Set gyro offsets with `imu_bias_x`, `imu_bias_y` and `imu_bias_z` in the YAML.
- Camera pose: `hero.cpp` hard-codes `PitchLink` to `CameraLink` as 0.17 m forward and 0.05 m up, then 0.10472 rad about Y in a second `set_transform` call. Check in `fast_tf` that the second call keeps the offset. `MuzzleLink` is at zero offset.
- Chassis: set `mass`, `moment_of_inertia`, `chassis_radius_x`, `chassis_radius_y` and `wheel_radius` in the YAML. `omni_wheel_controller.cpp` compiles in `k1_`, `k2_`, `no_load_power_` and friction 0.6; it ignores the YAML `friction_coefficient`.
- In the YAML, retune the PID blocks, `friction_velocities`, `bullets_per_feeder_turn` and pitch limits in rad (`upper_limit` is the smaller number). For a new robot, also add its name to `enable_vision_entities` in `rmcs.launch.py`.

## Worth reusing

- `controller/chassis/qcp_solver.hpp`: finds the best 2D torque point under a quadratic power limit and linear friction limits. Needs only Eigen.
- `rmcs_utility/ring_buffer.hpp` and `double_buffer.hpp`: lock-free buffers between two threads, standard C++20. `RingBuffer::back()` reads one slot past the last element; `DoubleBuffer::read()` can return false.
- `referee/frame.hpp`, `referee/status.cpp`, `referee/status/field.hpp` and `rmcs_utility/crc/dji_crc.hpp`: referee system parser with timeouts. Needs the `rmcs_executor` component API.
- `utility/kalman_filter.hpp`: linear and extended Kalman filters on Eigen. `dual_yaw_solver.cpp` uses the extended one. Fix the linear one first: it adds the correction to the old estimate, not the prediction.
- `controller/shooting/bullet_feeder_controller_17mm.cpp`: feeder logic with single shot, automatic fire and two-level jam reversal. Needs the component API and a feeder velocity PID.
- `controller/chassis/steering_wheel_controller.cpp`: swerve controller with power limiting. Needs the component API, `QcpSolver`, the PID headers and chassis IMU yaw rate. None of the five configs loads it.

## Watch out

- Both infantry configs and the hero config use `wheel_radius_` and `spinning_bais_coefficient`, but `omni_wheel_controller.cpp` reads `wheel_radius` and `spinning_bias_coefficient`. The hero therefore runs with 0.07 m, not 0.077 m, and zero spin correction.
- Firing on 17 mm robots: with the friction wheels ready and the right switch not down, left switch down fires. With the right switch up, `/gimbal/auto_aim/shoot_permit` fires with no operator trigger. Both switches down disables control.
- `chassis_power_controller.cpp` always subtracts 20 W (`anti_power_leak`) and sets `excess_power_limit` to 0; a comment blames the supercapacitor. At the 45 W fallback limit, the chassis gets 25 W at most without boost.
- In `chassis_power_controller.cpp`, boost in `LAUNCH_RAMP` mode sets an infinite power limit. If supercapacitor energy reads 0 % while enabled, infinity times 0 gives a NaN limit.
- `dual_yaw_solver.cpp` divides its velocity estimate by 4.0 with a TODO about units, and writes `top_yaw_control_angle_` without registering it. The YAML sets `bottom_yaw_max_torque` to 16384.0; the code default is 3.0.
- `bullet_feeder_controller_42mm.cpp` hard-codes its gains, 5 projectiles per turn and a 1.05 rad zero point. Jam detection needs a torque command of 300 or more for about 1000 ticks; check that a J4310 command can reach it.
- `autopilot_client` sends raw C++ structs over UDP, so both programs need identical layouts. `gimbal_faceing` is dummy data. The receive thread blocks in `recvfrom` with no timeout, so shutdown can hang.
- No repository-wide license is stated; only some packages have a `LICENSE` file. Auto-aim, `librmcs`, `hikcamera` and `serial` have no files in the tree, so clone with `--recursive` and check that they download.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
