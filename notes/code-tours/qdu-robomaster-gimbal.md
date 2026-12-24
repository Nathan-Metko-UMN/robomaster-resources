# Code tour: Gimbal: two-axis gimbal control module for LibXR, WEILAI (Qingdao University)

<!-- source: https://github.com/QDU-Robomaster/Gimbal -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: Single-header LibXR module that controls a pitch and yaw gimbal with IMU angle and rate loops, torque output, feedforward, gravity compensation and patrol mode. -->

A single-header C++ module that runs angle and rate loops for a pitch and yaw gimbal and sends torque commands to two motors. It runs as a LibXR thread on an embedded controller; no specific board is named. It is a reusable module, not full robot firmware: motor, command and IMU data come from other modules.

[Repository](https://github.com/QDU-Robomaster/Gimbal) · WEILAI (Qingdao University) · license: Apache-2.0 · commit `7ff4665` of 2026-12-02 · [README notes](../repos/qdu-robomaster-gimbal.md)

## How it runs

1. Construction (`Gimbal.hpp`): the `Gimbal` constructor copies `Param`, then creates `GimbalThread` running `ThreadFunc`. Default stack depth is 2048, default priority `MEDIUM`.
2. Events (`Gimbal.hpp`): the constructor registers the four `GimbalEvent` modes on `gimbal_event_`. `CMD_EVENT_START_CTRL` and `CMD_EVENT_LOST_CTRL` from `CMD` both call `SetMode(SET_MODE_RELAX)`.
3. Inputs (`Gimbal.hpp`): `ThreadFunc` subscribes to `gimbal_cmd`, `ahrs_euler` and `bmi088_gyro` (default names). Each pass copies any new data, then calls `Update()`, `ParseCMD()`, `Control()` and `Sleep(2)` (2 ms).
4. Feedback (`Gimbal.hpp`): `Update()` refreshes both motors, measures `dt_` in seconds, subtracts `pit_zero_` and `yaw_zero_` from `abs_angle`, and publishes both angles through `topic_yaw_angle_` and `topic_pit_angle_`.
5. Operator targets (`Gimbal.hpp`): under `CMD_OP_CTRL`, `ParseCMD()` integrates yaw and pitch input into target angles, scaled by `GIMBAL_MAX_SPEED` (4 pi rad/s). `SET_MODE_LOW_SENSITIVITY` multiplies this by 0.1.
6. Automatic targets (`Gimbal.hpp`, per README): with `cmd.GetAIGimbalStatus()` true, command angles and derivatives apply directly. Otherwise `SET_MODE_AUTOPATROL` turns yaw at 1 rad/s and swings pitch; other modes integrate stick input, yaw inverted.
7. Pitch output (`Gimbal.hpp`, per README): angle loop on IMU Euler angle, rate loop on IMU gyro, plus `j_pit` inertia feedforward and gravity term `-pit_lc * sin(pitch + pit_theta)`. The pitch target is clamped to the limits.
8. Yaw output (`Gimbal.hpp`, per README): angle and rate loops, plus `j_yaw` inertia feedforward and damping `yaw_k` times yaw motor velocity. Both axes are sent to the motors in torque mode.
9. Mode changes (`Gimbal.hpp`): in `SetMode()`, `SET_MODE_RELAX` disables motors, clears targets and resets PIDs. Other modes take the current attitude as target and reset PIDs, except switches between common and low sensitivity.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/QDU-Robomaster/Gimbal/blob/7ff46653da253e3acf048e180fb38ce5f6b9c6d0/README.md) | Bilingual Chinese and English manual: purpose, modes, constructor, parameter list with units and defaults. Read this first. |
| [`Gimbal.hpp`](https://github.com/QDU-Robomaster/Gimbal/blob/7ff46653da253e3acf048e180fb38ce5f6b9c6d0/Gimbal.hpp) | All the code. Start with the `GimbalEvent` enum and the `Param` struct, then the constructor, `ThreadFunc`, `Update`, `ParseCMD`, `Control`, `JFeedforward` and `SetMode`. |
| Gimbal.hpp (manifest comment at top) | Module dependencies: `QDU-Robomaster/CMD`, `QDU-Robomaster/Motor` and `QDU-Robomaster/Referee`, each with ref `same-or-dev`. |
| [`CMakeLists.txt`](https://github.com/QDU-Robomaster/Gimbal/blob/7ff46653da253e3acf048e180fb38ce5f6b9c6d0/CMakeLists.txt) | CMake file for the module. Its content was not available for this tour. |
| [`.github/workflows/build.yml`](https://github.com/QDU-Robomaster/Gimbal/blob/7ff46653da253e3acf048e180fb38ce5f6b9c6d0/.github/workflows/build.yml) | CI job that calls the shared `xrobot-org/XRobot` workflow `module-ci.yml@v1` on push, pull request or manual start. |
| [`LICENSE`](https://github.com/QDU-Robomaster/Gimbal/blob/7ff46653da253e3acf048e180fb38ce5f6b9c6d0/LICENSE) | License text; the repository is listed as Apache-2.0. |

## To run it on your robot

- Gains: set `pid_yaw_angle`, `pid_yaw_omega`, `pid_pit_angle` and `pid_pit_omega` in the `Param` you pass to `Gimbal`. Every term defaults to 0, including `k` and `out_limit`.
- Motors: pass your own `motor_pit` and `motor_yaw` objects of type `Motor`; the README gives `DMMotor` as an example. Motor IDs and bus wiring are not set in `Gimbal.hpp`.
- Zeros and direction: set `pit_zero` and `yaw_zero` in rad. Set `reverse_flag` to `true` only if pitch motor angle and pitch Euler angle increase in the same direction (default `false`).
- Pitch limits: set `pit_max_angle` and `pit_min_angle` in rad. They are motor angles, not IMU angles; the module converts them to an Euler range.
- Mass properties: measure `pit_lc` (center-of-mass distance in m times weight in N), `pit_theta` (rad), and `j_pit` and `j_yaw` (kg*m^2). Tune `yaw_k` for yaw damping. All default to 0.
- Topics: set `euler_topic_name`, `gyro_topic_name` and `gimbal_cmd_topic_name` in `Param` to match your IMU and command modules. Data types are `LibXR::EulerAngle<float>`, a 3x1 float Eigen vector and `CMD::GimbalCMD`.
- Mode switches: bind remote-control events to the IDs on the event returned by `GetEvent()`, usually with `EventBinder`. The module contains no key or switch mapping.
- Patrol: set `patrol_range` (pitch swing amplitude) and `patrol_omega` (rad/ms) in `Param`. The 1 rad/s patrol yaw speed is not a `Param` field.

## Worth reusing

- `JFeedforward()` in `Gimbal.hpp`: static function returning J times the change in target rate over `dt_`. Uses only floats.
- Pitch gravity compensation, `-pit_lc * sin(pitch + pit_theta)`: a one-line formula that needs only pitch angle and two measured constants.
- `SetMode()` pattern in `Gimbal.hpp`: takes the current attitude as the new target and resets PIDs, so an old target is not kept on mode entry. Depends on LibXR PID and motor classes.
- The whole `Gimbal` class: usable in a LibXR project that also has the `CMD`, `Motor` and `Referee` modules.

## Watch out

- About 8,460 characters in the middle of `Gimbal.hpp` were not visible for this tour, including the rest of `ParseCMD()` and `Control()`. Steps marked "per README" were not checked against code.
- Defaults sit in the constructor's default argument, not in `Param` itself. If you pass your own `Param`, fill every field, including stack depth and topic names. The defaults set all gains to 0, so they give no useful output.
- Pitch limiting is off when `pit_max_angle` and `pit_min_angle` are both 0, which is the default. Set them before the first powered test.
- `CMD_EVENT_START_CTRL` also selects `SET_MODE_RELAX`. Regaining control does not start the gimbal; another mode event must be sent.
- `patrol_omega` is in rad/ms, as stated in the `Param` comment. A value meant as rad/s would be 1000 times too fast.
- `JFeedforward()` divides by `dt_` with no zero check inside the function. `dt_` is measured each loop, so timing jitter also affects the feedforward torque.
- `ThreadFunc` keeps using the last command and IMU data if a topic stops. It has no timeout; whether `Control()` checks for stale data or an offline motor could not be seen.
- `SetMode()` runs from event callbacks and changes targets and PIDs that the control thread also uses. No lock appears in `SetMode()` or `ThreadFunc`. Separately, the constructor marks `referee_` as unused.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
