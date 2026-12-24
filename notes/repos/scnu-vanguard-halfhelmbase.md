# HalfHelmBase: lower-board controller for a 2-steer, 2-omni infantry, SCNU Vanguard, 2026

<!-- source: https://github.com/SCNU-Vanguard/HalfHelmBase -->
<!-- section: embedded/chassis-control -->
<!-- about: C++ LibXR module for the lower board of SCNU Vanguard's 2026 retracting-head infantry: yaw, 2-swerve 2-omni chassis with power limiting, and feeder with heat and jam handling. -->

A single-header C++ LibXR module by VANGUARD (South China Normal University, Foshan Campus) that runs the lower board of its 2026 infantry with a retracting head. It controls the yaw motor, a chassis with two swerve and two omni wheels, and the feeder wheel. It is one module, not a complete firmware project.

[Repository](https://github.com/SCNU-Vanguard/HalfHelmBase) · C++ · VANGUARD (South China Normal University, Foshan Campus) · 2026 · license: Apache-2.0 · last change 2026-12-22

## What you need

- MC02 controller as the lower board, plus an upper board linked over FDCAN (`SharedTopicFDCAN`)
- 4x M3508 drive motors (2 on swerve wheels, 2 on omni wheels), feedback IDs `0x201` to `0x204`
- 2x GM6020 steering motors
- 1x DM6006 yaw motor and 1x M2006 feeder motor
- Supercapacitor (read through `PowerControl`) and referee system UART
- LibXR and the `xrobot` command-line tool
- Modules `QDU-Robomaster/Motor`, `QDU-Robomaster/PowerControl`, `QDU-Robomaster/Referee`
- `SCNU-Vanguard/HalfHelmHead` for the cross-board protocol `HelmProtocol.hpp`
- `SCNU-Vanguard/NeckGimbal` for the yaw model compensation `GimbalMbc.hpp`

## Build and run

1. In an existing XRobot/LibXR project, add the module: `xrobot instance add SCNU-Vanguard/HalfHelmBase`.
2. Under `modules:` in the YAML config, list the four drive motors, two steering motors, `motor_yaw`, `motor_feeder` and `power_control` before this instance.
3. Copy the README example config, then set your own zero angles, wheel radii, reduction ratios, mount angles and PID values under `param:`.
4. Bridge `helm_ctrl_sync` and `helm_base_status` between the two boards with `SharedTopicFDCAN`, and run a `Referee` instance for the three referee topics.
5. For bench tests without a referee system, set `allow_ref_offline_bench_test: true`. Set it back to `false` for matches.
6. Optional: for model-based yaw compensation, fill in the `mbc` field under `param:` with valid values and `enable_yaw` set to `true`. Otherwise yaw uses cascade PID.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/SCNU-Vanguard/HalfHelmBase/blob/master/README.md) | Chinese and English text: control logic, all parameters with defaults, topics, example YAML config, dependencies |
| [`HalfHelmBase.hpp`](https://github.com/SCNU-Vanguard/HalfHelmBase/blob/master/HalfHelmBase.hpp) | The module source, in one header |
| [`CMakeLists.txt`](https://github.com/SCNU-Vanguard/HalfHelmBase/blob/master/CMakeLists.txt) | CMake file for the module |
| [`.github/`](https://github.com/SCNU-Vanguard/HalfHelmBase/tree/master/.github) | GitHub configuration; contents not shown in the file list |
| [`LICENSE`](https://github.com/SCNU-Vanguard/HalfHelmBase/blob/master/LICENSE) | Apache-2.0 license text |

## Good to know

- One thread runs at 1 kHz: yaw every tick, chassis kinematics and power limiting at 500 Hz, feeder, heat estimate and status publishing at 200 Hz.
- If the upper-board link is silent for more than 20 ms, yaw and chassis motors are released and the feeder brakes, then releases. Firing stays blocked until the link is back and the trigger has been let go.
- Power limiting covers only the four M3508 motors, not the GM6020 steering motors. The limit follows referee power and buffer energy, adds 25 W when the supercapacitor is above 15%, and defaults to 45 W with no referee data.
- Firing needs heat room: 10 heat per shot and a 20 margin by default. The estimate counts feeder rotation, including coasting after a stop, and takes the higher of its own and the referee value.
- A jam is confirmed over 300 ms by torque or current, then the feeder backs off 0.26 rad. After 3 failed retries it locks until the trigger is released. Feed rate is capped at 30 Hz.
- The yaw motor is disabled above 90 °C, which also blocks firing. Spinning is inhibited while the head is retracted or yaw is locked.
- Defaults and the example config differ, for example `yaw_shrink_zero` is 0.39 rad by default and 1.164 rad in the example. Zero angles and PID gains must be measured and tuned on your robot.
- The README gives no compiler, build or flashing steps, wiring diagram, dependency versions or test results. The upper-board control is not in this repository.
- The README is already fully bilingual, so no translation is needed. The license is Apache-2.0. The repository was created 2026-12-05 and last changed 2026-12-22.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
