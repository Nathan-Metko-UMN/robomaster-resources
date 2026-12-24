# StandardRobot++ fork: omni chassis dual C board test firmware, TUT Team Nirvana, 2027

<!-- source: https://github.com/TUT-TeamNirvana/up -->
<!-- section: embedded/robot-code -->
<!-- about: STM32F407 chassis test firmware from TUT Team Nirvana, based on StandardRobot++, with four omni wheels, a CAN2 board link, heading hold, spinning and PID logging over SWD. -->

STM32F407 firmware by TUT Team Nirvana, modified from SMBU PolarBear's StandardRobot++. Indexed as 2027 sentry code, but the README describes the current state as a test build for the chassis board: four omni wheels, remote control, heading hold and spinning. The large yaw axis is disabled.

[Repository](https://github.com/TUT-TeamNirvana/up) · C · Nirvana (Tianjin University of Technology) · 2027 · license: MIT · last change 2026-11-29

## What you need

- Two C boards (STM32F407) linked over CAN2; the README's current configuration is for the chassis board
- Chassis with four omni wheels at the corners, numbered FL1, FR2, RR3, RL4
- DBUS remote control with two switches, used for the safety unlock
- SWD debug probe supported by OpenOCD; the README logs through a wireless one
- CLion with CMake, ARM GCC and OpenOCD; VS Code for editing
- Python for live PID plots and CSV logging

## Build and run

1. Open the project in CLion and select the `Debug` configuration with target `StandardRobotpp_master`. The build directory is `cmake-build-debug/`.
2. Run the target from CLion. It builds first, then flashes `StandardRobotpp_master.elf` through OpenOCD. Root configs include `openocd_dap.cfg` and `openocd_jlink.cfg`.
3. Read the dual-board chassis debugging guide in `doc/` (Chinese) for the switch unlock and driving procedure before enabling the motors.
4. For logging, first end any CLion debug session that is holding the probe.
5. Use the OpenOCD scripts in the project root with `tools/pid_rtt.py` for RTT text logs and 50 Hz chassis telemetry. The README does not give the exact command.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/TUT-TeamNirvana/up/blob/main/README.md) | Current test configuration, module support list and tool setup |
| [`doc/`](https://github.com/TUT-TeamNirvana/up/tree/main/doc) | Chinese guides: dual-board debugging, chassis stability tests, SWD wireless PID logging |
| `doc/framework.md` | Framework description and detailed module support |
| `doc/API.md` | Module interface standard that new code should follow |
| [`application/`](https://github.com/TUT-TeamNirvana/up/tree/main/application) | Application code folder (contents not listed) |
| [`components/`](https://github.com/TUT-TeamNirvana/up/tree/main/components) | Components folder (contents not listed) |
| [`bsp/`](https://github.com/TUT-TeamNirvana/up/tree/main/bsp) | Board support folder (contents not listed) |
| [`standard_robot.ioc`](https://github.com/TUT-TeamNirvana/up/blob/main/standard_robot.ioc) | STM32CubeMX project file |
| `tools/pid_rtt.py` | Python script used for RTT logs and chassis telemetry |
| [`start_pid_rtt.ps1`](https://github.com/TUT-TeamNirvana/up/blob/main/start_pid_rtt.ps1) | PowerShell script for PID logging over RTT, judging by its name |
| [`tests/`](https://github.com/TUT-TeamNirvana/up/tree/main/tests) | Tests folder (contents not listed) |
| `doc/TODO.md` | Planned work |

## Good to know

- This is a test configuration, not finished sentry firmware. The README does not mention sentry use or auto-aim. The GitHub description says pitch and yaw are tuned and now under remote control, while the README says the large yaw is not enabled for now.
- Listed chassis functions: translation relative to a fixed IMU heading, spinning with translation at 70%, heading hold with an angular rate outer loop, S-curve commands, wheel speed and derivative filtering, and feedforward.
- Red, blue and green LEDs show status. The README does not explain the colors; it points to the debugging guide for operation.
- The logging tool records target and feedback values for all four wheels plus PID parameters, using a wireless SWD probe and OpenOCD RTT. Python shows live curves and saves CSV.
- The base framework marks mecanum, omni and balancing chassis as supported. Swerve chassis and lead-screw gimbals are unchecked.
- The framework lists DJI, Damiao, LK (Lingkong) and Xiaomi motors, a supercapacitor board, and PWM servos and air pumps. This does not show that each was tested in this copy.
- To adapt the framework, the README says to choose the chassis and gimbal types and change the physical parameters. It does not name the files to edit.
- The README has no wiring diagram, parts list or measured results. A separate Chinese document in `doc/` covers chassis stability tests; it was not read for this note.
- MIT license. The repository was created and last changed on 2026-11-29. The original StandardRobot++, its PC debugging tool and its ROS2 driver are on Gitee under SMBU-POLARBEAR.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
