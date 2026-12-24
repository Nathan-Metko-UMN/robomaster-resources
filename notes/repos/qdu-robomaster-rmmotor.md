# RMMotor: CAN driver for M2006, M3508 and GM6020 motors, QDU-Robomaster

<!-- source: https://github.com/QDU-Robomaster/RMMotor -->
<!-- section: embedded/drivers -->
<!-- about: C++ LibXR module that drives M2006, M3508 and GM6020 motors over CAN with torque or current commands, feedback decoding and a 75 C output cutoff. -->

A single-header C++ module for the LibXR firmware framework that drives DJI M2006, M3508 and GM6020 motors over CAN. It sends torque or current commands and decodes feedback. From QDU-Robomaster (Qingdao University); not tied to one robot type.

[Repository](https://github.com/QDU-Robomaster/RMMotor) · C++ · WEILAI (Qingdao University) · license: Apache-2.0 · last change 2026-12-06

## What you need

- M2006, M3508 or GM6020 motor
- CAN bus exposed as a `LibXR::CAN` object, registered in the board support package with `XR_REGISTER`
- LibXR (version not stated)
- `QDU-Robomaster/Motor`, the motor interface this module implements
- `xrobot` command-line tool, used to add the module instance

## Build and run

1. Register the CAN bus in the board support package with `XR_REGISTER`, for example under the name `can1`.
2. Run `xrobot instance add QDU-Robomaster/RMMotor` to write an instance into the YAML configuration.
3. In that instance set `can_bus` to the registered name and `model` to `RMMotor::Model::MOTOR_M2006`, `MOTOR_M3508` or `MOTOR_GM6020`.
4. Set `feedback_id` to match the motor: `0x201` to `0x208` for M2006/M3508, `0x205` to `0x20B` for GM6020. Set `reverse` if the direction must flip.
5. In the control loop, call `Update()` to decode feedback, then `Control()` with `MODE_TORQUE` or `MODE_CURRENT`.
6. Call `Control()`, `Relax()` or `Disable()` once per cycle for every motor in a group, or the shared CAN frame is not sent.

## Where things are

| Path | What is there |
|---|---|
| [`RMMotor.hpp`](https://github.com/QDU-Robomaster/RMMotor/blob/master/RMMotor.hpp) | The driver; the only C++ source file in the repository |
| [`README.md`](https://github.com/QDU-Robomaster/RMMotor/blob/master/README.md) | Bilingual Chinese and English: CAN ID tables, motor constants, constructor, YAML example |
| [`CMakeLists.txt`](https://github.com/QDU-Robomaster/RMMotor/blob/master/CMakeLists.txt) | CMake build file for the module |
| [`.github/`](https://github.com/QDU-Robomaster/RMMotor/tree/master/.github) | GitHub configuration; contents not listed |

## Good to know

- Control frame IDs: M2006/M3508 use `0x200` for feedback `0x201`-`0x204` and `0x1FF` for `0x205`-`0x208`. GM6020 uses `0x1FE` for `0x205`-`0x208` and `0x2FE` for `0x209`-`0x20B`.
- Constants (N*m/A, max current, full-scale command): M2006 0.005, 10 A, 10000; M3508 0.0156224, 20 A, 16384; GM6020 0.741, 3 A, 16384.
- `MODE_TORQUE` takes output-shaft torque and divides it by `reduction_ratio`. `MODE_CURRENT` reads a normalized current from -1 to 1 out of the `velocity` field. Other modes are ignored, so speed and position loops must live elsewhere.
- Position is single-turn only, in rad, from an 8192-count encoder. `velocity` is in rpm and `omega` in rad/s. Multi-turn tracking is not described.
- Above 75 C feedback temperature, output is set to 0 and a warning is logged. The README does not describe a gradual reduction before that point.
- Loss of feedback is reported slowly: `Update()` returns `NO_RESPONSE` only after more than 255 consecutive calls without a frame.
- `Enable()`, `ClearError()` and `SaveZeroPoint()` do nothing. `Disable()` and `Relax()` both send zero current.
- The README gives no build or flash steps, supported boards, LibXR version or test results. It is a module for a LibXR project, not a complete firmware.
- Apache-2.0 license. Created 2025-11-18, last changed 2026-12-06.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
