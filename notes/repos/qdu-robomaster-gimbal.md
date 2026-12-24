# Gimbal: two-axis gimbal control module for LibXR, QDU RoboMaster

<!-- source: https://github.com/QDU-Robomaster/Gimbal -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: Single-header LibXR module for pitch and yaw gimbal control with cascaded loops, feedforward, gravity compensation, patrol mode and auto-aim input, by QDU RoboMaster. -->

Single-header C++ module that closes angle and angular-velocity loops on the pitch and yaw axes of a robot gimbal and sends torque commands to the motors. Written by QDU RoboMaster for its LibXR-based module system. The README's sample configuration comes from an omni wheel infantry.

[Repository](https://github.com/QDU-Robomaster/Gimbal) · C++ · WEILAI (Qingdao University) · license: Apache-2.0 · last change 2026-12-23 · **[Code tour](../code-tours/qdu-robomaster-gimbal.md)**

## What you need

- LibXR (version not stated)
- `QDU-Robomaster/CMD` module: gimbal command, control mode, start and lost-control events
- `QDU-Robomaster/Motor` interface, with one motor instance each for pitch and yaw
- Motor drivers used in the sample: `QDU-Robomaster/RMMotor` (pitch) and `QDU-Robomaster/DMMotor` (yaw)
- `QDU-Robomaster/Referee` module for the parameter type; the pointer itself may be `nullptr`
- Gimbal IMU plus attitude estimation publishing Euler angles and angular velocity in the FLU frame
- `xrobot` command-line tool to add the module instance

## Build and run

1. In an XRobot/LibXR project, run `xrobot instance add QDU-Robomaster/Gimbal` to write an instance into the YAML configuration.
2. List the CMD and both motor instances before this one, then put their ids in `cmd`, `motor_pit` and `motor_yaw`. Set `referee` to `nullptr` or a pointer such as `'&ref'`.
3. Match `euler_topic_name`, `gyro_topic_name` and `gimbal_cmd_topic_name` to the names your IMU, attitude and CMD instances publish. Defaults: `ahrs_euler`, `bmi088_gyro`, `gimbal_cmd`.
4. Set `pit_zero`, `yaw_zero`, `pit_max_angle` and `pit_min_angle` in rad from the motor `abs_angle`. Set `reverse_flag` to `true` if pitch motor angle and Euler angle increase in the same direction.
5. Fill in all four PID blocks, including `k`, then `j_pit`, `j_yaw` (kg·m²), `pit_lc` (N·m), `pit_theta` (rad) and `yaw_k` for your mechanism.
6. Bind remote-controller events to the `GimbalEvent` values, usually with `EventBinder`. Start-control and lost-control events both select `SET_MODE_RELAX`, so another mode must be activated before the gimbal moves.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/QDU-Robomaster/Gimbal/blob/master/README.md) | Bilingual Chinese and English reference: modes, parameters, Topics and a full YAML example |
| [`Gimbal.hpp`](https://github.com/QDU-Robomaster/Gimbal/blob/master/Gimbal.hpp) | The module's only C++ file, holding the `Gimbal` class |
| [`CMakeLists.txt`](https://github.com/QDU-Robomaster/Gimbal/blob/master/CMakeLists.txt) | CMake build file for the module |
| [`.github/`](https://github.com/QDU-Robomaster/Gimbal/tree/master/.github) | GitHub configuration; contents not listed |
| [`LICENSE`](https://github.com/QDU-Robomaster/Gimbal/blob/master/LICENSE) | Apache-2.0 license text |

## Good to know

- This is one module, not complete firmware. The README gives no compile or flash steps and names no main controller. It points to `User/RobotConfig/omni_infantry_3.yaml` in the team's bsp-dev-c project for a real configuration.
- All PID terms, including overall gain `k`, default to 0, so the loops produce no output until tuned. Sample proportional gains: yaw angle 14.0, yaw rate 4.8, pitch angle 13.5, pitch rate 3.58. Treat them as specific to that robot.
- Pitch torque combines inertia feedforward, the rate loop and gravity compensation `-pit_lc * sin(pitch + pit_theta)`. Yaw torque combines inertia feedforward, the rate loop and a damping term `yaw_k` times yaw motor speed.
- The control thread sleeps 2 ms after each pass, so it runs somewhat below 500 Hz. Default stack depth is 2048 and priority MEDIUM; the sample uses 1536 and HIGH.
- Four modes: relax, common, low sensitivity (operator input times 0.1) and autopatrol. Operator input is a rate command, at most 4π rad/s, integrated into the target angle.
- For auto-aim, when automatic control is active and `cmd.GetAIGimbalStatus()` is true, the module takes target angles directly and uses their first and second derivatives as feedforward.
- If that status is false, autopatrol turns yaw at 1 rad/s and swings pitch by `patrol_range` at `patrol_omega` (both default to 0, so no pitch sweep). Other modes integrate stick input with yaw direction inverted.
- Pitch limiting is off when both limits are 0, the default. Limits are motor `abs_angle` values; the sample has `pit_max_angle` 0.16 and `pit_min_angle` 5.75, so the maximum can be the smaller number.
- It publishes `yawmotor_angle` (used for chassis follow) and `pitchmotor_angle`, both in rad relative to the zero points. No measured tracking results are given. License is Apache-2.0.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
