# TurtleHead: upper-board gimbal and shooter controller, SCNU Vanguard sentry, season 2027

<!-- source: https://github.com/SCNU-Vanguard/TurtleHead -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: C++ upper-board module for a retracting-neck sentry: 1 kHz small yaw, pitch and neck control with interlocks, plus 200 Hz control of three friction wheels and an M2006 feeder wheel. -->

C++ control module by SCNU Vanguard for the upper board of a dual-board sentry whose head retracts on a folding neck. It runs gimbal and neck interlocks at 1 kHz and three friction wheels plus the feeder wheel at 200 Hz. It is one module, not a complete firmware.

[Repository](https://github.com/SCNU-Vanguard/TurtleHead) · C++ · VANGUARD (South China Normal University, Foshan Campus) · 2027 · license: Apache-2.0 · last change 2026-12-06

## What you need

- GM6020 motor for small yaw
- DM4310 motor for head pitch
- J4310 motor for the neck, which works with a bistable gas spring
- Three friction wheels on G4 ESCs driven by `G4FricMotor` (CAN IDs `0x010` and `0x011..0x013`)
- M2006 motor for the feeder wheel (default reduction ratio 36, 8 projectiles per revolution)
- IMU topics for both the head and the big yaw
- Lower board running `TurtleBase`, linked over CAN-FD by `SCNU-Vanguard/SharedTopicFDCAN`
- QDU-Robomaster modules `Motor`, `CMD`, `Referee` (each `@same-or-dev`)
- SCNU-Vanguard modules `G4FricMotor`, `NeckGimbal` (each `@same-or-dev`); LibXR types and the `xrobot` tool

## Build and run

1. Get the module dependencies: `Motor`, `CMD` and `Referee` from QDU-Robomaster, `G4FricMotor` and `NeckGimbal` from SCNU-Vanguard.
2. In the upper-board firmware project, generate the module entry with `xrobot instance add`. The team keeps its configuration in `User/sentry_gimbal.yaml`, which is not in this repository.
3. In the YAML `args`, connect `motor_small_yaw`, `motor_pit`, `motor_neck`, `fric`, `motor_feeder` and `cmd` to your own instances.
4. Enter your calibration under `param`: encoder zeros, small yaw and pitch limits, neck positions, IMU polarity, PID gains, and gravity terms `pit_lc` and `pit_theta`.
5. Provide the subscribed topics: `gimbal_cmd`, `launcher_cmd`, `gimbal_euler`, `gimbal_gyro`, `big_yaw_euler`, `big_yaw_gyro`, `turtle_base_status` and `launcher_ref`.
6. Bind operator events to the mode IDs: `RELAX` 0, `NORMAL` 1, `STRETCH` 2, `SHRINK` 3, `ENABLE` 4. After `RELAX`, only `ENABLE` clears the kill latch.
7. To shoot, extend the neck and send `FEEDER_CONTINUOUS` (`0x21`). After the friction wheels spin for `fric_ready_ms` (default 2500 ms), a fire request (`isfire` in `launcher_cmd`) starts feeding.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/SCNU-Vanguard/TurtleHead/blob/master/README.md) | Chinese and English reference: control logic, parameters, mode IDs, topics, sample YAML and dependencies |
| [`TurtleHead.hpp`](https://github.com/SCNU-Vanguard/TurtleHead/blob/master/TurtleHead.hpp) | The controller module: `TurtleHead` class and its parameters |
| [`TurtleProtocol.hpp`](https://github.com/SCNU-Vanguard/TurtleHead/blob/master/TurtleProtocol.hpp) | Board-to-board messages `SentryCtrlSync` (16 B) and `TurtleBaseStatus` (8 B), mode enums, `WrapPi`, and the DM motor helper `DriveDMMotorCmd` |
| [`CMakeLists.txt`](https://github.com/SCNU-Vanguard/TurtleHead/blob/master/CMakeLists.txt) | CMake file for the module |
| [`.github/`](https://github.com/SCNU-Vanguard/TurtleHead/tree/master/.github) | GitHub configuration; contents not listed |
| [`LICENSE`](https://github.com/SCNU-Vanguard/TurtleHead/blob/master/LICENSE) | Apache-2.0 license text |

## Good to know

- The README already covers nearly everything in English, so an engineer can work from it directly. The parameter list is more detailed in Chinese, including many default values.
- Retraction is interlocked: the lower board must confirm big yaw is locked at zero, small yaw centers and pitch levels, all held for `shrink_dwell_ms` (default 30 ms), and only then does the neck fold.
- Fault handling: the neck ramp freezes on interlock timeout (default 5000 ms), the neck motor releases after a 2500 ms stall, and the DM4310 shuts down at 90 deg C.
- Pitch and small yaw can each use cascade PID or the `GimbalMbc` controller. The sample YAML enables `GimbalMbc` for pitch only. Pitch control pauses while the neck is folded so its observer cannot saturate against the hard stop.
- Feeding requires an extended neck, ready friction wheels, referee shooter power and barrel heat margin. After any interruption the trigger must be released first. Jams trigger a feeder reversal.
- Sample values are specific to this robot. For example, sample pitch limits are +/-0.48 rad against defaults of -0.35 and 0.11 rad. Recalibrate zeros, limits, neck positions, assist torques and gravity terms.
- The README gives no main controller model, compiler, build or flash commands, wiring, mechanical files or measured results. The YAML sample is only an excerpt.
- `allow_ref_offline_bench_test` allows bench testing without a referee system. Check its setting before a match.
- The GitHub description says 2026 while the README says 2027. The repository was created and last changed on 2026-12-06. License is Apache-2.0.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
