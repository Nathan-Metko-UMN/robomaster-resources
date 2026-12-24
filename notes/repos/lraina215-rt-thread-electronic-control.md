# QHXD (Qionghai Xindong) sentry firmware on RT-Thread for the RoboMaster C board

<!-- source: https://github.com/LRaina215/RT-Thread-Electronic-Control -->
<!-- section: embedded/robot-code -->
<!-- about: RT-Thread 4.1.1 firmware for team QHXD's mecanum sentry on the RoboMaster C board, covering chassis, gimbal, shooter, INS, referee and onboard computer links. -->

Embedded control firmware for team QHXD's sentry on an STM32F407 board. It runs the mecanum chassis, gimbal, shooter, inertial navigation, referee system link and serial link to an onboard computer. The README does not say how complete it is or whether it was used in matches.

[Repository](https://github.com/LRaina215/RT-Thread-Electronic-Control) · C · QHXD · license: not stated · last change 2026-07-14

## What you need

- DJI RoboMaster C board (STM32F407IGH6TR, 168 MHz, 1024 KB flash, 192 KB RAM)
- Motors: M3508, M2006, GM6020 on CAN1/CAN2
- IMU: BMI088 6-axis; magnetometer: IST8310 3-axis
- Onboard computer: RK3588 board or NUC, over serial (BCP protocol)
- RC receiver input on UART (DBUS)
- ST-Link or DAP-Link debugger, MX1.25 4-pin SWD cable
- RT-Thread 4.1.1 (kernel source included in the repository)
- MDK5, or CLion with CMake plus the RT-Thread Env tool

## Build and run

1. For CLion and CMake, read `ENV_SETUP.md` first to set up the tools.
2. In the RT-Thread Env terminal, run `menuconfig` and switch on the tasks you need, for example `BSP_USING_CHASSIS_TASK`, `BSP_USING_GIMBAL_TASK`, `BSP_USING_SHOOT_TASK`.
3. Run `pkgs --update` to fetch the software packages.
4. Run `scons --target=cmake` to generate the CMake project, then build it in CLion.
5. The README's other route is to open `project.uvprojx` in MDK5, but that file is not in the top-level listing.
6. Connect an ST-Link or DAP-Link to the board's SWD port and flash the build.
7. Connect a serial adapter to the 4-pin port labelled UART2 on the board (serial port 1 in the README) at 115200-8-1-N.
8. Reset the board. The RT-Thread 4.1.1 banner and an `msh >` prompt show that the system has started.

## Where things are

| Path | What is there |
|---|---|
| [`ENV_SETUP.md`](https://github.com/LRaina215/RT-Thread-Electronic-Control/blob/main/ENV_SETUP.md) | Setup guide for the CLion and CMake build |
| `src/task/robot.c` | Registers the RT-Thread threads; best starting point for the task structure |
| `src/modules/` | Drivers for motors, IMU, referee system, DWT timer and the publish/subscribe messaging |
| `src/algorithm/` | PID, LQR and Kalman filter code |
| [`applications/`](https://github.com/LRaina215/RT-Thread-Electronic-Control/tree/main/applications) | Application entry point |
| [`board/`](https://github.com/LRaina215/RT-Thread-Electronic-Control/tree/main/board) | Board support package configuration |
| [`rtconfig.h`](https://github.com/LRaina215/RT-Thread-Electronic-Control/blob/main/rtconfig.h) | Generated configuration, including the task switches |
| [`Kconfig`](https://github.com/LRaina215/RT-Thread-Electronic-Control/blob/main/Kconfig) | Top-level menu definitions for `menuconfig` |
| [`CMakeLists.txt`](https://github.com/LRaina215/RT-Thread-Electronic-Control/blob/main/CMakeLists.txt) | CMake build file |
| [`openocd/`](https://github.com/LRaina215/RT-Thread-Electronic-Control/tree/main/openocd) | OpenOCD folder; contents not described in the README |
| [`rt-thread/`](https://github.com/LRaina215/RT-Thread-Electronic-Control/tree/main/rt-thread) | RT-Thread kernel source |
| [`libraries/`](https://github.com/LRaina215/RT-Thread-Electronic-Control/tree/main/libraries) | Libraries folder; contents not described in the README |

## Good to know

- Work is split into eight tasks: INS, motor, chassis, gimbal, shooter, referee, command and transmission. Each has its own `BSP_USING_..._TASK` switch, and they exchange data by publish/subscribe messages.
- The chassis task uses mecanum wheel kinematics and has a spinning mode. A robot with omni wheels or swerve would need different kinematics.
- The gimbal task can follow vision targets, but the vision code is not described here. The README names the BCP serial protocol without giving its packet format.
- The PID controller supports trapezoidal integration, integral limiting and derivative-on-measurement. LQR and Kalman filter code is also listed, but the README does not say where it is used.
- The README's motor roles conflict: its hardware list gives M2006 for the feeder and friction wheels and M3508 for chassis and gimbal, while its diagram shows GM6020 on the gimbal and M2006 on the feeder only. Check the code before wiring.
- The README gives no CAN IDs, wiring diagram, PID gains, tuning steps or test results. Expect to find or set these in the source.
- `project.uvprojx` and `packages/` are mentioned in the README but missing from the top-level listing. `pkgs --update` should fetch the packages; the README does not explain the missing MDK5 project.
- It is based on the official RT-Thread BSP for this board and credits `basic_framework` by Hunan University's Yuelu team (HNUYueLuRM) as a reference.
- No license is stated, so ask the authors before reusing code. The repository was created 2026-07-08 and last changed 2026-07-14; no season is named.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
