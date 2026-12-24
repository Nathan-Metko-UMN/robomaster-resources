# basic_framework: C firmware framework for RoboMaster, YueLu (Hunan University), 2023

<!-- source: https://github.com/HNUYueLuRM/basic_framework -->
<!-- section: embedded/frameworks -->
<!-- about: Layered C firmware framework for the RoboMaster Type C board (STM32F407, FreeRTOS) from YueLu, Hunan University, with a mecanum infantry example and Chinese guides. -->

General embedded control framework in C from YueLu's 2022-2023 season, layered as BSP, modules and apps on FreeRTOS. The example app drives a standard mecanum infantry. The team says its hero, engineer, sentry, drone and balancing infantry code uses the same structure.

[Repository](https://github.com/HNUYueLuRM/basic_framework) · C · YueLu (Hunan University) · 2023 · license: MIT · last change 2026-11-06

## What you need

- RoboMaster Development Board Type C (STM32F407IG, onboard BMI088 IMU)
- Example gimbal: 2-axis with GM6020 motors
- Example shooter: M2006 feeder wheel motor, two M3508 friction wheel motors, MG90 servo for the ammo cover
- Example chassis: four mecanum wheels with a supercapacitor controller
- DT7 remote with DR16 receiver (supported by a module)
- Debug probe: DAP or J-Link (OpenOCD configs for both)
- Arm GNU toolchain (arm-none-eabi), Msys2 recommended
- VS Code; Segger Ozone for plotting variables, SystemView for task timing
- STM32CubeMX to change peripherals or task stack sizes

## Build and run

1. Install the Arm GNU toolchain, preferably through Msys2 (mingw64, ucrt64 or clang64), and add the tools to PATH. The setup guide in `.Doc/` covers this.
2. Edit `robot_def.h` in `application/` (the README calls the folder `app`) to set the board layout and robot parameters.
3. Set the init config in each app: motor IDs, onboard computer link (UART or USB virtual COM port) and baud rate, IMU rate, supercapacitor ID.
4. Open the project in VS Code and choose Terminal > Run Build Task. The output reports RAM, CCRAM and flash use.
5. Connect the probe, choose Terminal > Run Task, then `download_dap` or `download_jlink`.
6. Press F5 to debug. `launch.json` has launch and attach setups for J-Link and OpenOCD.
7. To test one BSP or module, replace `RoboInit()` in `main.c` with `BSPInit()` and include `bsp_init.h`. Comment out the RTOS init, then run the example from that module's document in `while(1)`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/HNUYueLuRM/basic_framework/blob/master/README.md) | Overview of architecture, data flow, tools and usage (Chinese) |
| [`.Doc/`](https://github.com/HNUYueLuRM/basic_framework/tree/master/.Doc) | Eight guides, including environment setup, architecture and coding rules with a file tree, PID tuning and bug finding |
| [`application/`](https://github.com/HNUYueLuRM/basic_framework/tree/master/application) | Robot apps: command, gimbal, chassis, balancing chassis, shooter; also robot settings and task setup |
| [`modules/`](https://github.com/HNUYueLuRM/basic_framework/tree/master/modules) | Motors, referee system, onboard computer link, remote, IMU, supercapacitor, algorithms, message center, watchdog |
| [`bsp/`](https://github.com/HNUYueLuRM/basic_framework/tree/master/bsp) | Wrappers over ST HAL: USART, SPI, I2C, CAN, USB, GPIO, PWM, ADC, flash, log, DWT timing |
| [`basic_framework.ioc`](https://github.com/HNUYueLuRM/basic_framework/blob/master/basic_framework.ioc) | STM32CubeMX project for pins, peripherals and FreeRTOS |
| [`Makefile`](https://github.com/HNUYueLuRM/basic_framework/blob/master/Makefile) | Main build file; `Makefile.upgrade` is a scripted version for advanced users |
| [`CMakeLists.txt`](https://github.com/HNUYueLuRM/basic_framework/blob/master/CMakeLists.txt) | Optional CMake build, with little guidance in the README |
| [`.vscode/`](https://github.com/HNUYueLuRM/basic_framework/tree/master/.vscode) | Build, flash, log terminal and debug tasks |
| [`openocd_dap.cfg`](https://github.com/HNUYueLuRM/basic_framework/blob/master/openocd_dap.cfg) | OpenOCD settings for DAP probes; `openocd_jlink.cfg` is the J-Link version |

## Good to know

- Apps exchange data by publish-subscribe: the command app reads the remote or onboard computer and publishes targets; chassis, gimbal and shooter subscribe.
- BSP and module objects are C structs created by `XXXRegister(config)`, which returns an instance pointer. Lower layers call upper ones through callbacks, and a watchdog module reports offline devices.
- Conditional compilation supports several boards, for example one on the gimbal and one on the chassis, linked by CAN, SPI or UART.
- For another robot, change sensor position, wheel spacing and feeder wheel capacity in `robot_def.h`, plus motor IDs in the apps. The team suggests forking, then cherry-picking BSP and module updates.
- The BSP layer is tied to ST HAL. The team says other ST chips need few changes there, while other vendors' chips need the BSP functions rewritten.
- The README lists DJI, Haitai HT04, LK-TECH, stepper and servo motor modules. The index entry also lists Damiao motors and the 2026 V2.0.0 referee protocol, which the README does not mention.
- Keil still works, but all sources and headers must be added by hand, and the team advises against it.
- The README gives no control accuracy or timing measurements. Its documentation is in Chinese.
- MIT license. The team has also released powerful_framework, a C++ rewrite on Gitee with CMake and Ninja, new messaging and protected data sharing between tasks.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
