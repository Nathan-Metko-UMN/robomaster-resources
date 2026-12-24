# SUEP RM2027 balance chassis: serial-leg balancing infantry firmware (STM32F407)

<!-- source: https://github.com/BBQ-666-dot/SUEP_RM2027_balance_chassis -->
<!-- section: embedded/balance-control -->
<!-- about: STM32F407 and FreeRTOS chassis firmware for SUEP's serial-leg balancing infantry, with a 10-state whole-body LQR, based on StandardRobot++ and built with CMake. -->

Chassis embedded control firmware for a serial-leg balancing infantry by SUEP (Shanghai University of Electric Power), built on SMBU's StandardRobot++ framework. The GitHub description states a 10-state whole-body LQR; the README does not say how well it works on a real robot.

[Repository](https://github.com/BBQ-666-dot/SUEP_RM2027_balance_chassis) · C · Lingye Lightning (Shanghai University of Electric Power) · 2027 · license: MIT · last change 2026-12-02

## What you need

- STM32F407 main controller (the upstream framework targets the DJI RoboMaster C board)
- FreeRTOS
- CMake build
- OpenOCD for flashing and debugging
- VS Code as editor; recommended extensions are set in `.vscode/`
- Framework motor drivers: DJI, Damiao, LK (Lingkong), Xiaomi; the motors used on this robot are not stated
- Optional: StandardRobot++ Tool, a PC program for viewing robot state and parameters
- Optional: ROS2_StandardRobot++, a ROS 2 driver for control from an onboard computer

## Build and run

1. Read `CMAKE_BUILD.md` first. The README itself gives no build or flash commands.
2. Open the folder in VS Code and enter `@recommended` in the Extensions page to install the suggested extensions.
3. `check_build_env.py`, `build.bat` and `CMakePresets.json` are in the top level; by name they cover the toolchain check, the Windows build and the CMake presets. Their usage is not described in the README.
4. Flash and debug with OpenOCD. The README names the tool but gives no command or probe type.
5. For your own robot, select the chassis and gimbal types and change the physical parameters, which is how the framework is meant to be adapted.

## Where things are

| Path | What is there |
|---|---|
| [`CMAKE_BUILD.md`](https://github.com/BBQ-666-dot/SUEP_RM2027_balance_chassis/blob/main/CMAKE_BUILD.md) | CMake build document; start here |
| [`application/`](https://github.com/BBQ-666-dot/SUEP_RM2027_balance_chassis/tree/main/application) | By name, the application layer; likely place for the chassis control code |
| [`components/`](https://github.com/BBQ-666-dot/SUEP_RM2027_balance_chassis/tree/main/components) | By name, shared framework components |
| [`bsp/`](https://github.com/BBQ-666-dot/SUEP_RM2027_balance_chassis/tree/main/bsp) | By name, board support code |
| `doc/framework.md` | Framework structure and module details |
| `doc/API.md` | Module interface standard that code should follow |
| `doc/LOG.md` | Development log with ideas and lessons |
| `doc/TODO.md` | Planned work |
| `doc/reference.md` | Main references, including other teams' open-source code |
| [`standard_robot.ioc`](https://github.com/BBQ-666-dot/SUEP_RM2027_balance_chassis/blob/main/standard_robot.ioc) | STM32CubeMX project with pin and peripheral setup |
| [`tests/`](https://github.com/BBQ-666-dot/SUEP_RM2027_balance_chassis/tree/main/tests) | Tests; contents not described |
| [`emberprobe_telemetry_2026-10-30.html`](https://github.com/BBQ-666-dot/SUEP_RM2027_balance_chassis/blob/main/emberprobe_telemetry_2026-10-30.html) | By name, a telemetry export dated 2026-10-30; not explained in the README |

## Good to know

- The README is mostly the upstream StandardRobot++ text. Its feature list describes the framework, not what SUEP tested on this robot.
- The README does not explain the 10-state LQR: no state definition, gains, leg dimensions, masses or test results. Expect to find these in the code, if they are present.
- The framework list marks mecanum, omni wheel and balancing chassis as done. Swerve is not done.
- The framework also lists a direct-drive yaw-pitch gimbal, a friction wheel plus feeder wheel shooter, a 6-axis arm with custom controller, and supercapacitor board support.
- The README contradicts itself on tools: the heading says Keil5 has been dropped, but the text below still calls Keil5 the IDE. The project introduction says CMake and OpenOCD.
- No mechanical drawings, wiring diagram or parts list are mentioned. Gains and physical parameters must be redone for a robot with different legs or mass.
- MIT license: keep the copyright and license notice when reusing the code.
- Created and last changed on 2026-12-02, with 0 stars, so there is no visible record of use by others.
- The linked documents under `doc/` were not read for this note. The README is in Chinese, so expect them to need translation.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
