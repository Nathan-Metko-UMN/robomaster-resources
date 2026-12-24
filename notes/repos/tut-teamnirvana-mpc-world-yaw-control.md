# mpc-world-yaw-control: dual-yaw omni sentry firmware for STM32F407, Team Nirvana (TUT)

<!-- source: https://github.com/TUT-TeamNirvana/mpc-world-yaw-control -->
<!-- section: embedded/robot-code -->
<!-- about: STM32F407 firmware for a dual-yaw omni wheel sentry, based on StandardRobot++; currently a chassis test build with heading hold, spinning and PID logging over SWD. -->

C firmware for a dual-yaw omni wheel sentry, published by TUT Team Nirvana and built on StandardRobot++ from SMBU PolarBear. The current configuration is a test build for the chassis board only: four omni wheels, remote control, CAN link between two boards. The large yaw axis is disabled.

[Repository](https://github.com/TUT-TeamNirvana/mpc-world-yaw-control) · C · Nirvana (Tianjin University of Technology) · license: MIT · last change 2026-12-22

## What you need

- STM32F407 C board as chassis controller; the setup uses two boards linked over CAN2
- DBUS remote control receiver and transmitter (two switches unlock the chassis)
- Chassis with four omni wheels at the corners: FL1, FR2, RR3, RL4
- IMU, used for the fixed heading reference
- SWD programmer (the README describes a wireless one); OpenOCD configs are named for DAP and J-Link
- ARM GCC, CMake and OpenOCD (versions not stated)
- CLion to configure, build and flash; VS Code to edit
- Python for the RTT wheel PID logger and live plots

## Build and run

1. Open the project root in CLion and use the `Debug` CMake configuration. The build folder is `cmake-build-debug/`.
2. Select the target `StandardRobotpp_master`. CLion builds it before each run and writes `StandardRobotpp_master.elf` to the build folder.
3. Flash from CLion through OpenOCD. `openocd_dap.cfg` and `openocd_jlink.cfg` are in the project root.
4. Unlock the chassis with the two switches on the DBUS remote. The README gives no switch positions; it points to the Chinese two-board chassis guide in `doc/` for operation.
5. Before logging, end any CLion debug session that is holding the programmer.
6. For text logs and 50 Hz chassis telemetry, use the OpenOCD scripts in the project root with `tools/pid_rtt.py`. It gives live plots and CSV files.

## Where things are

| Path | What is there |
|---|---|
| [`doc/`](https://github.com/TUT-TeamNirvana/mpc-world-yaw-control/tree/main/doc) | Chinese guides: two-board chassis setup, chassis stability tests, SWD PID logging |
| `doc/framework.md` | Description of the StandardRobot++ framework and its modules |
| `doc/API.md` | Module interface standard that the code should follow |
| `doc/LOG.md` | Development log with ideas and lessons from the authors |
| `doc/TODO.md` | Planned work |
| [`application/`](https://github.com/TUT-TeamNirvana/mpc-world-yaw-control/tree/main/application) | Robot application code, by folder name |
| [`components/`](https://github.com/TUT-TeamNirvana/mpc-world-yaw-control/tree/main/components) | Shared components, by folder name |
| [`bsp/`](https://github.com/TUT-TeamNirvana/mpc-world-yaw-control/tree/main/bsp) | Board support code, by folder name |
| `tools/pid_rtt.py` | Python tool for wheel PID telemetry over RTT |
| [`openocd_pid_rtt.cfg`](https://github.com/TUT-TeamNirvana/mpc-world-yaw-control/blob/main/openocd_pid_rtt.cfg) | OpenOCD config for the PID log, by file name; `start_pid_rtt.ps1` sits beside it |
| [`standard_robot.ioc`](https://github.com/TUT-TeamNirvana/mpc-world-yaw-control/blob/main/standard_robot.ioc) | STM32CubeMX project file for pins and peripherals |
| [`tests/`](https://github.com/TUT-TeamNirvana/mpc-world-yaw-control/tree/main/tests) | Tests; the README does not describe them |

## Good to know

- The repository name mentions MPC (model predictive control) and world yaw control, but the README describes no MPC. Check the source before choosing it for that.
- Chassis functions listed: translation in a fixed IMU heading frame, spinning with translation at 70%, heading hold, an outer yaw rate loop, S-curve commands, wheel speed and derivative filters, feedforward, and red, blue and green status lights.
- The README points to a separate document with measured results for the chassis control, but gives no numbers itself.
- To adapt the base framework to another robot, its README says to select the chassis and gimbal types and change the physical parameters.
- The framework lists mecanum, omni wheel and balancing chassis as supported. Swerve is not done. Direct-drive yaw-pitch gimbals are supported; lead screw gimbals are not.
- Framework motor support covers DJI, Damiao, LK (Lingkong) and Xiaomi motors, plus a supercapacitor board, PWM servos and PWM air pumps. The shooter module supports friction wheels with a feeder wheel.
- Most of the README is the original StandardRobot++ text, so its feature lists describe the framework and not what was tested on this sentry.
- The README gives no command line build steps, tool versions, wiring or motor models. `CMakePresets.json` exists but is not explained.
- MIT license. Created 2026-12-01, last changed 2026-12-22, 0 stars. The original StandardRobot++ is on Gitee under SMBU-POLARBEAR, with a companion PC debugging tool and a ROS2 driver.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
