# Sentry-Embeded-2026: dual C board sentry firmware, PHOENIX (Hangzhou Dianzi Univ.), 2026

<!-- source: https://github.com/HDU-PHOENIX/Sentry-Embeded-2026 -->
<!-- section: embedded/robot-code -->
<!-- about: PHOENIX 2026 sentry firmware for two C boards (small gimbal, and large gimbal with chassis); working code is in two development branches, not main. -->

Embedded control firmware in C for the PHOENIX team's 2026 sentry, split over two C boards: one for the small gimbal, one for the large gimbal and chassis. The robot code is in two development branches; main holds only a base template. The README lists open problems and unfinished work.

[Repository](https://github.com/HDU-PHOENIX/Sentry-Embeded-2026) · C · PHOENIX (Hangzhou Dianzi University) · 2026 · license: not stated · last change 2026-05-23

## What you need

- Two C boards: one on the small gimbal, one on the large gimbal and chassis
- Keil MDK (inferred from the `MDK-ARM/` folder; version not stated)
- STM32CubeMX to open `frame.ioc` (version not stated)

## Build and run

1. Check out `Gimbal_IMU_dev` for the small gimbal board. The README calls it the code actually used there.
2. Check out `Chassis_powerlimit` for the lower board. The README calls it the newest version and the actual chassis code.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/HDU-PHOENIX/Sentry-Embeded-2026/blob/main/README.md) | Branch guide, task structure, known problems and to-do list (Chinese) |
| [`Task/`](https://github.com/HDU-PHOENIX/Sentry-Embeded-2026/tree/main/Task) | By its name, the task code; the README describes gimbal, shooter, IMU, chassis and command tasks |
| [`Sentry_libs/`](https://github.com/HDU-PHOENIX/Sentry-Embeded-2026/tree/main/Sentry_libs) | By its name, the team's sentry libraries; contents not described |
| [`robot_config.h`](https://github.com/HDU-PHOENIX/Sentry-Embeded-2026/blob/main/robot_config.h) | By its name, the robot configuration header |
| [`frame.ioc`](https://github.com/HDU-PHOENIX/Sentry-Embeded-2026/blob/main/frame.ioc) | STM32CubeMX project file with pin and peripheral setup |
| [`MDK-ARM/`](https://github.com/HDU-PHOENIX/Sentry-Embeded-2026/tree/main/MDK-ARM) | Keil project folder |
| [`Core/`](https://github.com/HDU-PHOENIX/Sentry-Embeded-2026/tree/main/Core) | STM32CubeMX application code folder |
| [`add_includes.py`](https://github.com/HDU-PHOENIX/Sentry-Embeded-2026/blob/main/add_includes.py) | Python script, by its name for adding include paths; not explained in the README |
| *.drawio (top level) | draw.io diagram; its Chinese file name means power distribution board. Not explained in the README |

## Good to know

- Do not judge the project by main, which is only a template. The original Gimbal and Chassis branch plan broke down under schedule pressure and parallel testing.
- The gimbal board runs four tasks: gimbal, shooter, IMU and command. The chassis board runs three: chassis, IMU and command. Each task has its own state machine, but command sets the overall state and handles communication.
- The authors note a tradeoff: this layout cuts duplicate code and keeps state machines clear, but does not enforce initialization order as strictly as a design wrapped in one Robot layer.
- Both boards now use Fusion for attitude estimation. The earlier split, Mahony on the gimbal and EKF on the chassis, is crossed out in the README.
- Open items: chassis-follow PID still needs tuning, small gimbal gravity compensation must move from encoder angle to IMU angle, and small gimbal IMU no-go zones are not done.
- Crossed out in the README, so apparently resolved: packet loss between boards, lower-board IMU faults that sometimes made the robot run out of control, small/large gimbal relative coordinates, large gimbal IMU PID, power control, and Mahony zero-drift correction.
- `SMC_test` and similar branches are experiments built on the two working branches, for example for sliding-mode control.
- The lower-board code was rewritten in the separate repository `Sentry_Clean_Down`, with much better stability and less packet loss in tests. Further work stopped this season; the team moved to onboard computer middleware, to ease the move to infantry and upkeep.
- The README gives no build or flash steps, motor list, pin map, tool versions or measured results. No license is stated, so ask the team before reusing code.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
