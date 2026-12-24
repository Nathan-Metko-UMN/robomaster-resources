# qdu-rm-mcu: multi-robot embedded firmware, Future team, Qingdao University (archived)

<!-- source: https://github.com/Jiu-xiao/qdu-rm-mcu -->
<!-- section: embedded/robot-code -->
<!-- about: Archived Qingdao University firmware for infantry, hero, sentry and balancing infantry in one CMake/GCC project, with Webots simulation; replaced by XRobot. -->

Embedded control firmware from the Future team at Qingdao University. One CMake/GCC project covers infantry, hero, sentry and balancing infantry robots. The README still says it is in development and testing; the repository is now archived in favor of XRobot.

[Repository](https://github.com/Jiu-xiao/qdu-rm-mcu) · C · WEILAI (Qingdao University) · license: GPL-3.0 · last change 2022-12-21

## What you need

- RoboMaster C board (build target `rm-c`); other boards are supported but not named in the README
- J-Link debug probe with SEGGER Ozone for flashing and debugging
- Ubuntu, native or under WSL 2 on Windows
- Packages: `cmake`, `gcc-arm-none-eabi`, `ninja-build`, `python3-tk` (no versions given)
- Visual Studio Code with the C/C++ and CMake extensions (recommended)
- Webots on Linux, only for simulation

## Build and run

1. Install the tools: `sudo apt install cmake gcc-arm-none-eabi ninja-build python3-tk`
2. Clone with submodules: `git clone --recursive https://github.com/Jiu-xiao/qdu-rm-mcu.git`. The README's own clone command uses a Gitee address.
3. List the available board and robot targets: `./project.py list`
4. Load a preset, for example C board infantry: `./project.py select rm-c infantry`. To edit options in a graphical window, run `./project.py config`.
5. Build by hand: `cmake -DCMAKE_TOOLCHAIN_FILE:STRING=toolchain/toolchain.cmake -H. -B./build -G Ninja`, then `cd build && ninja`
6. Or load a preset and build in one step: `./project.py build rm-c infantry`. `./project.py build all all` builds every robot for every board.
7. Flash and debug with Ozone over J-Link. On native Ubuntu, install the J-Link driver and Ozone for Linux.
8. On WSL with WSLg, put the J-Link driver on Windows, run Ozone in WSL and reach the J-Link over the network. Without WSLg, run Ozone on Windows over USB and correct the paths in the Ozone project.

## Where things are

| Path | What is there |
|---|---|
| [`project.py`](https://github.com/Jiu-xiao/qdu-rm-mcu/blob/2023/project.py) | Script to list, select, configure and build board and robot targets |
| [`config/`](https://github.com/Jiu-xiao/qdu-rm-mcu/tree/2023/config) | Configuration files |
| `src/robot/` | Configuration and initialization for each robot type |
| `src/module/` | Abstractions of robot subsystems that combine into a full robot |
| `src/device/` | Drivers for devices outside the main board; depends on the board layer |
| `src/component/` | Self-contained components with no dependency on other folders |
| `src/component/comp_pid.c` | PID controller the README points to as a reference |
| `src/system/` | Operating system compatibility layer |
| [`hw/`](https://github.com/Jiu-xiao/qdu-rm-mcu/tree/2023/hw) | Board support packages |
| [`toolchain/`](https://github.com/Jiu-xiao/qdu-rm-mcu/tree/2023/toolchain) | Compiler toolchain files, including `toolchain.cmake` |
| [`utils/`](https://github.com/Jiu-xiao/qdu-rm-mcu/tree/2023/utils) | Supporting tools such as CubeMonitor and Matlab files |
| [`doc/`](https://github.com/Jiu-xiao/qdu-rm-mcu/tree/2023/doc) | Documentation |

## Good to know

- Archived: the GitHub description sends readers to XRobot for the newer version. The last change here was 2022-12-21, so check XRobot before starting new work.
- The board support layer is plain C and the code above it is C++. The team wrote it from scratch, drawing on DJI's official code, other teams' code and PX4.
- Gimbal control follows a structure similar to PX4's controller diagrams. The chassis mixer and CAN control groups follow PX4's mixing and actuator design.
- To adapt it to another robot, start with `src/robot/` and the presets in `config/`; a new board needs a support package in `hw/`. The README has no porting guide.
- It can run natively on Linux and in Webots simulation. Online simulation of every robot type is still an open to-do item.
- Other listed features: a command line for calibration, robot initialization and reading parameters, a custom operator UI, and control from an onboard computer over USB.
- The OpenOCD section only says TODO, so J-Link with Ozone is the only documented way to flash and debug.
- The README gives no motor models, wiring list, tuning values or measured performance. Its system, data flow and gimbal control diagrams are images that were not read for this note.
- License is GPL-3.0: if you distribute firmware based on this code, its source must be made available under the same license.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
