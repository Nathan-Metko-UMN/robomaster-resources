# MiniGimbal: small pitch and scope motor control for lob shots, QDU-Robomaster

<!-- source: https://github.com/QDU-Robomaster/MiniGimbal -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: LibXR C++ module from Qingdao University that controls a small pitch motor and a scope motor to adjust the view for lob shots, with re-zeroing and referee UI lines. -->

A single-header C++ module for the LibXR/XRobot framework, by Qingdao University's QDU-Robomaster team. It drives a small pitch motor and a scope motor to adjust the operator's view for lob shots. The README does not name the robot type or any test results.

[Repository](https://github.com/QDU-Robomaster/MiniGimbal) · C++ · WEILAI (Qingdao University) · license: Apache-2.0 · last change 2026-10-11

## What you need

- LibXR (version not stated)
- QDU-Robomaster/Motor module (motor interface)
- QDU-Robomaster/RMMotor instances, used for both motors in the example configuration
- QDU-Robomaster/Referee module (used to draw operator UI lines)
- One small pitch motor and one scope motor (models not stated)
- A source of gimbal attitude publishing `LibXR::EulerAngle<float>`, default topic `ahrs_euler`
- The `xrobot` command-line tool, to add the module instance

## Build and run

1. In an existing XRobot/LibXR project, run `xrobot instance add QDU-Robomaster/MiniGimbal` to write a module instance into the configuration.
2. List two `QDU-Robomaster/RMMotor` instances and one `QDU-Robomaster/Referee` instance before the MiniGimbal instance.
3. Set `motor_small_pitch`, `motor_scope` and `referee` to the ids of those instances.
4. Set `euler_topic_name` to the topic your attitude module publishes (default `ahrs_euler`).
5. Tune the four PID blocks (`pid_pit_angle`, `pid_pit_omega`, `pid_scope_angle`, `pid_scope_omega`) and `scope_open_angle` (rad) on your mechanism.
6. From your control code, use the event object from `GetEvent()` to trigger modes such as `SET_MODE_COMMON`, `SET_MODE_LOB`, `SET_SCOPE_OPEN` and `SET_SCOPE_CLOSE`.
7. Call `DrawUI()` repeatedly to show the pitch and scope lines; each call draws only one of the two, on layer 1.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/QDU-Robomaster/MiniGimbal/blob/master/README.md) | Chinese and English documentation: events, constructor, parameters, topic and a YAML example |
| [`MiniGimbal.hpp`](https://github.com/QDU-Robomaster/MiniGimbal/blob/master/MiniGimbal.hpp) | The module source, in one header |
| [`CMakeLists.txt`](https://github.com/QDU-Robomaster/MiniGimbal/blob/master/CMakeLists.txt) | CMake build file for the module |
| [`.github/`](https://github.com/QDU-Robomaster/MiniGimbal/tree/master/.github) | GitHub configuration; contents not listed |
| [`LICENSE`](https://github.com/QDU-Robomaster/MiniGimbal/blob/master/LICENSE) | Apache-2.0 license text |

## Good to know

- Each motor has an angle loop in series with a speed loop and is commanded in current mode. The control thread sleeps 2 ms after each pass; defaults are stack depth 1536 and medium priority.
- The 36:1 reduction ratio and the 14976 rpm speed normalization are described as fixed values and are not in the parameter list, so other motors or gearboxes probably need a source edit.
- Zero is the motor angle at the first refresh after startup, so the mechanism's position at power-on matters.
- `RESET_MINIGIMBAL` re-zeros, only in `COMMON` mode: fixed current for 0.8 s, relaxed until 1.5 s, then the current angles become zero. Check that your mechanism can take this drive.
- In lob mode the pitch target is the initial angle plus (gimbal IMU pitch + 0.13), with that sum limited to -0.78 to 0. Send `RESET_LOB_MODE` to recompute it from the current IMU pitch.
- `scope_open_angle` defaults to 0, so the scope does not move on open until you set it. The example uses 1.5 rad.
- The example PID gains differ from the defaults, for instance pitch speed loop p is 8.0 against 5.0. The README says to calibrate them on the mechanism.
- Not covered in the README: main controller board, motor models, mechanical design or CAD, wiring, full build and flash steps, and measured performance.
- Licensed Apache-2.0. Created 2026-05-10, last changed 2026-10-11. No season is stated.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
