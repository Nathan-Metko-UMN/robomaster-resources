# AIR-pump-hero: hero firmware on basic_framework, Alliance (NJUST), 2024

<!-- source: https://github.com/Alliance-EC/AIR-pump-hero -->
<!-- section: embedded/robot-code -->
<!-- about: STM32F407 C firmware for Alliance's 2024 air-pump hero, built on Hunan University's basic_framework; the README covers only the framework, not the hero. -->

C firmware for the main controller of Alliance's 2024 hero robot (Nanjing University of Science and Technology), in an air-pump version. It is built on Hunan University's basic_framework. The README describes only the shared framework, so how complete the hero code is cannot be told from it.

[Repository](https://github.com/Alliance-EC/AIR-pump-hero) · C · Alliance (Nanjing University of Science and Technology) · 2024 · license: see repository · last change 2024-07-15

## What you need

- RoboMaster Development Board Type C (STM32F407IG, onboard BMI088 IMU)
- Framework example gimbal: GM6020 motors, 2 axes
- Framework example shooter: M2006 feeder wheel motor, 2 M3508 friction wheel motors, MG90 servo for the ammo cover
- Framework example chassis: 4 mecanum wheels with a supercapacitor controller
- arm-gnu toolchain (arm-none-eabi), with Msys2 recommended on Windows
- VSCode; Segger Ozone for plotting variables and PID tuning
- Debug probe: J-Link or DAP
- STM32CubeMX for `basic_framework.ioc`; the code uses ST HAL and FreeRTOS

## Build and run

1. Install the arm-gnu toolchain, VSCode and the plugins listed in the VSCode and Ozone guide in `.Doc/` (Chinese). Put the debugger executables on your PATH.
2. Set the board layout and robot parameters in `robot_def.h` in the app layer (folder `application/`).
3. Edit the init configuration in each app: motor IDs, onboard computer serial port or VCP and baud rate, IMU rate, supercapacitor ID.
4. Open the project in VSCode and choose Terminal > Run Build Task. The output reports RAM, CCRAM and flash use.
5. Connect the debug probe, choose Terminal > Run Task, then `download_dap` or `download_jlink` to flash.
6. Pick a debug configuration in VSCode and press F5. The README describes J-Link server and OpenOCD options, each as launch or attach.
7. To test one bsp or module, replace `RoboInit()` in `main.c` with `BSPInit()`, include `bsp_init.h`, and follow the example in that module's own document.

## Where things are

| Path | What is there |
|---|---|
| [`application/`](https://github.com/Alliance-EC/AIR-pump-hero/tree/AIR-PUMP_hero/application) | App layer: robot logic. The README names chassis, gimbal, shoot and cmd apps; look here for the hero-specific code |
| [`modules/`](https://github.com/Alliance-EC/AIR-pump-hero/tree/AIR-PUMP_hero/modules) | Module layer: motors, IMU, PID, filters, remote control, message center |
| [`bsp/`](https://github.com/Alliance-EC/AIR-pump-hero/tree/AIR-PUMP_hero/bsp) | Board support layer: wrappers around ST HAL peripherals such as CAN |
| [`.Doc/`](https://github.com/Alliance-EC/AIR-pump-hero/tree/AIR-PUMP_hero/.Doc) | Chinese guides: tool setup, PID tuning, bug finding, coding rules, architecture |
| [`basic_framework.ioc`](https://github.com/Alliance-EC/AIR-pump-hero/blob/AIR-PUMP_hero/basic_framework.ioc) | STM32CubeMX project for pins, peripherals and FreeRTOS settings |
| [`CMakeLists.txt`](https://github.com/Alliance-EC/AIR-pump-hero/blob/AIR-PUMP_hero/CMakeLists.txt) | CMake build file |
| [`.vscode/`](https://github.com/Alliance-EC/AIR-pump-hero/tree/AIR-PUMP_hero/.vscode) | VSCode tasks for build, flash, RTT log and Ozone, plus debug configurations |
| [`Ozone_debug.jdebug`](https://github.com/Alliance-EC/AIR-pump-hero/blob/AIR-PUMP_hero/Ozone_debug.jdebug) | Segger Ozone debug project |
| [`Src/`](https://github.com/Alliance-EC/AIR-pump-hero/tree/AIR-PUMP_hero/Src) | Source folder in the usual CubeMX layout |
| [`2024_Hero.code-workspace`](https://github.com/Alliance-EC/AIR-pump-hero/blob/AIR-PUMP_hero/2024_Hero.code-workspace) | VSCode workspace for this hero project |
| [`LICENSE`](https://github.com/Alliance-EC/AIR-pump-hero/blob/AIR-PUMP_hero/LICENSE) | License text; GitHub does not recognize it as a standard license |

## Good to know

- The README does not mention the air pump, the hero's shooter, its wiring or any test results. That logic has to be read from the code, starting in `application/`.
- The hardware list in the README is the framework's standard infantry example, not a parts list for this hero. Check motor types and IDs in the code before wiring anything.
- Three layers: bsp wraps the hardware, modules use bsp, apps use modules. Apps exchange data only through publish-subscribe messages, so chassis, gimbal and shooter code do not include each other.
- The cmd app reads the remote control or onboard computer and publishes targets; the chassis, gimbal and shoot apps subscribe and drive the motors.
- One code base can cover several boards: macros in `robot_def.h` select the gimbal or chassis board, linked by CAN, SPI or UART.
- The README mentions a Makefile, `Makefile.upgrade` and two OpenOCD config files, but none is in the top-level file list. `CMakeLists.txt` is there, so check which build the VSCode task calls.
- The README advises against Keil. The arm-cc toolchain is possible, but you must generate an MDK project and add all framework files by hand.
- The robots shown in the README, including a 400 HP dual-gimbal sentry firing at 30 m/s, belong to Hunan University and are not results for this hero.
- GitHub reports the license as NOASSERTION, so read `LICENSE` before reuse. Last change was 2024-07-15. The README links Alliance's base framework, `2024_Control_New_Framework_Base`.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
