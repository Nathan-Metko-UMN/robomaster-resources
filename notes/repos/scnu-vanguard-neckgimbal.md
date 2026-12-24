# NeckGimbal: XRobot module for a 2-axis gimbal on a lifting neck, Vanguard (SCNU)

<!-- source: https://github.com/SCNU-Vanguard/NeckGimbal -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: XRobot C++ module that controls a yaw and pitch gimbal on a J4310 lifting neck, with PID or model-based control and a safety interlock for retracting. -->

C++ control module by VANGUARD (South China Normal University, Foshan Campus) that runs the yaw, pitch and lifting neck motors of a robot in one 1 ms thread. It handles motor enabling, gimbal control and a safety interlock for retracting the neck. It is one module, not full robot firmware, and the robot type is not stated.

[Repository](https://github.com/SCNU-Vanguard/NeckGimbal) · C++ · VANGUARD (South China Normal University, Foshan Campus) · license: Apache-2.0 · last change 2026-12-22

## What you need

- Three configured CAN motors for yaw, pitch and neck, driven through the Damiao state logic; the neck motor is a J4310
- A motor driver module such as `VanguardDMMotor`
- `LibXR` and an XRobot project configured through `User/xrobot.yaml`
- `QDU-Robomaster/Motor@same-or-dev`
- `QDU-Robomaster/CMD@same-or-dev`
- `MadgwickAHRS` instance publishing `gimbal_euler` and `gimbal_gyro` at 100 Hz or higher
- IMU data in the FLU frame (nose-up pitch is negative)

## Build and run

1. Add `SCNU-Vanguard/NeckGimbal` to the modules in `User/xrobot.yaml` with `motor_yaw`, `motor_pit`, `motor_neck`, `cmd`, `task_stack_depth` (2048) and `param`.
2. Make sure the `MadgwickAHRS` and `CMD` instances are constructed before this module.
3. Fill in `param`: PID gains, `yaw_zero`, `pit_zero`, pitch limits, neck stretch and shrink positions, the neck window and the yaw centering window.
4. With `EventBinder`, map left switch down to `RELAX`, middle and up to `ENABLE`, and the right switch positions to `NORMAL`, `STRETCH` and `SHRINK`.
5. First power-up: set `mbc.enable_pit` and `mbc.enable_yaw` to false and `pit_lc` to 0, then check remote, IMU and motor directions under cascade PID. Fix a reversed motor with `reverse: true`.
6. Hold the gimbal still at several pitch angles, fit `pit_lc` and `pit_theta`, and check the gravity feedforward direction at low gain.
7. Record motion data and fit inertia and friction offline by least squares with the README equations.
8. Enable `mbc.enable_pit` and `mbc.enable_yaw` one axis at a time. Start the observer bandwidth `wo` at 20 to 25 rad/s.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/SCNU-Vanguard/NeckGimbal/blob/master/README.md) | Chinese and English text: mode logic, interlock, identification equations, all parameters, topics, config example |
| [`NeckGimbal.hpp`](https://github.com/SCNU-Vanguard/NeckGimbal/blob/master/NeckGimbal.hpp) | Main module header, named after the `NeckGimbal` class |
| [`GimbalMbc.hpp`](https://github.com/SCNU-Vanguard/NeckGimbal/blob/master/GimbalMbc.hpp) | Header for `GimbalMbc`, the rigid-body feedforward and extended state observer |
| [`CMakeLists.txt`](https://github.com/SCNU-Vanguard/NeckGimbal/blob/master/CMakeLists.txt) | CMake file of the module |
| [`.github/`](https://github.com/SCNU-Vanguard/NeckGimbal/tree/master/.github) | GitHub configuration; contents not listed |
| [`LICENSE`](https://github.com/SCNU-Vanguard/NeckGimbal/blob/master/LICENSE) | Apache-2.0 license text |

## Good to know

- Retract interlock: the neck shrinks only while yaw is inside the centering window and pitch is within `neck_pit_tolerance` (default 0.03 rad) of its level target. After `interlock_timeout_ms` (default 5000 ms) the neck ramp holds its position.
- Extending is less guarded: `STRETCH` commands the neck target directly, without waiting for yaw to center. In `NORMAL`, operator and auto-aim commands move the gimbal only while the neck counts as extended.
- All three motors relax in `RELAX` mode, or if a motor update fails, a position is not finite, or IMU data is older than 100 ms. Lost-control and start-control events select `RELAX`, which stays latched until `ENABLE`. A motor above 90 degrees C is disabled.
- Two gimbal control options: cascade PID, or a rigid-body model with a second-order extended state observer, selectable per axis. The neck uses MIT mode if `neck_mit_kp` is above 0, otherwise cascade PID.
- Auto-aim targets are slew-limited to 8.0 rad/s in yaw and 2.5 rad/s in pitch by default. If the yaw target is 1.5708 rad or more from the current yaw, the gimbal holds its pose.
- Suggested model gains: natural frequency 18 to 22 rad/s with damping 0.8, giving kp 324 to 484 and kd 28.8 to 35.2. Typical observer bandwidth is 30 to 35 rad/s, with a cap of 300 rad/s.
- Most calibration values default to 0 or false and the example passes an empty `param`, so another robot needs its own gains, zeros, limits and neck positions. No tuned values are given in the README.
- The README has no build or flash commands, main controller name, mechanical files, or test results. It also gives no scripts for the identification step, only the equations.
- License: Apache-2.0. Created 2026-11-29, last changed 2026-12-22. Dependencies are set to `same-or-dev`, not fixed versions.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
