# embedded-2026: shared STM32F407 C board firmware, Xidian University IRobot, season 2026

<!-- source: https://github.com/XDU-IRobot/embedded-2026 -->
<!-- section: embedded/robot-code -->
<!-- about: Xidian University IRobot's season 2026 STM32F407 C board firmware, with shared controllers and separate targets for infantry, drone, sentry and dart launcher. -->

Season 2026 firmware repository of the IRobot team at Xidian University. One CubeMX and CMake base serves many robots: swerve infantry, drone gimbal, dart launcher, an omni wheel target car and the 2025 sentry. The engineer arm and special hardware projects are kept elsewhere.

[Repository](https://github.com/XDU-IRobot/embedded-2026) · C · IRobot (Xidian University) · 2026 · license: not stated · last change 2026-12-10 · **[Code tour](../code-tours/xdu-irobot-embedded-2026.md)**

## What you need

- RoboMaster C board (STM32F407)
- STM32CubeMX 6.15.0
- STM32Cube FW_F4 V1.28.3
- CMake (presets file included)
- OpenOCD for debugging
- Git submodules (`.gitmodules` is present)

## Where things are

| Path | What is there |
|---|---|
| [`app/targets/`](https://github.com/XDU-IRobot/embedded-2026/tree/main/app/targets) | One folder per target, meaning one entity controlled by one C board |
| [`app/common/`](https://github.com/XDU-IRobot/embedded-2026/tree/main/app/common) | Modules shared by all targets: buzzer, RGB LED, timers, CAN link for auto-aim |
| [`app/common/controllers/`](https://github.com/XDU-IRobot/embedded-2026/tree/main/app/common/controllers) | Controllers for 2-axis and double-yaw gimbals, four-wheel omni and swerve chassis, and shooters with 2 or 3 friction wheels |
| [`app/targets/dart_rack/`](https://github.com/XDU-IRobot/embedded-2026/tree/main/app/targets/dart_rack) | Dart launcher code: core, state machine, USB |
| [`app/targets/drone_gb/`](https://github.com/XDU-IRobot/embedded-2026/tree/main/app/targets/drone_gb) | Drone gimbal code with USB communication |
| [`app/targets/new_target.md`](https://github.com/XDU-IRobot/embedded-2026/blob/main/app/targets/new_target.md) | Guide: adding a new target |
| [`app/common/new_common_module.md`](https://github.com/XDU-IRobot/embedded-2026/blob/main/app/common/new_common_module.md) | Guide: adding a shared module |
| [`app/add_target.cmake`](https://github.com/XDU-IRobot/embedded-2026/blob/main/app/add_target.cmake) | CMake script for adding targets, judging by its name |
| [`openocd/`](https://github.com/XDU-IRobot/embedded-2026/tree/main/openocd) | Debug configuration; the main README links to a guide here |
| [`boardc.ioc`](https://github.com/XDU-IRobot/embedded-2026/blob/main/boardc.ioc) | CubeMX project for the C board |
| [`.github/workflows/`](https://github.com/XDU-IRobot/embedded-2026/tree/main/.github/workflows) | CI builds for seven targets, plus lint and static analysis |

## Good to know

- User code stays in `app/`. The only intended change to CubeMX output is a call to `AppMain()` from `main()`.
- `main` is protected and meant to always compile and run. Each target has its own branch, `target/<name>`, usually with one owner, who merges `main` in before working and opens a pull request once stable.
- CI has separate builds for the swerve infantry chassis and gimbal, omni target car, drone gimbal, 2025 sentry, test platform gimbal and dart launcher. The README text does not show whether they currently pass.
- The file list available for this note stops partway through `app/targets/`. It shows code for `algorithm_enroll_test`, `dart_rack` and `drone_gb`; the swerve, sentry and other target folders were not visible.
- The README gives no build or flash commands. Start with `CMakePresets.json`, the CI workflow files and the OpenOCD guide in `openocd/`.
- The README is in Chinese. It does not list motors, sensors, wiring, tuning values or test results, so expect to read the code to match it to another robot.
- No license is stated. Ask the team before reusing its code.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
