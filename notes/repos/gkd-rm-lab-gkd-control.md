# GKD_Control: C++ robot control code for sentry, infantry and hero, GKD team

<!-- source: https://github.com/GKD-RM-Lab/GKD_Control -->
<!-- section: embedded/robot-code -->
<!-- about: C++ control code from team GKD that builds for sentry, infantry or hero with one xmake option; build steps are documented, hardware setup is not. -->

The control half of GKD's combined control-and-vision codebase, written in C++. It builds with xmake, CMake or Make into a program that runs on a computer; the README's example is x86_64 Linux. It was generalized from the team's sentry code and builds for sentry, infantry or hero. The README covers building only, not wiring or tuning.

[Repository](https://github.com/GKD-RM-Lab/GKD_Control) · C++ · GKD (Southwest University) · license: not stated · last change 2026-03-25

## What you need

- Linux computer (the README's example output is for x86_64 Linux)
- xmake, or GNU Make, or CMake
- Docker plus VS Code with the Dev Containers extension (optional, for the ready-made environment)
- Internet access on the first build, because xmake downloads third-party libraries
- Hardware with source files in the repository: DJI motors, M9025 motor, IMU, remote control receiver, referee system link, supercapacitor
- CAN and serial connections (source files in `src/io/`)

## Build and run

1. Optional container setup: install Docker and the VS Code Dev Containers extension, open the repository in VS Code and accept the prompt to reopen in the container. Enter `y` when asked to install libraries.
2. Without the container, install xmake: `curl -fsSL https://xmake.io/shget.text | bash`
3. Choose robot and build mode: `xmake config --type=<type> --mode=<debug/release>`, where type is `sentry`, `infantry` or `hero`. Run it again at any time to change them.
4. Build with `xmake` and enter `y` when it asks to install third-party libraries.
5. Find the program under `build`, in subfolders for platform, architecture and mode, for example `build/linux/x86_64/release`. The file is named after the chosen robot type.
6. Alternative with Make: `make $(robot_type) -j8`, then `make run`.
7. Alternative with CMake: the README lists `mkdir build`, `cd build && make -j 8`, `make run`. It leaves out the `cmake` configure command.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/GKD-RM-Lab/GKD_Control/blob/main/README.md) | Build instructions for Make, CMake, Docker and xmake (Chinese) |
| [`xmake.lua`](https://github.com/GKD-RM-Lab/GKD_Control/blob/main/xmake.lua) | Main build file; holds the robot type option |
| [`include/configs/`](https://github.com/GKD-RM-Lab/GKD_Control/tree/main/include/configs) | Separate config headers for sentry, infantry and hero, plus a fallback and shooter settings |
| [`src/main.cc`](https://github.com/GKD-RM-Lab/GKD_Control/blob/main/src/main.cc) | Program entry point |
| [`src/robot_controller/`](https://github.com/GKD-RM-Lab/GKD_Control/tree/main/src/robot_controller) | Top-level robot controller |
| [`src/chassis/`](https://github.com/GKD-RM-Lab/GKD_Control/tree/main/src/chassis) | Chassis control and power controller |
| [`src/gimbal/`](https://github.com/GKD-RM-Lab/GKD_Control/tree/main/src/gimbal) | Gimbal control, with one sentry version and one named `gimbal_temp` |
| [`src/shoot/`](https://github.com/GKD-RM-Lab/GKD_Control/tree/main/src/shoot) | Shooter control and `bullet_solver.cc` |
| [`src/device/`](https://github.com/GKD-RM-Lab/GKD_Control/tree/main/src/device) | Drivers for DJI motors, M9025, IMU, remote control, referee system, UI and supercapacitor |
| [`src/io/`](https://github.com/GKD-RM-Lab/GKD_Control/tree/main/src/io) | CAN, serial and socket communication |
| [`doc/hardware_manager.md`](https://github.com/GKD-RM-Lab/GKD_Control/blob/main/doc/hardware_manager.md) | Hardware manager notes; `doc/` also has `CH10X.md` and `referee.md` |
| [`scripts/`](https://github.com/GKD-RM-Lab/GKD_Control/tree/main/scripts) | Python plotting scripts for friction wheel, IMU and feeder trigger data; sample logs are in `log/` |

## Good to know

- This is only the control half. The README does not link the matching vision code or describe the interface to it; the socket files in `src/io/` are a place to look.
- No license is stated, so ask the team before reusing the code.
- The README does not give the computer model, motor list, CAN IDs, wiring or wheel type. Look for these in `include/configs/` and `doc/hardware_manager.md`.
- The main documentation file, `doc/doc.md`, is empty according to the library index.
- For another robot, start with the matching header in `include/configs/`. The README gives no porting or tuning steps.
- The README reports no test results, competition season or known problems.
- The README warns that the Docker setup can fail on network errors and suggests retrying or using a VPN, advice aimed at users in China.
- The repository was created 2024-02-09 and last changed 2026-03-25.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
