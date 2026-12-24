# bsp-dev-c: LibXR / XRobot firmware base for RoboMaster Type C board (Qingdao University)

<!-- source: https://github.com/QDU-Robomaster/bsp-dev-c -->
<!-- section: embedded/frameworks -->
<!-- about: Qingdao University's LibXR / XRobot firmware base for the RoboMaster Type C board, with YAML configurations for hero, omni wheel infantry, sentry, drone and dart. -->

Firmware project for the RoboMaster Type C board (STM32F407, FreeRTOS) from Qingdao University's RoboMaster team. One project builds different robots, each chosen by a YAML file. Hero, two omni wheel infantry, sentry, drone and dart have real configurations; three others are placeholders.

[Repository](https://github.com/QDU-Robomaster/bsp-dev-c) · C · WEILAI (Qingdao University) · license: Apache-2.0 · last change 2026-12-02

## What you need

- RoboMaster Development Board Type C (STM32F407IGHx, Cortex-M4F)
- Python with `xrobot` 1.0.0 and `libxr` 6.0.0 (from pip)
- CMake and Ninja
- ST `starm-clang` on `PATH` (from STM32CubeCLT or the VS Code STM32Cube extension), or `arm-none-eabi-gcc`
- SWD debug probe: ST-Link, J-Link or CMSIS-DAP (DAPLink)
- STM32CubeMX, only to change pins or peripherals in `DevC.ioc`
- DR16 remote control for the hero, infantry, drone and dart configurations; hero and infantry also support the VT13 remote control

## Build and run

1. Clone with submodules: `git clone --recursive https://github.com/QDU-Robomaster/bsp-dev-c.git`, then `cd bsp-dev-c`. If you forgot the flag, run `git submodule update --init --recursive`.
2. Install the tools: `pip install xrobot==1.0.0 libxr==6.0.0`
3. Run `xrobot setup` to download the modules at the commits in `xrobot.lock`, check all configurations and generate `User/xrobot_main.hpp`.
4. Pick a robot: `xrobot gen -c User/RobotConfig/hero.yaml`. Before any selection, the default is `User/xrobot.yaml`, which only blinks the status LED.
5. Build: `cmake --preset debug`, then `cmake --build --preset debug`. Output is `build/debug/DevC.elf`. Other presets: `relWithDebInfo`, `release`, `minSizeRel`.
6. For GCC, add `-DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` when configuring.
7. Flash over SWD: open `DevC.jdebug` in SEGGER Ozone, use the ST-Link or J-Link entries in `.vscode/launch.json`, or for DAPLink run `./tools/ozone_openocd_launcher.sh --openocd-path <OpenOCD folder>` (GDB at `127.0.0.1:3333`).
8. After start-up, open the USB serial port named `XRobot Terminal` for the terminal. The auto-aim computer opens `XRobot AutoAim`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/QDU-Robomaster/bsp-dev-c/blob/master/README.md) | Chinese and English text: hardware names, configurations, build and flash steps |
| [`User/RobotConfig/`](https://github.com/QDU-Robomaster/bsp-dev-c/tree/master/User/RobotConfig) | Nine robot configurations in YAML, including `hero.yaml`, `sentry.yaml`, `aerial.yaml` and `dart.yaml` |
| [`User/xrobot.yaml`](https://github.com/QDU-Robomaster/bsp-dev-c/blob/master/User/xrobot.yaml) | Default configuration, BlinkLED only |
| [`User/app_main.cpp`](https://github.com/QDU-Robomaster/bsp-dev-c/blob/master/User/app_main.cpp) | Generated entry point: creates and registers the hardware objects, then calls `XROBOT_MAIN()` |
| [`User/libxr_config.yaml`](https://github.com/QDU-Robomaster/bsp-dev-c/blob/master/User/libxr_config.yaml) | Peripheral settings, including USB serial ports and the Flash database |
| [`Modules/modules.yaml`](https://github.com/QDU-Robomaster/bsp-dev-c/blob/master/Modules/modules.yaml) | List of modules used and the XRobot version |
| [`Modules/sources.yaml`](https://github.com/QDU-Robomaster/bsp-dev-c/blob/master/Modules/sources.yaml) | Sources the modules come from |
| [`xrobot.lock`](https://github.com/QDU-Robomaster/bsp-dev-c/blob/master/xrobot.lock) | Exact commit of each module |
| [`DevC.ioc`](https://github.com/QDU-Robomaster/bsp-dev-c/blob/master/DevC.ioc) | CubeMX project with the board's pin and peripheral setup |
| [`cmake/`](https://github.com/QDU-Robomaster/bsp-dev-c/tree/master/cmake) | Toolchain files and `LibXR.CMake`, which sets optimization levels |
| [`tools/`](https://github.com/QDU-Robomaster/bsp-dev-c/tree/master/tools) | Build, format and debug scripts |
| [`.github/workflows/xrobot_stm32.yml`](https://github.com/QDU-Robomaster/bsp-dev-c/blob/master/.github/workflows/xrobot_stm32.yml) | CI that builds all configurations and publishes firmware |

## Good to know

- The robot control code is not in this repository. `xrobot setup` downloads the chassis, gimbal, shooter and other modules, so a plain clone shows only the board layer and the configurations.
- `helm_infantry.yaml` (swerve infantry), `radar.yaml` and `wheel_leg.yaml` are placeholders that only blink an LED.
- The hero uses a mecanum chassis with power control; the sentry uses a swerve chassis. Both, and the two omni wheel infantry, include camera synchronization.
- To adapt it, write or edit a YAML file under `User/RobotConfig/`. Hardware is named by registered object, such as `can1`, `usart3` or `spi1`. Version 0.x used aliases such as `uart_dr16`; the README has a conversion table.
- USB OTG FS carries the terminal and USB OTG HS carries two more serial ports. Both USB devices share the same VID:PID, so the computer must tell the ports apart by interface name.
- The 64 KiB FreeRTOS heap sits in CCM RAM. The LibXR database uses the last two Flash sectors, so keep firmware out of them.
- After changing `DevC.ioc` and regenerating, or editing `User/libxr_config.yaml`, run `libxr stm32 setup`. It updates the generated files and keeps the `User Code` regions.
- The README gives no motor list, wiring diagram, tuning guide or measured results, and does not name a season.
- Apache-2.0 license. Bundled third-party code keeps its own licenses, listed in `NOTICE`. Built `.hex` and `.bin` files are published under Releases.

## Known problems and fixes

- **SharedTopic stops in libxr_fatal_error at startup with "Topic not found: %s/%s" (domain/name).** The topic must already exist when SharedTopic is constructed. The reply says to create the topic in CMD. No further detail or confirmation is given, but the issue is closed. ([issue 1](https://github.com/QDU-Robomaster/bsp-dev-c/issues/1))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
