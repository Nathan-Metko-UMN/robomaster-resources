# SUEP RM2027 gimbal firmware for a serial-leg balancing infantry

<!-- source: https://github.com/shakuras0606/SUEP_RM2027_balance_gimbal -->
<!-- section: embedded/gimbal-shooter-control -->
<!-- about: SUEP's RM2027 gimbal firmware in C for a serial-leg balancing infantry, based on SMBU's StandardRobot++ for the DJI C board and built with CMake. -->

C firmware for the gimbal side of a serial-leg balancing infantry, by SUEP (Shanghai University of Electric Power) for season 2027. It is based on SMBU Polar Bear's StandardRobot++ framework for the DJI C board. The README does not say how complete or tested the SUEP version is.

[Repository](https://github.com/shakuras0606/SUEP_RM2027_balance_gimbal) · C · Lingye Lightning (Shanghai University of Electric Power) · 2027 · license: MIT · last change 2026-12-22

## What you need

- DJI C board (the framework's target main controller)
- CMake
- Ninja
- Arm GNU toolchain (version not stated in the README)
- OpenOCD for flashing and debugging
- VS Code with the extensions recommended in `.vscode/`
- Motors the framework supports: DJI, Damiao, LK (Lingkong), Xiaomi; the set on this robot is not stated

## Build and run

1. Open the project in VS Code, type `@recommended` in the Extensions page and install the listed extensions.
2. Read `CMAKE_BUILD.md`, the build document by its name. The README itself gives no build commands.
3. The top level also has `check_build_env.py` and `build.bat`; by their names, an environment check and a Windows build script. Their contents were not reviewed.
4. Flash and debug through OpenOCD. The README gives no command or debug probe model.

## Where things are

| Path | What is there |
|---|---|
| [`CMAKE_BUILD.md`](https://github.com/shakuras0606/SUEP_RM2027_balance_gimbal/blob/main/CMAKE_BUILD.md) | Build document for the CMake setup, judging by its name |
| [`CMakePresets.json`](https://github.com/shakuras0606/SUEP_RM2027_balance_gimbal/blob/main/CMakePresets.json) | CMake presets |
| [`application/`](https://github.com/shakuras0606/SUEP_RM2027_balance_gimbal/tree/main/application) | Application code folder; likely the first place to look for gimbal logic |
| [`components/`](https://github.com/shakuras0606/SUEP_RM2027_balance_gimbal/tree/main/components) | Shared components folder |
| [`bsp/`](https://github.com/shakuras0606/SUEP_RM2027_balance_gimbal/tree/main/bsp) | Board support folder |
| [`standard_robot.ioc`](https://github.com/shakuras0606/SUEP_RM2027_balance_gimbal/blob/main/standard_robot.ioc) | STM32CubeMX project file for pins and peripherals |
| `doc/framework.md` | Framework description and module details |
| `doc/API.md` | Module interface standard; code that conflicts with it should be changed to match |
| `doc/LOG.md` | Development log with ideas and lessons learned |
| `doc/TODO.md` | Planned work |
| `doc/questions.md` | Known problem list |
| `doc/reference.md` | Reference projects the framework drew on |

## Good to know

- The README title says `SUEP_RM2027_balance_chassis`, but the line below it and the GitHub description both call this the gimbal project. The matching chassis firmware is not linked.
- Most of the README is the upstream framework's. Its module list describes StandardRobot++, so it does not prove what runs on the SUEP robot.
- Framework modules marked done: direct-drive yaw-pitch gimbal, friction wheel plus feeder wheel shooter, mecanum, omni wheel and balancing chassis, supercapacitor board, 6-DOF arm with custom controller, CAN and UART2 board-to-board links, onboard computer link.
- Framework modules marked not done: swerve chassis, gimbals with lead-screw pitch or lead-screw yaw and pitch, and a shooter with friction wheels, drum magazine and pushrod.
- To adapt the framework to another robot, the README says to select the chassis and gimbal type and change the physical parameters. It does not name the files to edit.
- The README heading says Keil 5 has been abandoned, yet the text below still calls it the IDE and the `MDK-ARM/` folder remains. Use the CMake build.
- Upstream offers two companion projects on Gitee: StandardRobot++ Tool, a PC program for viewing robot state and parameters, and ROS2_StandardRobot++, a ROS 2 driver for control from the onboard computer.
- The README gives no wiring, motor IDs, control gains or test results for this robot.
- MIT license. The repository was created 2026-10-26 and last changed 2026-12-22, so it may still be changing during the 2027 season.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
