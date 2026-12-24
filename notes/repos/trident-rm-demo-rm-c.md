# Demo-RM-C: STM32F407 starter firmware with CMake and OpenOCD (Trident RoboMaster)

<!-- source: https://github.com/trident-rm/Demo-RM-C -->
<!-- section: embedded/tutorials -->
<!-- about: C11 starter project for the STM32F407IGH6 that blinks an LED and reads a key, with CMake/Ninja builds, OpenOCD flashing and VS Code debugging. -->

A C11 teaching project by Trident RoboMaster for the STM32F407IGH6. The onboard RGB LED switches on or off every 500 ms and stays on while KEY is held. It shows a full setup without Keil: STM32CubeMX, CMake/Ninja, OpenOCD flashing and VS Code debugging. The README describes no robot control code.

[Repository](https://github.com/trident-rm/Demo-RM-C) · C · Trident RoboMaster · license: not stated · last change 2026-11-13

## What you need

- Board with an STM32F407IGH6, an RGB LED and a KEY button
- Debug probe: CMSIS-DAP (default), ST-Link or J-Link
- Windows, Linux or macOS
- CMake 3.22 or newer (3.24 or newer for `--fresh`)
- Ninja
- ARM GNU Toolchain with C/C++ standard libraries (the one in STM32CubeCLT works)
- OpenOCD, configs based on 0.12.0
- Optional: VS Code with the Cortex-Debug extension
- Optional: clangd for completion and diagnostics

## Build and run

1. Install the tools and add their executable folders to `PATH`. Check with `cmake --version`, `ninja --version` and `arm-none-eabi-gcc --version`.
2. From the project root, configure once: `cmake --preset Debug`. Preset names are case-sensitive.
3. Build: `cmake --build --preset Debug --parallel`. The output is `build/Debug/Demo-RM-C.elf` plus a `.map` file.
4. Flash with CMSIS-DAP: `openocd -f openocd/cmsis-dap.cfg -c "program {build/Debug/Demo-RM-C.elf} verify reset exit"`.
5. For another probe, use `openocd/stlink.cfg` or `openocd/jlink.cfg` in the same command.
6. Check the board: the RGB LED toggles every 500 ms, stays on while KEY is held, and blinks again after release.
7. To debug, open the project in VS Code with Cortex-Debug installed and press F5. Settings are in `.vscode/launch.json`.
8. For a release build, use the `Release` preset in both CMake commands and flash `build/Release/Demo-RM-C.elf`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/trident-rm/Demo-RM-C/blob/main/README.md) | Setup, build, flash, debug and clangd instructions, in Chinese |
| [`Core/`](https://github.com/trident-rm/Demo-RM-C/tree/main/Core) | Application code, including `Core/Src/main.c` |
| [`Demo-RM-C.ioc`](https://github.com/trident-rm/Demo-RM-C/blob/main/Demo-RM-C.ioc) | STM32CubeMX project file for pins, clocks and peripherals |
| [`CMakePresets.json`](https://github.com/trident-rm/Demo-RM-C/blob/main/CMakePresets.json) | Debug and Release presets: Ninja generator, toolchain, build folders |
| [`CMakeLists.txt`](https://github.com/trident-rm/Demo-RM-C/blob/main/CMakeLists.txt) | Main CMake build file |
| [`cmake/`](https://github.com/trident-rm/Demo-RM-C/tree/main/cmake) | CMake support files |
| [`openocd/`](https://github.com/trident-rm/Demo-RM-C/tree/main/openocd) | OpenOCD configs for CMSIS-DAP, ST-Link and J-Link |
| [`.vscode/`](https://github.com/trident-rm/Demo-RM-C/tree/main/.vscode) | VS Code settings, including the Cortex-Debug `launch.json` |
| [`.clangd`](https://github.com/trident-rm/Demo-RM-C/blob/main/.clangd) | clangd settings; reads the compile database in `build/Debug` |
| [`Drivers/`](https://github.com/trident-rm/Demo-RM-C/tree/main/Drivers) | Vendor drivers, including the STM32F4 HAL |
| [`STM32F407XX_FLASH.ld`](https://github.com/trident-rm/Demo-RM-C/blob/main/STM32F407XX_FLASH.ld) | Linker script |
| [`STM32F407.svd`](https://github.com/trident-rm/Demo-RM-C/blob/main/STM32F407.svd) | Peripheral register description for the STM32F407 |

## Good to know

- The README describes only the LED and key demo. It mentions no motor control, CAN, RTOS, IMU or referee system code.
- Debug builds use `-O0 -g3`; Release builds use `-Os -g0`, so Release has no debug symbols.
- The README names the chip but not the board. Compare the LED and KEY pins in `Demo-RM-C.ioc` with your board before flashing.
- clangd needs the editor startup argument `--query-driver=**/arm-none-eabi-gcc*` to find the ARM headers. Run `cmake --preset Debug` first to create `compile_commands.json`.
- `.clangd` removes `USE_HAL_DRIVER` only when HAL headers are parsed alone, to avoid false include-order errors. Real builds keep the macro.
- After changing or moving the compiler, use a new build folder or reconfigure with `cmake --preset Debug --fresh` (CMake 3.24 or newer).
- No license is stated, so ask the team before reusing its code.
- Created 2026-11-06 and last changed 2026-11-13, with 0 stars at indexing.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
