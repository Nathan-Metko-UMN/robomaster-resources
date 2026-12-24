# RMPP: STM32F407 robot firmware from team Potential (NJUPT)

<!-- source: https://github.com/njupt-robomasters/rmpp -->
<!-- section: embedded/robot-code -->
<!-- about: STM32F407 firmware from NJUPT's team Potential, with one CMake app per robot type over shared motor, PID, IMU, remote control and referee system libraries. -->

C and C++ firmware for RoboMaster robots by Potential, Nanjing University of Posts and Telecommunications. One CMake project holds a separate app for each robot type, including infantry, plus examples, all built on shared motor, PID, IMU, remote control and referee system code. The README does not say how complete each app is.

[Repository](https://github.com/njupt-robomasters/rmpp) · C · PoTenTial (Nanjing University of Posts and Telecommunications) · license: not stated · last change 2026-12-22 · **[Code tour](../code-tours/njupt-robomasters-rmpp.md)**

## What you need

- STM32F407 main controller board (board folder `boards/c_board`)
- CMSIS-DAP debug probe
- Arm GNU Toolchain (`arm-none-eabi-gcc`) on PATH
- CMake 3.22 or newer, and Ninja (both bundled with CLion)
- OpenOCD 0.12 or newer
- Python 3 for the maintenance scripts
- CLion (recommended), or VS Code with the CMake Tools and EmberProbe extensions

## Build and run

1. Install the Arm GNU Toolchain, CMake, Ninja and OpenOCD, and put them on PATH.
2. Optional: fetch the reference documents in `refs/` with `git submodule update --init`.
3. List the available apps: `cmake --list-presets`. Named examples are `infantry` and `examples-rc`.
4. Configure and build one app: `cmake --preset infantry`, then `cmake --build build/infantry`. The output is `build/infantry/rmpp.elf`.
5. Flash and reset: `openocd -f boards/c_board/stm32f4discovery.cfg -c "program build/infantry/rmpp.elf verify reset exit"`
6. In CLion: open the repository root, enable a preset in the CMake settings, build target `rmpp`, then add an `OpenOCD Download & Run` configuration using `boards/c_board/stm32f4discovery.cfg`.
7. In VS Code: pick a preset with `CMake: Select Configure Preset`, run `CMake: Build`, then flash or debug from the EmberProbe sidebar with `stm32f4x.cfg` and `cmsis-dap.cfg`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/njupt-robomasters/rmpp/blob/master/README.md) | Tool setup, build, flash and debug instructions, in Chinese |
| [`app/`](https://github.com/njupt-robomasters/rmpp/tree/master/app) | One folder per robot type plus examples; each starts at `app_main()` in `app.cpp` |
| app/<app>/chassis.cpp, gimbal.cpp, feeder.cpp | Constants at the top set robot parameters, remote control mapping and handling |
| `app/<app>/board.cmake` | `RMPP_BOARD` selects the board that the app uses |
| [`lib/`](https://github.com/njupt-robomasters/rmpp/tree/master/lib) | Shared algorithms and device code: motors, PID, IMU, remote control, referee system |
| `boards/<board>/rmpp.ioc` | CubeMX project with pins, baud rates and other hardware settings |
| `boards/<board>/bsp/` | Board support code for the peripherals |
| [`CMakePresets.json`](https://github.com/njupt-robomasters/rmpp/blob/master/CMakePresets.json) | Build presets, one for each app |
| [`tools/`](https://github.com/njupt-robomasters/rmpp/tree/master/tools) | Python scripts to update presets, build all apps and format code |
| [`midi/`](https://github.com/njupt-robomasters/rmpp/tree/master/midi) | MIDI source files for buzzer tunes |
| [`refs/`](https://github.com/njupt-robomasters/rmpp/tree/master/refs) | Reference documents (`shared-docs`), held as a git submodule |
| [`agents/`](https://github.com/njupt-robomasters/rmpp/tree/master/agents) | Working directory for AI coding agents |

## Good to know

- No license is stated. Ask the team before reusing or redistributing the code.
- To adapt it to another robot, start with the constants at the top of `chassis.cpp`, `gimbal.cpp` and `feeder.cpp` in the app folder. Pins and baud rates are changed in the board's `rmpp.ioc`.
- After adding an app, run `python tools/update_presets.py` so that it gets a build preset. `python tools/check_builds.py` builds every app and writes logs to `build/checks/`.
- The README does not list supported motors, the IMU model, chassis types, wiring or the full set of robot apps. Check `app/` and `lib/` for these.
- The README gives no test results, control performance figures or competition season.
- Presets build in Debug mode by default, so variables can be inspected while debugging.
- EmberProbe can attach without a reset, which helps when diagnosing a hang. It can also plot and edit global variables live and export CSV, which helps with PID tuning.
- EmberProbe picks the newest ELF in the workspace, so confirm the right app is selected before flashing. Only one OpenOCD instance can use a probe at a time.
- The repository was created 2026-01-30 and last changed 2026-12-22, so it is recent and may still change.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
