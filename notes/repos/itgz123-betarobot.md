# BetaRobot: STM32 C framework for DJI A, DJI C and DM_MC02 boards (team not stated)

<!-- source: https://github.com/itgz123/BetaRobot -->
<!-- section: embedded/frameworks -->
<!-- about: C firmware framework, used as a Git submodule, that gives RoboMaster apps drivers, libraries and CMake builds for DJI A, DJI C and DM_MC02 boards. -->

A C firmware framework by GitHub user itgz123 that an application repository adds as a Git submodule. It supplies board configuration, HAL setup, drivers, libraries and CMake build rules for three RoboMaster main controllers. It is a base to build on, not finished robot code: the default app entry file is empty.

[Repository](https://github.com/itgz123/BetaRobot) · C · license: MIT · last change 2026-12-23

## What you need

- Main controller: DM_MC02, DJI_A or DJI_C
- Python 3 for the setup script
- CMake 3.25 or newer
- Ninja
- `arm-none-eabi-gcc/g++` with C23 support (author tested GCC 15.2)
- OpenOCD, for the supplied board configurations
- STM32CubeMX with CMake export, only if you make your own HAL project
- Optional submodules: `umm_malloc` for `LIB_MALLOC`; `tflite-micro`, `CMSIS-NN` and `flatbuffers` for `LIB_TFLM`

## Build and run

1. In an empty Git application repository, run `git submodule add git@github.com:itgz123/BetaRobot.git BetaRobot`. Name the root folder as a valid CMake target, e.g. `my_robot`; it becomes the firmware name.
2. Run `python3 BetaRobot/scripts/init_app.py --board DM_MC02` (or `DJI_A`, `DJI_C`) and press Enter at the prompt to copy the basic project. `--list` describes each template item. Existing files are skipped.
3. In the app `CMakeLists.txt`, list the modules you need, e.g. `betarobot_use(DRV_DMMOTOR DRV_SBUS LIB_AXIS_PID_LITE)`. Dependencies between modules are resolved automatically.
4. Write your code starting from `app/app.c`, which is empty by default and starts no motors.
5. Configure with `cmake --preset default`.
6. Build with `cmake --build --preset Debug` or `cmake --build --preset Release`.
7. Open the application root, not the framework folder, in VS Code. The copied `launch.json` finds the ELF file from the folder name.
8. For an existing application, run `git submodule update --init BetaRobot`; the templates need not be copied again. Do not force-update a submodule that has local changes.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/itgz123/BetaRobot/blob/main/readme.md) | Setup, board selection, CubeMX and pin mapping, module selection (Chinese) |
| `scripts/init_app.py` | Creates a new application from templates; `--check` reports Git configuration and hooks |
| [`MyCMakeLists.md`](https://github.com/itgz123/BetaRobot/blob/main/MyCMakeLists.md) | Details of the build rules, including the `betarobot_jsf_av` options |
| [`CMakeLists.txt`](https://github.com/itgz123/BetaRobot/blob/main/CMakeLists.txt) | Framework entry point, included by the app with `add_subdirectory(BetaRobot)` |
| [`bsp/`](https://github.com/itgz123/BetaRobot/tree/main/bsp) | Board support modules; default board mappings are in `bsp/bsp_map/` |
| [`cubemx/`](https://github.com/itgz123/BetaRobot/tree/main/cubemx) | Built-in CubeMX projects; `cubemx/board_config/` holds a `bsp_board.h` per board |
| [`hal/`](https://github.com/itgz123/BetaRobot/tree/main/hal) | HAL-level modules selectable with `betarobot_use()` |
| [`drv/`](https://github.com/itgz123/BetaRobot/tree/main/drv) | Selectable driver modules |
| [`drvlib/`](https://github.com/itgz123/BetaRobot/tree/main/drvlib) | Selectable `DRVLIB_` modules |
| [`lib/`](https://github.com/itgz123/BetaRobot/tree/main/lib) | Selectable `LIB_` library modules |
| [`Middlewares/`](https://github.com/itgz123/BetaRobot/tree/main/Middlewares) | Third-party code, including optional submodules under `Third_Party/` |
| [`example/`](https://github.com/itgz123/BetaRobot/tree/main/example) | Examples; the README does not describe them |

## Good to know

- `BETAROBOT_BOARD` selects the CPU, FPU, startup file, linker script, `bsp_board.h`, SVD file and OpenOCD configuration together.
- For custom wiring, copy `cubemx` and `bsp_map` with the setup script, set `BETAROBOT_HAL_DIR` and `BETAROBOT_BSP_MAP_DIR` in the app CMake file, and enable `BSP_TIM` and `BSP_USB`. Paths passed with `-D` stay in the local build cache.
- Do not reuse a CubeMX project from a different MCU when changing boards. A self-generated HAL must keep the `function_in_main_c()` entry and the required TIM, USB and RTOS callbacks, each defined only once.
- Each application folder builds one firmware. Enabled modules become compile definitions on that target; no configuration header is generated.
- The build never downloads anything. Fetch optional libraries first, from the app root, with `git -C BetaRobot submodule update --init Middlewares/Third_Party/<name>`.
- After moving or renaming the application folder, clear the old `build/` folder, then configure and build again.
- The README names modules for BMI088 with a Kalman/ESKF filter, DM motors, SBUS, PID and trajectories, but has no full module list. Look in the `CMakeLists.txt` files of `bsp`, `hal`, `lib`, `drv` and `drvlib`.
- The README gives no flashing command, robot type, test results or team name. It shows no ready-made chassis, gimbal or shooter application.
- MIT license. The repository was created 2026-07-09, last changed 2026-12-23, and had 0 stars when indexed.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
