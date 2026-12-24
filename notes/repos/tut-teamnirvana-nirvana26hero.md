# Nirvana26Hero: STM32F407 hero firmware on basic_framework (TUT Nirvana, 2026)

<!-- source: https://github.com/TUT-TeamNirvana/Nirvana26Hero -->
<!-- section: embedded/robot-code -->
<!-- about: STM32F407 C firmware for team Nirvana's 2026 hero robot, based on Hunan University's basic_framework. The README has no hero-specific information. -->

C firmware for the 2026 season hero robot of team Nirvana (TUT), built on the 2022-2023 basic_framework from Hunan University's YueLu team. The README is the framework's own text, so it does not describe the hero itself or how finished the code is.

[Repository](https://github.com/TUT-TeamNirvana/Nirvana26Hero) · C · Nirvana (Tianjin University of Technology) · 2026 · license: MIT · last change 2026-03-26

## What you need

- RoboMaster Development Board Type C (STM32F407IG), the framework's example board
- Onboard BMI088 IMU
- Framework example gimbal and shooter: GM6020 gimbal motors, M2006 feeder wheel, 2 M3508 friction wheels
- Framework example chassis: 4 mecanum wheels with a supercapacitor controller
- Arm GNU toolchain (arm-none-eabi); MSYS2 is the recommended way to install it
- VSCode, with Segger Ozone for live plots and debugging
- J-Link or DAP debug probe
- FreeRTOS and ST HAL, generated with STM32CubeMX

## Build and run

1. Install the Arm GNU toolchain, preferably through MSYS2, and add the tools to PATH. The VSCode and Ozone guide in `.Doc/` (in Chinese) covers the setup.
2. Set the board layout and robot parameters in `robot_def.h` in the app layer (`application/` here).
3. Edit the init configuration in each app: motor IDs, onboard computer link (UART or USB virtual COM port) and baud rate, IMU rate, supercapacitor ID.
4. Open the project in VSCode and choose Terminal > Run Build Task. The output reports RAM, CCRAM and flash use.
5. Connect the debug probe, choose Terminal > Run Task, then `download_dap` or `download_jlink`.
6. To debug, pick a configuration in the VSCode debug tab and press F5.
7. To test one driver alone, replace `RoboInit()` in `main.c` with `BSPInit()`, include `bsp_init.h` and the driver header, then follow that driver's own document.

## Where things are

| Path | What is there |
|---|---|
| [`application/`](https://github.com/TUT-TeamNirvana/Nirvana26Hero/tree/main/application) | App layer: robot-specific code. The framework defines command, gimbal, chassis and shoot apps here |
| [`modules/`](https://github.com/TUT-TeamNirvana/Nirvana26Hero/tree/main/modules) | Module layer: motors, IMU, referee system, remote control, supercapacitor, algorithms, message center |
| [`bsp/`](https://github.com/TUT-TeamNirvana/Nirvana26Hero/tree/main/bsp) | Board support layer: CAN, UART, SPI, I2C, USB, PWM, ADC, GPIO, flash, log, timing |
| [`.Doc/`](https://github.com/TUT-TeamNirvana/Nirvana26Hero/tree/main/.Doc) | Framework guides in Chinese: environment setup, architecture, PID tuning, bug finding |
| [`Nirvana26Hero.ioc`](https://github.com/TUT-TeamNirvana/Nirvana26Hero/blob/main/Nirvana26Hero.ioc) | STM32CubeMX project with pin and peripheral setup |
| [`Src/`](https://github.com/TUT-TeamNirvana/Nirvana26Hero/tree/main/Src) | Source folder of the CubeMX project |
| [`Makefile`](https://github.com/TUT-TeamNirvana/Nirvana26Hero/blob/main/Makefile) | Main build file; `Makefile.upgrade` is a scripted alternative |
| [`CMakeLists.txt`](https://github.com/TUT-TeamNirvana/Nirvana26Hero/blob/main/CMakeLists.txt) | CMake build, with `CMakePresets.json` and `cmake/` |
| [`.vscode/`](https://github.com/TUT-TeamNirvana/Nirvana26Hero/tree/main/.vscode) | Build, flash, log and debug tasks |
| [`openocd_dap.cfg`](https://github.com/TUT-TeamNirvana/Nirvana26Hero/blob/main/openocd_dap.cfg) | OpenOCD configuration for DAP probes; `openocd_jlink.cfg` is the J-Link version |

## Good to know

- The README does not say what Nirvana changed. It gives no hero motors, wheel type, shooter design, CAN IDs or test results, so read `application/` and compare it with upstream basic_framework.
- The hardware listed under needs is the framework's standard infantry example. The hero may use different motors and wheels.
- Apps exchange data through publish-subscribe messages: the command app publishes targets, and chassis, gimbal and shoot subscribe. This keeps the apps independent of each other.
- Modules and drivers are C objects created with `XXXRegister(config)`, which returns an instance pointer. Drivers call back into modules through function pointers.
- Conditional compilation in `robot_def.h` supports multi-board robots, such as one board on the gimbal and one on the chassis.
- The root holds a PDF of the referee system serial protocol appendix V1.9.0 (2025-07-03), in Chinese. Whether the parser in the code matches that version is not stated.
- The repository was created on 2026-03-25 and last changed on 2026-03-26, with 0 stars. It looks like a one-time code upload.
- For a new project, start from upstream `HNUYueLuRM/basic_framework`. Its authors also released powerful_framework, a C++ rewrite that uses CMake and Ninja.
- The license is MIT: reuse is allowed if the copyright and license notice are kept.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
