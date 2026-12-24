# basic_framework_MC02: YueLu (Hunan University) C firmware framework for the DM-MC02 board

<!-- source: https://github.com/HNUYueLuRM/basic_framework_MC02 -->
<!-- section: embedded/frameworks -->
<!-- about: Hunan University YueLu's layered C robot firmware framework ported to the Damiao DM-MC02 board (STM32H723), without Flash and USB support so far. -->

Port of Hunan University YueLu's general robot firmware framework from the STM32F407 RoboMaster C board to the Damiao MC02 board (STM32H723VGT6). It gives drivers, modules and example gimbal, chassis, shooter and command apps. Flash storage and USB are not ported yet.

[Repository](https://github.com/HNUYueLuRM/basic_framework_MC02) · C · YueLu (Hunan University) · 2026 · license: MIT · last change 2026-05-21

## What you need

- Damiao DM-MC02 board (STM32H723VGT6)
- J-Link V9 or later for J-Link debugging (V7 and OB do not support the H7; V8 untested)
- Arm GNU toolchain (arm-none-eabi); Msys2 is the recommended way to install it
- VSCode as editor; Segger Ozone for live plots and debugging
- STM32CubeMX to change pins or task stacks (`Basic_Framework_MC02.ioc`)
- FreeRTOS, ST HAL and CMSIS-DSP; HAL and CMSIS sources are under `Drivers/`
- Example robot in the original README: GM6020 gimbal motors, M3508 friction wheels, M2006 feeder wheel, MG90 servo, mecanum chassis

## Build and run

1. Install the Arm GNU toolchain and Make, and put the tool folders on PATH. The VSCode and Ozone guide in `.Doc/` covers the setup (Chinese).
2. Set the board layout and robot parameters in `robot_def.h` in the application folder.
3. Set motor IDs, onboard computer serial port and baud rate, IMU rate and supercapacitor ID in the init code of each app.
4. Build with the root `Makefile` (run `make` in the repository root). The README uses a VSCode build task, but this port has no `tasks.json`.
5. Connect the debugger and flash the board. The README's `download_dap` and `download_jlink` tasks are not in this port, so add your own task or use your debugger's software.
6. Debug in Ozone with the root project file `h723ozone.jdebug`.
7. To test one driver or module, replace `RoboInit()` in `main.c` with `BSPInit()` (include `bsp_init.h`), then run the example from that module's document.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/HNUYueLuRM/basic_framework_MC02/blob/master/README.md) | Short port notes first, then the full README of the original C board framework (Chinese) |
| [`.Doc/`](https://github.com/HNUYueLuRM/basic_framework_MC02/tree/master/.Doc) | Guides (Chinese): tool setup, architecture and coding rules, PID tuning, bug finding, do and do not list |
| [`application/`](https://github.com/HNUYueLuRM/basic_framework_MC02/tree/master/application) | Top layer: robot apps and robot configuration |
| [`modules/`](https://github.com/HNUYueLuRM/basic_framework_MC02/tree/master/modules) | Middle layer: motors, IMU, referee system, remote control, supercapacitor, algorithms, message center |
| [`bsp/`](https://github.com/HNUYueLuRM/basic_framework_MC02/tree/master/bsp) | Board layer: wrappers for the chip peripherals; the main changes of this port are here |
| [`Core/Src/fdcan.c`](https://github.com/HNUYueLuRM/basic_framework_MC02/blob/master/Core/Src/fdcan.c) | FDCAN peripheral setup |
| [`Core/Src/main.c`](https://github.com/HNUYueLuRM/basic_framework_MC02/blob/master/Core/Src/main.c) | Program entry, where `RoboInit()` is called according to the README |
| [`Basic_Framework_MC02.ioc`](https://github.com/HNUYueLuRM/basic_framework_MC02/blob/master/Basic_Framework_MC02.ioc) | STM32CubeMX project with pin and peripheral setup |
| [`Makefile`](https://github.com/HNUYueLuRM/basic_framework_MC02/blob/master/Makefile) | Build file; Flash and USB module options are removed |
| [`STM32H723VGTx_FLASH.ld`](https://github.com/HNUYueLuRM/basic_framework_MC02/blob/master/STM32H723VGTx_FLASH.ld) | Linker script for the STM32H723VG |
| [`h723ozone.jdebug`](https://github.com/HNUYueLuRM/basic_framework_MC02/blob/master/h723ozone.jdebug) | Segger Ozone debug project |

## Good to know

- Most of the README is copied from the original C board (STM32F407IG) framework. Only its opening section describes this port, so some statements may not hold here.
- The Flash and USB modules are not ported and are left out of the Makefile. Use a serial port, not USB, for the onboard computer link.
- FDCAN is configured to be compatible with CAN 2.0, and the DSP library was changed to suit the Cortex-M7.
- Three layers: board drivers, modules, apps. Apps exchange data only by publish and subscribe messages. Drivers and modules are created with `XXXRegister(config)`, which returns an instance pointer.
- Listed motor support: DJI, HT04, LK, stepper motors and servos. Other modules include BMI088, IST8310, TFmini Plus, OLED, DT7/DR16 remote, VOFA and seasky protocols.
- For another robot, change sensor position, wheel track, wheelbase, feeder wheel capacity and magazine load in `robot_def.h`. The README says several boards linked by CAN, SPI or UART are supported by conditional compilation.
- The README mentions a `CMakeLists.txt`, `Makefile.upgrade`, OpenOCD config files, and VSCode tasks and `launch.json`. None of these are in this port; `.vscode/` holds only `settings.json`.
- No test results are given for the MC02 port. The robots shown in the README belong to the original framework. The repository was created and last changed on 2026-05-21.
- MIT license. The README links the original basic_framework and a newer C++ rewrite, powerful_framework, which uses CMake and Ninja.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
