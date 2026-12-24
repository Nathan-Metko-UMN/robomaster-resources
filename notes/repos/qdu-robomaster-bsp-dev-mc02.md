# bsp-dev-mc02: LibXR / XRobot starter firmware for the MC02 board, QDU-Robomaster

<!-- source: https://github.com/QDU-Robomaster/bsp-dev-mc02 -->
<!-- section: embedded/frameworks -->
<!-- about: LibXR / XRobot starter firmware for the STM32H723 MC02 board on FreeRTOS, with peripheral registration, a USB terminal, a heated BMI088 IMU and a buzzer alarm. -->

Board support package from QDU-Robomaster (Qingdao University) for the MC02 board with an STM32H723VGTx. It registers the board's peripherals with LibXR on FreeRTOS and ships one example configuration: a buzzer alarm and a heated BMI088 IMU. It is a base to build on, not firmware for a specific robot.

[Repository](https://github.com/QDU-Robomaster/bsp-dev-mc02) · C · WEILAI (Qingdao University) · license: Apache-2.0 · last change 2026-12-02

## What you need

- MC02 board (STM32H723VGTx)
- SWD debug probe usable with SEGGER Ozone, for the supplied debug project
- CMake and Ninja
- ST `starm-clang` toolchain on `PATH`, from STM32CubeCLT or the VS Code STM32Cube extension
- Python with pip, for `xrobot` 1.0.0 and `libxr` 6.0.0 (the code generator)
- STM32CubeMX, only to change the peripheral setup
- FreeRTOS and LibXR, both under `Middlewares/` (LibXR is a git submodule)

## Build and run

1. Clone with submodules: `git clone --recursive https://github.com/QDU-Robomaster/bsp-dev-mc02.git`, then `cd bsp-dev-mc02`.
2. Install the pinned tools: `pip install xrobot==1.0.0 libxr==6.0.0`.
3. Run `xrobot setup` to fetch the modules, check the configuration and generate `User/xrobot_main.hpp`.
4. Build: `cmake --preset Debug`, then `cmake --build --preset Debug`. The output is `build/Debug/CtrBoard-H7_ALL.elf`. A `Release` preset also exists.
5. Flash and debug: open `DevMC02.jdebug` in SEGGER Ozone. It connects over SWD at 4 MHz and loads the Debug build.
6. Connect to the board's USB HS CDC port to use the terminal.
7. To change modules or their settings, edit `User/xrobot.yaml` and refer to hardware by registered name, such as `spi2`, `usart1` or `fdcan1`.
8. To change peripherals, edit `CtrBoard-H7_ALL.ioc` in CubeMX, regenerate the code, then run `libxr stm32 setup`. Code inside the `User Code` regions is kept.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/QDU-Robomaster/bsp-dev-mc02/blob/master/README.md) | Setup, build and flash instructions in both Chinese and English |
| `User/xrobot.yaml` | Default configuration: buzzer alarm and BMI088 IMU modules with their pins and settings |
| `User/app_main.cpp` | Generated entry source: registers the hardware and calls `XROBOT_MAIN()` |
| `User/libxr_config.yaml` | LibXR peripheral parameters, database settings and code generator version |
| `Modules/modules.yaml` | List of modules used and the XRobot version |
| `Modules/sources.yaml` | Sources the modules are fetched from |
| [`xrobot.lock`](https://github.com/QDU-Robomaster/bsp-dev-mc02/blob/master/xrobot.lock) | Exact commit used for each module |
| [`CtrBoard-H7_ALL.ioc`](https://github.com/QDU-Robomaster/bsp-dev-mc02/blob/master/CtrBoard-H7_ALL.ioc) | CubeMX project with the pin and peripheral setup |
| [`cmake/`](https://github.com/QDU-Robomaster/bsp-dev-mc02/tree/master/cmake) | Toolchain file `starm-clang.cmake` and `LibXR.CMake` with build and optimization settings |
| [`Middlewares/`](https://github.com/QDU-Robomaster/bsp-dev-mc02/tree/master/Middlewares) | FreeRTOS and the LibXR submodule |
| [`DevMC02.jdebug`](https://github.com/QDU-Robomaster/bsp-dev-mc02/blob/master/DevMC02.jdebug) | SEGGER Ozone project for flashing and debugging |
| `.github/workflows/xrobot_stm32.yml` | CI that builds the Debug firmware and publishes it on a push to master or a `v*` tag |

## Good to know

- No robot-level code is described: the README mentions no chassis, gimbal, shooter, motor control or referee system modules. You add these as XRobot modules or your own code.
- Registered hardware covers GPIO, PWM, ADC, DAC, SPI, UART, FDCAN, RamFS, a terminal and a database. Each FDCAN port has two names: `fdcanN` for the FDCAN interface and `canN` for the CAN interface.
- The BMI088 IMU runs on `spi2` and is heated to a 45 °C target through `pwm_tim8_ch3n`. An ADC channel is used to cap heater power on 5 V or 24 V supply, and the hardware turns the heater off when the debugger halts the chip.
- The buzzer alarm uses `pwm_tim12_ch2` at 1500 Hz with a 300 ms / 300 ms pattern.
- The database uses a 32-byte block size because that is the smallest unit the H7 flash can write.
- `Modules/CMakeLists.txt`, the downloaded module folders and `User/xrobot_main.hpp` are not in git. Run `xrobot setup` on a fresh clone before building.
- Application code is compiled with `-Og` in Debug and `-Os` in Release. Change `LIBXR_OPT_DEBUG` and `LIBXR_OPT_RELEASE` at the top of `cmake/LibXR.CMake`.
- The README gives no board schematic, pin table, purchase source or test results. Ozone is the only flashing method it describes.
- Licensed under Apache-2.0. Bundled third-party code has its own licenses, listed in `NOTICE`.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
