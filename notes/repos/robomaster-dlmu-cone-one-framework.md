# one-framework: Zephyr-based RoboMaster firmware framework, C-One (Dalian Minzu University)

<!-- source: https://github.com/RoboMaster-DLMU-CONE/one-framework -->
<!-- section: embedded/frameworks -->
<!-- about: C++ firmware framework on Zephyr RTOS for the DJI C board, with motor and buzzer drivers and an application base class; the chassis unit is not done. -->

A C++ embedded control framework on Zephyr RTOS by team C-One of Dalian Minzu University. It aims to let one codebase serve several boards and robots. Motor drivers, a buzzer, an application base class and a CPU load counter are marked done; the chassis unit is not, so it is a base to build on, not finished robot firmware.

[Repository](https://github.com/RoboMaster-DLMU-CONE/one-framework) · C++ · C ONE (Dalian Minzu University) · license: BSD-3-Clause · last change 2026-07-26

## What you need

- DJI C board (build target `dji_board_c`)
- Zephyr toolchain, installed per the official Zephyr getting started guide (version not stated)
- `west`, run from an activated Zephyr Python environment
- Network access to GitHub, since `west update` downloads the dependencies
- Debug probe; the README names DAP-Link with OpenOCD as one flashing option

## Build and run

1. Install the Zephyr toolchain from the official getting started guide, then activate the Python environment that contains `west`.
2. Create a workspace: `west init -m https://github.com/RoboMaster-DLMU-CONE/one-framework --mr main --clone-opt=--depth=1 zephyr_workspace` (the folder name is free to choose).
3. Fetch dependencies: `cd zephyr_workspace`, then `west update --fetch-opt=--depth=1`.
4. Go to the framework's root folder inside the workspace and build: `west build -b dji_board_c app`. Check first that `app` exists (see the notes).
5. Flash with `west flash`; add `--openocd` to use OpenOCD with a DAP-Link probe.
6. Debug with `west debug`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/RoboMaster-DLMU-CONE/one-framework/blob/main/README.md) | Goals, setup commands and to-do list, in Chinese |
| [`west.yml`](https://github.com/RoboMaster-DLMU-CONE/one-framework/blob/main/west.yml) | West manifest: the dependencies that `west update` fetches |
| [`boards/`](https://github.com/RoboMaster-DLMU-CONE/one-framework/tree/main/boards) | Board definitions, by Zephyr convention; start here when adding a board |
| [`dts/`](https://github.com/RoboMaster-DLMU-CONE/one-framework/tree/main/dts) | Devicetree files, by Zephyr convention |
| [`drivers/`](https://github.com/RoboMaster-DLMU-CONE/one-framework/tree/main/drivers) | Driver code; the README lists motor and buzzer drivers as done |
| [`include/`](https://github.com/RoboMaster-DLMU-CONE/one-framework/tree/main/include) | Header files |
| [`lib/`](https://github.com/RoboMaster-DLMU-CONE/one-framework/tree/main/lib) | Library code |
| [`Kconfig`](https://github.com/RoboMaster-DLMU-CONE/one-framework/blob/main/Kconfig) | Build-time configuration options |
| [`tests/`](https://github.com/RoboMaster-DLMU-CONE/one-framework/tree/main/tests) | Tests |
| [`doc/`](https://github.com/RoboMaster-DLMU-CONE/one-framework/tree/main/doc) | Documentation sources; Doxygen output is published to GitHub Pages |

## Good to know

- The README's build command uses a folder named `app`, but the top-level file list has no `app/`. The command may be out of date; look in the wiki or `tests/` for a buildable target.
- The chassis unit is still on the to-do list, and the README mentions no gimbal, shooter or referee system code. Expect to write the robot-level control yourself.
- The team chose Zephyr to avoid re-porting code for each board, maintaining several frameworks, and commenting code in or out when hardware changes. It also found FreeRTOS too limited for communication between modules.
- Only the DJI C board is named as a build target. The README does not list other supported boards, motor models or a Zephyr version.
- Another open to-do item is moving to Zephyr SDK 1.0 and using CCM memory for template classes.
- Usage and development instructions are in the project wiki: https://robomaster-dlmu-cone.github.io/one-framework/develop.html. It was not read for this note.
- The README gives no control performance figures, match results or season.
- License is BSD-3-Clause. The README credits HNUYueLuRM/basic_framework as a source of RoboMaster code.
- Created 2025-04-24, last change 2026-07-26, 6 stars.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
