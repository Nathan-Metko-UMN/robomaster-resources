# dart_final_work: guided dart flight controller firmware, SRM (Shanghai University)

<!-- source: https://github.com/HURS0219/dart_final_work -->
<!-- section: embedded/dart-drone-control -->
<!-- about: STM32F407 firmware for a vision-guided dart with four servo fins, using proportional navigation in yaw and PID roll hold, with experimental roll control branches. -->

STM32F407 firmware by SHU SRM for a vision-guided RoboMaster dart with four X-layout servo fins. It steers yaw toward a green light target and holds roll with a PID. The main branch is at version 1.0.4; the README gives no flight or hit-rate results.

[Repository](https://github.com/HURS0219/dart_final_work) · C · SRM (Shanghai University) · license: not stated · last change 2026-10-06

## What you need

- STM32F407 main controller (RoboMaster C board)
- 4x PTK7350 PWM servos on TIM1 CH1-4 (PE9, PE11, PE13, PE14)
- BMI088 IMU (on the C board)
- OpenMV camera for the green light target
- Windows PowerShell for the build script
- J-Link with RTT Viewer for debugging
- STM32CubeMX projects are included for F4 and H7

## Build and run

1. Read `UserApp/robot/dart_final/README.md` first; it describes the full flight controller.
2. Pick a branch: stay on `main`, or run `git switch smc` (or `adrc`, `roll_dec`) for a roll control experiment.
3. Build from the repository root: `powershell -ExecutionPolicy Bypass -File make_one\build.ps1 -Robot dart_final -Board GIMBAL_BOARD`
4. Find the output at `make_one\build_dart_final\control-2026.hex`.
5. Set servo calibration, fin mixing and guidance values in `servo_motor_cfg.h`, `servo_mix_ai_cfg.h` and `png_cfg.h`.
6. Fill in the two interfaces left to configure in `robot.c`: the enable condition and the guidance start timing.
7. Flash and debug with the scripts in `Tools/scripts/` (`flash`, `reset`, `rtt_send`, `mem_read`), or use J-Link RTT Viewer.

## Where things are

| Path | What is there |
|---|---|
| `UserApp/robot/dart_final/` | Dart application: IMU, vision, guidance and fin apps, plus README |
| `UserApp/robot/dart_final/robot.c` | App orchestration, state machine, monitoring, and the two interfaces to configure |
| `UserApp/robot/dart_final/robot_def.h` | Shared data structures and error bits |
| `UserApp/os_task.c` | Task framework that calls the selected app's RobotInit and RobotTask |
| `Modules/algorithm/` | Fin mixer (servo_mix_ai) and proportional navigation (png_ai) |
| `Modules/motor/` | Motor drivers, including the servo_motor PWM driver with calibration and rate limit |
| `Modules/message_center` | Publish-subscribe messaging between apps, with three bugs fixed |
| [`Bsp/`](https://github.com/HURS0219/dart_final_work/tree/main/Bsp) | Board drivers: USART, PWM, CAN, GPIO, I2C, SPI, USB, logging, and flash with power-loss-safe storage |
| [`Hardware/`](https://github.com/HURS0219/dart_final_work/tree/main/Hardware) | CubeMX projects for STM32 F4 and H7 |
| [`make_one/`](https://github.com/HURS0219/dart_final_work/tree/main/make_one) | Build script build.ps1 and build output |
| `Tools/AGENTS.md` | Project rules, workflow, known pitfalls, and which files may be changed |
| `Tools/scripts/` | Scripts for building, flashing, reset, memory reads and RTT input |

## Good to know

- Only yaw is guided. Roll is stabilized with a PID and pitch control is always 0.
- Guidance is proportional navigation (PPN or APN): commanded acceleration is N x speed x line-of-sight rate, with a dead zone and a limit. APN adds a feedforward term.
- The four apps exchange data over the topics `attitude`, `target`, `mix` and `servo_fb`. States are IDLE, ARMED, GUIDING and FAULT; the fins return to center on failure.
- Branch `smc` tests sliding mode roll control, selected through `ROLL_CTRL_MODE` in `guidance.c`. Branch `adrc` tests linear second-order ADRC with an extended state observer. Neither will be merged.
- Branch `roll_dec` lets the dart spin and rotates commands into the body frame by roll angle, with phase lead for servo lag. It is also an experiment that will not be merged.
- Branch `esp` (ESP32 web page and wireless flashing to replace SWD) is listed as planned.
- All tuning is in config headers and the dart app does not store parameters in flash, so each change needs a rebuild. The H7 port is a future goal with an H743 checklist in the dart README.
- The README does not state the compiler or toolchain versions, tuned gains, dart mass or dimensions, mechanical files, or test results. It does not mention OpenMV camera code either.
- No license is stated, so reuse terms are unknown. Ask the team before reusing the code.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
