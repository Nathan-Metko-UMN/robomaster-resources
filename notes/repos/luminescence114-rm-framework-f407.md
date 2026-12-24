# RM_Framework_F407: layered STM32F407 firmware template for the DJI C board

<!-- source: https://github.com/Luminescence114/RM_Framework_F407 -->
<!-- section: embedded/frameworks -->
<!-- about: Layered STM32F407 firmware template for the DJI C board, with C++ application code, C board drivers, and a CMake, CLion and STM32CubeMX workflow. -->

A starting template for RoboMaster robot firmware on the DJI Development Board Type C, published by GitHub user Luminescence114. It separates C++ robot logic, C board drivers, and optional components and device drivers into three folders. The README describes no finished robot, chassis or gimbal control.

[Repository](https://github.com/Luminescence114/RM_Framework_F407) · C · license: not stated · last change 2024-11-30

## What you need

- DJI RoboMaster Development Board Type C (STM32F407); other boards need a port
- CLion (version not stated)
- STM32CubeMX (version not stated)
- CMake (version not stated here)
- DAPLink or ST-Link debug probe; a config file for each is included

## Build and run

1. Fork the repository, then `git clone` your fork.
2. Open the project folder in CLion.
3. Open `RM_Framework_F407.ioc` in STM32CubeMX and generate code. The `Core` folder is not in the repository listing, so do this before building.
4. In `Core/Src/main.c`, add the startup calls: `bsp_rc_init();` `bsp_led_init();` `bsp_led_set(255, 0, 0);`
5. Also add `bsp_can_init(E_CAN1, &hcan1);` and `bsp_can_init(E_CAN2, &hcan2);` for the two CAN buses.
6. Add `bsp_uart_init(E_UART_DEBUG, &huart1);` and change `huart1` if your debug serial port is a different one.
7. Build and run from CLion. `daplink.cfg` and `stlink.cfg` are the probe configs; the README does not explain how to select one.

## Where things are

| Path | What is there |
|---|---|
| [`readme.md`](https://github.com/Luminescence114/RM_Framework_F407/blob/master/readme.md) | Layer rules and quick start, in Chinese |
| [`APP/`](https://github.com/Luminescence114/RM_Framework_F407/tree/master/APP) | Main robot logic, written in C++ |
| [`BSP/`](https://github.com/Luminescence114/RM_Framework_F407/tree/master/BSP) | C wrappers for the board's peripherals; the quick start uses its remote control, LED, CAN and UART functions |
| [`Components/`](https://github.com/Luminescence114/RM_Framework_F407/tree/master/Components) | Optional modules and device drivers, with no robot logic |
| [`External/`](https://github.com/Luminescence114/RM_Framework_F407/tree/master/External) | Third-party static libraries |
| [`RM_Framework_F407.ioc`](https://github.com/Luminescence114/RM_Framework_F407/blob/master/RM_Framework_F407.ioc) | STM32CubeMX project used to generate the startup code |
| [`CMakeLists.txt`](https://github.com/Luminescence114/RM_Framework_F407/blob/master/CMakeLists.txt) | Build script |
| [`CMakeLists_template.txt`](https://github.com/Luminescence114/RM_Framework_F407/blob/master/CMakeLists_template.txt) | Template version of the build script |
| [`daplink.cfg`](https://github.com/Luminescence114/RM_Framework_F407/blob/master/daplink.cfg) | Debug probe config for DAPLink |
| [`stlink.cfg`](https://github.com/Luminescence114/RM_Framework_F407/blob/master/stlink.cfg) | Debug probe config for ST-Link |

## Good to know

- Layer rule: `APP` holds only robot logic, `BSP` must work without any other project code, and `Components` holds drivers and optional modules. The three parts are meant to stay independent.
- `-Werror` is on, so any compiler warning stops the build. Expect to fix warnings when you bring in older code.
- The author advises keeping code in `Core` to a minimum to avoid trouble. The initialization calls in `main.c` are the exception.
- The README does not list supported motors, sensors or control algorithms. Check `Components/` and `APP/` to see what is implemented.
- No compiler version, command-line build, flashing command or test result is given.
- No license is stated, so reuse terms are unclear. Ask the author before copying code into your own project.
- The repository was created and last changed on the same day, 2024-11-30, and has 0 stars. Do not count on maintenance.
- Team, season and target robot type are not stated.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
