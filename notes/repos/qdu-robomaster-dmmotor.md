# DMMotor: LibXR CAN driver for Damiao DM4310 and DM8009 motors, QDU RoboMaster

<!-- source: https://github.com/QDU-Robomaster/DMMotor -->
<!-- section: embedded/drivers -->
<!-- about: LibXR C++ CAN driver for Damiao DM4310 and DM8009 motors with MIT, torque, position and velocity modes, from QDU RoboMaster. -->

C++ driver module from QDU RoboMaster (Qingdao University) that runs Damiao DM4310 and DM8009 motors over CAN through the team's shared `Motor` interface. It is one building block for LibXR firmware, not a full robot program, and is not tied to one robot type.

[Repository](https://github.com/QDU-Robomaster/DMMotor) · C++ · WEILAI (Qingdao University) · license: Apache-2.0 · last change 2026-12-20

## What you need

- Damiao DM4310 or DM8009 motor on a CAN bus
- LibXR (version not stated)
- `QDU-Robomaster/Motor` interface module
- A board support package that registers the CAN bus with `XR_REGISTER`
- `xrobot` command-line tool, for the documented way to add the module

## Build and run

1. In a LibXR project, register the CAN bus in the board support package with `XR_REGISTER`, for example as `can1`.
2. Add an instance: `xrobot instance add QDU-Robomaster/DMMotor`.
3. In the YAML entry it writes, set `can_bus` to the registered name, then set `model` (`DMMotor::Model::MOTOR_DM4310` or `DMMotor::Model::MOTOR_DM8009`), `reverse` and `can_id`.
4. Make the motor's own IDs match: it must accept commands on `can_id` and send feedback on `0x10 + can_id`.
5. List this instance before any module that uses it, and give its id (for example `motor_pit`) as that module's `Motor&` argument, as with `QDU-Robomaster/Gimbal`.
6. From code, call `Enable()`, then `Control()` with a `MotorCmd` or `MITControl(pos, vel, kp, kd, tor)`. Call `Update()` to decode the newest feedback.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/QDU-Robomaster/DMMotor/blob/master/README.md) | Chinese and English documentation: modes, model ranges, constructor, YAML example, dependencies |
| [`DMMotor.hpp`](https://github.com/QDU-Robomaster/DMMotor/blob/master/DMMotor.hpp) | The driver; the only C++ file at the top level |
| [`CMakeLists.txt`](https://github.com/QDU-Robomaster/DMMotor/blob/master/CMakeLists.txt) | CMake build file for the module |
| [`.github/`](https://github.com/QDU-Robomaster/DMMotor/tree/master/.github) | GitHub configuration; contents not shown in the listing |
| [`LICENSE`](https://github.com/QDU-Robomaster/DMMotor/blob/master/LICENSE) | Apache-2.0 license text |

## Good to know

- Modes: MIT, torque (MIT frame with only torque set), position with velocity, and velocity. `MODE_CURRENT` is ignored.
- Commands are clamped to the model range. DM4310: 6.283185 rad, 30 rad/s, 10 N·m. DM8009: 12.56637 rad, 45 rad/s, 54 N·m. Both use KP 0 to 500 and KD 0 to 5. Another Damiao model would need its own range added.
- Overheat handling: above 90 °C in MIT and position modes, or 85 °C in velocity mode, it sends a disable frame and logs a warning. The control frame from that same call is still sent afterwards, so test the real shutdown behavior.
- Feedback covers position (rad), speed (rad/s and rpm), torque (N·m), the higher of two temperatures, error code and state. Only the latest frame is kept.
- `reduction_ratio` is not used in the calculation, so account for any external gearing in your own code.
- `reverse = true` negates position, speed and torque in both feedback and commands.
- Special frames: enable `0xFC`, disable `0xFD`, clear error `0xFB`, save zero point `0xFE`. `Relax()` does the same as `Disable()`.
- The README gives no build or flash steps, supported boards, LibXR version, CAN bit rate or test results. The README is already bilingual, so the English half can be read directly.
- License is Apache-2.0. Created 2025-11-18, last changed 2026-12-20.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
