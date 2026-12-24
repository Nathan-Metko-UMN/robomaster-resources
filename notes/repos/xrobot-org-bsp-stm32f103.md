# bsp_stm32f103: XRobot / LibXR starter firmware project for the STM32F103RC

<!-- source: https://github.com/xrobot-org/bsp_stm32f103 -->
<!-- section: embedded/frameworks -->
<!-- about: Starter project for running XRobot and LibXR on an STM32F103RC with FreeRTOS, CubeMX and a USB terminal; its only application is a blinking status LED. -->

Board support project from xrobot-org that runs the XRobot module system and LibXR on an STM32F103RCTx with FreeRTOS and a USB terminal. The only configured application is a blinking status LED, so it is a starting template, not firmware for a specific robot.

[Repository](https://github.com/xrobot-org/bsp_stm32f103) · C · license: Apache-2.0 · last change 2026-10-11

## What you need

- STM32F103RCTx board
- SWD debug probe
- ST `starm-clang` toolchain on `PATH` (from STM32CubeCLT or the VS Code STM32Cube extension)
- CMake and Ninja
- Python with pip, for `xrobot` 1.0.0 and `libxr` 6.0.0
- STM32CubeProgrammer command line, for flashing
- STM32CubeMX, only to change peripherals
- Git with submodule support (LibXR is a submodule)

## Build and run

1. Clone with submodules: `git clone --recursive https://github.com/xrobot-org/bsp_stm32f103.git`, then `cd bsp_stm32f103`.
2. Install the pinned tools: `pip install xrobot==1.0.0 libxr==6.0.0`.
3. Run `xrobot setup` to fetch modules, check the configuration and generate `User/xrobot_main.hpp`.
4. Build: `cmake --preset debug`, then `cmake --build --preset debug`. Output is `build/debug/BluePill.elf`.
5. Flash over SWD: `STM32_Programmer_CLI --connect port=swd --download build/debug/BluePill.elf -hardRst -rst --start`, or use the VS Code task `Build + Flash`.
6. Connect to the terminal over USB CDC. The status LED should blink with a 250 ms cycle.
7. To change the application, edit `User/xrobot.yaml` using the registered hardware names.
8. To change peripherals, edit `STM32F103RC.ioc` in CubeMX, regenerate the code, then run `libxr stm32 setup`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/xrobot-org/bsp_stm32f103/blob/master/README.md) | Setup, build and flash guide in both Chinese and English |
| `User/xrobot.yaml` | Application configuration: one BlinkLED instance on `LED` |
| `User/app_main.cpp` | Generated entry source: registers hardware and starts XRobot |
| `User/libxr_config.yaml` | LibXR peripheral parameters and code generator version |
| [`STM32F103RC.ioc`](https://github.com/xrobot-org/bsp_stm32f103/blob/master/STM32F103RC.ioc) | CubeMX project for pins and peripherals |
| `Modules/modules.yaml` | Modules in use and the XRobot version |
| `Modules/sources.yaml` | Sources that modules are fetched from |
| [`xrobot.lock`](https://github.com/xrobot-org/bsp_stm32f103/blob/master/xrobot.lock) | Commit used for each module |
| [`cmake/`](https://github.com/xrobot-org/bsp_stm32f103/tree/master/cmake) | Toolchain files and `LibXR.CMake`, which holds the optimization settings |
| [`Middlewares/`](https://github.com/xrobot-org/bsp_stm32f103/tree/master/Middlewares) | FreeRTOS and the LibXR submodule |
| `.vscode/tasks.json` | VS Code tasks for building, flashing and listing debug probes |
| `.github/workflows/xrobot_stm32.yml` | CI that builds and publishes firmware |

## Good to know

- The README has no motor control, referee system or other robot functions. Those must come from other XRobot modules or your own code.
- Registered hardware names: `LED`, `PA8`, `pwm_tim2_ch3`, `adc1_adc_channel_0`, `spi1`, `usart1`, `i2c1`, `usb_fs_cdc`, `ramfs`, `terminal`, `power_manager`. No CAN device is in this list.
- The CMake project is named `BluePill`, but the target chip is the STM32F103RCTx. The README does not name a specific board or give a schematic, so check pins in `STM32F103RC.ioc` against your hardware.
- `libxr stm32 setup` rewrites `User/app_main.cpp` and other generated files but keeps the `User Code` regions. Put your own edits there.
- `Modules/<owner>/<Repo>/`, `Modules/CMakeLists.txt` and `User/xrobot_main.hpp` are generated and not in Git, so run `xrobot setup` before the first build.
- Presets are `debug`, `relWithDebInfo`, `release` and `minSizeRel`. Application code uses `-Og` in Debug and `-Os` in Release, set in `cmake/LibXR.CMake`.
- CI publishes firmware on a push to master, which also tags the next patch version, or on a `v*` tag push. Account for this if you fork it.
- Licensed under Apache-2.0. Licenses of bundled third-party code are listed in `NOTICE`.
- The library index also mentions an MSPM0G3519 project, but this repository's README and file list only cover the STM32F103.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
