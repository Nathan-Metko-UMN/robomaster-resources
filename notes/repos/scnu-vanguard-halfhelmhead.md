# HalfHelmHead: upper-board module for a retracting-head infantry, SCNU Vanguard, 2026

<!-- source: https://github.com/SCNU-Vanguard/HalfHelmHead -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: LibXR C++ module for the upper board of SCNU Vanguard's 2026 retracting-head infantry: GM6020 pitch, DM4310 neck, three VESC friction wheels and a CAN-FD link. -->

C++ LibXR module by South China Normal University's Vanguard team for the upper board of a half-swerve infantry whose head retracts. It runs pitch, neck and friction wheel control and exchanges data with a lower board over CAN-FD. It is one module, not a complete firmware project.

[Repository](https://github.com/SCNU-Vanguard/HalfHelmHead) · C++ · VANGUARD (South China Normal University, Foshan Campus) · 2026 · license: Apache-2.0 · last change 2026-12-19

## What you need

- 1 GM6020 pitch motor
- 1 DM4310 neck motor
- 3 VESC ESCs for the friction wheels
- Head IMU publishing `gimbal_euler` and `gimbal_gyro`
- Lower board running `HalfHelmBase`, linked over CAN-FD
- LibXR and Eigen (versions not stated)
- Modules `QDU-Robomaster/Motor`, `QDU-Robomaster/CMD`, `QDU-Robomaster/Referee`
- Modules `SCNU-Vanguard/VescMotor`, `SCNU-Vanguard/NeckGimbal`

## Build and run

1. Generate an instance skeleton in your XRobot project with `xrobot instance add`, for module `SCNU-Vanguard/HalfHelmHead`.
2. In the YAML config, connect `motor_pit`, `motor_neck`, `fric_0`, `fric_1`, `fric_2` and `cmd` to your own instances.
3. Enter calibrated values under `param`: `pit_zero`, pitch limits, `neck_stand_pos`, `neck_lay_pos`, `yaw_shrink_zero`, IMU polarity flags and PID gains.
4. To use the model-based pitch controller, set `pit_lc`, `pit_theta` and the `mbc` block with `enable_pit: true`. Otherwise pitch uses cascade PID plus `pit_gravity_ff`.
5. Set up `HalfHelmBase` on the lower board so that `helm_ctrl_sync` and `helm_base_status` cross the CAN-FD link.
6. Send mode events: `Mode::ENABLE` (1), `NECK_STAND` (0x11), then `SHOOT_READY` (0x31) to spin up and `SHOOT_FIRE` (0x32) to fire.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/SCNU-Vanguard/HalfHelmHead/blob/master/README.md) | Chinese and English text: control logic, mode IDs, parameters and defaults, topics, sample YAML |
| [`HalfHelmHead.hpp`](https://github.com/SCNU-Vanguard/HalfHelmHead/blob/master/HalfHelmHead.hpp) | The module itself: constructor, parameters and control code |
| [`HelmProtocol.hpp`](https://github.com/SCNU-Vanguard/HalfHelmHead/blob/master/HelmProtocol.hpp) | Board-to-board structs `HelmCtrlSync` and `HelmBaseStatus`, plus the `DriveDMMotorCmd` helper for the DM motor |
| [`CMakeLists.txt`](https://github.com/SCNU-Vanguard/HalfHelmHead/blob/master/CMakeLists.txt) | CMake file for the module |
| [`.github/`](https://github.com/SCNU-Vanguard/HalfHelmHead/tree/master/.github) | GitHub configuration; contents not shown in the listing |
| [`LICENSE`](https://github.com/SCNU-Vanguard/HalfHelmHead/blob/master/LICENSE) | Apache-2.0 text |

## Good to know

- The README does not name the main controller board or toolchain, and gives no build or flash commands, wiring diagram, CAN IDs or test results.
- Pitch runs at 1 kHz with a model-based controller and extended state observer. The model is off by default; the fallback is cascade PID with a static gravity offset.
- To retract, pitch must be near its safe angle, lower-board status under 50 ms old and, by default, yaw aligned. Only then does the neck ramp to the stowed position at 1.88 by default.
- Friction wheels default to 8000 rpm. They count as ready after all three stay within 1200 rpm of target for 300 ms, checked every 5 ms. When stopped they coast at 0 mA.
- Firing needs the head up, ready wheels, a live lower-board link and an active system. In auto-aim it also needs an accepted target, unless the fire mode is manual.
- Pitch and neck motors are released if IMU data is older than 20 ms, motor feedback is lost or climb mode is on. The neck motor is also disabled above 90 °C.
- Each cross-board struct is limited to 46 bytes so that it fits one `SharedTopicFDCAN` frame. Control frames go out at 1 kHz.
- The sample YAML differs from the defaults, e.g. `neck_lay_pos` 1.30 against 1.10 and `yaw_shrink_zero` 1.164 against 0.3915. Recalibrate zeros, limits, gains and inertia for another robot.
- Created 2026-12-05 and last changed 2026-12-19, with 0 stars. License is Apache-2.0; the required modules are separate repositories, so check their licenses too.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
